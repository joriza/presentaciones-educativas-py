#!/usr/bin/env python3
"""Deterministic orphan-file cleaner for salidas/ deliveries.

Rules (explicit and verifiable only, no heuristics):
  1. Completed delivery  = folder with a final *.mp4 deliverable.
     Safe to purge: .manim_media/, .tts_tmp/, *.log, tts_medicion.json.
  2. Incomplete delivery = no *.mp4. Nothing is deleted; reported only.
  3. Orphan folder = empty, or without guion_narracion.md and without *.mp4.
     Reported only (never auto-deleted).

Default mode is --dry-run: lists exact files and freed space.
Pass --apply to actually delete.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SALIDAS = PROJECT_ROOT / "salidas"

PURGE_DIRS = {".manim_media", ".tts_tmp"}
PURGE_FILES = {"tts_medicion.json"}
PURGE_SUFFIXES = {".log"}


def classify(folder: Path) -> tuple[str, list[Path]]:
    """Return (status, purge_targets) for one delivery folder."""
    entries = list(folder.iterdir())
    has_video = any(p.is_file() and p.suffix == ".mp4" for p in entries)
    has_guion = (folder / "guion_narracion.md").is_file()

    has_content_dir = any(p.is_dir() and p.name in {"escenas", "archify", "audio"} for p in entries)
    if not has_video and not has_guion and not has_content_dir:
        return "orphan_folder", []

    if not has_video:
        return "incomplete", []

    targets: list[Path] = []
    for p in entries:
        is_purge_dir = p.is_dir() and p.name in PURGE_DIRS
        is_purge_file = p.is_file() and (p.name in PURGE_FILES or p.suffix in PURGE_SUFFIXES)
        if is_purge_dir or is_purge_file:
            targets.append(p)
    return "completed", targets


def dir_size(path: Path) -> int:
    return sum(f.stat().st_size for f in path.rglob("*") if f.is_file())


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true",
                        help="delete the listed artifacts (default: dry-run)")
    args = parser.parse_args()

    if not SALIDAS.is_dir():
        print(f"No existe {SALIDAS}", file=sys.stderr)
        return 1

    total_bytes = 0
    counts = {"completed": 0, "incomplete": 0, "orphan_folder": 0}
    deletions: list[Path] = []

    for folder in sorted(SALIDAS.iterdir()):
        if not folder.is_dir():
            continue
        status, targets = classify(folder)
        counts[status] += 1
        if status == "incomplete":
            print(f"[INCOMPLETA - sin acción] {folder.name}")
        elif status == "orphan_folder":
            print(f"[HUÉRFANA  - solo reporte] {folder.name}")
        elif targets:
            print(f"[COMPLETA] {folder.name}")
            for t in targets:
                size = dir_size(t) if t.is_dir() else t.stat().st_size
                total_bytes += size
                deletions.append(t)
                print(f"    purgeable: {t.relative_to(PROJECT_ROOT)} ({size / 1e6:.1f} MB)")

    print(f"\nEntregas completas: {counts['completed']} | incompletas: {counts['incomplete']} | huérfanas: {counts['orphan_folder']}")
    print(f"Espacio a liberar: {total_bytes / 1e6:.1f} MB en {len(deletions)} objetivos")

    if not deletions:
        return 0
    if not args.apply:
        print("\nDry-run: no se modificó el disco. Use --apply para eliminar.")
        return 0

    for t in deletions:
        try:
            if t.is_dir():
                import shutil
                shutil.rmtree(t)
            else:
                t.unlink()
        except OSError as exc:
            print(f"    ERROR al eliminar {t}: {exc}", file=sys.stderr)
            return 1
    print(f"\nEliminados {len(deletions)} objetivos ({total_bytes / 1e6:.1f} MB).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
