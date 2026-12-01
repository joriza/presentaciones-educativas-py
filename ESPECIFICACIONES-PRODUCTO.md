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
     `entradas/`; el guion se basa estrictamente en ellos, sin extrapolar.

## Entregables

1. **Video educativo animado** generado con **Manim**, con **audio narrado**.
2. **Documento modo dark explorable con archify**, del tipo de documento que
   mejor se adapte al tema desarrollado (diagrama, timeline, flujo, etc. a
   elección según el contenido).

## Parámetros por defecto

- **Resolución:** 480p (854×480, 30 fps) por defecto; solo cambia con
  indicación explícita.
- **Voz TTS:** `es-AR-TomasNeural` (edge-tts) por defecto.
- **Duración:** no fija por defecto. Si el usuario no indica una duración
  estimada, el video es pedagógico y se extiende lo que el contenido necesite.
  Si la indica, ajustar guion y escenas a esa duración.

## Estilo del video pedagógico

- Tono **relajado pero con rigor académico**: explicación clara y progresiva,
  sin informalidad que degrade el contenido ni rigidez que lo haga pesado.
- Idioma: español (contenido y narración).

## Principio de implementación

- Usar **lo más posible componentes deterministas** (scripts, plantillas,
  render y mezcla scripted, TTS determinista) sin degradar la calidad del
  producto final. La IA se reserva para lo creativo (guion, diseño de escenas),
  no para pasos que un script puede repetir igual.

## Convenciones de salida y flujo (2025-11-30)

- `salidas/` va en `.gitignore`: no se versiona.
- **Una subcarpeta por generación** dentro de `salidas/`, aunque sean dos
  pedidos del mismo tema: nunca se mezclan resultados de generaciones
  distintas (si el tema se repite, sufijo `-2`, fecha, o el usuario elige).
- **Todos los videos contienen audio**: no hace falta decirlo en el pedido ni
  en el nombre del archivo. El video final se llama `video_<tema>.mp4`.
- En `salidas/` solo se conservan los archivos estrictamente necesarios
  (video final, HTML archify, spec JSON y guion de narración). Los
  temporales (fotogramas de verificación, audios parciales, pista mezclada,
  reportes visual-check, media de Manim) se eliminan al cerrar la entrega.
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
  un prefijo timestamp `YYYYMMDD-HHMM-` en el NOMBRE de la carpeta (solo el
  nombre; las referencias internas no cambian) para ordenarlas por orden de
  creación.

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
