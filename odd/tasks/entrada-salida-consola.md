# Presentación educativa: Entrada y salida por consola (Encuentro 5)

Video Manim 480p30 con narración + HTML archify modo dark, basados
estrictamente en `entradas/clase-05-entrada-y-salida-por-consola.md`.

## Specs
- S1: Guion y escena estrictamente basados en el documento fuente; sin extrapolar (doc: "basar el guion estrictamente en él; no extrapolar").
- S2: "Todos los videos contienen audio" — voz `es-AR-TomasNeural` por defecto.
- S3: "TODO video abre (antes de la narración, solo texto, sin audio) con una carta que indique claramente que es una síntesis del tema y que de ninguna manera reemplaza el material didáctico ni las clases guiadas por el docente".
- S4: Carpeta de salida única `salidas/20261130-2328-entrada_salida_consola/`; en ella solo quedan: `video_entrada_salida_consola.mp4`, `guion_narracion.md`, spec archify JSON, HTML final; parciales de audio `audio/sN.mp3` conservados; el resto de temporales eliminados.
- S5: Glosario de pronunciación (`references/pronunciacion.md`) aplicado al texto TTS con evidencia de los primeros 200 caracteres por sección.
- S6: Verificación visual obligatoria de fotogramas del video y visual-check 9/9 + 4 viewports del HTML archify.

## Tasks
- T1 (S1): Escena Manim `escenas/entrada_salida_consola.py`, render 480p30, verificación de fotogramas, timing MARK — ✅ worker (render limpio, 8 fotogramas verificados).
- T2 (S2,S5): Guion + TTS edge-tts con glosario + mezcla + mux → `video_entrada_salida_consola.mp4` — ✅ parent (140,73 s, pico −0,0 dB; S2–S4/S6–S8 recortadas para sincronizar, antes de la regla nueva L2).
- T3 (S6): Spec archify → validate 9/9 → deliver → visual-check — ✅ worker (3 carriles, 7 nodos, 4 viewports OK).
- T4 (S4): Limpieza de temporales y cierre — ✅ parent (frames, scratch JSON, visual-check sidecars, media Manim y Video.mp4 sin audio eliminados).

## Log
- L1 (usuario, 2026-11-30): «genere una presentacion educativa en base al documento: g:\Mi unidad\...\clase-05-entrada-y-salida-por-consola.md» — plan aprobado («inicie»).
- L2 (usuario, 2026-11-30): nueva regla de trabajo permanente — no recortar texto por sincronización; extender animación/pausas (registrada en ESPECIFICACIONES-PRODUCTO.md). Aplica a futuras tareas; esta generación ya cerró su guion.
- L3 (usuario, 2026-12-01): reglas nuevas aplicadas retroactivamente — sin referencias a «Encuentro N» (3 corregidas) e indentación Python en animaciones (no aplica: código plano). Video re-generado y re-mezclado (2:21). Registradas en ESPECIFICACIONES-PRODUCTO.md.
