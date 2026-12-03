# Presentaciones educativas (Python + Manim + archify)

Proyecto para generar **videos educativos animados** sobre un tema dado
(libre o derivado de un documento aportado en `entradas/`):

1. **Video Manim** (480p30 por defecto) con narración en español (edge-tts).
2. **Diagrama explorable archify** (HTML con export a WebM).

Las indicaciones vigentes del producto (voz, estilo, parámetros) viven en
**[ESPECIFICACIONES-PRODUCTO.md](ESPECIFICACIONES-PRODUCTO.md)**.

## Convenciones

- **Estructura híbrida:** el código compartido y el pipeline determinista
  viven versionados en el proyecto (`core/` y `scripts/`); cada carpeta de
  `salidas/<gen>/` guarda solo los artefactos del tema. Las escenas nuevas
  importan desde `core/` (ver `references/plantilla_escena.py`) y el audio
  se genera con los scripts parametrizables, sin duplicar código por
  presentación. Detalle en `ESPECIFICACIONES-PRODUCTO.md`.
- **Única carpeta de salida:** `salidas/` (en `.gitignore`) — TODO artefacto
  generado va ahí, en **una subcarpeta por generación** (aunque el tema se
  repita). Solo se conservan los archivos estrictamente necesarios; los
  temporales se eliminan al cerrar la entrega
  (`python scripts/limpiar_huerfanos.py`, dry-run por defecto, `--apply`
  para eliminar).
- **Medición de consumo:** `python scripts/medir_consumo.py` (tokens,
  costo y duración por sesión de pi; `--por-gen` atribuye por presentación;
  marca disparos > 2× la mediana). **Regla permanente:** al recibir el
  encargo, `--iniciar <gen>`; al cerrar, `--registrar <gen>` — informa la
  **diferencia** (consumo de la tarea) por pantalla y avisa disparos; el registro histórico queda en
  `registro-consumo.md` (raíz, versionado). La atribución por gen es
  aproximada: cuenta la sesión completa para cada `salidas/<gen>`
  mencionada en ella.
- **Pipeline de audio compartido:** TTS medido con
  `python scripts/generar_tts.py --gen salidas/<gen>` (glosario base en
  `core/tts_base.py` + glosario opcional del tema en `<gen>/glosario.py`);
  mezcla y mux con `python scripts/mezclar.py --gen salidas/<gen>
  --tema <tema>` (lee `marks.log` y `tts_medicion.json` de la generación).
- **Delegación a subagentes (regla permanente 2026-12-03):** todo lo
  delegable del pipeline va a subagentes (escenas, dry-run/TTS, render y
  mezcla, archify, verificaciones, purga y mediciones); el hilo principal
  retiene plan, guion, glosario y decisiones con el usuario. Los workers
  corren en paralelo con superficies de edición disjuntas (ej.: `escenas/`
  vs `archify/`).
- **Sin «próximo tema» (2026-12-03):** el cierre de cada presentación NO
  anuncia «Próximo tema: …» — no es fijo y puede cambiar dinámicamente.
  Detalle en `ESPECIFICACIONES-PRODUCTO.md`.
- **Todo video lleva audio** (voz por defecto `es-AR-TomasNeural`); el final
  se llama `<tema>.mp4` (sin prefijo). Sin carpeta `audio/` en la entrega;
  **archify como sub-carpeta `archify/`** dentro de cada presentación.
- **archify siempre modo dark**, tipo de documento según el contenido,
  interactivo cuando se pueda.
- **Diagrama del pipeline:** `references/archify/pipeline.html` — workflow
  interactivo (modo dark) de todo el flujo de generación, con vistas guiadas
  y los estándares fijados; fuente editable en `pipeline.workflow.json`.
- **Catálogo de estilos visuales invocables** (detalle en
  `ESPECIFICACIONES-PRODUCTO.md`). Definidos:
  - `estilo: esquema` — predominio de diagramas: bloques, enlaces, topologías,
    mapas de campos (referencia: `references/escenas/dispositivos_conexionado.py`);
    para temas estructurales de redes/arquitectura.
  - `estilo: lección` — predominio de bloques de código + tarjetas de texto
    (referencia: la serie Python desde `references/escenas/condicionales_operadores.py`);
    para enseñanza de sintaxis y ejemplos ejecutables.
  En catálogo para usar según el tema (a definir en detalle cuando se usen
  por primera vez):
  - `estilo: cronologia` — línea de tiempo (evolución histórica de
    tecnologías o protocolos).
  - `estilo: comparativa` — columnas espejadas todo el video (TCP vs UDP,
    IPv4 vs IPv6, X vs Y).
  - `estilo: recorrido` — un caso concreto que avanza paso a paso (ej.: qué
    pasa al escribir una URL), narrativa sobre estructura.
  - `estilo: taller` — práctica guiada: ejercicio resuelto de a pasos, con
    pausas para que el alumno lo intente.
  - `estilo: quiz` — pregunta → pausa → respuesta, para repaso.
  Se invocan en el pedido («estilo: X»); **regla vigente (2026-12-02):
  estilo mixto por defecto** — combinar cualquiera de los estilos sección
  por sección, usando siempre el que mejor se adapte a cada contenido. La
  combinación elegida se declara en el plan de escenas (qué estilo usa cada
  sección).
- `entradas/` — material fuente aportado (PDF, apuntes), SOLO como zona de
  descarga temporal. El guion se basa estrictamente en este material; si no
  hay documento, se acuerda con el usuario si se usa conocimiento público
  del dominio. Al iniciar la generación, los documentos se mueven a
  `salidas/<gen>/entradas/` (autocontención).
- **Salidas autocontenidas:** cada generación vive íntegramente en
  `salidas/<gen>/` — escena (`escenas/<tema>.py` dentro de la carpeta),
  **documentos fuente** (`entradas/` dentro de la carpeta), media
  Manim (`.manim_media/`), venvs/scripts one-off y entregables. Borrar una
  generación es `rm -rf salidas/<gen>`, sin huérfanos. SOLO la escena está
  versionada (excepción en `.gitignore`); los documentos fuente NO: mueren
  con la salida (decisión 2026-12-02, salidas temporales). `entradas/` raíz
  es SOLO zona de descarga: al iniciar la generación, sus documentos se
  mueven (mv) a `salidas/<gen>/entradas/`. Referencias de estilo y
  estructura: `references/escenas/`.
- `references/` — reglas y guiones reutilizables (ver `REPLICA-VIDEO-EDUCATIVO.md`).

## Flujo resumido

Ver la receta completa en **[REPLICA-VIDEO-EDUCATIVO.md](REPLICA-VIDEO-EDUCATIVO.md)**.
Versión corta:

1. Presentar plan (tabla de escenas + duraciones estimadas) y esperar conformidad.
2. Escribir la escena en `salidas/<gen>/escenas/<tema>.py` **importando los
   componentes de `core/`** (plantilla: `references/plantilla_escena.py`),
   renderizar `manim -r 854,480 --fps 30
   --media_dir salidas/<gen>/.manim_media ... 2> salidas/<gen>/marks.log`,
   verificar fotogramas, corregir, re-renderizar.
3. Medir tiempos por sección (dry-run instrumentado), narrar con
   `python scripts/generar_tts.py --gen salidas/<gen>`, mezclar y mux con
   `python scripts/mezclar.py --gen salidas/<gen> --tema <tema>`.
4. Autor JSON archify en `salidas/<gen>/archify/`, validar 9/9 showcase,
   `deliver` el HTML en la misma sub-carpeta, `visual-check` en 4 viewports.

## Stack tecnológico

- **Python 3.11+** — lenguaje base del pipeline (scripts de generación,
  TTS, mezcla y verificación).
- **Manim 0.22** — motor de animación: genera el video educativo (480p30
  por defecto) desde la scene de la generación en `salidas/<gen>/escenas/`.
- **edge-tts** — voces neuronales de Microsoft (por defecto
  `es-AR-TomasNeural`, «Tomas Locutor»); sustituciones fonéticas
  deterministas vía `references/pronunciacion.md` (sin SSML).
- **XTTS-v2 local (Coqui, CPU)** — clonado de voz opcional en `.venv-voz/`
  (Felipe, Skylar, Micaela); alternativa a las voces edge-tts a pedido.
- **ffmpeg** — cadena DSP de postproducción de voz (EQ, compresión,
  limitador según `references/postproduccion_voz.md`), mezcla de las
  locuciones sobre silencio (`amix` + `volume=1.3` + `alimiter`), mux
  final AAC 128k y extracción de fotogramas de verificación.
- **archify** (skill Node.js) — autoría, validación (showcase 9/9),
  `deliver` y `visual-check` del diagrama explorable HTML en modo dark.
- **Node.js** — runtime del skill archify (validador, generador del HTML
  interactivo y reporte visual en 4 viewports).

## Entorno requerido

Python 3.11+, `manim` (probado con 0.22.1), `ffmpeg`, `edge-tts`,
Node.js con el skill archify (`C:\Users\USER\.pi\agent\skills\archify\`).
El clonado de voz usa el venv aparte `.venv-voz/` (opcional).
