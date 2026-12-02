"""Base compartida del pipeline de audio (voz, DSP, glosario, guion).

Extraído del pipeline de calidad_servicio_qos para reutilizarlo en
generaciones futuras sin duplicar un script por presentación. El glosario
específico del tema va en «salidas/<gen>/glosario.py» (lista SUBS opcional)
y se suma al glosario base; ver scripts/generar_tts.py.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

# --- Voz y cadena DSP «Locutor» --------------------------------------------
VOZ_DEFAULT = "es-AR-TomasNeural"
RATE_DEFAULT = "-4%"

DSP = (
    "equalizer=f=180:t=q:w=1:g=2,"
    "equalizer=f=2800:t=q:w=1.2:g=1.5,"
    "highpass=f=70,"
    "acompressor=threshold=-18dB:ratio=2.5:attack=15:release=200:makeup=3,"
    "alimiter=limit=0.95"
)

# --- Glosario base (términos recurrentes entre temas) -----------------------
SUBS_BASE = [
    (r"\bIPv4\b", "I P cuatro"),
    (r"\bIPv6\b", "I P seis"),
    (r"\bTCP\b", "te-ce-pe"),
    (r"\bUDP\b", "u-de-pe"),
    (r"\bHTTP\b", "agá-te-te-pe"),
    (r"\bDNS\b", "de-ene-ese"),
    (r"\bCPU\b", "ce-pe-u"),
    (r"\bRAM\b", "rram"),
    (r"\bIETF\b", "i-e-te-efe"),
    (r"\brouters?\b", "rrauters?"),
    (r"\bhost\b", "jost"),
    (r"\bsoftware\b", "sóf-uer"),
    (r"\bhardware\b", "jár-duer"),
    (r"\bbug(s)?\b", "bag\\1"),
    (r"\bloop(s)?\b", "lup\\1"),
]


def clean(par: str) -> str:
    """Párrafo del guion -> frase continua sin marcas de presentación."""
    par = re.sub(r"[`*_]", "", par)
    par = re.sub(r"^\s*[-•]\s+", "", par, flags=re.M)
    par = re.sub(r"\s*\n\s*", " ", par)
    return re.sub(r"\s{2,}", " ", par).strip()


def aplicar_subs(par: str, subs: list[tuple[str, str]]) -> str:
    for pat, rep in subs:
        par = re.sub(pat, rep, par)
    return par


def clips_from_guion(guion: Path, subs: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """Extrae los clips (tag, texto TTS) del guion_narracion.md de la entrega.

    Formato esperado: secciones «## S<n> — ...»; la S1 se asume apertura sin
    audio. Bloques «Pregunta ... Respuesta.» dentro de una sección generan
    pares S<n>Q<k> / S<n>A<k> (formato quiz). Los bloques citados con «>»
    se excluyen del audio.
    """
    text = guion.read_text(encoding="utf-8")
    secs = {
        m.group(1): m.group(2)
        for m in re.finditer(r"^## (S\d+) —.*?$\n(.*?)(?=^## S\d+|\Z)", text, re.M | re.S)
    }
    clips: list[tuple[str, str]] = []
    for sid, body in secs.items():
        if sid == "S1":
            continue
        if "Pregunta" in body and "Respuesta." in body:
            chunks = [c for c in re.split(r"\n\s*\n", body) if "Pregunta" in c]
            for n, chunk in enumerate(chunks, start=1):
                q, a = re.split(r"Respuesta\.\s*", chunk, maxsplit=1)
                clips.append((f"{sid}Q{n}", aplicar_subs(clean(q), subs)))
                clips.append((f"{sid}A{n}", aplicar_subs(clean(a), subs)))
            continue
        par = "\n\n".join(p for p in re.split(r"\n\s*\n", body) if not p.startswith(">"))
        clips.append((sid, aplicar_subs(clean(par), subs)))
    return clips


def run(cmd: list[str]) -> tuple[int, str]:
    """Ejecuta sin lanzar: (código, stderr+stdout), incluso si falta el binario."""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True)
    except OSError as exc:
        return 127, f"no se pudo ejecutar {cmd[0]}: {exc}"
    return p.returncode, (p.stderr or p.stdout).strip()


def duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    raw = out.stdout.strip()
    if not re.fullmatch(r"\d+(\.\d+)?", raw):
        raise ValueError(f"ffprobe no devolvió una duración numérica: {raw!r}")
    return round(float(raw), 3)


def cargar_medicion(gen: Path) -> dict:
    """Lee tts_medicion.json de la entrega; lanza FileNotFoundError si falta."""
    return json.loads((gen / "tts_medicion.json").read_text(encoding="utf-8"))
