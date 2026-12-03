# Especificaciones del producto (permanentes)

Documento de referencia **permanente** del proyecto: define lo que hay que
entregar en cada generación. Fue acumulando indicaciones y ajustes hasta
estabilizarse; lo vigente manda sobre lo anterior, y todo cambio futuro se
agrega aquí con fecha.

## Origen del contenido

- **Fecha 2025-11-30**
- El tema puede pedirse de dos formas:
  1. **Tema libre:** el usuario nombra el tema y se genera la presentación con
     conocimiento del dominio (acordar alcance si hace falta).
  2. **Basado en documentos:** el usuario aporta uno o varios documentos en
     `entradas/` raíz (solo zona de descarga); al iniciar la generación se
     mueven con `mv` a `salidas/<gen>/entradas/` (autocontención, SIN
     versionar: viven y mueren con la salida — decisión 2026-12-02,
     salidas temporales); el guion se basa estrictamente en ellos, sin
     extrapolar.

## Entregables

1. **Video educativo animado** generado con **Manim**, con **audio narrado**.
2. **Documento modo dark explorable con archify**, del tipo de documento que
   mejor se adapte al tema desarrollado (diagrama, timeline, flujo, etc. a
   elección según el contenido).

## Parámetros por defecto

- **Resolución:** 480p (854×480, 30 fps) por defecto; solo cambia con
  indicación explícita.
- **Voz TTS:** `es-AR-TomasNeural` (edge-tts) por defecto.
- **Mezcla de audio (2026-12-02, actualizado):** ganancia `volume=1.3` +
  limitador de techo `alimiter=limit=0.87:attack=5:release=80:level=false`
  después del `amix`. Historial: 1.6 (saturaba) → 1.3; limitador 0.89 →
  **0.87** (con modelo_osi el 0.89 midió pico −0,8 dB > −0,9 objetivo).
  Objetivo medido: pico ≤ −0,9 dB, promedio ≈ −14 dB. Verificar siempre
  `volumedetect` sobre el MP4 final, nunca solo sobre el WAV intermedio.
- **Duración:** no fija por defecto. Si el usuario no indica una duración
  estimada, el video es pedagógico y se extiende lo que el contenido necesite.
  Si la indica, ajustar guion y escenas a esa duración.

## Estilo del video pedagógico

- Tono **relajado pero con rigor académico**: explicación clara y progresiva,
  sin informalidad que degrade el contenido ni rigidez que lo haga pesado.
- Idioma: español (contenido y narración).
- **Dos estilos visuales invocables (2026-12-02):**
  - **`estilo: esquema`** — predominio de diagramas: bloques, enlaces,
    topologías, mapas de campos, flujos (referencia:
    `references/escenas/dispositivos_conexionado.py`). Para temas estructurales:
    redes, arquitecturas, protocolos, relaciones.
  - **`estilo: lección`** — predominio de bloques de código y tarjetas de
    texto (referencia: la serie Python desde
    `references/escenas/condicionales_operadores.py`). Para enseñanza de sintaxis y
    ejemplos ejecutables.
  - Si el pedido no indica estilo, el agente elige según el tema
    (estructural → esquema; sintaxis → lección) y puede mezclar secciones
    de ambos. El estilo elegido se declara en el plan de escenas.

## Principio de implementación

- Usar **lo más posible componentes deterministas** (scripts, plantillas,
  render y mezcla scripted, TTS determinista) sin degradar la calidad del
  producto final. La IA se reserva para lo creativo (guion, diseño de escenas),
  no para pasos que un script puede repetir igual.

## Convenciones de salida y flujo (2025-11-30)

- `salidas/` va en `.gitignore` (única excepción: las escenas co-locadas
  `salidas/<gen>/escenas/*.py` se versionan; los documentos fuente
  co-locados NO — viven y mueren con la salida).
- **Borrado de una generación:** `rm -rf salidas/<gen>`. La carpeta es
  autocontenida (entrega + escena + media Manim + venvs/scripts one-off);
  no quedan huérfanos. Si la escena versionada hiciera falta de nuevo, se
  recupera del historial git.
- **Una subcarpeta por generación** dentro de `salidas/`, aunque sean dos
  pedidos del mismo tema: nunca se mezclan resultados de generaciones
  distintas (si el tema se repite, sufijo `-2`, fecha, o el usuario elige).
- **Todos los videos contienen audio**: no hace falta decirlo en el pedido ni
  en el nombre del archivo. El video final se llama `<tema>.mp4`.
- **Estructura híbrida (2026-12-02, refactor):** el código compartido vive
  versionado fuera de `salidas/`:
  - `core/` — paquete base de las escenas: constantes de diseño
    (`core/diseno.py`: paleta, tipografía, márgenes) y componentes visuales
    Manim reutilizables (`core/componentes.py`: `chip`, `packet`, `MarkTime`,
    `title_card`, `section_header`, `synth_rule`). Las escenas nuevas
    importan desde aquí (plantilla: `references/plantilla_escena.py`) y
    definen solo la estructura narrativa y los colores semánticos del tema.
  - `core/tts_base.py` — base del pipeline de audio: voz, cadena DSP
    «Locutor», glosario de pronunciación base y parser del guion.
  - `scripts/` — pipeline determinista parametrizable por generación:
    `scripts/generar_tts.py --gen salidas/<gen>` (TTS medido; glosario extra
    del tema en `<gen>/glosario.py`), `scripts/mezclar.py --gen ... --tema ...`
    (ventanas MARK, mezcla, mux y volumedetect) y
    `scripts/limpiar_huerfanos.py` (purga de temporales; dry-run por defecto,
    eliminación solo con `--apply`).
- **Delegación a subagentes — regla permanente (2026-12-03):** realizar en
  subagentes todo lo delegable del pipeline: revisión de fotogramas,
  iteraciones de validación/deliver de archify, corridas del pipeline de
  audio (generar_tts / mezclar), mediciones y actualizaciones de
  documentación. El hilo principal se reserva para lo que requiere el
  contexto acumulado (plan, guion, decisiones con el usuario). Delegar por
  referencia al documento ODD de la tarea (Spec: odd/tasks/<tarea>.md).
- **Medición de consumo — regla permanente (2026-12-02, corregida):** el
  registro mide LA TAREA, no la sesión. Al recibir el encargo de generar una
  presentación, ejecutar `python scripts/medir_consumo.py --iniciar <gen>`
  (foto del consumo acumulado de la sesión activa). Al finalizar (mp4
  verificado), ejecutar `--registrar <gen>`: muestra la **diferencia** —
  tokens, costo y tiempo de la tarea encargada — e **informar por pantalla**. El script avisa cuando el costo o el tiempo supera 2× la
  mediana histórica de las sesiones del proyecto y agrega la fila al
  registro permanente **`registro-consumo.md`** (versionado en la raíz),
  fuente de consulta futura. Si hay disparo, mencionarlo explícitamente en
  el informe de cierre.
  - Las entregas anteriores en `salidas/` NO se reescriben: quedan
    autocontenidas tal como se generaron; solo las generaciones nuevas
    usan `core/` y `scripts/`.
- En `salidas/` solo se conservan los archivos estrictamente necesarios
  (video final, guion de narración y la sub-carpeta archify). Los temporales
  (fotogramas de verificación, audios parciales, pista mezclada, reportes
  visual-check, media de Manim) se eliminan al cerrar la entrega.
- **Estructura de entrega (2026-12-02):** dentro de cada carpeta de
  generación, el video se llama `<tema>.mp4` (sin prefijo `video_`); **no se
  conserva carpeta `audio/`** — los parciales sN.mp3 se eliminan al cerrar;
  **archify vive como sub-carpeta `archify/`** dentro de la carpeta de la
  presentación (con su spec JSON y el HTML). Estructura final:
  `salidas/YYMMDD-HHMM-<tema>/<tema>.mp4` + `guion_narracion.md` + `archify/`.
- **archify: siempre modo dark**, con el tipo de presentación que más se
  adecue al contenido y, en lo posible, interactivo (vistas guiadas, pan/zoom,
  trazado de rutas).

## Línea de trabajo (2025-11-30, complemento)

- **Subagentes por defecto:** delegar todo lo que sea posible a subagentes
  (escenas, archify, verificaciones), para preservar el contexto de la sesión
  principal y ahorrar tokens de ingesta por el crecimiento del contexto.
  La sesión principal coordina y verifica, no redacta todo inline.
- **Repo remoto:** https://github.com/joriza/presentaciones-educativas-py.git
  (origin).
- **Advertencia inicial obligatoria:** TODO video abre (antes de la narración,
  solo texto, sin audio) con una carta que indique claramente que es una
  **síntesis del tema** y que **de ninguna manera reemplaza el material
  didáctico ni las clases guiadas por el docente**.
- **Prefijo de orden en carpetas de salida:** cada carpeta de `salidas/` lleva
  un prefijo timestamp `YYMMDD-HHMM-` en el NOMBRE de la carpeta (solo el
  nombre; las referencias internas no cambian) para ordenarlas por orden de
  creación. El año basta con 2 dígitos (2026-12-02); TODAS las carpetas de
  `salidas/` respetan esta convención, incluidas las anteriores (renombradas
  retroactivamente por pedido del usuario).

## Regla: sin «próximo tema» (2026-12-03)

- NO incluir indicaciones de «Próximo tema: …» en ninguna salida (video,
  narración, escena, archify): el próximo tema no es fijo y puede cambiar
  dinámicamente. El cierre queda con el resumen del tema.

## Pronunciación (edge-tts)

edge-tts no acepta SSML con fonemas: la vía determinista es un **glosario de
pronunciación** (`references/pronunciacion.md`) cuyas sustituciones se aplican
sobre el texto del guion antes de generar el audio. Glosario inicial:

- `python` → se escribe **páiton** en el texto TTS (la tilde fuerza la acentuación grave en la "a")
- `OSI` → se pronuncia como palabra: **osi** (no letra por letra)
- `TCP/IP` → letra por letra, sin la barra: **te ce pe I P** → escribir
  "te-ce-pe I P"
- `case` → **queis**

Nuevos anglicismos/modismos se agregan al glosario; el guion usa la forma
TTS y el documento conserva el término real.

## Roadmap pendiente

- **Clonado de voz:** como opción futura del audio, probar clonando la voz del
  usuario. No bloquea el flujo actual; mantener la voz TTS por defecto hasta
  que se pruebe.

## Sincronización audio-video (2026-11-30)

- **Regla:** si el texto narrado es correcto y desborda la ventana de su
  sección, **no recortar el texto**: extender los tiempos de la animación o
  ampliar las pausas (`self.wait`) para que la locución completa entre.
- El recorte de guion solo procede si el usuario lo pide o si el texto era
  incorrecto/redundante, nunca como mecanismo de sincronización.

## Indentación en las animaciones (2026-11-30)

- El código Python mostrado en las escenas debe conservar la **indentación
  real del lenguaje**: es parte de la sintaxis, no un detalle estético.
- Manim `Text` (Pango) **recorta los espacios iniciales**: la vía determinista
  es convertir la indentación inicial a **espacios duros** (U+00A0) dentro del
  helper `code_block` (implementado en `references/escenas/condicionales_operadores.py`;
  copiar el helper actualizado en escenas nuevas de cada generación).
- Verificar la indentación en los fotogramas de las secciones con código
  anidado (if/while/try) antes de dar por limpio el render.

## Sin referencias al número de encuentro (2026-11-30)

- El número de encuentro («Encuentro N», «E6», «5 de 36», etc.) es una
  **referencia interna del docente**: NO debe aparecer en ninguna parte de la
  presentación (video, pantalla, narración, diagrama archify, guion visible).
- En su lugar, usar referencias de contenido («Unidad 1 — Fundamentos de
  Python», «próximo tema: …») sin numerar encuentros.
- El Encuentro 6 entregado hoy menciona «Encuentro 6» en la carta de título
  (S1) y «Encuentro 7» en el cierre; corregirlo en la próxima regeneración de
  esa presentación.

## Catálogo de voces (2026-12-01)

- **Voz por defecto (2026-12-01): «Tomas Locutor»** = `es-AR-TomasNeural`
  (edge-tts) + cadena DSP de postproducción (ver
  `references/postproduccion_voz.md`), decisión final del usuario tras
  evaluar clonados y motores locales: «excelente puntuación general». La
  cadena DSP se aplica SIEMPRE al audio de edge-tts antes de la mezcla.
- **Voces alternativas disponibles** (a pedido explícito; sin cambios de
  flujo): Felipe (clon XTTS-v2, recomendado del catálogo clonado; alternativa
  premium: Felipe nativo vía API Cartesia, pendiente de integrar y de
  verificar términos de uso), Skylar (clon en-US, acento anglo), Micaela
  (clon con reserva de timbre). El benchmark de motores locales (Piper,
  Kokoro, MeloTTS, Chatterbox) quedó cancelado por decisión del usuario.
- **Voces clonadas (XTTS-v2 local, venv `.venv-voz/`):** disponibles como
  opciones más; muestras grabadas con el texto espécimen
  (`references/muestra_voz.md`):
  - **Felipe (recomendada del catálogo clonado)** — muestra oficial
    `entradas/voz/voz_felipe_v2.wav` (texto espécimen). Estable y sin
    imperfecciones perceptibles.
  - **Micaela (opción con limitaciones)** — muestra oficial
    `entradas/voz/voz_micaela_v2.wav` (texto espécimen). El usuario la
    acepta como opción pero con reserva: la voz generada presenta un timbre
    con cierta "faringitis" y cadencias de la muestra original que XTTS no
    procesa bien; mejora con la muestra espécimen pero no iguala a Felipe.
    Usar solo si se pide explícitamente.
  - **Skylar (opción intermedia)** — muestra `entradas/voz/voz_skylar.wav`
    (texto espécimen, **grabada en inglés en-US**): el español generado
    conserva un acento anglo. El usuario la ubica mejor que Micaela y menos
    que Felipe.
  - Historial (2026-12-02): las muestras v1 (`voz_ejemplo.wav`,
    `voz_micaela.wav`) fueron eliminadas por obsoletas (regla de dependencia:
    solo se conservan las muestras del catálogo vigente); recuperables de la
    memoria del proyecto si hiciera falta.
- **Observación de calidad conocida (2026-12-01):** al clonar voces
  femeninas, XTTS-v2 pierde «cuerpo» (cuerpo/armónicos graves del original);
  no sucede así con la voz masculina. Mitigación futura posible: ecualización
  leve de medios-graves sobre el wav generado, o probar motor alternativo.
- Receta y dependencias exactas del clonado: memoria del proyecto
  (`presentaciones-educativas-py-clonado-voz-xtts`) y `.venv-voz/`.
- **CPU por defecto para XTTS (2026-12-02, decisión del usuario):** usar el
  **50% de los núcleos de CPU** (`torch.set_num_threads(os.cpu_count() // 2)`).
  El benchmark de hilos (topic `benchmark-hilos-xtts`) mostró meseta desde
  4 hilos; 8 hilos (50% de 16) es el punto equilibrado por defecto: deja
  núcleos libres para otras tareas sin sacrificar rendimiento medible.
- Las muestras de voz van en `entradas/voz/`; el clonado es local (XTTS-v2,
  CPU), sin servicios externos.
