# Video educativo animado: Calidad de Servicio (QoS)
# Estilo: mixto con predominio esquema (diagramas de red, mapa de campos,
#         colas, comparativas espejadas, recorrido E2E y quiz)
# Render: manim -r 854,480 --fps 30 \
#           --media_dir salidas/261202-1342-calidad_servicio_qos/.manim_media \
#         salidas/261202-1342-calidad_servicio_qos/escenas/calidad_servicio_qos.py \
#         CalidadServicioQos
# Sincronización: mark_time(tag) emite "MARK <tag> <t>" a stderr; NO eliminar
#   (es la referencia de adelay del pipeline de audio). Ventana por sección =
#   duración real de la locución + ~1,5 s (ver guion_narracion.md).
import sys

from manim import (
    BOLD,
    DOWN,
    GREEN,
    GREEN_D,
    GREY,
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
    Cross,
    FadeIn,
    FadeOut,
    LaggedStart,
    Line,
    RoundedRectangle,
    Scene,
    Square,
    Text,
    Transform,
    VGroup,
    Write,
)

ACCENT = YELLOW
C_EF = GREEN        # tráfico prioritario (voz)
C_AF = TEAL         # clases garantizadas (video / apps)
C_BE = GREY_B       # mejor esfuerzo
C_BAD = RED         # descarte / congestión
C_WARN = ORANGE     # límite del enlace


def chip(label, w=2.6, h=0.6, color=ACCENT, font=22, fill=0.28, weight=None):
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


def packet(color=C_EF, side=0.34, stroke=WHITE):
    return Square(side_length=side, fill_color=color, fill_opacity=0.9,
                  stroke_color=stroke, stroke_width=1.5)


class CalidadServicioQos(Scene):
    def mark_time(self, tag):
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

    def label_rows(self, data, name_w=2.9, desc_font=20, name_font=21,
                   row_buff=0.45, h=0.6):
        """Filas verticales seguras: caja de nombre + etiqueta a la derecha."""
        rows = VGroup()
        for name, desc, color in data:
            c = chip(name, w=name_w, h=h, color=color, font=name_font, weight=BOLD)
            d = Text(desc, font_size=desc_font).next_to(c, RIGHT, buff=0.45)
            rows.add(VGroup(c, d))
        rows.arrange(DOWN, buff=row_buff, aligned_edge=LEFT)
        return rows

    def two_panels(self, left, right):
        """Columnas espejadas (estilo comparativa): título + líneas."""
        panels = VGroup()
        for j, (title, lines, color) in enumerate((left, right)):
            head = chip(title, w=5.5, h=0.62, color=color, font=21, weight=BOLD)
            head.move_to(RIGHT * (-3.5 if j == 0 else 3.5) + UP * 2.0)
            body = VGroup()
            prev = head
            for ln in lines:
                t = Text(ln, font_size=20, color=WHITE)
                t.next_to(prev, DOWN, buff=0.32, aligned_edge=LEFT)
                body.add(t)
                prev = t
            body.move_to(head.get_bottom() + DOWN * (body.height / 2 + 0.35))
            body.set_x(head.get_x())
            panels.add(VGroup(head, body))
        return panels

    def construct(self):
        # ---------- 1. Apertura silenciosa (sin audio) ----------
        self.mark_time("S1")
        aviso = Text("AVISO", font_size=32, weight=BOLD, color=ORANGE).move_to(UP * 1.2)
        card1 = Text("Este video es una síntesis del tema.", font_size=30,
                     weight=BOLD).move_to(ORIGIN)
        card2 = Text(
            "No reemplaza el material didáctico\nni las clases guiadas por el docente.",
            font_size=26, color=GREY_A, line_spacing=1.3)
        card2.next_to(card1, DOWN, buff=0.6)
        opening = VGroup(aviso, card1, card2)
        self.play(FadeIn(aviso, scale=0.8))
        self.play(Write(card1))
        self.play(FadeIn(card2, shift=UP * 0.2))
        self.wait(5.0)
        self.play(FadeOut(opening))

        # ---------- 2. El problema: todo al mismo mostrador ----------
        self.mark_time("S2")
        card = self.title_card("Calidad de Servicio", "QoS · cómo decide una red a quién atiende primero")
        self.wait(1.5)
        self.play(FadeOut(card))

        h = self.section_header("El problema: todo al mismo mostrador")
        flows = VGroup(
            chip("Voz", w=1.9, h=0.55, color=C_EF, font=20, weight=BOLD),
            chip("Video", w=1.9, h=0.55, color=C_AF, font=20, weight=BOLD),
            chip("Datos", w=1.9, h=0.55, color=C_BE, font=20, weight=BOLD),
        ).arrange(DOWN, buff=0.55).move_to(LEFT * 5.2 + UP * 0.35)

        router = chip("Router\nsalida limitada", w=3.0, h=1.7, color=C_WARN, font=19)
        router.move_to(LEFT * 1.3 + UP * 0.35)
        arrows_in = VGroup(*[
            Arrow(f.get_right(), router.get_left(), buff=0.12, stroke_width=3,
                  color=GREY_B, max_tip_length_to_length_ratio=0.28)
            for f in flows
        ])

        dest = chip("Destino", w=1.7, h=0.6, color=GREY_A, font=19).move_to(RIGHT * 6.1 + UP * 0.35)
        link = Line(router.get_right(), dest.get_left(), color=GREY_B, stroke_width=3)

        queue = VGroup(
            packet(C_EF), packet(C_AF), packet(C_BE), packet(C_BE), packet(C_BE),
        ).arrange(RIGHT, buff=0.1).move_to(RIGHT * 1.9 + UP * 0.35)

        dropped = VGroup(packet(C_BE, side=0.3), packet(C_AF, side=0.3)).arrange(RIGHT, buff=0.5)
        dropped.move_to(RIGHT * 4.3 + DOWN * 1.35)
        crosses = VGroup(*[Cross(p, stroke_color=C_BAD, stroke_width=4) for p in dropped])

        self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.3) for f in flows], lag_ratio=0.25))
        self.play(Create(arrows_in), FadeIn(router))
        self.play(Create(link), FadeIn(dest))
        self.play(LaggedStart(*[FadeIn(p, scale=0.6) for p in queue], lag_ratio=0.3))
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.2) for d in dropped], lag_ratio=0.3),
                  LaggedStart(*[Create(c) for c in crosses], lag_ratio=0.3))
        rule = self.synth_rule("Mejor esfuerzo: el correo y la videollamada reciben el mismo trato")
        self.wait(21.0)
        self.play(FadeOut(VGroup(h, flows, router, arrows_in, link, dest, queue,
                                 dropped, crosses, rule)))

        # ---------- 3. Cuatro indicadores ----------
        self.mark_time("S3")
        h = self.section_header("Cuatro indicadores que hay que medir")
        rows = self.label_rows([
            ("Ancho de banda", "cuántos datos caben por segundo", C_AF),
            ("Latencia", "cuánto tarda un paquete en llegar", C_EF),
            ("Pérdida", "cuántos paquetes nunca llegan", C_BAD),
            ("Jitter", "variación del retardo entre paquetes", C_WARN),
        ], name_w=3.2, desc_font=21, row_buff=0.55)
        rows.move_to(UP * 0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.3))

        dots = VGroup(*[packet(C_EF, side=0.22, stroke=C_EF) for _ in range(7)])
        dots.arrange(RIGHT, buff=0.5).move_to(DOWN * 1.9 + LEFT * 3.4)
        jitter_lbl = Text("llegada irregular = audio cortado", font_size=20,
                          color=GREY_A).next_to(dots, RIGHT, buff=0.6)
        self.play(FadeIn(dots), FadeIn(jitter_lbl))
        self.play(*[p.animate.shift(RIGHT * (0.25 if i % 2 else -0.1))
                    for i, p in enumerate(dots)], run_time=1.2)
        rule = self.synth_rule("Voz y video: casi nada de jitter · Datos: toleran pérdida y retransmiten")
        self.wait(29.0)
        self.play(FadeOut(VGroup(h, rows, dots, jitter_lbl, rule)))

        # ---------- 4. IntServ vs DiffServ ----------
        self.mark_time("S4")
        h = self.section_header("Dos formas de pedir calidad")
        panels = self.two_panels(
            ("IntServ · reserva por flujo", [
                "RSVP pide camino antes de enviar",
                "cada salto guarda el estado del flujo",
                "preciso: entrega la tasa pedida",
                "no escala en redes grandes",
            ], C_AF),
            ("DiffServ · clases y marcado", [
                "no reserva: clasifica y marca",
                "cada salto aplica un comportamiento",
                "escala: no guarda estado por flujo",
                "es el modelo dominante hoy",
            ], C_EF),
        )
        self.play(FadeIn(panels[0], shift=RIGHT * 0.3))
        self.play(FadeIn(panels[1], shift=LEFT * 0.3))
        rule = self.synth_rule("IntServ reserva recursos · DiffServ prioriza lo marcado")
        self.wait(31.5)
        self.play(FadeOut(VGroup(h, panels, rule)))

        # ---------- 5. Clasificación y marcado ----------
        self.mark_time("S5")
        h = self.section_header("Clasificación y marcado")

        l1 = chip("802.1Q · capa 2", w=2.7, h=0.6, color=C_AF, font=18, weight=BOLD)
        bar_cos = VGroup(
            chip("PRI · 3 bits", w=2.4, h=0.6, color=C_EF, font=17),
            chip("DEI", w=0.9, h=0.6, color=GREY, font=17),
            chip("VLAN ID · 12 bits", w=3.9, h=0.6, color=C_AF, font=17),
        ).arrange(RIGHT, buff=0.02)
        note_cos = Text("CoS 0-7", font_size=19, color=ACCENT).next_to(bar_cos, RIGHT, buff=0.4)
        row1 = VGroup(l1, bar_cos, note_cos).arrange(RIGHT, buff=0.45, aligned_edge=UP)

        l2 = chip("ToS / TC · capa 3", w=2.7, h=0.6, color=C_AF, font=18, weight=BOLD)
        bits = VGroup(*[packet(C_EF if i < 6 else GREY, side=0.5, stroke=WHITE) for i in range(8)])
        bits.arrange(RIGHT, buff=0.04).next_to(l2, RIGHT, buff=0.45)
        bits.move_to(bits.get_center() + UP * 0.05)
        note_dscp = Text("DSCP 6 bits → 0-63", font_size=19, color=ACCENT).next_to(bits, RIGHT, buff=0.45)
        row2 = VGroup(l2, bits, note_dscp)

        crit = VGroup(
            chip("IP origen / destino", w=2.95, h=0.6, color=PURPLE, font=16),
            chip("Puerto · protocolo", w=2.95, h=0.6, color=PURPLE, font=16),
            chip("Anuncio del equipo", w=2.95, h=0.6, color=PURPLE, font=16),
        ).arrange(RIGHT, buff=0.35)
        l3 = chip("¿Cómo?", w=2.4, h=0.6, color=C_AF, font=18, weight=BOLD)
        row3 = VGroup(l3, crit).arrange(RIGHT, buff=0.45, aligned_edge=UP)

        field = VGroup(row1, row2, row3).arrange(DOWN, buff=0.72, aligned_edge=LEFT)
        field.move_to(UP * 0.55)
        self.play(FadeIn(row1, shift=RIGHT * 0.3))
        self.play(FadeIn(row2, shift=RIGHT * 0.3))
        self.play(LaggedStart(*[FadeIn(c, scale=0.85) for c in crit], lag_ratio=0.3), FadeIn(l3))
        rule = self.synth_rule("Se marca una vez: cada salto decide con la etiqueta, sin re-analizar")
        self.wait(31.0)
        self.play(FadeOut(VGroup(h, field, rule)))

        # ---------- 6. Colas ----------
        self.mark_time("S6")
        h = self.section_header("Las colas: donde se juega la calidad")
        rows = self.label_rows([
            ("FIFO", "el primero que llega sale primero · sin distinciones", GREY_B),
            ("PQ", "la cola prioritaria se vacía antes · riesgo de hambruna", C_BAD),
            ("CQ", "turnos fijos de tiempo del enlace por clase", C_AF),
            ("WFQ / WRR", "reparte el ancho con pesos · nadie domina solo", GREEN_D),
            ("LLQ", "cola prioritaria con límite + cola justa ponderada", C_EF),
        ], name_w=2.5, desc_font=20, name_font=21, row_buff=0.42)
        rows.move_to(UP * 0.45)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.35) for r in rows], lag_ratio=0.35))
        hl = RoundedRectangle(corner_radius=0.1, width=rows[-1].width + 0.5,
                              height=0.85, color=ACCENT, stroke_width=3)
        hl.move_to(rows[-1])
        self.play(Create(hl))
        rule = self.synth_rule("LLQ es la referencia: protege la voz sin dejar de hambre al resto")
        self.wait(37.0)
        self.play(FadeOut(VGroup(h, rows, hl, rule)))

        # ---------- 7. Gestión y evitación de congestión ----------
        self.mark_time("S7")
        h = self.section_header("Controlar cuánto tráfico pasa")
        panels = self.two_panels(
            ("Policing · mide y corta", [
                "supera la tasa: descarta o remarca",
                "no acumula demora en la salida",
                "reacción inmediata, corte brusco",
            ], C_BAD),
            ("Shaping · demora el excedente", [
                "el búfer deja salir después",
                "suaviza la curva y absorbe ráfagas",
                "a cambio de algo más de latencia",
            ], C_AF),
        )
        self.play(FadeIn(panels[0], shift=RIGHT * 0.3))
        self.play(FadeIn(panels[1], shift=LEFT * 0.3))

        wred_lbl = chip("Descarte anticipado (WRED)", w=4.6, h=0.6, color=ORANGE,
                        font=19, weight=BOLD)
        wred_txt = Text("tira primero las clases bajas y evita el colapso",
                        font_size=20).next_to(wred_lbl, RIGHT, buff=0.45)
        wred = VGroup(wred_lbl, wred_txt).move_to(DOWN * 2.15)
        self.play(FadeIn(wred, shift=UP * 0.25))
        rule = self.synth_rule("Marcar y encolar ordena; policing y shaping limitan el caudal")
        self.wait(33.0)
        self.play(FadeOut(VGroup(h, panels, wred, rule)))

        # ---------- 8. Familias EF / AF / BE ----------
        self.mark_time("S8")
        h = self.section_header("Las tres familias de DiffServ")
        rows = self.label_rows([
            ("EF", "reenvío acelerado · DSCP 46 · voz y señales de control", C_EF),
            ("AF1-AF4", "servicio garantizado · video y apps del negocio", C_AF),
            ("BE", "mejor esfuerzo · web, correo y descargas", GREY_B),
        ], name_w=2.5, desc_font=21, row_buff=0.5)
        rows.move_to(UP * 0.95)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.35) for r in rows], lag_ratio=0.35))

        share_lbl = Text("cómo se reparte el enlace en un diseño sano", font_size=20,
                         color=GREY_A).move_to(DOWN * 1.55)
        share = VGroup(
            chip("EF · poco", w=1.5, h=0.55, color=C_EF, font=15),
            chip("AF · algo", w=3.4, h=0.55, color=C_AF, font=16),
            chip("BE · la mayor parte", w=6.2, h=0.55, color=GREY_B, font=17),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.35)
        self.play(FadeIn(share_lbl))
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.4) for s in share], lag_ratio=0.3))
        rule = self.synth_rule("Regla de diseño: privilegiar poco tráfico, dejar mucho en mejor esfuerzo")
        self.wait(30.5)
        self.play(FadeOut(VGroup(h, rows, share_lbl, share, rule)))

        # ---------- 9. Recorrido E2E de un paquete marcado ----------
        self.mark_time("S9")
        h = self.section_header("El viaje de un paquete de voz")
        nodes = VGroup(
            chip("Teléfono\nVoIP", w=2.05, h=0.95, color=C_EF, font=17, fill=0.3),
            chip("Switch de\nacceso", w=2.05, h=0.95, color=C_AF, font=17, fill=0.3),
            chip("Router\ndel sitio", w=2.05, h=0.95, color=C_WARN, font=17, fill=0.3),
            chip("WAN del\nproveedor", w=2.05, h=0.95, color=PURPLE, font=17, fill=0.3),
            chip("Destino", w=2.05, h=0.95, color=GREY_A, font=17, fill=0.3),
        ).arrange(RIGHT, buff=0.42).move_to(UP * 1.25)
        hops = VGroup(*[
            Arrow(nodes[i].get_right(), nodes[i + 1].get_left(), buff=0.04,
                  stroke_width=3, color=GREY_B, max_tip_length_to_length_ratio=0.45)
            for i in range(4)
        ])
        self.play(LaggedStart(*[FadeIn(n, scale=0.9) for n in nodes], lag_ratio=0.25))
        self.play(Create(hops))

        pk = VGroup(packet(C_EF, side=0.3, stroke=ACCENT),
                    Text("DSCP 46", font_size=15, color=ACCENT))
        pk[1].next_to(pk[0], UP, buff=0.12)
        pk.move_to(nodes[0])
        cap = Text("el teléfono marca su tráfico: clase EF", font_size=21,
                   color=WHITE).move_to(DOWN * 0.45)
        self.play(FadeIn(pk), Write(cap))

        steps = [
            "el switch conserva la marca y la refleja en su prioridad CoS",
            "el router lo pone delante en la cola de baja latencia",
            "el proveedor entrega la clase acordada en el contrato",
            "el destino desecha la marca y reproduce con su búfer de jitter",
        ]
        be_drop = VGroup(packet(C_BE, side=0.26), packet(C_BE, side=0.26),
                         packet(C_BE, side=0.26)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.95)
        be_lbl = Text("descartado primero: mejor esfuerzo", font_size=19,
                      color=C_BAD).next_to(be_drop, RIGHT, buff=0.5)
        be_cross = None
        for i, txt in enumerate(steps):
            self.play(pk.animate.move_to(nodes[i + 1]), run_time=1.1)
            self.play(Transform(cap, Text(txt, font_size=21, color=WHITE).move_to(cap)))
            if i == 1:
                self.play(FadeIn(be_drop, shift=UP * 0.2), FadeIn(be_lbl))
                be_cross = VGroup(*[Cross(p, stroke_color=C_BAD, stroke_width=3) for p in be_drop])
                self.play(LaggedStart(*[Create(c) for c in be_cross], lag_ratio=0.25))
        rule = self.synth_rule("La marca viaja todo el camino; el tratamiento se aplica en cada salto")
        self.wait(24.5)
        s9_mobs = [h, nodes, hops, pk, cap, be_drop, be_lbl, rule]
        if be_cross is not None:
            s9_mobs.append(be_cross)
        self.play(*[FadeOut(m) for m in s9_mobs])

        # ---------- 10. Quiz (3 preguntas) ----------
        self.mark_time("S10")
        h = self.section_header("Quiz · tres preguntas")

        def quiz_question(num, q, opts, ans):
            self.mark_time(f"S10Q{num}")
            qt = Text(f"{num}. {q}", font_size=25, weight=BOLD,
                      color=ACCENT).move_to(UP * 1.5)
            og = VGroup(*[Text(o, font_size=22, color=WHITE) for o in opts])
            og.arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(qt, DOWN, buff=0.5)
            self.play(Write(qt))
            self.play(LaggedStart(*[FadeIn(o, shift=LEFT * 0.3) for o in og], lag_ratio=0.25))
            self.wait(6.5)
            self.mark_time(f"S10A{num}")
            rt = Text(f"Respuesta: {ans}", font_size=23, color=GREEN)
            rt.next_to(og, DOWN, buff=0.45)
            self.play(Write(rt))
            self.wait(6.8)
            self.play(FadeOut(VGroup(qt, og, rt)))

        quiz_question("1", "¿Qué indicador mide la variación del retardo?",
                      ["A · Latencia promedio", "B · Jitter", "C · Pérdida"],
                      "B — el jitter es cuánto varía el retardo entre paquetes")
        quiz_question("2", "¿Qué modelo reserva recursos por flujo antes de enviar?",
                      ["A · IntServ con RSVP", "B · DiffServ", "C · Mejor esfuerzo"],
                      "A — IntServ guarda el estado de cada flujo en cada salto")
        quiz_question("3", "Con el enlace saturado y voz priorizada, ¿qué se descarta primero?",
                      ["A · La voz", "B · El mejor esfuerzo", "C · Todo por igual"],
                      "B — las colas de baja latencia protegen la clase EF")
        self.play(FadeOut(h))

        # ---------- 11. Cierre ----------
        self.mark_time("S11")
        lines = VGroup(
            Text("El QoS no agrega ancho de banda: decide cómo se reparte", font_size=27, color=ORANGE),
            Text("Se mide: ancho de banda, latencia, pérdida y jitter", font_size=27, color=WHITE),
            Text("Se marca: CoS en capa 2 · DSCP en capa 3", font_size=27, color=GREEN_D),
            Text("Se administra en las colas, con LLQ como referencia", font_size=27, color=GREEN),
            Text("Próximo tema: dimensionar un diseño de QoS sobre una topología real",
                 font_size=27, color=TEAL),
        ).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t) for t in lines], lag_ratio=0.35))
        self.wait(26.0)
        self.play(FadeOut(lines))
        self.wait(0.5)
