# Análisis de consumo de tokens y recomendación de estructura híbrida

> **Estado (2026-12-02): implementado.** El paquete `core/` (diseño +
> componentes + base de audio), el pipeline parametrizable `scripts/`
> (`generar_tts.py`, `mezclar.py`) y el limpiador determinista
> `scripts/limpiar_huerfanos.py` ya existen; plantilla de escena en
> `references/plantilla_escena.py`. Las entregas previas en `salidas/`
> quedan congeladas (no se reescriben); solo las generaciones nuevas usan
> la estructura híbrida.

## Contexto

La migración hacia una estructura completamente autocontenida, en la que todo el código fuente y los artefactos generados residen dentro de cada carpeta individual en `salidas/<fecha>-<tema>/`, incrementa de forma notable el consumo de tokens. Este efecto se acentúa cuando se generan presentaciones sucesivas que comparten convenciones visuales, estructura narrativa o dominio temático.

---

## Causas del incremento en el consumo de tokens

1. **Regeneración reiterada de código base (boilerplate)**
   Al ubicar todo el código fuente de forma aislada dentro de cada directorio en `salidas/`, cada nueva presentación requiere volver a escribir definiciones que permanecen constantes entre entregas: paletas de colores, estilos tipográficos, funciones auxiliares de maquetación en Manim, registro de marcas de sincronización y scripts de síntesis de voz (por ejemplo, un script de TTS distinto por cada tema). Esto incrementa de forma directa el volumen de tokens de salida en cada ejecución.

2. **Lectura redundante para preservar consistencia entre temas afines**
   Cuando una presentación nueva comparte convenciones visuales, estructura narrativa o mecánicas de animación con presentaciones previas, la ausencia de una capa común obliga a inspeccionar carpetas anteriores en `salidas/` para recuperar patrones, parámetros de audio o estructura de escenas. Cada lectura de archivos extensos de entregas anteriores amplía el contexto de entrada y multiplica el consumo de tokens a medida que avanza la sesión.

3. **Ruido en el espacio de trabajo por artefactos acumulados**
   Mantener en cada carpeta de salida tanto los archivos fuente como los artefactos intermedios (registros extensos de ejecución, archivos JSON de medición, cachés de renderizado y directorios temporales de audio) aumenta el volumen de archivos descubiertos durante búsquedas o listados, lo que eleva el riesgo de incorporar contenido irrelevante al contexto.

4. **Imposibilidad de reutilización por importación**
   Cuando presentaciones sucesivas comparten elementos conceptuales o visuales (por ejemplo, diagramas de capas, cabeceras de red o esquemas recurrentes), el aislamiento estricto impide importar componentes ya probados y fuerza su duplicación o reescritura.

---

## Estrategia de mitigación recomendada: estructura híbrida

Para conservar las ventajas de trazabilidad de las carpetas de salida sin penalizar el consumo de tokens, se recomienda adoptar una **estructura híbrida**:

### 1. Centralizar el código compartido en un paquete base
Extraer en módulos pequeños y estables (por ejemplo, `core/` o `lib/`) todo aquello que no depende del tema:
- Constantes de diseño (paleta, tipografía, márgenes) y componentes visuales reutilizables de Manim.
- Utilidades de registro de tiempos y sincronización.
- Un único script parametrizable para generación de TTS, medición de duraciones y mezcla final de audio y video, en lugar de crear un script dedicado por cada presentación.

### 2. Restringir `salidas/<fecha>-<tema>/` a los artefactos específicos del tema
Cada carpeta de salida debe contener únicamente:
- El guion de narración.
- La escena específica del tema (que importa estilos y utilidades desde el paquete base).
- Los diagramas propios del tema.
- El producto multimedia final.

### 3. Establecer una plantilla mínima de escena
Disponer de un único archivo de referencia breve que muestre la firma y el uso de los componentes comunes evita la necesidad de leer presentaciones anteriores completas para replicar el estilo.

### 4. Separar o limpiar artefactos temporales
Mantener fuera de los directorios de trabajo activos (o depurar tras la generación) los archivos de registro extensos y las cachés temporales reduce el ruido estructural y previene lecturas innecesarias.

---

## Evaluación costo-beneficio: script determinista de limpieza de archivos huérfanos

Se evalúa la incorporación de un script determinista (en Python estándar, sin intervención de modelos de lenguaje) que inspeccione el espacio de trabajo y las carpetas en `salidas/` para identificar y eliminar archivos temporales o huérfanos.

### Análisis de costo-beneficio

| Dimensión | Evaluación |
| :--- | :--- |
| **Costo de implementación** | **Bajo.** Un script basado en reglas deterministas (`pathlib`, patrones de nombres y verificación de entregables) requiere pocas decenas de líneas y cero dependencias externas. |
| **Costo de ejecución** | **Nulo en tokens.** Al ser completamente determinista, elimina la necesidad de que el agente inspeccione o depure manualmente directorios extensos. |
| **Beneficio operativo** | **Alto.** Reduce el ruido en búsquedas y listados del repositorio, disminuye el riesgo de cargar logs o cachés en el contexto y libera espacio en disco. |
| **Riesgo principal** | **Falsos positivos en trabajos en progreso.** Si el script intenta inferir dependencias semánticas complejas o borra archivos de entregas aún no finalizadas, el costo de mantenimiento y recuperación supera el beneficio. |

### Enfoque recomendado (óptimo costo-beneficio)

La relación costo-beneficio más favorable se obtiene limitando el script a **reglas explícitas y verificables**, evitando heurísticas ambiguas:

1. **Clasificación por estado de la entrega**
   - **Entrega completada** (existe el video final `*.mp4` en `salidas/<fecha>-<tema>/`): se consideran purgas seguras los directorios de caché y temporales (`.manim_media/`, `.tts_tmp/`), registros de ejecución (`*.log`) y mediciones intermedias (`tts_medicion.json`).
   - **Entrega incompleta** (sin `*.mp4` final): se reporta como candidata a revisión, sin eliminación automática, para evitar destruir trabajo en curso.

2. **Detección de artefactos huérfanos**
   - Identificar carpetas de salida vacías o residuales sin guion ni entregable.
   - Detectar archivos auxiliares en la raíz o en directorios compartidos (por ejemplo, `.gen_path` o cachés en `media/`) que no correspondan a una ejecución activa.

3. **Ejecución segura por defecto**
   - Modo simulación (`--dry-run`) activado por defecto: muestra el listado exacto de archivos a eliminar y el espacio a liberar sin modificar el disco.
   - Eliminación efectiva únicamente mediante bandera explícita (por ejemplo, `--apply`), idealmente integrada como paso opcional al cierre del pipeline de generación.

