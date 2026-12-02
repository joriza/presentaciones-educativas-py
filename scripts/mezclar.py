#!/usr/bin/env python3
"""Mezcla + mux parametrizables para una generación (reemplaza el script
one-off por presentación).

1. Lee los MARK del dry-run/stderr de la escena desde «<gen>/marks.log».
2. Lee las duraciones medidas («<gen>/tts_medicion.json», producido por
   scripts/generar_tts.py).
3. Verifica que cada locución entra en su ventana (inicio = MARK + 300 ms;
   tolerancia −0,5 s) y FALLA si alguna desborda.
4. Mezcla sobre silencio de la duración exacta del video (amix normalize=0,
   volume=1.3, alimiter 0.87) -> narracion.wav en temp.
5. Mux con el video sin recodificar (AAC 128k) -> «<gen>/<tema>.mp4».
6. volumedetect sobre el MP4 FINAL: pico ≤ −0,9 dB.

Uso:
    python scripts/mezclar.py --gen salidas/261203-1000-tema --tema cabecera_dns
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

START_PAD_MS = 300
TOLERANCE_S = 0.5
MIX_FILTER_TAIL = ("amix=inputs={n}:normalize=0,volume=1.3,"
                   "alimiter=limit=0.87:attack=5:release=80:level=false[aout]")

PROYECTO = Path(__file__).resolve().parent.parent


def sh(cmd: list[str]) -> tuple[int, str]:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True)
    except OSError as exc:
        return 127, f"no se pudo ejecutar {cmd[0]}: {exc}"
    return p.returncode, (p.stderr or p.stdout).strip()


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gen", required=True, type=Path,
                        help="carpeta de la generación")
    parser.add_argument("--tema", required=True,
                        help="nombre base del entregable <tema>.mp4")
    parser.add_argument("--marks", default="marks.log", type=Path,
                        help="archivo de marcas dentro de <gen> (default: marks.log)")
    args = parser.parse_args()

    gen = (PROYECTO / args.gen).resolve() if not args.gen.is_absolute() else args.gen
    log = gen / args.marks
    if not log.is_file():
        print(f"ERROR: no existe {log} (renderizar la escena redirigiendo stderr: "
              f"... 2> salidas/<gen>/marks.log, o pasar --marks <archivo>)")
        return 1
    video = gen / ".manim_media" / "videos" / args.tema / "480p30" / \
        f"{args.tema.replace('_', '').title().replace('-', '')}.mp4"
    # El nombre de clase del video lo fija Manim según la clase de la escena;
    # se autodetecta si el nombre derivado no existe.
    if not video.exists():
        candidatos = sorted((gen / ".manim_media" / "videos").glob("*/*.mp4")) \
            if (gen / ".manim_media" / "videos").is_dir() else []
        if len(candidatos) == 1:
            video = candidatos[0]
        else:
            print(f"ERROR: video no encontrado en {gen}/.manim_media/videos "
                  f"(renderizar primero; candidatos: {len(candidatos)})")
            return 1
    final = gen / f"{args.tema}.mp4"

    marks: dict[str, float] = {}
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.search(r"MARK (\S+) (\d+\.\d+)", line)
        if m:
            marks[m.group(1)] = float(m.group(2))
    try:
        medicion = json.loads((gen / "tts_medicion.json").read_text(encoding="utf-8"))
        clips = medicion["clips"]
    except (OSError, ValueError, KeyError) as exc:
        print(f"ERROR leyendo tts_medicion.json: {exc}")
        return 1

    if not video.exists():
        print(f"ERROR: no está el video renderizado: {video}")
        return 1
    rc, err = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                  "-of", "csv=p=0", str(video)])
    if rc != 0:
        print(f"ERROR ffprobe video: {err[-300:]}")
        return 1
    video_dur = float(err.strip().splitlines()[-1])
    print(f"video: {video_dur:.2f} s ({video.name})")

    # Orden de mezcla: el orden de los clips en la medición; ventana de cada
    # locución = desde su MARK hasta el MARK del clip siguiente (o fin de video).
    order = list(clips.keys())
    faltan = [t for t in order if t not in marks]
    if faltan:
        print(f"ERROR: MARK faltantes para: {', '.join(faltan)} (¿marks.log desactualizado?)")
        return 1
    bounds = {**marks, "END": video_dur}
    fallos = []
    for i, tag in enumerate(order):
        start = marks[tag] + START_PAD_MS / 1000
        fin_ventana = bounds["END" if i == len(order) - 1 else order[i + 1]]
        margen = fin_ventana - (start + clips[tag]["dur"])
        estado = "OK " if margen >= 0 else "DESBORDE"
        if margen < -TOLERANCE_S:
            fallos.append(tag)
        print(f"{tag:8s} start={start:7.2f}  dur={clips[tag]['dur']:6.2f}  "
              f"fin={start + clips[tag]['dur']:7.2f}  ventana_hasta={fin_ventana:7.2f}  "
              f"margen={margen:+5.2f}  {estado}")
    if fallos:
        print(f"ERROR: locuciones desbordadas: {', '.join(fallos)}")
        return 1

    tmp = Path(tempfile.mkdtemp(prefix="mix_"))
    wav = tmp / "narracion.wav"
    inputs = ["-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", f"{video_dur:.3f}"]
    for tag in order:
        inputs += ["-i", clips[tag]["file"]]
    partes = []
    for i, tag in enumerate(order, start=1):
        delay = round(marks[tag] * 1000 + START_PAD_MS)
        partes.append(f"[{i}]adelay={delay}[a{i}]")
    partes.append("[0]" + "".join(f"[a{i}]" for i in range(1, len(order) + 1))
                  + MIX_FILTER_TAIL.format(n=len(order) + 1))
    rc, err = sh(["ffmpeg", "-y", "-v", "error"] + inputs
                 + ["-filter_complex", ";".join(partes), "-map", "[aout]",
                    "-t", f"{video_dur:.3f}", "-c:a", "pcm_s16le", str(wav)])
    if rc != 0 or not wav.exists():
        print(f"ERROR mezcla: {err[-500:]}")
        return 1

    rc, err = sh(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(wav),
                  "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest", str(final)])
    if rc != 0 or not final.exists():
        print(f"ERROR mux: {err[-500:]}")
        return 1

    rc, err = sh(["ffmpeg", "-i", str(final), "-af", "volumedetect", "-f", "null", "-"])
    pico = re.search(r"max_volume:\s*(-?[\d.]+) dB", err)
    medio = re.search(r"mean_volume:\s*(-?[\d.]+) dB", err)
    print(f"\nFINAL: {final.name}  pico={pico.group(1) if pico else '?'} dB  "
          f"promedio={medio.group(1) if medio else '?'} dB")
    if not pico or float(pico.group(1)) > -0.9:
        print("ERROR: pico por encima de −0,9 dB (revisar limitador)")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
