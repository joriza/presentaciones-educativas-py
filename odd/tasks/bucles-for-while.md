# Bucles for y while (Encuentro 7, tema libre)

Pipeline completo: video Manim 480p narrado (Tomas Locutor + DSP) + archify dark showcase.

## Specs

- S1: Tema libre (confirmado por el usuario): bucles `for` y `while`, continúa el curso LPR 2026 tras condicionales.
- S2: Carta de apertura silenciosa obligatoria (síntesis del tema, no reemplaza clases).
- S3: Voz «Tomas Locutor»: es-AR-TomasNeural + cadena DSP de references/postproduccion_voz.md, SIEMPRE antes de mezclar.
- S4: Pronunciación por references/pronunciacion.md (pá-i-ton, etc.); evidencia de sustituciones impresa.
- S5: NO recortar guion por sincronización: extender animación/pausas; ventana = locución + ~1.5s.
- S6: Indentación geométrica en code_block (Pango recorta espacios); helper de escenas/condicionales_operadores.py.
- S7: Sin números de encuentro en video, narración ni archify.
- S8: salidas/<timestamp>-bucles_for_while/ con solo lo necesario (+ audio/sN.mp3 conservados).
- S9: archify modo dark showcase, validate 9/9 + visual-check 4 viewports; deliver con SHA-256.
- S10: Verificación visual de fotogramas obligatoria antes de entregar.

## Tasks

- T1 [S1] Guion de narración por secciones → guion_narracion.md ✔ (odd/tasks/guion-bucles-for-while.md)
- T2 [S4,S6] ✔ escenas/bucles_for_while.py + render 480p30 (indentación geométrica, 18 fotogramas verificados sin solapes)
- T3 [S3,S5] ✔ video_bucles_for_while.mp4 en salidas/20261202-2155-bucles_for_while/ (306,7 s, Tomas + DSP, S7/S9 sin recortes: waits extendidos)
- T4 [S9] ✔ salidas/261202-2210-bucles_for_while_archify/ — workflow dark showcase, validate 9/9, deliver SHA-256 (spec 1d75a6d8…, HTML 5f9c4fa0…), visual-check pass en 4 viewports
- T5 [S8,S10] ✔ fotogramas verificados por el worker de video; limpieza: sidecars visual-check y carpeta vieja eliminados; carpeta archify renombrada a YYMMDD

## Log

- L1 (2026-12-02): «retoma con el encuentro 7» → tema registrado en memoria: bucles for y while, pipeline completo. Entrada de documento clase-07 inexistente; usuario elige «tema libre». Plan de 9 secciones + carta aprobado («arranque»).
- L2 (2026-12-02): ajuste de volumen pedido por el usuario (mezcla volume=1.3 + alimiter 0.89); registrado en specs, receta y memoria.
- L3 (2026-12-02): convención de carpetas: año a 2 dígitos (YYMMDD-HHMM-<tema>); carpeta E7 renombrada a salidas/261202-2155-bucles_for_while/; registrado en specs, receta y memoria.
