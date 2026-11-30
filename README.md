# Presentaciones educativas (Python + Manim + archify)

Proyecto para generar **videos educativos animados** sobre un tema dado
(libre o derivado de un documento aportado en `entradas/`):

1. **Video Manim** (480p30 por defecto) con narración en español (edge-tts).
2. **Diagrama explorable archify** (HTML con export a WebM).

## Convenciones

- **Única carpeta de salida:** `salidas/` — TODO artefacto generado va ahí
  (video, narraciones, spec archify y HTML archify). Sin destinos mezclados.
- `entradas/` — material fuente aportado (PDF, apuntes). El guion se basa
  estrictamente en este material; si no hay documento, se acuerda con el
  usuario si se usa conocimiento público del dominio.
- `escenas/` — scenes de Manim por tema (`<tema>.py`). `ejemplo_568b.py` es la
  referencia de estructura que funcionó (secciones separadas, layout vertical,
  secciones con header → contenido → síntesis → FadeOut).
- `references/` — reglas y guiones reutilizables (ver `REPLICA-VIDEO-EDUCATIVO.md`).

## Flujo resumido

Ver la receta completa en **[REPLICA-VIDEO-EDUCATIVO.md](REPLICA-VIDEO-EDUCATIVO.md)**.
Versión corta:

1. Presentar plan (tabla de escenas + duraciones estimadas) y esperar conformidad.
2. Escribir la scene en `escenas/`, renderizar `manim -r 854,480 --fps 30`,
   verificar fotogramas, corregir, re-renderizar.
3. Medir tiempos por sección (dry-run instrumentado), narrar con edge-tts
   (`es-AR-ElenaNeural` / `es-AR-TomasNeural`), mezclar y mux.
4. Autor JSON archify en `salidas/`, validar 9/9 showcase, `deliver` el HTML
   en `salidas/`, `visual-check` en 4 viewports.

## Entorno requerido

Python 3.11+, `manim` (probado con 0.22.1), `ffmpeg`, `edge-tts`,
Node.js con el skill archify (`C:\Users\USER\.pi\agent\skills\archify\`).
