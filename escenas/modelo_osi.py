# Video educativo animado: El modelo OSI (7 capas)
# Render: manim -r 854,480 --fps 30 modelo_osi.py ModeloOsi
from manim import (
    BLUE_D,
    BOLD,
    DOWN,
    GREEN,
    GREEN_D,
    GREY_A,
    GREY_B,
    ITALIC,
    LEFT,
    ORANGE,
    ORIGIN,
    RED,
    RIGHT,
    UP,
    WHITE,
    YELLOW,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    LaggedStart,
    Line,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    Write,
)

ACCENT = YELLOW


def layer_box(label, sublabel, color, width=3.6, height=0.62):
    box = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                           fill_color=color, fill_opacity=0.3,
                           stroke_color=color, stroke_width=2)
    t = Text(label, font_size=20, weight=BOLD).move_to(
        box.get_center() + (LEFT * 1.05 if sublabel else ORIGIN))
    g = VGroup(box, t)
    if sublabel:
        s = Text(sublabel, font_size=17, color=GREY_A).next_to(t, RIGHT, buff=0.3)
        g.add(s)
    return g


class ModeloOsi(Scene):
    def mark_time(self, tag):
        import sys
        print(f"MARK {tag} {self.renderer.time:.3f}", file=sys.stderr)

    def title_card(self, txt, sub=None):
        t = Text(txt, weight=BOLD).scale(0.9)
        s = Text(sub, slant=ITALIC).scale(0.5) if sub else None
        grp = VGroup(t)
        if s is not None:
            s.next_to(t, DOWN, buff=0.4)
            grp.add(s)
        grp.move_to(ORIGIN)
        self.play(Write(t))
        if s is not None:
            self.play(FadeIn(s, shift=UP * 0.2))
        self.wait(1.0)
        self.play(FadeOut(grp))

    def section_header(self, txt):
        h = Text(txt, weight=BOLD, color=ACCENT).scale(0.6)
        h.to_edge(UP, buff=0.3)
        self.play(FadeIn(h, shift=DOWN * 0.3))
        return h

    def synth_rule(self, txt):
        r = Text(txt, font_size=24, color=GREY_A).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(r))
        return r

    def construct(self):
        # ---------- 1. Intro ----------
        self.mark_time("S1")
        self.title_card("El modelo OSI", "ISO · 7 capas")
        names = [
            ("7 · Aplicación", ORANGE), ("6 · Presentación", BLUE_D),
            ("5 · Sesión", GREEN), ("4 · Transporte", GREEN_D),
            ("3 · Red", YELLOW), ("2 · Enlace", RED), ("1 · Física", GREY_B),
        ]
        stack = VGroup()
        for i, (lbl, col) in enumerate(names):
            stack.add(layer_box(lbl, None, col, width=4.4, height=0.5)
                      .move_to(UP * (1.5 - i * 0.58)))
        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.4) for b in stack],
                              lag_ratio=0.15))
        note = Text("Referencia para entender y diagnosticar redes",
                    font_size=22, color=GREY_A).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note))
        self.wait(11.0)
        self.play(FadeOut(stack), FadeOut(note))

        # ---------- 2. Capa 1 física ----------
        self.mark_time("S2")
        h = self.section_header("1 · Capa física")
        cable = Line(LEFT * 3.4, RIGHT * 3.4, stroke_width=10, color=GREY_B)
        cable.move_to(UP * 0.6)
        self.play(Create(cable))
        bits = VGroup()
        for i, b in enumerate("1011001"):
            bits.add(Text(b, font_size=26, weight=BOLD,
                          color=GREEN if b == "1" else GREY_A)
                     .move_to(LEFT * 2.7 + RIGHT * i * 0.9 + UP * 1.05))
        self.play(LaggedStart(*[FadeIn(t2, scale=0.7) for t2 in bits],
                              lag_ratio=0.12))
        lbl = Text("Bits: sin direcciones, solo señales",
                   font_size=24, color=WHITE).next_to(cable, DOWN, buff=1.1)
        self.play(Write(lbl))
        rule = self.synth_rule("Cable, fibra, señales eléctricas o de luz")
        self.wait(10.4)
        self.play(FadeOut(h), FadeOut(VGroup(cable, bits, lbl, rule)))

        # ---------- 3. Capa 2 enlace ----------
        self.mark_time("S3")
        h = self.section_header("2 · Capa de enlace de datos")
        frame = RoundedRectangle(corner_radius=0.08, width=5.2, height=0.85,
                                 fill_color=RED, fill_opacity=0.15,
                                 stroke_color=RED, stroke_width=2)
        frame.move_to(UP * 0.9)
        mac_o = Text("MAC origen", font_size=19).move_to(frame.get_center() + LEFT * 1.5)
        mac_d = Text("MAC destino", font_size=19).move_to(frame.get_center() + RIGHT * 1.5)
        t_lbl = Text("TRAMA", font_size=17, color=RED).next_to(frame, LEFT, buff=0.3)
        self.play(Create(frame), FadeIn(t_lbl))
        self.play(FadeIn(mac_o), FadeIn(mac_d))
        sw = Text("El switch trabaja aquí: entrega entre vecinos directos",
                  font_size=23, color=WHITE).next_to(frame, DOWN, buff=0.8)
        self.play(Write(sw))
        rule = self.synth_rule("Tramas · direcciones MAC · detección de errores")
        self.wait(10.3)
        self.play(FadeOut(h), FadeOut(VGroup(frame, mac_o, mac_d, t_lbl, sw, rule)))

        # ---------- 4. Capa 3 red ----------
        self.mark_time("S4")
        h = self.section_header("3 · Capa de red")
        pkt = RoundedRectangle(corner_radius=0.08, width=1.8, height=0.7,
                               fill_color=YELLOW, fill_opacity=0.15,
                               stroke_color=YELLOW, stroke_width=2)
        pkt.move_to(UP * 0.9)
        pkt_t = Text("PAQUETE · IP", font_size=18, color=YELLOW).move_to(pkt)
        self.play(Create(pkt), FadeIn(pkt_t))
        r1 = Text("Router A", font_size=20, color=ORANGE).move_to(LEFT * 2.2 + DOWN * 0.7)
        r2 = Text("Router B", font_size=20, color=ORANGE).move_to(RIGHT * 2.2 + DOWN * 0.7)
        route = Line(r1.get_top(), r2.get_top(), stroke_width=4, color=ORANGE)
        hop = Text("de router en router hasta la red destino",
                   font_size=23).next_to(route, DOWN, buff=0.4)
        self.play(FadeIn(r1), FadeIn(r2), Create(route), Write(hop))
        dot = Dot(color=YELLOW, radius=0.11).move_to(r1.get_top())
        self.play(FadeIn(dot))
        self.play(dot.animate.move_to(r2.get_top()), run_time=1.0)
        rule = self.synth_rule("Direcciones IP · ruteo · el router trabaja aquí")
        self.wait(9.1)
        self.play(FadeOut(h), FadeOut(VGroup(pkt, pkt_t, r1, r2, route, hop, dot,
                                             rule)))

        # ---------- 5. Capas 4 a 7 ----------
        self.mark_time("S5")
        h = self.section_header("4 · Transporte  →  7 · Aplicación")
        rows = [
            ("7 · Aplicación", "HTTP · DNS · correo", ORANGE),
            ("6 · Presentación", "cifrado · compresión · formatos", BLUE_D),
            ("5 · Sesión", "abre, gestiona y cierra sesiones", GREEN),
            ("4 · Transporte", "TCP confiable · UDP veloz · segmentos", GREEN_D),
        ]
        stack = VGroup()
        for i, (lbl, sub, col) in enumerate(rows):
            stack.add(layer_box(lbl, sub, col, width=7.2, height=0.62)
                      .move_to(UP * (1.2 - i * 0.75)))
        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.4) for b in stack],
                              lag_ratio=0.2))
        rule = self.synth_rule(
            "Físicamente enlazamos redes, transportando sesiones que presentan aplicaciones")
        self.wait(32.3)
        self.play(FadeOut(h), FadeOut(stack), FadeOut(rule))

        # ---------- 6. Encapsulado ----------
        self.mark_time("S6")
        h = self.section_header("Encapsulado: sobres dentro de sobres")
        base = RoundedRectangle(corner_radius=0.06, width=4.6, height=1.5,
                                fill_color=ORANGE, fill_opacity=0.12,
                                stroke_color=ORANGE, stroke_width=2)
        base.move_to(UP * 0.8)
        base_t = Text("DATOS", font_size=22, color=ORANGE).move_to(base)
        self.play(Create(base), FadeIn(base_t))
        t4 = RoundedRectangle(corner_radius=0.06, width=5.2, height=2.1,
                              fill_color=GREEN_D, fill_opacity=0.10,
                              stroke_color=GREEN_D, stroke_width=2)
        t4.move_to(base.get_center() + UP * 0.08)
        t4_t = Text("+ transporte → SEGMENTO", font_size=17,
                    color=GREEN_D).next_to(t4, UP, buff=0.15)
        self.play(Create(t4), FadeIn(t4_t))
        t3 = RoundedRectangle(corner_radius=0.06, width=5.8, height=2.7,
                              fill_color=YELLOW, fill_opacity=0.08,
                              stroke_color=YELLOW, stroke_width=2)
        t3.move_to(base.get_center() + UP * 0.2)
        t3_t = Text("+ red → PAQUETE", font_size=17,
                    color=YELLOW).next_to(t3, UP, buff=0.15)
        self.play(Create(t3), FadeIn(t3_t))
        t2 = RoundedRectangle(corner_radius=0.06, width=6.4, height=3.3,
                              fill_color=RED, fill_opacity=0.06,
                              stroke_color=RED, stroke_width=2)
        t2.move_to(base.get_center() + UP * 0.35)
        t2_t = Text("+ enlace → TRAMA", font_size=17,
                    color=RED).next_to(t2, UP, buff=0.15)
        self.play(Create(t2), FadeIn(t2_t))
        bits_t = Text("→ BITS en el cable", font_size=19,
                      color=GREY_A).next_to(t2, DOWN, buff=0.15)
        self.play(FadeIn(bits_t))
        rule = self.synth_rule("En el destino, cada capa abre su propio sobre")
        self.wait(20.0)
        self.play(FadeOut(h), FadeOut(VGroup(base, base_t, t2, t2_t, t3, t3_t,
                                             t4, t4_t, bits_t, rule)))

        # ---------- 7. Síntesis ----------
        self.mark_time("S7")
        lines = VGroup(
            Text("Física mueve bits", font_size=26, color=GREY_B),
            Text("Enlace entrega tramas entre vecinos", font_size=26, color=RED),
            Text("Red encamina paquetes de punta a punta", font_size=26, color=YELLOW),
            Text("Las capas altas dan significado", font_size=26, color=GREEN),
            Text("OSI no compite con TCP/IP: lo explica", font_size=26, color=BLUE_D),
        ).arrange(DOWN, buff=0.32).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.3))
        self.wait(17.3)
        self.play(FadeOut(lines))
        self.wait(0.5)
