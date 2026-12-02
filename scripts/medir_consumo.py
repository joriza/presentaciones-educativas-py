#!/usr/bin/env python3
"""Medición de tiempo, tokens y costo por sesión y por presentación.

Agrega los registros de sesión de pi (~/.pi/agent/sessions) para este
proyecto: cada mensaje de asistente trae usage (input, output, cacheRead,
cacheWrite) y costo; los timestamps de las entradas dan la duración.

Atribución a presentaciones (APROXIMADA): una sesión se cuenta para cada
«salidas/<gen>» mencionada en su conversación. Si una sesión generó varias
presentaciones, su consumo completo aparece en cada una (no se divide).

Detección de disparos: marca las sesiones con costo o duración mayores a
2× la mediana de todas las sesiones.

Uso:
    python scripts/medir_consumo.py                 # resumen por sesión
    python scripts/medir_consumo.py --por-gen       # resumen por presentación
    python scripts/medir_consumo.py --umbral 1.5    # otro factor de disparo
    python scripts/medir_consumo.py --registrar 261203-1000-tema
        # cierra una presentación: imprime su consumo, avisa si se dispara
        # (> 2× mediana) y agrega la fila al registro permanente
        # registro-consumo.md en la raíz del proyecto (versionado)
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from datetime import UTC, datetime
from pathlib import Path

PROYECTO = Path(__file__).resolve().parent.parent
SESIONES_DIR = Path.home() / ".pi" / "agent" / "sessions"


def fecha(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def horas(delta_seg: float) -> str:
    return f"{delta_seg / 3600:.1f}h" if delta_seg >= 3600 else f"{delta_seg / 60:.0f}m"


def cargar_sesion(archivo: Path) -> dict | None:
    """Parsea un .jsonl de sesión; devuelve None si no es de este proyecto."""
    uso = {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0}
    costo = 0.0
    modelos: set[str] = set()
    mensajes = 0
    primera: datetime | None = None
    ultima: datetime | None = None
    texto = []
    cwd_proyecto: str | None = None
    try:
        with archivo.open(encoding="utf-8", errors="replace") as fh:
            for linea in fh:
                try:
                    entrada = json.loads(linea)
                except ValueError:
                    continue
                ts = entrada.get("timestamp")
                if ts:
                    dt = fecha(ts)
                    primera = dt if primera is None or dt < primera else primera
                    ultima = dt if ultima is None or dt > ultima else ultima
                if entrada.get("type") == "session":
                    cwd_proyecto = entrada.get("cwd")
                mensaje = entrada.get("message") or {}
                if entrada.get("type") == "message" and mensaje.get("role") == "assistant":
                    mensajes += 1
                    u = mensaje.get("usage") or {}
                    for clave in uso:
                        uso[clave] += u.get(clave, 0) or 0
                    costo += (u.get("cost") or {}).get("total", 0.0) or 0.0
                    if mensaje.get("model"):
                        modelos.add(mensaje["model"])
                    for bloque in mensaje.get("content") or []:
                        if isinstance(bloque, dict) and bloque.get("type") == "text":
                            texto.append(bloque.get("text", ""))
                if entrada.get("type") == "compaction":
                    u = entrada.get("usage") or {}
                    for clave in uso:
                        uso[clave] += u.get(clave, 0) or 0
                    costo += (u.get("cost") or {}).get("total", 0.0) or 0.0
    except OSError as exc:
        print(f"WARNING: no se pudo leer {archivo.name}: {exc}", file=sys.stderr)
        return None
    if cwd_proyecto is not None:
        try:
            if Path(cwd_proyecto).resolve() != PROYECTO.resolve():
                return None
        except OSError:
            return None
    if primera is None or ultima is None:
        return None
    return {
        "archivo": archivo.name,
        "inicio": primera,
        "fin": ultima,
        "segundos": (ultima - primera).total_seconds(),
        "mensajes": mensajes,
        "modelos": modelos,
        "total_tokens": sum(uso.values()),
        "uso": uso,
        "costo": costo,
        "texto": "\n".join(texto),
    }


def cerrar_gen(gen: str, sesiones: list[dict], mediana_costo: float,
               mediana_tiempo: float, umbral_costo: float,
               umbral_tiempo: float) -> int:
    """Cierre de una presentación: reporte en pantalla, aviso de disparo y fila
    en el registro permanente registro-consumo.md."""
    coincidentes = [s for s in sesiones if re.search(re.escape(gen), s["texto"])]
    if not coincidentes:
        print(f"ERROR: ninguna sesión menciona «{gen}» (¿nombre exacto de salidas/<gen>?)",
              file=sys.stderr)
        return 1
    tokens = sum(s["total_tokens"] for s in coincidentes)
    costo = sum(s["costo"] for s in coincidentes)
    segundos = sum(s["segundos"] for s in coincidentes)
    disparos = []
    if costo > umbral_costo:
        disparos.append(f"COSTO {costo:.2f} US$ > 2× mediana ({mediana_costo:.2f} US$)")
    if segundos > umbral_tiempo:
        disparos.append(f"TIEMPO {horas(segundos)} > 2× mediana ({horas(mediana_tiempo)})")
    print(f"\n=== CIERRE {gen} ===")
    print(f"sesiones: {len(coincidentes)}  tokens: {tokens:,d}  "
          f"costo: US$ {costo:.2f}  tiempo acumulado: {horas(segundos)}")
    if disparos:
        for d in disparos:
            print(f"⚠ DISPARO: {d}")
    else:
        print("sin disparos (dentro de 2× la mediana histórica)")

    registro = PROYECTO / "registro-consumo.md"
    fecha = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    fila = (f"| {fecha} | {gen} | {len(coincidentes)} | {tokens:,d} | "
            f"{costo:.2f} | {horas(segundos)} | {'⚠ ' + '; '.join(disparos) if disparos else 'OK'} |\n")
    if not registro.exists():
        registro.write_text(
            "# Registro de consumo por presentación\n\n"
            "Agregado por `scripts/medir_consumo.py --registrar <gen>` al cerrar "
            "cada presentación. Disparo = costo o tiempo > 2× la mediana histórica "
            "de las sesiones del proyecto al momento del cierre.\n\n"
            "| cierre | generación | sesiones | tokens | US$ | tiempo | estado |\n"
            "|---|---|---|---|---|---|---|\n",
            encoding="utf-8")
    with registro.open("a", encoding="utf-8") as fh:
        fh.write(fila)
    print(f"registrado en {registro.name}")
    return 0


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--por-gen", action="store_true",
                        help="agregar por presentación (salidas/<gen>)")
    parser.add_argument("--umbral", type=float, default=2.0,
                        help="factor sobre la mediana para marcar disparo (default 2.0)")
    parser.add_argument("--sesiones-dir", type=Path, default=SESIONES_DIR)
    parser.add_argument("--registrar", metavar="GEN",
                        help="cerrar una presentación: reportar, avisar disparos "
                             "y agregar la fila a registro-consumo.md")
    args = parser.parse_args()

    if not args.sesiones_dir.is_dir():
        print(f"No existe {args.sesiones_dir}", file=sys.stderr)
        return 1

    sesiones = []
    for archivo in sorted(args.sesiones_dir.rglob("*.jsonl")):
        s = cargar_sesion(archivo)
        if s is not None:
            sesiones.append(s)
    if not sesiones:
        print("No se encontraron sesiones de este proyecto.")
        return 0

    mediana_costo = statistics.median(s["costo"] for s in sesiones)
    mediana_tiempo = statistics.median(s["segundos"] for s in sesiones)
    umbral_costo = mediana_costo * args.umbral
    umbral_tiempo = mediana_tiempo * args.umbral

    if args.registrar:
        return cerrar_gen(args.registrar, sesiones, mediana_costo, mediana_tiempo,
                          umbral_costo, umbral_tiempo)

    print(f"{'inicio':17s} {'dur':>5s} {'msgs':>5s} {'tokens':>10s} {'in':>9s} "
          f"{'out':>7s} {'cache':>10s} {'US$':>8s}  modelos / disparo")
    for s in sesiones:
        disparo = []
        if s["costo"] > umbral_costo:
            disparo.append("COSTO")
        if s["segundos"] > umbral_tiempo:
            disparo.append("TIEMPO")
        tag = " ⚠ " + ",".join(disparo) if disparo else ""
        cache = s["uso"]["cacheRead"] + s["uso"]["cacheWrite"]
        print(f"{s['inicio'].strftime('%y-%m-%d %H:%M'):17s} {horas(s['segundos']):>5s} "
              f"{s['mensajes']:>5d} {s['total_tokens']:>10,d} {s['uso']['input']:>9,d} "
              f"{s['uso']['output']:>7,d} {cache:>10,d} {s['costo']:>8.2f}  "
              f"{','.join(sorted(s['modelos'])) or '?'}{tag}")
    total = sum(s["total_tokens"] for s in sesiones)
    costo_total = sum(s["costo"] for s in sesiones)
    print(f"\nTOTAL {len(sesiones)} sesiones: {total:,d} tokens, US$ {costo_total:.2f}")
    print(f"(mediana: {mediana_costo:.2f} US$ / {horas(mediana_tiempo)}; "
          f"disparo > {args.umbral}× mediana)")

    if not args.por_gen:
        return 0

    gens = sorted({p.name for p in (PROYECTO / "salidas").iterdir() if p.is_dir()}) \
        if (PROYECTO / "salidas").is_dir() else []
    if not gens:
        return 0
    print("\nPor presentación (aproximado: sesión completa contada en cada gen mencionada):")
    filas = []
    for gen in gens:
        coincidentes = [s for s in sesiones if re.search(re.escape(gen), s["texto"])]
        filas.append((gen, coincidentes))
    ancho = max(len(g) for g, _ in filas)
    for gen, coincidentes in filas:
        if coincidentes:
            tok = sum(s["total_tokens"] for s in coincidentes)
            cost = sum(s["costo"] for s in coincidentes)
            disp = " ⚠" if any(s["costo"] > umbral_costo for s in coincidentes) else ""
            print(f"  {gen:<{ancho}s}  {len(coincidentes)} sesión(es)  {tok:>12,d} tok  "
                  f"US$ {cost:>7.2f}{disp}")
        else:
            print(f"  {gen:<{ancho}s}  sin sesión que la mencione (¿renombrada o borrada?)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
