# Receta: Video educativo animado (Manim + archify + narración)

Guía para replicar el flujo completo en este proyecto: video animado con Manim,
narración en español y diagrama interactivo archify. El tema puede ser libre
o derivar de un documento aportado en `entradas/`.

> **Convención de este proyecto:** TODOS los artefactos de una generación
> (escena, documentos fuente, media Manim, narraciones, spec archify, HTML
> archify, venvs one-off) viven dentro de su carpeta **`salidas/<gen>/`** — la
> generación es autocontenida: borrarla es `rm -rf salidas/<gen>`, sin
> huérfanos. La escena (`salidas/<gen>/escenas/<tema>.py`) está versionada
> (excepción en `.gitignore`); los documentos fuente NO (decisión
> 2026-12-02: mueren con la salida). `entradas/` raíz es SOLO zona de
> descarga: al iniciar la generación, sus documentos se mueven (mv) dentro
> de la carpeta de la generación. Las referencias de estilo/estructura viven
> en `references/escenas/`.

## Estructura de `salidas/` por tema

```text
salidas/YYMMDD-HHMM-<tema>/          # prefijo timestamp SOLO en el nombre de la carpeta (año a 2 dígitos)
├── <tema>.mp4                        # ENTREGABLE 1 final (siempre con audio; sin prefijo video_)
├── guion_narracion.md                # guion de la locución (términos reales)
├── escenas/<tema>.py                 # scene Manim (VERSIONADA; única excepción al ignore)
├── entradas/                         # documentos fuente aportados (SIN versionar)
├── .manim_media/                     # media Manim (temp, muere con la salida)
└── archify/                          # ENTREGABLE 2: sub-carpeta del diagrama explorable
    ├── <tema>.<tipo>.json            # spec archify (workflow, dataflow, etc.)
    └── <tema>.html                   # modo dark; export WebM desde el visor
```

La generación es AUTOCONTENIDA: borrarla es `rm -rf salidas/<gen>`, sin
huérfanos (los documentos fuente mueren con ella — decisión 2026-12-02).

Reglas vigentes (ver ESPECIFICACIONES-PRODUCTO.md):

- **Carta de apertura obligatoria:** antes de cualquier narración, una carta
  solo de texto indica que el video es una síntesis del tema y que no
  reemplaza el material didáctico ni las clases guiadas por el docente.
- **Pronunciación:** aplicar `references/pronunciacion.md` al texto TTS
  (edge-tts no soporta SSML de fonemas; la sustitución es determinista).
- **Subagentes:** delegar escenas, archify y verificaciones a subagentes para
  preservar el contexto principal.
- Repo remoto: `https://github.com/joriza/presentaciones-educativas-py.git`.

Al cerrar la entrega eliminar los temporales: fotogramas de verificación,
audios parciales y pista mezclada, reportes visual-check. La media de Manim
vive en `salidas/<gen>/.manim_media` y muere con la carpeta.

## Parámetros acordados

- **Resolución:** 480p30 (854×480) por defecto, salvo indicación explícita.
- **Duración:** la que necesite el contenido; presentar el tiempo estimado ANTES de generar.
- **Plan primero:** guion por escenas con duraciones estimadas, esperar conformidad antes de ejecutar.
- **Orden de entregables:** 1) video Manim, 2) artefacto archify.
- **Idioma:** contenido y narración en español; la UI del visor archify queda en inglés (solo soporta `en`/`zh-CN`).

## Paso 1 — Presentar el plan (antes de ejecutar)

Tabla de escenas con contenido y duración estimada, tiempo total del video,
tiempo estimado de trabajo, y los dos entregables. Esperar conformidad.

Si el tema viene de un documento aportado (en `entradas/` raíz como zona de
descarga), MOVERLO PRIMERO con `mv` a `salidas/<gen>/entradas/` y basar el
guion estrictamente en él; no extrapolar. El documento NO se versiona: vive
y muere con la salida (decisión del usuario 2026-12-02).

## Paso 2 — Scene de Manim

1. Verificar entorno: `python --version`, `pip show manim`, `ffmpeg -version`.
2. Escribir la scene en `salidas/<gen>/escenas/<tema>.py`, UNA clase `Scene` con todas las
   secciones separadas por `# ---------- N. Título ----------`. Usar
   `references/escenas/ejemplo_568b.py` como referencia de estructura.
3. Estructura por sección: encabezado amarillo arriba → contenido central →
   síntesis/regla abajo → `self.wait` → `FadeOut` de todo.
4. Layouts que NO fallan: filas verticales (swatch + etiqueta a la derecha);
   evitar textos debajo de elementos angostos en fila (se solapan).
5. Render 480p30:

   ```bash
   manim -r 854,480 --fps 30 --media_dir salidas/<gen>/.manim_media \
        salidas/<gen>/escenas/<tema>.py <Clase>
   ```

6. **Verificación visual obligatoria:** extraer fotogramas y mirarlos:

   ```bash
   ffmpeg -y -ss <t> -i Video.mp4 -frames:v 1 frame_<t>.png
   ```

   Corregir solapamientos y re-renderizar hasta que todas las secciones estén limpias.

### Gotchas de Manim 0.22 (validados)

- `GrowFromLeft` no existe → usar `GrowFromEdge(m, LEFT)`.
- `Text(..., alignment="LEFT")` no existe → omitir el parámetro.
- Los textos `Text` con `font_size` chicos bajo elementos angostos se pisan entre sí.
- `Text("")` o `Text(" ")` (línea vacía) es degenerate (0×0) y **rompe
  `VGroup.arrange`**: las líneas siguientes quedan superpuestas. Para bloques
  de código alineados a la izquierda, posicionar con
  `next_to(prev, DOWN, buff=..., aligned_edge=LEFT)` en bucle.
- Desvanecer TODOS los mobjects temporales (dots, paquetes) en el FadeOut de
  cierre de cada sección, o quedan flotando en las siguientes.
- Para cada generación, generar primero el TTS y fijar los `self.wait` con
  esas duraciones (ventana = locución + ~1.5 s); tras el primer render,
  verificar los MARK y ajustar los waits una vez si algo desborda.
- **ESTÁNDAR (2026-12-02, defecto del flujo detectado en modelo_osi):** el
  orden generación de escena → TTS subestima: 8/9 locuciones desbordaron la
  ventana (hasta +10.9 s) y obligaron a re-render completo. Orden correcto:
  (1) dry-run para los MARK con waits holgados, (2) generar TTS y medir cada
  MP3, (3) fijar los waits definitivos con la duración real, (4) UN solo
  render final. Nunca estimar waits solo por caracteres.
- Las llamadas `mark_time` son parte del pipeline de sincronización de audio
  (emiten `MARK <tag> <t>` a stderr): NO eliminarlas al limpiar la escena;
  documentarlas en el encabezado del archivo.

## Paso 3 — Narración con edge-tts

1. Medir los tiempos EXACTOS de cada sección con un dry-run instrumentado:
   insertar `self.mark_time("S<n>")` al inicio de cada sección (leer
   `self.renderer.time` e imprimir a stderr) y correr:

   ```bash
   manim --dry_run -r 854,480 --fps 30 scene_timing.py <Clase> 2>&1 | grep MARK
   ```

2. Ventana disponible de cada sección = inicio de la siguiente − inicio propio.
3. Generar las locuciones en el directorio temp del sistema (NO en el repo;
   sin carpeta `audio/` en la entrega, desde 2026-12-02):

   ```bash
   edge-tts --voice es-AR-ElenaNeural --rate=-4% --text "..." --write-media sN.mp3
   ```

   - Voces rioplatenses: `es-AR-ElenaNeural` (mujer), `es-AR-TomasNeural` (hombre).
   - **Glosario obligatorio**: aplicar las sustituciones de
     `references/pronunciacion.md` al texto enviado a edge-tts (el guion
     conserva los términos reales). Python se dice **“pá-i-ton”** (silabeo con
     tilde: sin ella o sin silabeo, el motor lo pronuncia agudo).
   - **Evidencia obligatoria**: imprimir los primeros 200 caracteres del texto
     TTS de cada sección para probar que las sustituciones llegaron al motor.
   - **Parciales NO conservados**: los `sN.mp3` van a temp y se eliminan al
     cerrar (convención 2026-12-02); eliminar también `narracion.wav`,
     fotogramas y visual-check.
   - `--rate=+N%` para acelerar cuando el texto no entra; medir con
     `ffprobe -v error -show_entries format=duration -of csv=p=0 sN.mp3`.
   - Preferir acortar el texto antes que acelerar demasiado; tolerancia
     práctica: ~0.5 s de desborde desplazando el inicio de la siguiente sección.

4. Mezclar sobre silencio de la duración exacta del video:

   ```bash
   ffmpeg -f lavfi -i anullsrc=r=24000:cl=mono -t <dur> \
     -i s1.mp3 ... -i sN.mp3 \
     -filter_complex "[1]adelay=300|300[a1]; ... ;[0][a1]...[aN]amix=inputs=N+1:normalize=0,volume=1.3,alimiter=limit=0.87:attack=5:release=80:level=false[aout]" \
     -map "[aout]" -t <dur> -c:a pcm_s16le narracion.wav
   ```

   (adelay en milisegundos; el silencio base fija la duración; NO usar
   `-map 0 -map [aout]` con salida .wav: el muxer WAV no acepta dos streams de audio.)

5. Mux sin re-codificar el video:

   ```bash
   ffmpeg -i Video.mp4 -i narracion.wav -c:v copy -c:a aac -b:a 128k -shortest <tema>.mp4
   ```

6. Verificar: `volumedetect` (pico ≤ 0 dB) y duración del archivo final.

## Paso 4 — Diagrama explorable con archify

Skill: `C:\Users\USER\.pi\agent\skills\archify\SKILL.md`.

1. Elegir tipo: `architecture` / `workflow` / `sequence` / `dataflow` / `lifecycle`.
2. Leer solo el schema del tipo + `schemas/common.schema.json` + UN ejemplo.
3. Escribir el candidato en `salidas/<gen>/<tema>.workflow.json`
   (`schema_version: 2` para workflows nuevos, `meta.quality_profile: "showcase"`,
   `meta.output` apuntando al HTML en `salidas/<gen>/`, máximo 12 nodos).
4. Validar y corregir en bucle hasta 9/9 checks:

   ```bash
   node bin/archify.mjs validate workflow <tema>.workflow.json --quality showcase --json
   ```

   Errores típicos:
   - `node-overlap`: dos nodos en el mismo carril/columna → mover uno de carril.
   - Label más ancho que el nodo → acortar label o subir `width`.
   - `desktop-readability` (fuente proyectada < 6 px) → compactar carriles o
     etiquetas; NO forzar `meta.viewBox` chico (genera solapamientos).
   - `overflowY` en el visual-check → reducir carriles (filas) hasta que
     `scrollHeight <= innerHeight` en 1440×900, 1600×1000, 1920×1080, 2048×1320.
5. Entregar (congela la spec, reporta SHA-256):

   ```bash
   node bin/archify.mjs deliver workflow <tema>.workflow.json <tema>.html --quality showcase --json
   ```

6. Evidencia de navegador:

   ```bash
   node bin/archify.mjs visual-check <tema>.html --json
   ```

   `overall: true` en los 4 viewports + revisión perceptual del PNG generado.
7. El "video" archify es la exportación **WebM** del visor (botón Export), o su
   modo presentación. El HTML también trae pan/zoom, búsqueda, foco y trazado de rutas.

## Notas transversales

- Fidelidad estricta a la fuente (`entradas/`); si el material no existe,
  declararlo y acordar con el usuario (documento o conocimiento público).
- Un tema = una carpeta bajo `salidas/`; nunca mezclar destinos.
- La revisión visual de fotogramas/screenshots es obligatoria: los renders
  "exitosos" pueden tener solapamientos invisibles para el renderizador.

## Gotchas de archify (validados)

- El desborde vertical (overflowY) lo decide el **aspect ratio del viewBox**:
  alto renderizado ≈ 1440 / viewBox_width × viewBox_height debe quedar ≤ ~870.
  Un viewBox angosto se escala demasiado de alto; ensancharlo y compactar
  contenido (2 tarjetas, filas contiguas) antes que recortar información.
- Workflow v2: NO fijar `route`/`fromSide`/`toSide` explícitos (drop,
  up-channel, return-left, etc. fallan con readable-v2): dejar que el solver
  auto resuelva y eliminar cruces ajustando la topología (p. ej. errores que
  retornan al nodo "run" en vez de al inicio).
- Mínimo 24 px de separación entre componentes conectados; el width de cada
  nodo debe ser ≥ al ancho de su label; el viewBox debe contener todo el
  layout (el validador informa el mínimo exacto).
- Enlaces diagonales que se cruzan (malla total) → usar malla parcial.
- En architecture, las etiquetas de conexión usan `labelAt` absoluto: dejar
  margen respecto de los nodos.
