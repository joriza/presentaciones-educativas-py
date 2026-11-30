# Video educativo animado: Dispositivos de conexionado (hub, switch, router)
# Render: manim -r 854,480 --fps 30 dispositivos_conexionado.py DispositivosConexionado
from manim import (
    BLUE_D,
    BOLD,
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
    MAROON_B,
    ORANGE,
    ORIGIN,
    RED,
    RED_D,
    RIGHT,
    UL,
    UP,
    UR,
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
BLUE_NODE = BLUE_D
GREEN_NODE = GREEN_D
RED_NODE = RED_D


def device_box(label, sublabel, color, width=1.6, height=0.9):
    box = RoundedRectangle(corner_radius=0.12, width=width, height=height,
                           fill_color=color, fill_opacity=0.35,
                           stroke_color=color, stroke_width=2.5)
    t = Text(label, font_size=26, weight=BOLD, color=color)
    t.move_to(box.get_center() + UP * 0.12 if sublabel else box.get_center())
    g = VGroup(box, t)
    if sublabel:
        s = Text(sublabel, font_size=18, color=GREY_A).scale(0.9)
        s.next_to(t, DOWN, buff=0.05)
        g.add(s)
    return g


def computer(label, color=GREY_B):
    box = RoundedRectangle(corner_radius=0.08, width=0.9, height=0.65,
                           fill_color=color, fill_opacity=0.3,
                           stroke_color=color, stroke_width=2)
    t = Text(label, font_size=20).move_to(box)
    return VGroup(box, t)


class DispositivosConexionado(Scene):
    def mark_time(self, tag):
        print(f"MARK {tag} {self.renderer.time:.3f}", file=__import__('sys').stderr)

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
        self.wait(1.2)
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
        self.title_card("Dispositivos de conexionado",
                        "Hub · Switch · Router")

        # small star topology teaser
        center = device_box("?", None, GREY_B, width=1.0, height=0.7)
        pcs = VGroup(*[computer(f"PC{i}") for i in range(1, 5)])
        positions = [UL, UR, DL, DR]
        lines = VGroup()
        for pc, pos in zip(pcs, positions, strict=True):
            pc.move_to(pos * 2.2)
            lines.add(Line(center.get_center(), pc.get_center(),
                           stroke_width=3, color=GREY_D))
        self.play(FadeIn(center, scale=0.8))
        self.play(Create(lines), LaggedStart(*[FadeIn(p, scale=0.8) for p in pcs]))
        q = Text("¿Qué dispositivo debería ir en el centro?",
                 color=ACCENT).scale(0.55).to_edge(DOWN, buff=0.5)
        self.play(Write(q))
        self.wait(13.3)
        self.play(FadeOut(VGroup(center, pcs, lines, q)))

        # ---------- 2. El problema del cable compartido ----------
        self.mark_time("S2")
        h = self.section_header("1 · El problema de la red compartida")
        pcs2 = VGroup(*[computer(f"PC{i}") for i in range(1, 4)])
        pcs2.arrange(RIGHT, buff=2.2).move_to(UP * 0.6)
        lines2 = VGroup()
        for pc in pcs2:
            lines2.add(Line(pcs2[1].get_center(), pc.get_center(),
                            stroke_width=4, color=GREY_D))
        # bus line behind
        bus = Line(pcs2[0].get_center(), pcs2[2].get_center(),
                   stroke_width=6, color=GREY_D)
        lbl = Text("Un solo medio compartido = dominio de colisiones",
                   font_size=24, color=GREY_A).next_to(pcs2, DOWN, buff=0.6)
        self.play(FadeIn(pcs2[1]))
        self.play(Create(lines2), FadeIn(pcs2[0]), FadeIn(pcs2[2]), FadeIn(bus))
        self.play(FadeIn(lbl))
        coll = Text("Si dos hablan a la vez → colisión",
                    font_size=26, color=RED).scale(0.95)
        coll.next_to(lbl, UP, buff=0.35)
        self.play(Write(coll))
        self.wait(19.6)
        self.play(FadeOut(h), FadeOut(VGroup(pcs2, lines2, bus, lbl, coll)))

        # ---------- 3. Hub ----------
        self.mark_time("S3")
        h = self.section_header("2 · Hub (concentrador)")
        hub = device_box("HUB", "Capa 1 · física", RED_NODE)
        hub.move_to(ORIGIN)
        pcs3 = VGroup(*[computer(f"PC{i}") for i in range(1, 5)])
        for pc, pos in zip(pcs3, [UL, UR, DL, DR], strict=True):
            pc.move_to(pos * 2.4)
        lines3 = VGroup(*[Line(hub.get_center(), pc.get_center(),
                               stroke_width=3, color=GREY_D) for pc in pcs3])
        self.play(FadeIn(hub, scale=0.8))
        self.play(Create(lines3), LaggedStart(*[FadeIn(p, scale=0.8) for p in pcs3]))
        # broadcast animation: dot from PC1 to hub, then to all
        dot = Dot(color=ACCENT, radius=0.12).move_to(pcs3[0].get_center())
        self.play(FadeIn(dot))
        self.play(dot.animate.move_to(hub.get_center()), run_time=0.7)
        copies = VGroup()
        for _pc in pcs3:
            d = Dot(color=ACCENT, radius=0.10).move_to(hub.get_center())
            copies.add(d)
        anims = [c.animate.move_to(p.get_center())
                 for c, p in zip(copies, pcs3, strict=True)]
        self.play(LaggedStart(*[a.build() for a in anims], lag_ratio=0.1),
                  run_time=1.0)
        bcast = Text("Copia la señal a TODOS los puertos (difusión)",
                     font_size=24, color=ACCENT).to_edge(DOWN, buff=0.9)
        self.play(FadeIn(bcast))
        rule = self.synth_rule("Repetidor multi-puerto · half-duplex · hoy obsoleto")
        self.wait(19.7)
        self.play(FadeOut(h),
                  FadeOut(VGroup(hub, pcs3, lines3, bcast, rule, dot, copies)))

        # ---------- 4. Switch ----------
        self.mark_time("S4")
        h = self.section_header("3 · Switch (conmutador)")
        sw = device_box("SWITCH", "Capa 2 · enlace", GREEN_NODE)
        sw.move_to(ORIGIN)
        pcs4 = VGroup(*[computer(f"PC{i}") for i in range(1, 5)])
        for pc, pos in zip(pcs4, [UL, UR, DL, DR], strict=True):
            pc.move_to(pos * 2.4)
        lines4 = VGroup(*[Line(sw.get_center(), pc.get_center(),
                               stroke_width=3, color=GREY_D) for pc in pcs4])
        self.play(FadeIn(sw, scale=0.8))
        self.play(Create(lines4), LaggedStart(*[FadeIn(p, scale=0.8) for p in pcs4]))
        mac = Text("Aprende direcciones MAC → tabla MAC", font_size=24)
        mac.next_to(sw, UP, buff=0.5)
        self.play(Write(mac))
        self.wait(1)
        # selective forwarding PC1 -> PC4
        dot = Dot(color=GREEN, radius=0.12).move_to(pcs4[0].get_center())
        self.play(FadeIn(dot))
        self.play(dot.animate.move_to(sw.get_center()), run_time=0.7)
        self.play(dot.animate.move_to(pcs4[3].get_center()), run_time=0.7)
        sel = Text("Envía el cuadro SOLO al puerto destino",
                   font_size=24, color=GREEN).to_edge(DOWN, buff=0.9)
        self.play(FadeIn(sel))
        rule = self.synth_rule(
            "Full-duplex · cada puerto = dominio de colisiones propio")
        self.wait(19.0)
        self.play(FadeOut(h),
                  FadeOut(VGroup(sw, pcs4, lines4, mac, sel, rule, dot)))

        # ---------- 5. Router ----------
        self.mark_time("S5")
        h = self.section_header("4 · Router (encaminador)")
        lan = device_box("RED LOCAL", "192.168.1.0/24", BLUE_NODE,
                         width=2.4, height=0.8)
        lan.move_to(LEFT * 2.6 + UP * 0.2)
        wan = device_box("INTERNET", "otras redes", MAROON_B,
                         width=2.4, height=0.8)
        wan.move_to(RIGHT * 2.6 + UP * 0.2)
        rt = device_box("ROUTER", "Capa 3 · red", ORANGE, width=1.8,
                        height=0.8).move_to(ORIGIN + UP * 0.2)
        link1 = Line(lan.get_right(), rt.get_left(), stroke_width=4, color=GREY_D)
        link2 = Line(rt.get_right(), wan.get_left(), stroke_width=4, color=GREY_D)
        self.play(FadeIn(lan), FadeIn(rt, scale=0.8), FadeIn(wan))
        self.play(Create(link1), Create(link2))
        rout = Text("Lee direcciones IP → tabla de ruteo → elige la mejor ruta",
                    font_size=24).next_to(rt, DOWN, buff=0.6)
        self.play(Write(rout))
        pkt = Dot(color=ORANGE, radius=0.12).move_to(lan.get_right())
        self.play(FadeIn(pkt))
        self.play(pkt.animate.move_to(rt.get_center()), run_time=0.6)
        self.play(pkt.animate.move_to(wan.get_left()), run_time=0.6)
        self.wait(1)
        rule = self.synth_rule("Interconecta redes DISTINTAS · decide por IP")
        self.wait(19.3)
        self.play(FadeOut(h),
                  FadeOut(VGroup(lan, rt, wan, link1, link2, rout, rule, pkt)))

        # ---------- 6. Comparación ----------
        self.mark_time("S6")
        h = self.section_header("5 · Comparación lado a lado")
        headers = ["", "HUB", "SWITCH", "ROUTER"]
        rows_data = [
            ("Capa OSI", "1 · física", "2 · enlace", "3 · red"),
            ("Reenvía por", "a todos", "MAC destino", "IP destino"),
            ("Inteligencia", "nula", "tabla MAC", "tabla de ruteo"),
            ("Colisiones", "un dominio", "uno por puerto", "segrega redes"),
        ]
        col_x = [-2.9, -1.0, 1.0, 3.1]
        hdr_grp = VGroup()
        for txt, x in zip(headers, col_x, strict=True):
            t = Text(txt, font_size=24, weight=BOLD, color=ACCENT).move_to(
                RIGHT * x + UP * 1.4)
            hdr_grp.add(t)
        row_grps = VGroup()
        for i, row in enumerate(rows_data):
            g = VGroup()
            for txt, x in zip(row, col_x, strict=True):
                t = Text(txt, font_size=20,
                         color=GREY_A if x == col_x[0] else WHITE).move_to(
                    RIGHT * x + UP * (0.8 - i * 0.62))
                g.add(t)
            row_grps.add(g)
        self.play(FadeIn(hdr_grp, shift=DOWN * 0.2))
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in row_grps],
                              lag_ratio=0.25))
        self.wait(20.9)
        self.play(FadeOut(h), FadeOut(hdr_grp), FadeOut(row_grps))

        # ---------- 7. Síntesis ----------
        self.mark_time("S7")
        self.title_card("En una frase",
                        None)
        lines = VGroup(
            Text("El hub DIFUNDE", font_size=30, color=RED),
            Text("el switch APRENDE", font_size=30, color=GREEN),
            Text("el router DECIDE", font_size=30, color=ORANGE),
        ).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.4))
        self.wait(6.8)
        self.play(FadeOut(lines))
        self.wait(0.5)
