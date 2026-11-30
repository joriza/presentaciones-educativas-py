# Video educativo animado: Conectorizacion con la norma T568B
# Render: manim -qh no. Use: manim -r 854,480 --fps 30 scene_568b.py Video568B
from manim import *
import numpy as np

# T568B pinout: (number, label, main color, stripe color or None)
T568B = [
    (1, "blanco/naranja", WHITE, ORANGE),
    (2, "naranja",        ORANGE, None),
    (3, "blanco/verde",   WHITE, GREEN),
    (4, "azul",           BLUE_D, None),
    (5, "blanco/azul",    WHITE, BLUE_D),
    (6, "verde",          GREEN, None),
    (7, "blanco/marrón",  WHITE, MAROON_B),
    (8, "marrón",         MAROON_B, None),
]
T568A = [
    (1, "blanco/verde",   WHITE, GREEN),
    (2, "verde",          GREEN, None),
    (3, "blanco/naranja", WHITE, ORANGE),
    (4, "azul",           BLUE_D, None),
    (5, "blanco/azul",    WHITE, BLUE_D),
    (6, "naranja",        ORANGE, None),
    (7, "blanco/marrón",  WHITE, MAROON_B),
    (8, "marrón",         MAROON_B, None),
]


def pin_swatch(spec, width=0.9, height=0.5):
    """Rectangle for one pin: solid color, or white with a colored stripe."""
    _, _, main, stripe = spec
    if stripe is None:
        return Rectangle(width=width, height=height, fill_color=main,
                         fill_opacity=1, stroke_color=GREY_B, stroke_width=1)
    base = Rectangle(width=width, height=height, fill_color=main,
                     fill_opacity=1, stroke_color=GREY_B, stroke_width=1)
    band = Rectangle(width=width * 0.22, height=height * 0.9, fill_color=stripe,
                     fill_opacity=1, stroke_width=0)
    band.move_to(base.get_center() + RIGHT * width * 0.15)
    return VGroup(base, band)


class Video568B(Scene):
    def title_card(self, txt, sub=None):
        t = Text(txt, weight=BOLD).scale(0.9)
        grp = VGroup(t)
        if sub:
            s = Text(sub, slant=ITALIC).scale(0.5).next_to(t, DOWN, buff=0.4)
            grp.add(s)
        grp.move_to(ORIGIN)
        self.play(Write(t))
        if sub:
            self.play(FadeIn(s, shift=UP * 0.2))
        self.wait(1.2)
        self.play(FadeOut(grp))

    def section_header(self, txt):
        h = Text(txt, weight=BOLD, color=YELLOW).scale(0.6)
        h.to_edge(UP, buff=0.3)
        self.play(FadeIn(h, shift=DOWN * 0.3))
        return h

    def construct(self):
        # ---------- 1. Intro ----------
        self.title_card("Conectorización con la norma T568B",
                        "Cableado estructurado · RJ45")

        cable = Line(LEFT * 4, LEFT * 1.2, stroke_width=14, color=GREY_D)
        plug = RoundedRectangle(corner_radius=0.15, width=1.6, height=1.0)
        plug.set_fill(GREY_B, 0.6).set_stroke(GREY, 2)
        plug.next_to(cable.get_end(), RIGHT, buff=0)
        t1 = Text("Cable UTP", font_size=26).next_to(cable, UP)
        t2 = Text("Conector RJ45 (8P8C)", font_size=26).next_to(plug, UP)
        self.play(GrowFromEdge(cable, LEFT), FadeIn(t1))
        self.play(FadeIn(plug, scale=0.8), FadeIn(t2))
        q = Text("¿En qué orden van los 8 cables dentro del conector?",
                 color=YELLOW).scale(0.55).to_edge(DOWN, buff=0.6)
        self.play(Write(q))
        self.wait(2)
        self.play(*[FadeOut(m) for m in [cable, plug, t1, t2, q]])

        # ---------- 2. Los 4 pares ----------
        h = self.section_header("1 · Los 4 pares del cable UTP")
        pair_specs = [
            ("Par 1", WHITE, ORANGE, "naranja"),
            ("Par 2", WHITE, GREEN, "verde"),
            ("Par 3", WHITE, BLUE_D, "azul"),
            ("Par 4", WHITE, MAROON_B, "marrón"),
        ]
        pairs = VGroup()
        for i, (name, w, c, _lbl) in enumerate(pair_specs):
            stripe = Rectangle(width=0.7, height=0.28, fill_color=w,
                               fill_opacity=1, stroke_width=0)
            solid = Rectangle(width=0.7, height=0.28, fill_color=c,
                              fill_opacity=1, stroke_width=0)
            wire = VGroup(stripe, solid).arrange(RIGHT, buff=0.06)
            lbl = Text(name, font_size=24).next_to(wire, UP, buff=0.15)
            g = VGroup(wire, lbl)
            pairs.add(g)
        pairs.arrange(DOWN, buff=0.55).move_to(ORIGIN)
        note = Text("Cada par: un conductor con franja blanca + uno de color sólido",
                    font_size=24, color=GREY_A).to_edge(DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(p, shift=RIGHT) for p in pairs], lag_ratio=0.25))
        self.play(FadeIn(note))
        self.wait(2)
        self.play(FadeOut(h), FadeOut(pairs), FadeOut(note))

        # ---------- 3. T568B pin a pin ----------
        h = self.section_header("2 · Norma T568B, pin 1 → 8 (vista frontal del RJ45)")
        rows = VGroup()
        for spec in T568B:
            n, lbl, _, _ = spec
            sw = pin_swatch(spec, width=1.1, height=0.32)
            num = Text(str(n), font_size=20, weight=BOLD, color=WHITE)
            num.move_to(sw.get_left() + RIGHT * 0.14)
            txt = Text(f"{n}  {lbl}", font_size=20)
            g = VGroup(sw, txt).arrange(RIGHT, buff=0.25)
            rows.add(g)
        rows.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        rows.move_to(ORIGIN).shift(UP * 0.15)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows],
                              lag_ratio=0.3, run_time=6))
        for r in rows:
            self.play(Indicate(r, color=YELLOW), run_time=0.45)
        summary = Text("T568B: 1 B/N · 2 N · 3 B/V · 4 Az · 5 B/Az · 6 V · 7 B/M · 8 M",
                       font_size=22, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(Write(summary))
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in [h, rows, summary]])

        # ---------- 4. T568A vs T568B ----------
        h = self.section_header("3 · T568A vs T568B")
        tb = Text("T568B", font_size=28, weight=BOLD).to_edge(UP, buff=0.8).shift(LEFT * 3)
        ta = Text("T568A", font_size=28, weight=BOLD).to_edge(UP, buff=0.8).shift(RIGHT * 3)
        rowsB, rowsA = VGroup(), VGroup()
        for specB, specA in zip(T568B, T568A):
            swB = pin_swatch(specB, width=0.5, height=0.3)
            lbB = Text(specB[1], font_size=16).next_to(swB, RIGHT, buff=0.15)
            swA = pin_swatch(specA, width=0.5, height=0.3)
            lbA = Text(specA[1], font_size=16).next_to(swA, RIGHT, buff=0.15)
            rowsB.add(VGroup(swB, lbB))
            rowsA.add(VGroup(swA, lbA))
        rowsB.arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(tb, DOWN, buff=0.3)
        rowsA.arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(ta, DOWN, buff=0.3)
        self.play(FadeIn(tb), FadeIn(ta),
                  LaggedStart(*[FadeIn(r, shift=LEFT) for r in rowsB], lag_ratio=0.08),
                  LaggedStart(*[FadeIn(r, shift=RIGHT) for r in rowsA], lag_ratio=0.08))
        # highlight the swapped pairs (pins 1,2,3,6)
        for idx in (0, 1, 2, 5):
            self.play(Indicate(rowsB[idx], color=YELLOW), run_time=0.5)
            self.play(Indicate(rowsA[idx], color=YELLOW), run_time=0.5)
        diff = Text("Única diferencia: se intercambian los pares naranja y verde",
                    font_size=24, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(Write(diff))
        self.wait(2)
        self.play(*[FadeOut(m) for m in [h, tb, ta, rowsB, rowsA, diff]])

        # ---------- 5. Directo vs cruzado ----------
        h = self.section_header("4 · Cable directo vs. cruzado")
        def mini_chain(label, left_std, right_std, color):
            t = Text(label, font_size=24, weight=BOLD)
            l = Text(left_std, font_size=20)
            r = Text(right_std, font_size=20)
            ln = Line(LEFT, RIGHT, stroke_width=6, color=color)
            g = VGroup(l, ln, r).arrange(RIGHT, buff=0.4)
            t.next_to(g, UP, buff=0.15)
            return VGroup(g, t)
        d1 = mini_chain("Directo (el más usado)", "T568B", "T568B", GREEN)
        d2 = mini_chain("Cruzado (legado, 100 Mbps)", "T568A", "T568B", ORANGE)
        both = VGroup(d1, d2).arrange(DOWN, buff=0.9).move_to(ORIGIN)
        self.play(FadeIn(both[0], shift=RIGHT))
        self.play(FadeIn(both[1], shift=RIGHT))
        use = Text("Hoy en día casi todos los equipos detectan el tipo automáticamente",
                   font_size=22, color=GREY_A).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(use))
        self.wait(2)
        self.play(*[FadeOut(m) for m in [h, both, use]])

        # ---------- 6. Pasos de conectorización ----------
        h = self.section_header("5 · Pasos de conectorización")
        steps = [
            "1. Pelar la vaina exterior (~2 cm) sin dañar los pares",
            "2. Desenrollar cada par y enderezar los conductores",
            "3. Ordenar los 8 cables según T568B",
            "4. Recortar parejo, dejando ~13 mm expuestos",
            "5. Insertar hasta el fondo del conector (pins hacia abajo)",
            "6. Crimpear con la pinza y verificar continuidad",
        ]
        lines = VGroup()
        for s in steps:
            lines.add(Text(s, font_size=26))
        lines.arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.3) for l in lines],
                              lag_ratio=0.35, run_time=8))
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in [h, lines]])

        # ---------- 7. Cierre ----------
        rule = Text("Regla T568B", weight=BOLD, color=YELLOW).scale(0.8)
        mnemonic = Text("O·V·Az·M  →  naranja, verde, azul, marrón\n"
                        "los blancos siempre antes que su color sólido",
                        font_size=28).next_to(rule, DOWN, buff=0.5)
        grp = VGroup(rule, mnemonic).move_to(ORIGIN)
        self.play(Write(rule))
        self.play(FadeIn(mnemonic, shift=UP * 0.2))
        self.wait(1.5)
        end = Text("¡Ahora sabés conectorizar con T568B!", color=GREEN,
                   weight=BOLD).scale(0.7).to_edge(DOWN, buff=0.6)
        self.play(Write(end))
        self.wait(2)
        self.play(FadeOut(grp), FadeOut(end))
