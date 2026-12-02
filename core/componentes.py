"""Componentes visuales Manim reutilizables (no dependen del tema).

Extraídos de las escenas existentes (chip/packet de calidad_servicio_qos,
header/title de las escenas de la serie) sin cambiar su comportamiento
visual. La escena del tema importa desde aquí:

    from core.componentes import chip, packet, MarkTime
"""

import sys

from manim import (
    BOLD,
    DOWN,
    ITALIC,
    ORIGIN,
    UP,
    FadeIn,
    RoundedRectangle,
    Square,
    Text,
    VGroup,
    Write,
)

from core.diseno import (
    ACCENT,
    CHIP_H,
    CHIP_W,
    FONT_CHIP,
    MARGEN_INF,
    MARGEN_SUP,
)


def chip(label, w=CHIP_W, h=CHIP_H, color=ACCENT, font=FONT_CHIP, fill=0.28, weight=None):
    """Caja redondeada con etiqueta centrada (bloque de esquema base)."""
    box = RoundedRectangle(
        corner_radius=0.08, width=w, height=h,
        fill_color=color, fill_opacity=fill,
        stroke_color=color, stroke_width=2,
    )
    t = Text(label, font_size=font)
    if weight is not None:
        t.set_weight(weight)
    t.move_to(box)
    return VGroup(box, t)


def packet(color=ACCENT, side=0.34, stroke=None):
    """Cuadradito de «paquete» para diagramas de flujo/tránsito."""
    kwargs = {"side_length": side, "fill_color": color, "fill_opacity": 0.9,
              "stroke_width": 1.5}
    if stroke is not None:
        kwargs["stroke_color"] = stroke
    return Square(**kwargs)


class MarkTime:
    """Registro de marcas de sincronización para el pipeline de audio.

    Uso dentro de la escena: en construct(), ``self.mark = MarkTime(self)``
    y llamar ``self.mark.t("seccion")`` al inicio de cada sección. Emite
    ``MARK <tag> <t>`` a stderr; el pipeline de audio (scripts/mezclar.py)
    usa esas marcas como inicio de cada ventana de locución.
    """

    def __init__(self, scene) -> None:
        self._scene = scene

    def t(self, tag: str) -> None:
        print(f"MARK {tag} {self._scene.renderer.time:.3f}", file=sys.stderr)


def title_card(scene, txt, sub=None):
    """Tarjeta de título: Write del título + FadeIn de subtítulo opcional."""
    t = Text(txt, weight=BOLD).scale(0.9)
    s = Text(sub, slant=ITALIC).scale(0.5) if sub else None
    grp = VGroup(t)
    if s is not None:
        s.next_to(t, DOWN, buff=0.4)
        grp.add(s)
    grp.move_to(ORIGIN)
    scene.play(Write(t))
    if s is not None:
        scene.play(FadeIn(s, shift=UP * 0.2))
    return grp


def section_header(scene, txt, color=ACCENT):
    """Encabezado de sección anclado arriba; lo anima y lo devuelve."""
    h = Text(txt, weight=BOLD, color=color).scale(0.6)
    h.to_edge(UP, buff=MARGEN_SUP)
    scene.play(FadeIn(h, shift=DOWN * 0.3))
    return h


def synth_rule(scene, txt, color=None, font=24):
    """Nota/regla anclada abajo (uso: reglas de síntesis, pies de sección)."""
    from manim import GREY_A

    r = Text(txt, font_size=font, color=color or GREY_A).to_edge(DOWN, buff=MARGEN_INF)
    scene.play(FadeIn(r))
    return r
