# Video educativo animado: Token Bucket en Calidad de Servicio
# Estilo: mixto con predominio esquema (balde de tokens, comparativa espejada,
#         recorrido de un paquete, tricolor RFC 2697, quiz)
# Render: manim -q m -r 854,480 --fps 30 \
#           --media_dir salidas/261202-1514-token_bucket_qos/.manim_media \
#         salidas/261202-1514-token_bucket_qos/escenas/token_bucket_qos.py \
#         TokenBucketQos 2> salidas/261202-1514-token_bucket_qos/marks.log
# Sincronización: MarkTime emite "MARK <tag> <t>" a stderr; NO eliminar
#   (es la referencia de adelay de scripts/mezclar.py). Ventana por sección =
#   duración real de la locución + ~1,5 s (ver guion_narracion.md).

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
    VGroup,
)

from core.componentes import (
    MarkTime,
    chip,
    packet,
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
)

VERDE = "#4CAF50"


def linea(origen, destino, color=None):
    from manim import Line

    return Line(origen, destino, color=color or ACCENT, stroke_width=3)


class TokenBucketQos(Scene):
    def construct(self) -> None:
        mark = MarkTime(self)

        # ---------------- S1: apertura (sin audio) ----------------
        titulo = title_card(self, "Token Bucket", sub="QoS · cómo controlar una ráfaga")
        self.wait(4.0)
        self.play(FadeOut(titulo))

        # ---------------- S2: el problema de las ráfagas ----------------
        h = section_header(self, "El problema: las ráfagas")
        const = chip("descarga constante · 1 Mb/s", w=4.6, color=C_PRIMARIO)
        rafaga = chip("app a saltos · 1 Mb/s promedio", w=4.6, color=C_ADVERTENCIA)
        const.to_edge(LEFT, buff=0.6).shift(UP * 1.2)
        rafaga.to_edge(RIGHT, buff=0.6).shift(UP * 1.2)
        rayos = VGroup(*[packet(color=C_ADVERTENCIA, side=0.22) for _ in range(3)])
        rayos.arrange(RIGHT, buff=0.15).move_to(rafaga.get_center() + UP * 0.9)
        cruz = chip("¿descartar la ráfaga?", w=3.4, color=C_ERROR, font=20).shift(DOWN * 0.8)
        self.play(FadeIn(const, shift=RIGHT * 0.3), FadeIn(rafaga, shift=LEFT * 0.3))
        mark.t("S2")
        self.play(FadeIn(rayos, shift=DOWN * 0.2))
        self.play(FadeIn(cruz, shift=UP * 0.3))
        self.wait(45.6)
        self.play(FadeOut(VGroup(h, const, rafaga, rayos, cruz)))

        # ---------------- S3: el algoritmo ----------------
        h = section_header(self, "El algoritmo")
        balde = RoundedRectangle(corner_radius=0.25, width=2.4, height=2.2,
                                 stroke_color=ACCENT, stroke_width=3)
        balde.shift(UP * 0.6)
        lbl_b = Text("capacidad b", font_size=18, color=C_NEUTRO)
        lbl_b.next_to(balde, DOWN, buff=0.25)
        tokens = VGroup(*[packet(color=ACCENT, side=0.3) for _ in range(6)])
        tokens.arrange_in_grid(rows=2, cols=3, buff=0.15).move_to(balde)
        grifo = chip("tokens a tasa r", w=3.0, color=C_PRIMARIO, font=20).next_to(balde, UP, buff=0.4)
        paquetes = chip("paquete de n bytes → consume n tokens", w=6.4, font=20).shift(DOWN * 1.8)
        self.play(Create(balde), Write(lbl_b))
        mark.t("S3")
        self.play(FadeIn(tokens), FadeIn(grifo))
        self.play(FadeIn(paquetes, shift=UP * 0.2))
        self.wait(44.6)
        self.play(FadeOut(VGroup(h, balde, lbl_b, tokens, grifo, paquetes)))

        # ---------------- S4: los dos parámetros ----------------
        h = section_header(self, "Los dos parámetros")
        p_r = chip("r · tasa sostenida\nancho de banda comprometido", w=4.2, h=1.1, color=C_PRIMARIO, font=20)
        p_b = chip("b · ráfaga máxima\npermiso acumulado en silencio", w=4.2, h=1.1, color=C_ADVERTENCIA, font=20)
        p_r.to_edge(LEFT, buff=0.7).shift(UP * 0.7)
        p_b.to_edge(RIGHT, buff=0.7).shift(UP * 0.7)
        efecto = Text("balde chico → aplana ráfagas   ·   balde grande → tolera ráfagas",
                      font_size=22, color=C_NEUTRO).shift(DOWN * 1.0)
        self.play(FadeIn(p_r, shift=RIGHT * 0.3), FadeIn(p_b, shift=LEFT * 0.3))
        mark.t("S4")
        self.play(FadeIn(efecto))
        self.wait(39.5)
        self.play(FadeOut(VGroup(h, p_r, p_b, efecto)))

        # ---------------- S5: token bucket vs leaky bucket ----------------
        h = section_header(self, "Token Bucket vs Leaky Bucket")
        h1 = chip("Token Bucket", w=3.6, color=C_PRIMARIO).to_edge(LEFT, buff=0.8).shift(UP * 1.3)
        h2 = chip("Leaky Bucket", w=3.6, color=C_SECUNDARIO).to_edge(RIGHT, buff=0.8).shift(UP * 1.3)
        fila1_l = Text("controla el permiso", font_size=20).next_to(h1, DOWN, buff=0.4)
        fila1_r = Text("controla la salida", font_size=20).next_to(h2, DOWN, buff=0.4)
        fila2_l = Text("puede acelerar si hay tokens", font_size=20).next_to(fila1_l, DOWN, buff=0.35)
        fila2_r = Text("tasa de salida fija, siempre", font_size=20).next_to(fila1_r, DOWN, buff=0.35)
        fila3_l = Text("premia el silencio con ráfaga", font_size=20, color=ACCENT).next_to(fila2_l, DOWN, buff=0.35)
        fila3_r = Text("suaviza siempre, sin ráfaga", font_size=20, color=C_NEUTRO).next_to(fila2_r, DOWN, buff=0.35)
        self.play(FadeIn(h1), FadeIn(h2))
        mark.t("S5")
        self.play(FadeIn(fila1_l), FadeIn(fila1_r))
        self.play(FadeIn(fila2_l), FadeIn(fila2_r))
        self.play(FadeIn(fila3_l), FadeIn(fila3_r))
        self.wait(38.3)
        self.play(FadeOut(VGroup(h, h1, h2, fila1_l, fila1_r, fila2_l, fila2_r, fila3_l, fila3_r)))

        # ---------------- S6: recorrido de un paquete ----------------
        h = section_header(self, "Recorrido de un paquete (1500 bytes)")
        pkg = packet(color=C_PRIMARIO, side=0.45).shift(LEFT * 3.2)
        pkg_lbl = Text("1500 B", font_size=16).next_to(pkg, DOWN, buff=0.15)
        consulta = chip("¿hay 1500 tokens?", w=3.0, font=18).shift(UP * 0.8)
        si = chip("conforming\npasa y consume", w=2.9, h=1.0, color=VERDE, font=18).to_edge(RIGHT, buff=0.8).shift(UP * 1.2)
        medio = chip("excedente\npasa marcado", w=2.9, h=1.0, color=C_ADVERTENCIA, font=18).to_edge(RIGHT, buff=0.8).shift(ORIGIN)
        no = chip("nonconforming\npolicer descarta · shaper encola", w=3.6, h=1.0, color=C_ERROR, font=16).shift(DOWN * 1.2)
        self.play(FadeIn(pkg), Write(pkg_lbl), FadeIn(consulta))
        mark.t("S6")
        self.play(pkg.animate.move_to(consulta.get_center() + LEFT * 1.9))
        self.play(FadeIn(si), FadeIn(medio), FadeIn(no))
        self.play(pkg.animate.move_to(si.get_center() + LEFT * 1.6))
        self.wait(37.9)
        self.play(FadeOut(VGroup(h, pkg, pkg_lbl, consulta, si, medio, no)))

        # ---------------- S7: tricolor RFC 2697 ----------------
        h = section_header(self, "En la práctica: tricolor · RFC 2697")
        v = chip("verde\ncumple ambas tasas · pasa", w=3.8, h=1.0, color=VERDE, font=18).shift(UP * 1.2)
        a = chip("amarillo\nexcede lo comprometido · pasa marcado", w=4.6, h=1.0, color=C_ADVERTENCIA, font=18).shift(ORIGIN)
        r = chip("rojo\nexcede todo · descarte o mejor esfuerzo", w=4.8, h=1.0, color=C_ERROR, font=18).shift(DOWN * 1.2)
        nota = Text("dos baldes en serie: comprometida (CBS) + pico (PBS)",
                    font_size=20, color=C_NEUTRO).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(v, shift=UP * 0.2))
        mark.t("S7")
        self.play(FadeIn(a, shift=UP * 0.2))
        self.play(FadeIn(r, shift=UP * 0.2))
        self.play(FadeIn(nota))
        self.wait(39.1)
        self.play(FadeOut(VGroup(h, v, a, r, nota)))

        # ---------------- S8: quiz (2 preguntas) ----------------
        h = section_header(self, "Quiz · dos preguntas")

        q1 = Text("1. ¿Qué parámetro fija el tamaño máximo de la ráfaga?",
                  weight=BOLD, font_size=24).shift(UP * 0.9)
        o1 = VGroup(Text("A · la tasa r", font_size=22),
                    Text("B · la profundidad b", font_size=22),
                    Text("C · el tamaño del paquete", font_size=22))
        o1.arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(q1, DOWN, buff=0.5)
        self.play(Write(q1), FadeIn(o1))
        mark.t("S8Q1")
        self.wait(13.5)
        r1 = Text("Respuesta: B — el balde acumula tokens en el silencio:\nese acumulado es la ráfaga posible.",
                  font_size=22, color=ACCENT).shift(DOWN * 1.6)
        self.play(FadeIn(r1))
        mark.t("S8A1")
        self.wait(11.5)
        self.play(FadeOut(VGroup(q1, o1, r1)))

        q2 = Text("2. Sin tokens suficientes, ¿qué hace el shaper que el policer no?",
                  weight=BOLD, font_size=24).shift(UP * 0.9)
        self.play(Write(q2))
        mark.t("S8Q2")
        self.wait(12.0)
        r2 = Text("Respuesta: lo guarda en cola y espera tokens nuevos;\nel policer descarta o re-marca en el acto.",
                  font_size=22, color=ACCENT).shift(DOWN * 1.6)
        self.play(FadeIn(r2))
        mark.t("S8A2")
        self.wait(10.5)
        self.play(FadeOut(VGroup(h, q2, r2)))

        # ---------------- S9: cierre ----------------
        h = section_header(self, "Cierre")
        s1 = Text("El token bucket traduce silencio en permiso:", font_size=24).shift(UP * 1.1)
        s2 = Text("tasa sostenida con r · ráfaga permitida con b", font_size=24, color=ACCENT).shift(ORIGIN)
        s3 = Text("verde, amarillo, rojo: la política decide quién pasa", font_size=24, color=C_NEUTRO).shift(DOWN * 1.1)
        self.play(Write(s1), Write(s2), FadeIn(s3))
        mark.t("S9")
        prox = Text("Próximo tema: dimensionar r y b sobre una topología real",
                    slant=ITALIC, font_size=22, color=C_PRIMARIO).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(prox))
        self.wait(29.0)
        self.play(*[FadeOut(m) for m in VGroup(h, s1, s2, s3, prox)])


from manim import Create, RoundedRectangle, Text, Write  # noqa: E402
