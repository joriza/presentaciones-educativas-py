# Video educativo animado: Topologías de red (bus, anillo, estrella, malla)
# Estilo: mixto, predominio esquema (diagramas de topología + comparativa + quiz)
# Render: manim -r 854,480 --fps 30 topologias_red.py TopologiasRed
from manim import (
    BLUE_D,
    BOLD,
    DEGREES,
    DL,
    DOWN,
    DR,
    GREEN,
    GREEN_D,
    GREY_A,
    GREY_B,
    GREY_D,
    ITALIC,
    LEFT,
    ORANGE,
    ORIGIN,
    RED,
    RIGHT,
    UL,
    UP,
    UR,
    WHITE,
    YELLOW,
    Circle,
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


def node(label, color=GREY_B, width=1.0, height=0.6):
    box = RoundedRectangle(corner_radius=0.1, width=width, height=height,
                           fill_color=color, fill_opacity=0.3,
                           stroke_color=color, stroke_width=2)
    t = Text(label, font_size=20).move_to(box)
    return VGroup(box, t)


class TopologiasRed(Scene):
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
        return grp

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
        # ---------- 1. Apertura silenciosa (sin audio) ----------
        self.mark_time("S1")
        aviso = Text("AVISO", font_size=32, weight=BOLD, color=ORANGE)
        aviso.move_to(UP * 1.2)
        card1 = Text(
            "Este video es una síntesis del tema.",
            font_size=30, weight=BOLD).move_to(ORIGIN)
        card2 = Text(
            "No reemplaza el material didáctico\nni las clases guiadas por el docente.",
            font_size=26, color=GREY_A, line_spacing=1.3)
        card2.next_to(card1, DOWN, buff=0.6)
        grp = VGroup(aviso, card1, card2)
        self.play(FadeIn(aviso, scale=0.8))
        self.play(Write(card1))
        self.play(FadeIn(card2, shift=UP * 0.2))
        self.wait(5.5)
        self.play(FadeOut(grp))

        # ---------- 2. Intro ----------
        self.mark_time("S2")
        card = self.title_card("Topologías de red", "Bus · Anillo · Estrella · Malla")
        self.wait(1.0)
        self.play(FadeOut(card))
        h = self.section_header("Física vs. lógica")
        fis = Text("Topología FÍSICA: cómo están cableados los equipos",
                   font_size=24, color=WHITE)
        log = Text("Topología LÓGICA: cómo viajan los datos",
                   font_size=24, color=WHITE)
        fis.move_to(UP * 0.5)
        log.next_to(fis, DOWN, buff=0.6)
        self.play(Write(fis))
        self.play(Write(log))
        self.wait(13.5)
        self.play(FadeOut(VGroup(h, fis, log)))

        # ---------- 3. Bus ----------
        self.mark_time("S3")
        h = self.section_header("1 · Topología en bus")
        trunk = Line(LEFT * 3.6, RIGHT * 3.6, stroke_width=8, color=GREY_B)
        trunk.move_to(UP * 0.4)
        self.play(Create(trunk))
        nodes = VGroup()
        lines = VGroup()
        for i, x in enumerate([-2.2, 0.0, 2.2]):
            n = node(f"PC{i + 1}").move_to(UP * 0.4 + DOWN * 1.3 + RIGHT * x)
            nodes.add(n)
            lines.add(Line(UP * 0.4 + RIGHT * x, n.get_top(),
                           stroke_width=3, color=GREY_D))
        self.play(Create(lines), LaggedStart(*[FadeIn(n, scale=0.8) for n in nodes],
                                             lag_ratio=0.2))
        term_l = Text("terminador", font_size=18, color=ORANGE).next_to(
            trunk.get_left(), UP, buff=0.1)
        term_r = Text("terminador", font_size=18, color=ORANGE).next_to(
            trunk.get_right(), UP, buff=0.1)
        self.play(FadeIn(term_l), FadeIn(term_r))
        note = Text("Un solo medio compartido: un corte en el troncal cae toda la red",
                    font_size=22, color=RED).next_to(nodes, DOWN, buff=0.5)
        self.play(Write(note))
        rule = self.synth_rule("Simple y económica · un solo dominio de colisiones")
        self.wait(12.0)
        self.play(FadeOut(h), FadeOut(VGroup(trunk, nodes, lines, term_l, term_r,
                                             note, rule)))

        # ---------- 4. Anillo ----------
        self.mark_time("S4")
        h = self.section_header("2 · Topología en anillo")
        ring = Circle(radius=1.7, color=GREY_B, stroke_width=6)
        ring.move_to(UP * 0.3)
        nodes = VGroup()
        for i in range(5):
            n = node(f"PC{i + 1}", width=0.85, height=0.5)
            n.move_to(ring.point_at_angle(i * 72 * DEGREES))
            nodes.add(n)
        self.play(Create(ring))
        self.play(LaggedStart(*[FadeIn(n, scale=0.8) for n in nodes], lag_ratio=0.15))
        token = Dot(color=ACCENT, radius=0.13).move_to(nodes[0].get_center())
        tlabel = Text("token", font_size=20, color=ACCENT).next_to(token, UP, buff=0.15)
        self.play(FadeIn(token), FadeIn(tlabel))
        self.play(token.animate.move_to(nodes[1].get_center()), run_time=0.8)
        self.play(token.animate.move_to(nodes[2].get_center()), run_time=0.8)
        self.play(token.animate.move_to(nodes[3].get_center()), run_time=0.8)
        note = Text("Un corte puede dejar sin servicio a toda la red",
                    font_size=22, color=RED).to_edge(DOWN, buff=1.2)
        self.play(Write(note))
        rule = self.synth_rule("Acceso ordenado por token · un solo sentido")
        self.wait(10.5)
        self.play(FadeOut(h), FadeOut(VGroup(ring, nodes, token, tlabel, note, rule)))

        # ---------- 5. Estrella ----------
        self.mark_time("S5")
        h = self.section_header("3 · Topología en estrella")
        sw = node("SWITCH", GREEN_D, width=1.4, height=0.7).move_to(ORIGIN)
        pcs = VGroup(*[node(f"PC{i}", width=0.9, height=0.55) for i in range(1, 5)])
        for pc, pos in zip(pcs, [UL, UR, DL, DR], strict=True):
            pc.move_to(pos * 2.0)
        lines = VGroup(*[Line(sw.get_center(), pc.get_center(),
                              stroke_width=3, color=GREY_D) for pc in pcs])
        self.play(FadeIn(sw, scale=0.8))
        self.play(Create(lines), LaggedStart(*[FadeIn(p, scale=0.8) for p in pcs]))
        dot = Dot(color=GREEN, radius=0.12).move_to(pcs[0].get_center())
        self.play(FadeIn(dot))
        self.play(dot.animate.move_to(sw.get_center()), run_time=0.6)
        self.play(dot.animate.move_to(pcs[2].get_center()), run_time=0.6)
        note = Text("Un corte de cable solo aísla a ese equipo",
                    font_size=22, color=GREEN).to_edge(DOWN, buff=1.2)
        self.play(FadeIn(note))
        rule = self.synth_rule("La más usada hoy · punto débil: el switch central")
        self.wait(14.5)
        self.play(FadeOut(h), FadeOut(VGroup(sw, pcs, lines, dot, note, rule)))

        # ---------- 6. Malla ----------
        self.mark_time("S6")
        h = self.section_header("4 · Topología en malla")
        pts = [UL * 2.1, UR * 2.1, LEFT * 2.4, ORIGIN, RIGHT * 2.4, DL * 2.1,
               DR * 2.1]
        nodes = VGroup()
        for i, p in enumerate(pts[:5]):
            nodes.add(node(f"N{i + 1}", width=0.8, height=0.5).move_to(p))
        links = VGroup()
        pairs = [(0, 1), (0, 2), (1, 4), (2, 3), (3, 4), (0, 3), (1, 3), (2, 4),
                 (0, 4), (1, 2)]
        for a, b in pairs:
            links.add(Line(nodes[a].get_center(), nodes[b].get_center(),
                           stroke_width=2, color=GREY_D))
        self.play(LaggedStart(*[FadeIn(n, scale=0.8) for n in nodes], lag_ratio=0.1))
        self.play(Create(links), run_time=1.5)
        note = Text("Más de un camino hacia cada destino: tolerancia a fallos",
                    font_size=22, color=GREEN).to_edge(DOWN, buff=1.2)
        self.play(FadeIn(note))
        rule = self.synth_rule("Total: todos con todos · Parcial: solo lo crítico")
        self.wait(13.0)
        self.play(FadeOut(h), FadeOut(VGroup(nodes, links, note, rule)))

        # ---------- 7. Comparativa ----------
        self.mark_time("S7")
        h = self.section_header("5 · Comparativa")
        headers = ["", "BUS", "ANILLO", "ESTRELLA", "MALLA"]
        rows_data = [
            ("Costo", "bajo", "medio", "medio", "alto"),
            ("Tolerancia a fallos", "baja", "baja", "media", "alta"),
            ("Uso hoy", "raro", "raro", "LANs", "troncales"),
        ]
        col_x = [-3.3, -1.7, -0.1, 1.6, 3.3]
        hdr = VGroup(*[Text(t, font_size=22, weight=BOLD, color=ACCENT).move_to(
            RIGHT * x + UP * 1.4) for t, x in zip(headers, col_x, strict=True)])
        rows = VGroup()
        for i, row in enumerate(rows_data):
            rows.add(VGroup(*[Text(t, font_size=19,
                                   color=GREY_A if j == 0 else WHITE).move_to(
                RIGHT * x + UP * (0.8 - i * 0.65))
                for j, (t, x) in enumerate(zip(row, col_x, strict=True))]))
        self.play(FadeIn(hdr, shift=DOWN * 0.2))
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in rows],
                              lag_ratio=0.25))
        self.wait(15.5)
        self.play(FadeOut(h), FadeOut(hdr), FadeOut(rows))

        # ---------- 8. Quiz ----------
        self.mark_time("S8")
        h = self.section_header("Quiz")
        q = Text("¿Qué topología hay en tu casa?", font_size=30,
                 weight=BOLD, color=ACCENT).move_to(UP * 1.3)
        self.play(Write(q))
        opts = VGroup()
        opt_texts = [
            "A · Bus: un solo cable para todos",
            "B · Anillo: datos en círculo con token",
            "C · Estrella: todo pasa por el switch",
            "D · Malla: caminos de sobra",
        ]
        for t in opt_texts:
            opts.add(Text(t, font_size=24, color=WHITE))
        opts.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(DOWN * 0.4)
        self.play(LaggedStart(*[FadeIn(o, shift=LEFT * 0.3) for o in opts],
                              lag_ratio=0.3))
        hint = Text("Pensalo antes de que termine la pausa…",
                    font_size=22, color=GREY_A).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(hint))
        self.wait(6.0)
        reveal = Text("Respuesta: C — la estrella es la típica red doméstica",
                      font_size=24, color=GREEN)
        reveal.move_to(UP * 0.4 + DOWN * 2.9)
        reveal.next_to(opts, DOWN, buff=0.5)
        self.play(Write(reveal))
        self.wait(5.0)
        self.play(FadeOut(VGroup(h, q, opts, hint, reveal)))

        # ---------- 9. Cierre ----------
        self.mark_time("S9")
        lines = VGroup(
            Text("Bus: un camino compartido", font_size=28, color=ORANGE),
            Text("Anillo: un círculo ordenado", font_size=28, color=WHITE),
            Text("Estrella: un centro que coordina", font_size=28, color=GREEN),
            Text("Malla: caminos de sobra", font_size=28, color=BLUE_D),
        ).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.35))
        # Ventana ampliada para la narración S9 (15.0 s) — regla: no recortar texto
        self.wait(11.0)
        self.play(FadeOut(lines))
        self.wait(0.5)
