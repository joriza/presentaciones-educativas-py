# Glosario de pronunciación (TTS es-AR)

edge-tts no soporta SSML con etiquetas de fonema. La forma determinista de
controlar la pronunciación es sustituir el término por su escritura fonética
**solo en el texto que se envía al TTS**; el guion documentado conserva el
término real. La sustitución se aplica por script antes de generar el audio.

## Tabla vigente

| Término real | Texto TTS | Ejemplo |
| --- | --- | --- |
| python | pá-i-ton (silabeo explícito; la tilde en la "a" refuerza la grave) | "vamos a empezar con pá-i-ton" |
| OSI | osi (palabra, no O-S-I) | "las siete capas del modelo osi" |
| TCP/IP | te-ce-pe I P (letra por letra, sin la barra) | "la pila te-ce-pe I P" |
| case | queis (también dentro de snake_case → "snake queis") | "se escribe snake queis" |
| float | flout | "un valor flout, un número real" |
| input | in-pút (acento en la i) | "la función in-pút lee datos" |
| enter | Énter (acento en la primera e) | "presioná Énter" |
| ValueError | véliu éror (error con acento en la e) | "lanza un véliu éror" |

## Reglas para agregar entradas

1. El término real va en el guion y en pantalla; la forma fonética se aplica
   solo al texto TTS.
2. Prioridad: escribir como se pronuncia en español rioplatense, sílabas
   separadas con guiones cuando ayuda (te-ce-pe).
3. Si una palabra tiene más de una pronunciación válida según contexto,
   crear variantes con clave contextual (por ejemplo `case-sustantivo`).
4. Mantener esta tabla como única fuente: el script de narración la aplica
   siempre, sin excepciones manuales.
