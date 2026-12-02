#!/usr/bin/env python3
"""Medición de tiempo, tokens y costo por sesión y por presentación.

Agrega los registros de sesión de pi (~/.pi/agent/sessions) para este
proyecto: cada mensaje de asistente trae usage (input, output, cacheRead,
cacheWrite) y costo; los timestamps de las entradas dan la duración.

Flujo por tarea (desde la corrección 2026-12-02):
  1. Al recibir el encargo:  python scripts/medir_consumo.py --iniciar <gen>
     (foto del consumo acumulado de la sesión activa en
     salidas/<gen>/consumo_inicio.json)
  2. Al cerrar la entrega:   python scripts/medir_consumo.py --registrar <gen>
     (DIFERENCIA desde la foto = consumo de la tarea; avisa disparos y
     agrega la fila al registro permanente registro-consumo.md)

Detección de disparos: costo o tiempo de la tarea > 2× la mediana de las
sesiones del proyecto (ajustable con --umbral).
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


def sesion_activa(sesiones_dir: Path) -> dict | None:
    """La sesión más recientemente modificada de este proyecto (la activa)."""
    candidatos = sorted(sesiones_dir.rglob("*.jsonl"),
                        key=lambda p: p.stat().st_mtime, reverse=True)
    for archivo in candidatos:
        s = cargar_sesion(archivo)
        if s is not None:
            return s
    return None


def iniciar_gen(gen: str, sesiones_dir: Path) -> int:
    """Foto de inicio de tarea: consumo acumulado de la sesión activa."""
    s = sesion_activa(sesiones_dir)
    if s is None:
        print("ERROR: no hay sesión activa de este proyecto", file=sys.stderr)
        return 1
    carpeta = PROYECTO / "salidas" / gen
    carpeta.mkdir(parents=True, exist_ok=True)
    foto = {
        "fecha": datetime.now(UTC).isoformat(timespec="seconds"),
        "sesion": s["archivo"],
        "tokens": s["total_tokens"],
        "costo": s["costo"],
        "segundos_sesion": s["segundos"],
    }
    destino = carpeta / "consumo_inicio.json"
    destino.write_text(json.dumps(foto, indent=1), encoding="utf-8")
    print(f"INICIO {gen}: foto guardada ({s['total_tokens']:,d} tokens acumulados "
          f"en la sesión; {horas(s['segundos'])} de sesión)")
    print(f"  -> {destino}")
    return 0


def cerrar_gen(gen: str, sesiones_dir: Path, mediana_costo: float,
               mediana_tiempo: float, umbral_costo: float,
               umbral_tiempo: float) -> int:
    """Cierre de una presentación: DIFERENCIA desde la foto de --iniciar.

    Reporte en pantalla, aviso de disparo y fila en registro-consumo.md.
    """
    foto_path = PROYECTO / "salidas" / gen / "consumo_inicio.json"
    if not foto_path.is_file():
        print(f"ERROR: no hay foto de inicio ({foto_path}). Ejecutar "
              f"`--iniciar {gen}` al momento del encargo.", file=sys.stderr)
        return 1
    try:
        foto = json.loads(foto_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"ERROR: foto de inicio ilegible ({foto_path}): {exc}", file=sys.stderr)
        return 1
    actual = None
    for archivo in sorted(sesiones_dir.rglob("*.jsonl")):
        if archivo.name == foto["sesion"]:
            actual = cargar_sesion(archivo)
            break
    if actual is None:
        print(f"ERROR: la sesión de inicio ({foto['sesion']}) ya no existe",
              file=sys.stderr)
        return 1
    tokens = actual["total_tokens"] - foto["tokens"]
    costo = actual["costo"] - foto["costo"]
    segundos = actual["segundos"] - foto["segundos_sesion"]
    disparos = []
    if costo > umbral_costo:
        disparos.append(f"COSTO {costo:.2f} US$ > 2x mediana ({mediana_costo:.2f} US$)")
    if segundos > umbral_tiempo:
        disparos.append(f"TIEMPO {horas(segundos)} > 2x mediana ({horas(mediana_tiempo)})")
    print(f"\n=== CIERRE {gen} (consumo de la tarea, no de la sesión) ===")
    print(f"inicio de tarea: {foto['fecha']}")
    print(f"tokens de la tarea: {tokens:,d}  costo: US$ {costo:.2f}  "
          f"tiempo: {horas(segundos)}")
    if disparos:
        for d in disparos:
            print(f"AVISO DISPARO: {d}")
    else:
        print("sin disparos (dentro de 2x la mediana histórica)")

    registro = PROYECTO / "registro-consumo.md"
    fecha_cierre = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    estado = "AVISO: " + "; ".join(disparos) if disparos else "OK"
    fila = (f"| {fecha_cierre} | {gen} | tarea | {tokens:,d} | "
            f"{costo:.2f} | {horas(segundos)} | {estado} |\n")
    if not registro.exists():
        encabezado = (
            "# Registro de consumo por presentación\n\n"
            "Agregado por `scripts/medir_consumo.py --registrar <gen>` al cerrar "
            "cada presentación. El valor es la DIFERENCIA de la sesión activa "
            "desde la foto de `--iniciar <gen>` (tomada al momento del encargo): "
            "es el consumo de la tarea, no de la sesión completa. Disparo = "
            "costo o tiempo de la tarea > 2x la mediana histórica de las "
            "sesiones del proyecto. Filas con criterio «sesiones» (anteriores "
            "al 2026-12-02) usaban el método viejo: sesiones completas por gen.\n\n"
            "| cierre | generación | criterio | tokens | US$ | tiempo | estado |\n"
            "|---|---|---|---|---|---|---|\n"
        )
        registro.write_text(encabezado, encoding="utf-8")
    with registro.open("a", encoding="utf-8") as fh:
        fh.write(fila)
    foto_path.unlink()  # consumida: una foto sirve para un solo cierre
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
    parser.add_argument("--iniciar", metavar="GEN",
                        help="marcar el inicio de la tarea: foto del consumo de "
                             "la sesión activa en salidas/<gen>/consumo_inicio.json")
    parser.add_argument("--registrar", metavar="GEN",
                        help="cerrar una presentación: DIFERENCIA desde --iniciar, "
                             "avisar disparos y agregar la fila a registro-consumo.md")
    args = parser.parse_args()

    if not args.sesiones_dir.is_dir():
        print(f"No existe {args.sesiones_dir}", file=sys.stderr)
        return 1

    if args.iniciar:
        return iniciar_gen(args.iniciar, args.sesiones_dir)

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
        return cerrar_gen(args.registrar, args.sesiones_dir, mediana_costo,
                          mediana_tiempo, umbral_costo, umbral_tiempo)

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
          f"disparo > {args.umbral}x mediana)")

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
