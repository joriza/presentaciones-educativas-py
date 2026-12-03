# Video educativo animado: Seguridad de Puertos (MAC Sticky)
# Estilo: mixto con predominio esquema (switch + puertos, tabla de violation
#         modes) combinado con lección (bloques de consola IOS)
# Render: manim -q m -r 854,480 --fps 30 \
#           --media_dir salidas/261202-1644-seguridad_puertos/.manim_media \
#         salidas/261202-1644-seguridad_puertos/escenas/seguridad_puertos.py \
#         SeguridadPuertos 2> salidas/261202-1644-seguridad_puertos/marks.log
# Sincronización: MarkTime emite "MARK <tag> <t>" a stderr AL INICIO de cada
#   sección; NO eliminar (referencia de adelay de scripts/mezclar.py).

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from manim import (
    BOLD,
    DOWN,
    ITALIC,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
    FadeIn,
    FadeOut,
    Scene,
    Text,
    VGroup,
    Write,
)

from core.componentes import (
    MarkTime,
    chip,
    section_header,
    title_card,
)
from core.diseno import (
    ACCENT,
    C_ADVERTENCIA,
    C_ERROR,
    C_NEUTRO,
    C_PRIMARIO,
    C_SECUNDARIO,
    CODE_FONT,
)

VERDE = "#4CAF50"
CONSOLA = "#1B1B1B"


def consola(lineas, w=6.6, x=0.0, y=0.0, font=19):
    """Bloque de consola IOS; la caja se dimensiona desde el texto."""
    from manim import RoundedRectangle

    textos = VGroup(*[Text(ln, font=CODE_FONT, font_size=font,
                           color=AZUL_PROMPT if "(config" in ln else None)
                     for ln in lineas if ln])
    textos.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    ancho = max(w, textos.width + 0.6)
    caja = RoundedRectangle(corner_radius=0.1, width=ancho,
                            height=max(textos.height + 0.45, 0.9),
                            stroke_color=C_SECUNDARIO, stroke_width=1.5,
                            fill_color=CONSOLA, fill_opacity=0.95)
    caja.move_to((x, y, 0))
    textos.move_to(caja)
    return VGroup(caja, textos)


AZUL_PROMPT = "#58C4DD"


def switch_icono(n_puertos=4, color=C_PRIMARIO):
    """Switch esquemático: caja + puertos pequeños."""
    from manim import Rectangle, RoundedRectangle

    caja = RoundedRectangle(corner_radius=0.08, width=2.2, height=0.9,
                            stroke_color=color, stroke_width=2.5,
                            fill_color=color, fill_opacity=0.18)
    puertos = VGroup(*[Rectangle(width=0.28, height=0.14,
                                 stroke_color=color, stroke_width=1.5)
                       for _ in range(n_puertos)])
    puertos.arrange(RIGHT, buff=0.12).move_to(caja)
    return VGroup(caja, puertos)


class SeguridadPuertos(Scene):
    def construct(self) -> None:
        mark = MarkTime(self)

        # ---------------- S1: apertura (sin audio) ----------------
        titulo = title_card(self, "Seguridad de Puertos",
                            sub="MAC Sticky · control de quién se conecta en capa 2")
        self.wait(4.0)
        self.play(FadeOut(titulo))

        # Carta de aviso silenciosa (obligatoria: REPLICA-VIDEO-EDUCATIVO.md)
        aviso = Text("Este video es una síntesis del tema.\n"
                     "No reemplaza el material didáctico ni las clases\n"
                     "guiadas por el docente.",
                     font_size=24, color=C_NEUTRO).move_to(ORIGIN)
        self.play(FadeIn(aviso, shift=UP * 0.2))
        self.wait(5.0)
        self.play(FadeOut(aviso))

        # ---------------- S2: el problema de capa 2 ----------------
        h = section_header(self, "El problema de capa 2")
        sw = switch_icono().shift(LEFT * 2.5).shift(UP * 0.7)
        intruso = chip("cualquier MAC\nsin login · sin contraseña", w=3.6, h=0.9,
                       color=C_ERROR, font=16).to_edge(RIGHT, buff=0.7).shift(UP * 0.7)
        libre = chip("tránsito libre", w=2.6, font=18,
                     color=C_ADVERTENCIA).shift(DOWN * 0.9)
        mark.t("S2")
        self.play(FadeIn(sw), FadeIn(intruso, shift=LEFT * 0.3))
        self.play(FadeIn(libre, shift=UP * 0.2))
        self.wait(36.5)
        self.play(FadeOut(VGroup(h, sw, intruso, libre)))

        # ---------------- S3: qué es port security ----------------
        h = section_header(self, "¿Qué es port security?")
        c1 = chip("1 · limita CUÁNTAS MAC\n(default: 1 por puerto)", w=4.4, h=1.0,
                  font=16, color=C_PRIMARIO).to_edge(LEFT, buff=0.6).shift(UP * 0.6)
        c2 = chip("2 · define CUÁLES MAC\n(a mano o aprendidas)", w=4.4, h=1.0,
                  font=16, color=ACCENT).to_edge(RIGHT, buff=0.6).shift(UP * 0.6)
        regla = chip("todo MAC fuera de la lista = violación", w=4.6, font=18,
                     color=C_ERROR).shift(DOWN * 1.3)
        mark.t("S3")
        self.play(FadeIn(c1, shift=RIGHT * 0.3), FadeIn(c2, shift=LEFT * 0.3))
        self.play(FadeIn(regla, shift=UP * 0.2))
        self.wait(33.5)
        self.play(FadeOut(VGroup(h, c1, c2, regla)))

        # ---------------- S4: estáticas vs sticky ----------------
        h = section_header(self, "Estáticas vs sticky")
        e1 = chip("estática · a mano\n30 puertos = 30 comandos con 30 MAC",
                  w=4.6, h=1.0, font=16, color=C_NEUTRO).to_edge(LEFT, buff=0.6).shift(UP * 0.9)
        e2 = chip("sticky · el switch aprende\ny la pega en la running-config",
                  w=4.6, h=1.0, font=16, color=VERDE).to_edge(RIGHT, buff=0.6).shift(UP * 0.9)
        ojo = chip("las sticky viven en RAM: guardar con copy run start",
                   w=5.2, font=17, color=C_ADVERTENCIA).shift(DOWN * 1.1)
        mark.t("S4")
        self.play(FadeIn(e1, shift=RIGHT * 0.3), FadeIn(e2, shift=LEFT * 0.3))
        self.play(FadeIn(ojo, shift=UP * 0.2))
        self.wait(42.8)
        self.play(FadeOut(VGroup(h, e1, e2, ojo)))

        # ---------------- S5: violation modes ----------------
        h = section_header(self, "Los tres modos de violación")
        p = chip("protect\ndescarta silencioso · ni log ni aviso",
                 w=4.8, h=0.9, font=16, color=C_SECUNDARIO).shift(UP * 1.2)
        r = chip("restrict\ndescarta + log + contador (recomendado)",
                 w=4.8, h=0.9, font=16, color=C_ADVERTENCIA).shift(ORIGIN)
        s = chip("shutdown\ndefault · puerto err-disabled, recuperación manual",
                 w=5.0, h=0.9, font=16, color=C_ERROR).shift(DOWN * 1.2)
        mark.t("S5")
        self.play(FadeIn(p, shift=UP * 0.2))
        self.play(FadeIn(r, shift=UP * 0.2))
        self.play(FadeIn(s, shift=UP * 0.2))
        self.wait(46.2)
        self.play(FadeOut(VGroup(h, p, r, s)))

        # ---------------- S6: configuración paso a paso ----------------
        h = section_header(self, "Configuración paso a paso")
        bloq = consola([
            "S1(config)# interface fa0/1",
            "S1(config-if)# switchport mode access",
            "S1(config-if)# switchport port-security",
            "S1(config-if)# switchport port-security maximum 1",
            "S1(config-if)# switchport port-security mac-address sticky",
            "S1(config-if)# switchport port-security violation restrict",
        ], w=7.2, y=0.5, font=17)
        orden = chip("modo acceso → activar → cuántas → cuáles → violación",
                     w=5.6, font=17, color=C_NEUTRO).shift(DOWN * 2.1)
        mark.t("S6")
        self.play(FadeIn(bloq))
        self.play(FadeIn(orden, shift=UP * 0.2))
        self.wait(44.4)
        self.play(FadeOut(VGroup(h, bloq, orden)))

        # ---------------- S7: verificar y recuperar ----------------
        h = section_header(self, "Verificar y recuperar")
        bloq = consola([
            "S1# show port-security",
            "S1# show port-security interface fa0/1",
            "",
            "! err-disabled: recuperación manual",
            "S1(config-if)# shutdown",
            "S1(config-if)# no shutdown",
        ], w=7.0, y=0.5, font=17)
        ojo = chip("si la causa persiste, el intruso lo vuelve a apagar",
                   w=5.4, font=17, color=C_ADVERTENCIA).shift(DOWN * 2.1)
        mark.t("S7")
        self.play(FadeIn(bloq))
        self.play(FadeIn(ojo, shift=UP * 0.2))
        self.wait(38.0)
        self.play(FadeOut(VGroup(h, bloq, ojo)))

        # ---------------- S8: quiz (2 preguntas) ----------------
        h = section_header(self, "Quiz · dos preguntas")

        q1 = Text("1. ¿Qué hace mac-address sticky?",
                  weight=BOLD, font_size=24).shift(UP * 0.9)
        o1 = VGroup(Text("A · encripta la MAC", font_size=22),
                    Text("B · aprende la MAC y la pega en la running-config", font_size=22),
                    Text("C · bloquea el puerto", font_size=22))
        o1.arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(q1, DOWN, buff=0.5)
        mark.t("S8Q1")
        self.play(Write(q1), FadeIn(o1))
        self.wait(9.0)
        r1 = Text("Respuesta: B — aprende dinámicamente la MAC del equipo y la\n"
                  "escribe como estática; sobrevive al reinicio solo si se guarda.",
                  font_size=21, color=ACCENT).shift(DOWN * 1.6)
        mark.t("S8A1")
        self.play(FadeIn(r1))
        self.wait(12.2)
        self.play(FadeOut(VGroup(q1, o1, r1)))

        q2 = Text("2. ¿Diferencia entre restrict y shutdown?",
                  weight=BOLD, font_size=24).shift(UP * 0.9)
        mark.t("S8Q2")
        self.play(Write(q2))
        self.wait(9.5)
        r2 = Text("Respuesta: restrict descarta el tráfico del intruso pero el\n"
                  "puerto sigue activo; shutdown lo apaga (err-disabled) y exige\n"
                  "recuperación manual.",
                  font_size=21, color=ACCENT).shift(DOWN * 1.7)
        mark.t("S8A2")
        self.play(FadeIn(r2))
        self.wait(13.5)
        self.play(FadeOut(VGroup(h, q2, r2)))

        # ---------------- S9: cierre ----------------
        h = section_header(self, "Cierre")
        s1 = Text("lista de invitados por puerto: maximum + sticky", font_size=23).shift(UP * 1.1)
        s2 = Text("protect · restrict · shutdown: la política es suya", font_size=23, color=ACCENT).shift(ORIGIN)
        s3 = Text("verificar con show port-security · guardar la config",
                  font_size=23, color=C_NEUTRO).shift(DOWN * 1.1)
        mark.t("S9")
        self.play(Write(s1), Write(s2), FadeIn(s3))
        prox = Text("Próximo tema: VLANs — separar el tráfico en la misma red física",
                    slant=ITALIC, font_size=21, color=C_PRIMARIO).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(prox))
        self.wait(28.7)
        self.play(*[FadeOut(m) for m in VGroup(h, s1, s2, s3, prox)])
