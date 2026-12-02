# Guion de narración — Bucles for y while (Python · Unidad 1)

Tema libre, curso LPR 2026. Voz: es-AR-TomasNeural + cadena DSP.
El guion conserva términos reales; las sustituciones del glosario se aplican
solo al texto TTS (ver evidencia impresa en la generación).

---

## Carta de apertura (silenciosa, sin narración)

Este video es una síntesis del tema. De ninguna manera reemplaza el material
didáctico ni las clases guiadas por el docente.

## S1 — Portada (~15 s)

Los bucles son la herramienta que convierte tareas repetitivas en una sola
instrucción. Hoy vemos los dos bucles de pá-i-ton: el "for" y el "while",
cuándo usar cada uno y cómo evitar el error más clásico: el bucle infinito.

## S2 — ¿Por qué bucles? (~35 s)

Imaginá que tenés que mostrar los números del uno al diez en pantalla. Sin
bucles, tendrías que escribir diez líneas casi idénticas: print uno, print
dos, print tres... Con cien números, serían cien líneas. Y si mañana querés
del uno al mil, es inviable. La idea del bucle es simple: escribí la acción
UNA vez, y decile cuántas veces repetirla. Una sola línea de código reemplaza
a todas las demás.

## S3 — for con range (~45 s)

El bucle "for" recorre una secuencia de valores. La forma más común usa la
función "range": range de uno a once genera los números uno, dos, tres...
hasta diez. Ojo con un detalle importante: el límite final, el once, queda
excluido; range siempre llega hasta uno menos que el valor que le pasás.
En cada vuelta, la variable "i" toma el siguiente valor, y el cuerpo del
bucle — indentado, como vimos con los condicionales — se ejecuta con ese
valor. Cuando la secuencia se agota, el bucle termina solo.

## S4 — Recorrer listas (~40 s)

El "for" no sirve solo para números: recorre cualquier colección. Si tenés
una lista de frutas — manzana, banana, naranja — el bucle "for fruta en
frutas" entrega los elementos uno por uno, en orden. En la primera vuelta
"fruta" vale manzana; en la segunda, banana; en la tercera, naranja. Fijate
que no necesitamos índices ni contar nada: pá-i-ton recorre solo. Este es el
uso más idiomático del "for": recorrer colecciones.

## S5 — while (~45 s)

El bucle "while" repite mientras una condición sea verdadera. Antes de cada
vuelta, pá-i-ton evalúa la condición: si es verdadera, ejecuta el cuerpo y
vuelve a preguntar; si es falsa, sale del bucle. Acá la variable la
manejamos nosotros: hay que inicializar el contador antes del bucle —
contador igual a uno — y actualizarlo dentro del cuerpo — contador más
igual uno. Si olvidamos esa actualización, la condición nunca cambia... y el
bucle no termina nunca.

## S6 — for vs while (~40 s)

¿Cuándo usar cada uno? Regla práctica: si sabés de antemano cuántas veces
vas a repetir — diez vueltas, los elementos de una lista — usá "for": es más
corto y más claro. Si la cantidad de vueltas depende de algo que se decide
durante la ejecución — repetir hasta que el usuario escriba "salir", hasta
que un valor llegue a cero — usá "while". En resumen: cantidad conocida,
"for"; condición que se evalúa en el momento, "while".

## S7 — break y continue (~40 s)

Dos instrucciones controlan el flujo interno de cualquier bucle. "break"
corta el bucle completo: sale inmediatamente, aunque queden vueltas
pendientes. Es típico para buscar: recorré la lista, y cuando encontraste el
elemento, no sigas buscando. "continue" es más suave: salta solamente la
vuelta actual y pasa a la siguiente. Por ejemplo, en un bucle del uno al
diez, "continue" cuando "i" es par hace que solo se procesen los impares.
Con cualquiera de los dos, el código que sigue dentro del bucle, en esa
vuelta, no se ejecuta.

## S8 — Errores típicos (~35 s)

Dos errores clásicos con bucles. El primero: el bucle infinito. En un
"while", si nunca actualizás la condición — el contador que no incrementa —
el programa se queda iterando para siempre. El segundo: el error de uno, en
inglés "off by one". Con range, el límite final no se incluye, así que para
llegar hasta el diez tenés que pedir range de uno a once. Memorizalo: range
nunca incluye su extremo superior.

## S9 — Síntesis (~25 s)

Cerramos con la regla: si conocés la cantidad de repeticiones, "for" con
"range" o sobre la colección. Si la repetición depende de una condición que
se evalúa en el momento, "while", con el contador inicializado antes y
actualizado dentro. Y ante un programa que no responde, revisá primero si
hay un bucle infinito. En el próximo tema: funciones.
