# Plantilla mínima de escena (referencia, no se renderiza).
#
# Muestra la firma y el uso de los componentes comunes de core/ para que
# una nueva generación NO necesite leer entregas anteriores. La escena del
# tema define SOLO la estructura narrativa y los colores semánticos propios.
#
# Render típico (desde la raíz del proyecto):
#   manim -r 854,480 --fps 30 --media_dir salidas/<gen>/.manim_media \
#     salidas/<gen>/escenas/<tema>.py <ClaseTema> 2> salidas/<gen>/marks.log
# El stderr con «MARK <tag> <t>» se guarda en marks.log para scripts/mezclar.py.

import sys
from pathlib import Path

# Permite importar core/ desde la carpeta de la generación
# (la escena vive en salidas/<gen>/escenas/).
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from manim import (
    UP,
    FadeIn,
    FadeOut,
    Scene,
    VGroup,
)  # noqa: E402

from core.componentes import (  # noqa: E402
    MarkTime,
    chip,
    packet,
    section_header,
    synth_rule,
    title_card,
)
from core.diseno import ACCENT, C_ERROR, C_PRIMARIO  # noqa: E402


class TemaEjemplo(Scene):
    """Esqueleto de la escena: renombrar la clase al tema real."""

    def construct(self) -> None:
        mark = MarkTime(self)

        # S1 — apertura (sin audio)
        title_card(self, "Tema", sub="subtítulo opcional")

        # S2 — primera sección con audio
        section_header(self, "Sección uno")
        bloque = chip("concepto", color=ACCENT)
        paquete = packet(color=C_PRIMARIO)
        regla = synth_rule(self, "regla de síntesis / pie de sección", font=24)
        self.play(bloque.animate.next_to(regla, UP), FadeIn(paquete))

        # Ventanas de audio: wait = duración medida del clip (tts_medicion.json)
        mark.t("S2")
        self.wait(8.0)

        # Colores semánticos propios del tema (si aplica), junto a los de core:
        self.play(bloque.animate.set_color(C_ERROR))

        self.play(*[FadeOut(m) for m in VGroup(bloque, paquete, regla)])
        self.wait(0.5)
