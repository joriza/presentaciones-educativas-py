"""Constantes de diseño compartidas del proyecto (no dependen del tema).

Fuente de verdad de paleta y tipografía. Los valores replican los que
usan las escenas existentes para que el estilo visual no cambie.
"""

from manim import (
    GREY_A,
    GREY_B,
    ORANGE,
    RED,
    TEAL,
    WHITE,
    YELLOW,
)

# --- Paleta base -----------------------------------------------------------
ACCENT = YELLOW            # color de acento general (títulos, resaltados)
CODE_FONT = "Consolas"     # fuente de bloques de código

# Colores semánticos habituales en diagramas de red/arquitectura.
C_PRIMARIO = TEAL          # elemento garantizado / destacado
C_SECUNDARIO = GREY_B      # mejor esfuerzo / elemento secundario
C_OK = TEAL
C_ADVERTENCIA = ORANGE     # límite / precaución
C_ERROR = RED              # descarte / congestión
C_NEUTRO = GREY_A          # texto de apoyo / reglas de síntesis
C_TEXTO = WHITE

# --- Tipografía (escala consistente 480p30) --------------------------------
FONT_TITULO = 48           # título de apertura (con scale 0.9 en escena)
FONT_SECCION = 32          # encabezado de sección (con scale 0.6)
FONT_CUERPO = 24           # texto de apoyo / reglas de síntesis
FONT_CHIP = 22             # etiqueta por defecto de chip/caja
FONT_NOTA = 18

# --- Layout ----------------------------------------------------------------
MARGEN_SUP = 0.3           # buff del encabezado de sección a to_edge(UP)
MARGEN_INF = 0.4           # buff de reglas/notas a to_edge(DOWN)
CHIP_W = 2.6               # ancho por defecto de chip
CHIP_H = 0.6               # alto por defecto de chip
