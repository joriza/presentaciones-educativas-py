# Texto espécimen para muestras de voz (clonado TTS)

Texto diseñado (~70–80 s a ritmo normal) para grabar muestras de voz para
clonado XTTS-v2. Equivale al "pangrama" de las fuentes pero fonético:
cubre todos los fonemas del español rioplatense más el léxico técnico del
curso (lo que más impacto tiene en el clon final).

## Texto

Uno, dos, tres, cuatro, cinco.
La lluvia en Buenos Aires: hoy la bruma cubre el jilguero y el falso yunque zorrero.
Guillermo juega con el chico y la niña en el jardín de la quebrada.
¿Querés que te diga la verdad? El perro de Ramírez trae un hueso muy blando.
Tres tristes tigres tragaban trigo en un trigal.
El zapato azul de Hugo quedó abajo del sillón gris.
Vamos a escribir nuestro programa en Python: la función input lee lo que tipeás.
Convertí el texto con int si es entero, o con float si tiene decimales.
Si la conversión falla, Python lanza un ValueError y hay que atraparlo con try y except.
Las f-strings arman el mensaje: "Hola, tu nota es ocho punto cinco".
¿Cómo se escribe while? ¿Y break? ¿Y elif?
Cien, quinientos, dos mil veintiséis, un cuarto, tres cuartos, cero coma setenta y cinco.
Email, hardware, software, upload, download, runtime.
Y así termina la muestra: uno, dos, tres — listo.

## Cobertura fonética

- 5 vocales en contextos tónicos, átonos y diptongos (aie, ue, ia, ei).
- Consonantes: p/b/t/d/k/g, f/s/z/j/x, ch, m/n/ñ, l/ll, r/rr; clusters tr, bl, gr, qu.
- Rasgos rioplatenses: yeísmo (lluvia/yunque), voseo (querés/tipeás) con entonación de pregunta.
- Léxico técnico: Python, input, int, float, ValueError, try, except, f-strings, while, break, elif.
- Números, decimales y anglicismos frecuentes.

## Guía de grabación

1. Ambiente silencioso, sin eco; micrófono a 10–15 cm, el mismo siempre.
2. Ritmo natural de explicación; pausa breve entre líneas.
3. Mono, WAV, 44,1 o 48 kHz; 60–90 s; sin música ni silencios largos.
4. Ideal: 2 tomas completas de la misma sesión.

Guardar las muestras en `entradas/voz/` (convención: `voz_<nombre>.wav`;
si hay versiones, `voz_<nombre>_v2.wav`).
