#!/usr/bin/env python3
"""TTS medido parametrizable para una generación (reemplaza el script
one-off por presentación).

Lee «salidas/<gen>/guion_narracion.md», aplica el glosario base
(core.tts_base.SUBS_BASE) más el glosario opcional del tema
(«salidas/<gen>/glosario.py» con una lista SUBS), genera cada clip con
edge-tts, le aplica la cadena DSP «Locutor» y escribe
«salidas/<gen>/tts_medicion.json» con las duraciones que fijan los waits
de la escena. Los clips se mueven a «salidas/<gen>/.tts_tmp/».

Uso:
    python scripts/generar_tts.py --gen salidas/261203-1000-tema
    python scripts/generar_tts.py --gen ... --no-tts   (solo imprime textos)
    python scripts/generar_tts.py --gen ... --voz es-AR-ElenaNeural
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROYECTO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROYECTO))

from core.tts_base import (  # noqa: E402
    DSP,
    RATE_DEFAULT,
    SUBS_BASE,
    VOZ_DEFAULT,
    clips_from_guion,
    duration,
    run,
)


def glosario_tema(gen: Path) -> list[tuple[str, str]]:
    """Carga SUBS de «<gen>/glosario.py» si existe; suma al glosario base."""
    modulo = gen / "glosario.py"
    if not modulo.is_file():
        return []
    spec = importlib.util.spec_from_file_location("glosario_tema", modulo)
    if spec is None or spec.loader is None:
        raise ImportError(f"no se pudo cargar {modulo}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    subs = getattr(mod, "SUBS", None)
    if not isinstance(subs, list):
        raise TypeError(f"{modulo.name} debe definir una lista SUBS")
    return subs


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gen", required=True, type=Path,
                        help="carpeta de la generación, ej. salidas/261203-1000-tema")
    parser.add_argument("--no-tts", action="store_true",
                        help="solo imprime los textos TTS de cada clip")
    parser.add_argument("--voz", default=VOZ_DEFAULT)
    parser.add_argument("--rate", default=RATE_DEFAULT)
    args = parser.parse_args()

    gen = (PROYECTO / args.gen).resolve() if not args.gen.is_absolute() else args.gen
    guion = gen / "guion_narracion.md"
    if not guion.is_file():
        print(f"ERROR: no existe {guion}", file=sys.stderr)
        return 1

    subs = SUBS_BASE + glosario_tema(gen)
    clips = clips_from_guion(guion, subs)
    if not clips:
        print("ERROR: el guion no produjo clips (¿secciones «## S<n> — ...»?)",
              file=sys.stderr)
        return 1

    tmp = Path(tempfile.mkdtemp(prefix="tts_"))
    print(f"tmp: {tmp}", file=sys.stderr)
    resultado: dict = {}
    for tag, txt in clips:
        print(f"\n--- {tag} ({len(txt)} car.) ---\n{txt[:200]}", file=sys.stderr)
        if args.no_tts:
            continue
        raw = tmp / f"{tag}.mp3"
        rc, err = run(["edge-tts", f"--voice={args.voz}", f"--rate={args.rate}",
                       f"--text={txt}", f"--write-media={raw}", "--no-progress"])
        if rc != 0 or not raw.exists():
            print(f"ERROR edge-tts {tag}: {err[-300:]}", file=sys.stderr)
            return 1
        dsp = tmp / f"{tag}_dsp.mp3"
        rc, err = run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", DSP,
                       "-b:a", "128k", str(dsp)])
        if rc != 0 or not dsp.exists():
            print(f"ERROR ffmpeg {tag}: {err[-300:]}", file=sys.stderr)
            return 1
        try:
            resultado[tag] = {
                "chars": len(txt),
                "dur_raw": duration(raw),
                "dur": duration(dsp),
                "file": str(dsp),
            }
        except (ValueError, subprocess.CalledProcessError) as exc:
            print(f"ERROR midiendo {tag}: {exc}", file=sys.stderr)
            return 1

    if args.no_tts:
        return 0

    total = round(sum(v["dur"] for v in resultado.values()), 2)
    medicion = {"tmp": str(tmp), "total_speech": total, "clips": resultado}
    print(json.dumps(medicion, indent=1, ensure_ascii=False))
    try:
        (gen / "tts_medicion.json").write_text(
            json.dumps(medicion, indent=1), encoding="utf-8")
        shutil.move(str(tmp), str(gen / ".tts_tmp"))
    except OSError as exc:
        print(f"ERROR guardando medición: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
