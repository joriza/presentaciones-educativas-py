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
| host / hosts | jost / josts (verificar por escucha; usado en E-redes 2026-12-02) | "doscientos cincuenta y cuatro josts útiles" |
| broadcast | bródcast (verificar por escucha) | "la dirección de bródcast" |
| byte | bait (verificar por escucha) | "ocho bits forman un bait" |
| router | rrauter (verificar por escucha) | "el rrauter las traduce" |
| NAT | nat (palabra, no N-A-T) | "el nat las traduce" |
| TTL | ti-te-el | "el campo ti-te-el, time to live" |
| MTU | e-me-tu | "su e-me-tu, el enlace" |
| checksum | chécsom (verificar por escucha) | "el chécsom protege la cabecera" |
| DSCP | de-ese-ce-pe | "los sistemas de-ese-ce-pe" |
| flags | frágs (verificar por escucha) | "la flag don't fragment" |
| TCP | te-ce-pe | "seis significa te-ce-pe" |
| UDP | u-de-pe | "diecisiete significa u-de-pe" |
| IPv4 / IPv6 | I P cuatro / I P seis | "I P cuatro, treinta y dos bits" |
| IHL | I H L (letras sueltas) | "el I H L, longitud de cabecera" |
| three-way handshake | tri-wei jándsheik (verificar por escucha) | "el tri-wei jándsheik, el apretón de manos" |

## Reglas para agregar entradas

1. El término real va en el guion y en pantalla; la forma fonética se aplica
   solo al texto TTS.
2. Prioridad: escribir como se pronuncia en español rioplatense, sílabas
   separadas con guiones cuando ayuda (te-ce-pe).
3. Si una palabra tiene más de una pronunciación válida según contexto,
   crear variantes con clave contextual (por ejemplo `case-sustantivo`).
4. Mantener esta tabla como única fuente: el script de narración la aplica
   siempre, sin excepciones manuales.
