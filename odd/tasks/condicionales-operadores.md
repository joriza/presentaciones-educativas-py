# Presentación educativa: Condicionales y operadores (Encuentro 6)

Video Manim 480p30 con narración + HTML archify modo dark, basados
estrictamente en `entradas/clase-06-condicionales-y-operadores.md`.

## Specs
- S1: Guion y escena estrictamente basados en el documento fuente; sin extrapolar.
- S2: Video siempre con audio; voz `es-AR-TomasNeural`; ESPECIFICACIONES-PRODUCTO.md.
- S3: Carta de apertura silenciosa obligatoria (síntesis del tema, no reemplaza material ni clases).
- S4: Carpeta de salida única; conservar solo video final, guion, spec JSON, HTML y parciales audio/sN.mp3; resto eliminado al cerrar.
- S5: Glosario `references/pronunciacion.md` al texto TTS (incluye: in-pút, Énter, véliu éror, flout, pá-i-ton) con evidencia de los primeros 200 caracteres por sección.
- S6: Verificación visual: fotogramas del video; archify 9/9 + visual-check 4 viewports.
- S7 (nueva, L2): NO recortar texto correcto por sincronización — extender animación/pausas a la locución completa.

## Tasks
- T1 (S1,S3): Escena `escenas/condicionales_operadores.py`, render, fotogramas, MARK — ✅ worker (1 overlap en S6 corregido y reverificado).
- T2 (S2,S5,S7): Guion completo sin recortes + TTS con glosario + waits ajustados (audio+~3s) + mezcla + mux — ✅ parent (4:25, pico −0,3 dB, 8/8 secciones en ventana).
- T3 (S6): archify workflow → 9/9 → deliver → visual-check — ✅ worker (3 carriles, 7 nodos, fix overflowY con viewBox [1240,620]).
- T4 (S4): Limpieza y cierre — ✅ parent (frames, sidecars visual-check, Video.mp4 sin audio, media Manim, temporales /tmp eliminados).

## Log
- L1 (usuario, 2026-12-01): «genere una presentacion en base al documento: ...clase-06-condicionales-y-operadores.md» — plan de 9 secciones presentado y aprobado («arranque»).
- L2 (usuario, 2026-12-01): correcciones — (a) indentación Python: Pango recorta espacios iniciales; helper code_block con indentación geométrica (shift por nivel × ancho de carácter monoespaciado) y panel dimensionado desde txt.height; NBSP descartado (no rinde con la fuente del render). Fotogramas S4/S5/S6 verificados. (b) sin referencias a «Encuentro N» (2 corregidas). Video final 4:25 re-generado. Reglas permanentes en ESPECIFICACIONES-PRODUCTO.md.
- L3 (usuario, 2026-12-01): catálogo de voces ampliado en la misma carpeta de salida — Skylar (muestra en-US) mejor que Micaela, menos que Felipe; observación: XTTS pierde «cuerpo» en voces femeninas. Registrado en ESPECIFICACIONES-PRODUCTO.md.
- L4 (usuario, 2026-12-01): segunda versión del video con voz clonada **Felipe** (XTTS-v2) en `salidas/20261201-2023-condicionales_operadores_felipe/` para comparar con la de Tomas (intacta). Waits ampliados (S2/S4/S5/S8, audio completo sin recortes; S8 regenerada en 2 partes por límite de 239 caracteres de XTTS). Duración 4:42, pico 0,0 dB.
