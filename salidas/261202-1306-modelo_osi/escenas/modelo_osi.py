# Video educativo animado: Modelo OSI (7 capas)
# Estilo: mixto, predominio esquema (pila de capas + encapsulación + comparativa + quiz)
# Render: manim -r 854,480 --fps 30 --media_dir salidas/261202-1306-modelo_osi/.manim_media \
#         salidas/261202-1306-modelo_osi/escenas/modelo_osi.py ModeloOsi
from manim import (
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
    PURPLE,
    RED,
    RIGHT,
    TEAL,
    UP,
    WHITE,
    YELLOW,
    Arrow,
    Create,
    FadeIn,
    FadeOut,
    LaggedStart,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    Write,
)

ACCENT = YELLOW

# Colores por capa (7 arriba → 1 abajo)
LAYER_COLORS = [PURPLE, PURPLE, TEAL, GREEN_D, GREEN, ORANGE, RED]
LAYER_NAMES = [
    "7 · Aplicación",
    "6 · Presentación",
    "5 · Sesión",
    "4 · Transporte",
    "3 · Red",
    "2 · Enlace de datos",
    "1 · Física",
]
PDU_NAMES = ["Datos", "Datos", "Datos", "Segmento", "Paquete", "Trama", "Bits"]


def layer_box(i, width=3.6, height=0.52, label_size=22):
    """Caja de capa i (0=capa 7 ... 6=capa 1)."""
    color = LAYER_COLORS[i]
    box = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                           fill_color=color, fill_opacity=0.35,
                           stroke_color=color, stroke_width=2)
    t = Text(LAYER_NAMES[i], font_size=label_size).move_to(box)
    return VGroup(box, t)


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

    def layer_stack(self, x=ORIGIN, top_y=2.2, width=3.6, height=0.52):
        """Pila de 7 capas, 7 arriba → 1 abajo. Devuelve VGroup de cajas."""
        stack = VGroup()
        for i in range(7):
            stack.add(layer_box(i, width=width, height=height))
        stack.arrange(DOWN, buff=0.13).move_to(x + UP * top_y - UP * (3 * (height + 0.13)))
        return stack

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
        card = self.title_card("El modelo OSI", "Las 7 capas de una red · ISO/OSI")
        self.wait(1.0)
        self.play(FadeOut(card))
        h = self.section_header("¿Para qué sirve?")
        intro1 = Text("OSI = Open Systems Interconnection (ISO)",
                      font_size=24).move_to(UP * 1.0)
        intro2 = Text("Un marco común de 7 capas para entender cómo viajan los datos",
                      font_size=24).next_to(intro1, DOWN, buff=0.6)
        intro3 = Text("Cada capa tiene una tarea concreta y habla con la vecina",
                      font_size=24).next_to(intro2, DOWN, buff=0.6)
        self.play(Write(intro1))
        self.play(Write(intro2))
        self.play(Write(intro3))
        self.wait(12.5)
        self.play(FadeOut(VGroup(h, intro1, intro2, intro3)))

        # ---------- 3. La pila de 7 capas (7 → 1) ----------
        self.mark_time("S3")
        h = self.section_header("Las 7 capas (de arriba hacia abajo)")
        stack = self.layer_stack(ORIGIN, top_y=2.9)
        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.4) for b in stack],
                              lag_ratio=0.15))
        note = Text("Abajo: lo físico (cables y señales) · Arriba: lo que ve el usuario",
                    font_size=22, color=GREY_A).to_edge(DOWN, buff=0.4)
        self.play(Write(note))
        self.wait(25.0)
        self.play(FadeOut(VGroup(h, stack, note)))

        # ---------- 4. Encapsulación: PDU por capa ----------
        self.mark_time("S4")
        h = self.section_header("Encapsulación: el dato baja la pila")
        stack = self.layer_stack(LEFT * 2.3, top_y=2.9, width=3.0, height=0.46)
        pdus = VGroup()
        for i, pdu in enumerate(PDU_NAMES):
            t = Text(pdu, font_size=20, color=ACCENT)
            t.move_to(RIGHT * 2.2 + UP * (2.55 - i * 0.615))
            pdus.add(t)
        self.play(FadeIn(stack))
        arrows = VGroup()
        for i in range(7):
            a = Arrow(stack[i].get_right(), pdus[i].get_left(),
                      buff=0.1, stroke_width=3, color=GREY_B, max_tip_length_to_length_ratio=0.25)
            arrows.add(a)
        self.play(LaggedStart(*[Create(arrows[i], run_time=0.3) for i in range(7)],
                              lag_ratio=0.25))
        self.play(LaggedStart(*[FadeIn(p, scale=0.8) for p in pdus], lag_ratio=0.25))
        note = Text("Cada capa agrega SU encabezado: el PDU cambia de nombre",
                    font_size=22, color=WHITE).to_edge(DOWN, buff=0.4)
        self.play(Write(note))
        self.wait(20.5)
        self.play(FadeOut(VGroup(h, stack, arrows, pdus, note)))

        # ---------- 5. Detalle: capa 1 y capa 2 ----------
        self.mark_time("S5")
        h = self.section_header("Detalle · Capas 1 y 2 (Física y Enlace)")
        b1 = layer_box(6, width=4.4, height=0.6).move_to(UP * 1.2)
        d1 = Text("Bits: señales eléctricas, luz o radio sobre el medio",
                  font_size=22).next_to(b1, DOWN, buff=0.35)
        e1 = Text("Cables, fibra, conectores, hub",
                  font_size=22, color=GREY_A).next_to(d1, DOWN, buff=0.3)
        b2 = layer_box(5, width=4.4, height=0.6).move_to(DOWN * 1.2)
        d2 = Text("Tramas: direccionamiento MAC, detección de errores",
                  font_size=22).next_to(b2, DOWN, buff=0.35)
        e2 = Text("Switches, tarjetas de red",
                  font_size=22, color=GREY_A).next_to(d2, DOWN, buff=0.3)
        g1 = VGroup(b1, d1, e1)
        g2 = VGroup(b2, d2, e2)
        self.play(FadeIn(g1, shift=RIGHT * 0.3))
        self.play(FadeIn(g2, shift=RIGHT * 0.3))
        rule = self.synth_rule("Capa 1 mueve bits · Capa 2 entrega tramas en el mismo segmento")
        self.wait(19.0)
        self.play(FadeOut(VGroup(h, g1, g2, rule)))

        # ---------- 6. Detalle: capa 3 y capa 4 ----------
        self.mark_time("S6")
        h = self.section_header("Detalle · Capas 3 y 4 (Red y Transporte)")
        b3 = layer_box(4, width=4.4, height=0.6).move_to(UP * 1.2)
        d3 = Text("Paquetes: direcciones IP y ruteo entre redes",
                  font_size=22).next_to(b3, DOWN, buff=0.35)
        e3 = Text("Routers · elige el mejor camino",
                  font_size=22, color=GREY_A).next_to(d3, DOWN, buff=0.3)
        b4 = layer_box(3, width=4.4, height=0.6).move_to(DOWN * 1.2)
        d4 = Text("Segmentos: TCP (confiable) o UDP (rápido), con puertos",
                  font_size=22).next_to(b4, DOWN, buff=0.35)
        e4 = Text("Puerto 80 HTTP · puerto 53 DNS",
                  font_size=22, color=GREY_A).next_to(d4, DOWN, buff=0.3)
        g3 = VGroup(b3, d3, e3)
        g4 = VGroup(b4, d4, e4)
        self.play(FadeIn(g3, shift=RIGHT * 0.3))
        self.play(FadeIn(g4, shift=RIGHT * 0.3))
        rule = self.synth_rule("Capa 3 cruza redes (IP) · Capa 4 confía o velocidad (TCP/UDP)")
        self.wait(20.5)
        self.play(FadeOut(VGroup(h, g3, g4, rule)))

        # ---------- 7. Detalle: capas 5, 6 y 7 ----------
        self.mark_time("S7")
        h = self.section_header("Detalle · Capas 5, 6 y 7 (hacia la app)")
        rows = []
        data = [
            (2, "Sesión: abre, mantiene y cierra la conversación"),
            (1, "Presentación: formato, compresión y cifrado"),
            (0, "Aplicación: HTTP, DNS, SMTP… lo que usa el programa"),
        ]
        for i, (idx, txt) in enumerate(data):
            b = layer_box(idx, width=4.0, height=0.55).move_to(UP * (1.4 - i * 1.35))
            d = Text(txt, font_size=21).next_to(b, DOWN, buff=0.3)
            rows.append(VGroup(b, d))
        self.play(FadeIn(rows[0], shift=RIGHT * 0.3))
        self.play(FadeIn(rows[1], shift=RIGHT * 0.3))
        self.play(FadeIn(rows[2], shift=RIGHT * 0.3))
        rule = self.synth_rule("Las 3 superiores viven en el software del extremo")
        self.wait(21.5)
        self.play(FadeOut(VGroup(h, VGroup(*rows, rule))))

        # ---------- 8. OSI vs TCP/IP ----------
        self.mark_time("S8")
        h = self.section_header("OSI (7 capas) vs TCP/IP (4 capas)")
        osi = self.layer_stack(LEFT * 2.6, top_y=2.35, width=2.8, height=0.48)
        osi_label = Text("OSI", font_size=24, weight=BOLD, color=ACCENT).move_to(
            LEFT * 2.6 + UP * 2.95)
        tcp = VGroup()
        tcp_rows = [
            ("Aplicación", 0, PURPLE),
            ("Transporte", 3, GREEN_D),
            ("Internet", 4, GREEN),
            ("Acceso a red", 6, RED),
        ]
        for j, (name, _, color) in enumerate(tcp_rows):
            box = RoundedRectangle(corner_radius=0.08, width=2.8, height=1.0,
                                   fill_color=color, fill_opacity=0.35,
                                   stroke_color=color, stroke_width=2)
            t = Text(name, font_size=22).move_to(box)
            g = VGroup(box, t).move_to(RIGHT * 2.4 + UP * (1.65 - j * 1.25))
            tcp.add(g)
        tcp_label = Text("TCP/IP", font_size=24, weight=BOLD, color=ACCENT).move_to(
            RIGHT * 2.4 + UP * 2.95)
        self.play(FadeIn(osi_label), FadeIn(osi))
        self.play(FadeIn(tcp_label), LaggedStart(*[FadeIn(g, shift=LEFT * 0.3) for g in tcp],
                                                 lag_ratio=0.2))
        note = Text("TCP/IP es el que se usa en la práctica; OSI es el mapa de referencia",
                    font_size=22, color=GREY_A).to_edge(DOWN, buff=0.4)
        self.play(Write(note))
        self.wait(20.0)
        self.play(FadeOut(VGroup(h, osi_label, osi, tcp_label, tcp, note)))

        # ---------- 9. Quiz (3 preguntas) ----------
        self.mark_time("S9")
        h = self.section_header("Quiz · 3 preguntas")

        def quiz_question(num, q, opts, ans):
            qt = Text(f"{num}. {q}", font_size=26, weight=BOLD,
                      color=ACCENT).move_to(UP * 1.5)
            og = VGroup(*[Text(o, font_size=22, color=WHITE) for o in opts])
            og.arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(qt, DOWN, buff=0.5)
            self.play(Write(qt))
            self.play(LaggedStart(*[FadeIn(o, shift=LEFT * 0.3) for o in og],
                                  lag_ratio=0.25))
            self.wait(4.0)
            rt = Text(f"Respuesta: {ans}", font_size=24, color=GREEN)
            rt.next_to(og, DOWN, buff=0.45)
            self.play(Write(rt))
            self.wait(3.0)
            self.play(FadeOut(VGroup(qt, og, rt)))

        quiz_question("1", "¿En qué capa trabaja un router?",
                      ["A · Capa 2 (Enlace)", "B · Capa 3 (Red)",
                       "C · Capa 4 (Transporte)"],
                      "B — el router rutea paquetes IP entre redes")
        quiz_question("2", "¿Qué PDU viaja en la capa 2?",
                      ["A · Trama", "B · Paquete", "C · Segmento"],
                      "A — la capa de enlace transmite tramas con MAC")
        quiz_question("3", "¿Qué capa agrega cifrado y compresión?",
                      ["A · Sesión (5)", "B · Presentación (6)",
                       "C · Aplicación (7)"],
                      "B — Presentación se ocupa del formato y el cifrado")
        self.play(FadeOut(h))

        # ---------- 10. Cierre ----------
        self.mark_time("S10")
        lines = VGroup(
            Text("OSI: 7 capas, de los bits a la aplicación", font_size=28, color=ORANGE),
            Text("Cada capa encapsula y agrega su encabezado", font_size=28, color=WHITE),
            Text("Capa 1-2: el segmento local · Capa 3-4: el viaje global", font_size=28, color=GREEN_D),
            Text("TCP/IP es el mapa que se usa en la práctica", font_size=28, color=GREEN),
        ).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.35))
        self.wait(17.5)
        self.play(FadeOut(lines))
        self.wait(0.5)
