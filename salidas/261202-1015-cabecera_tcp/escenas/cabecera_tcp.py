# Video educativo animado: La cabecera TCP — ESTILO MIXTO
# Esquema (mapa de campos RFC, encapsulación) + recorrido (secuencia/ack,
# three-way handshake, cierre FIN) + comparativa (TCP vs UDP).
# Render: cd escenas && manim -r 854,480 --fps 30 cabecera_tcp.py CabeceraTcp
from manim import (  # type: ignore[import-unresolved]  # manim vive en Python 3.11 (entorno de render)
    BLUE_D,
    BOLD,
    DOWN,
    GREEN_D,
    GREY_A,
    GREY_B,
    GREY_D,
    ITALIC,
    LEFT,
    ORANGE,
    ORIGIN,
    RED_D,
    RIGHT,
    UP,
    WHITE,
    YELLOW,
    Arrow,
    Create,
    FadeIn,
    FadeOut,
    LaggedStart,
    Line,
    Rectangle,
    RoundedRectangle,
    Scene,
    SurroundingRectangle,
    Text,
    VGroup,
    Write,
)

ACCENT = YELLOW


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


# Grupos de la tabla TCP: puertos / confiabilidad / control / protección
GRP_COLOR = {"pue": RED_D, "conf": GREEN_D, "ctrl": BLUE_D,
             "prot": ORANGE, "extra": GREY_D}
GRP_NAME = {"pue": "puertos", "conf": "confiabilidad",
            "ctrl": "control", "prot": "protección", "extra": "opcional"}

# Campos: (bit_ini, bit_fin, etiqueta, grupo) por fila de 32 bits
HEADER_ROWS = [
    [(0, 16, "Puerto origen", "pue"), (16, 32, "Puerto destino", "pue")],
    [(0, 32, "Número de secuencia", "conf")],
    [(0, 32, "Número de confirmación", "conf")],
    [(0, 4, "Despl.", "ctrl"), (4, 10, "Reserv.", "ctrl"),
     (10, 16, "Banderas", "ctrl"), (16, 32, "Ventana", "ctrl")],
    [(0, 16, "Checksum", "prot"), (16, 32, "Puntero urgente", "prot")],
    [(0, 32, "Opciones", "extra")],
]

CELL_W = 0.3875   # 12.4 / 32
ROW_H = 0.52
ROW_GAP = 0.12
GRID_LEFT = -6.2

# índice en la tabla de cada campo, por grupo: {grupo: [idx_campo, ...]}
FIELD_IDX = {}
_i = 0
for _row in HEADER_ROWS:
    for (_a, _b, _lbl, _g) in _row:
        FIELD_IDX.setdefault(_g, []).append(_i)
        _i += 1


def field_table(dim_groups=()):
    """Grilla de campos estilo RFC: 6 filas × 32 celdas de bit.
    dim_groups: grupos que se dibujan atenuados. Devuelve (tabla, regla_bits)."""
    table = VGroup()
    fields = {g: VGroup() for g in GRP_COLOR}
    y = 2.15
    for row in HEADER_ROWS:
        x = GRID_LEFT
        for (a, b, label, grp) in row:
            color = GRP_COLOR[grp]
            dim = grp in dim_groups
            cells = VGroup()
            for _i in range(a, b):
                r = Rectangle(width=CELL_W, height=ROW_H)
                r.set_stroke(GREY_D, 1)
                r.set_fill(color, 0.08 if dim else 0.35)
                r.move_to(RIGHT * (x + CELL_W / 2) + UP * y)
                cells.add(r)
                x += CELL_W
            fw = (b - a) * CELL_W
            fs = 11 if fw < 2.0 else 14
            t = Text(label, font_size=fs,
                     color=GREY_B if dim else WHITE)
            if t.width > fw - 0.1:
                t.scale((fw - 0.1) / t.width)
            t.move_to(cells.get_center())
            field = VGroup(cells, t)
            fields[grp].add(field)
            table.add(field)
        y -= ROW_H + ROW_GAP
    ruler = VGroup()
    for i in range(0, 32, 4):
        ruler.add(Text(str(i), font_size=11, color=GREY_B).move_to(
            RIGHT * (GRID_LEFT + i * CELL_W + CELL_W / 2) + UP * (2.15 + 0.45)))
    return table, ruler


def legend(x=0, y=-2.45, groups=("pue", "conf", "ctrl", "prot", "extra")):
    items = VGroup()
    entries = [(GRP_COLOR[g], GRP_NAME[g]) for g in groups]
    gap = 2.7
    x0 = x - gap * (len(entries) - 1) / 2
    for i, (color, name) in enumerate(entries):
        sw = Rectangle(width=0.26, height=0.26)
        sw.set_fill(color, 0.6).set_stroke(color, 2)
        t = Text(name, font_size=16, color=GREY_A)
        sw.move_to(RIGHT * x0 + RIGHT * (i * gap) + UP * y)
        t.next_to(sw, RIGHT, buff=0.13)
        items.add(VGroup(sw, t))
    return items


def two_hosts():
    """Par de equipos para las secciones de recorrido. Devuelve (a, b)."""
    a = computer("A").move_to(LEFT * 6.0 + DOWN * 0.9)
    b = computer("B").move_to(RIGHT * 6.0 + DOWN * 0.9)
    link = Line(a.get_right(), b.get_left(), stroke_width=3, color=GREY_D)
    return a, b, link


def msg_arrow(frm, to, label, color=ACCENT, up=1.3, font_size=20):
    """Flecha de mensaje etiquetada entre dos equipos."""
    start = frm.get_right() + UP * up
    end = to.get_left() + UP * up
    arr = Arrow(start, end, stroke_width=5, color=color, buff=0.12)
    t = Text(label, font_size=font_size, weight=BOLD, color=color)
    t.next_to(arr, UP, buff=0.12)
    return VGroup(arr, t)


class CabeceraTcp(Scene):
    def mark_time(self, tag):
        print(f"MARK {tag} {self.renderer.time:.3f}",
              file=__import__('sys').stderr)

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
        # ---------- Carta de apertura (silenciosa) ----------
        card = VGroup(
            Text("Este video es una síntesis del tema.", font_size=30),
            Text("No reemplaza el material didáctico", font_size=26,
                 color=GREY_A),
            Text("ni las clases guiadas por el docente.", font_size=26,
                 color=GREY_A),
        ).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(FadeIn(card, shift=UP * 0.2))
        self.wait(4)
        self.play(FadeOut(card))

        # ---------- S1. Portada ----------
        self.mark_time("S1")
        self.title_card("La cabecera TCP", "Redes · Fundamentos")
        # mini tabla teaser
        teaser, truler = field_table()
        teaser.scale(0.82).move_to(ORIGIN + DOWN * 0.3)
        truler.scale(0.82).move_to(ORIGIN + DOWN * 0.3)
        self.play(Create(truler))
        self.play(LaggedStart(*[FadeIn(f, scale=0.9) for f in teaser],
                              lag_ratio=0.12))
        self.wait(13.1)
        self.play(FadeOut(VGroup(teaser, truler)))

        # ---------- S2. Dónde vive TCP (esquema: encapsulación) ----------
        self.mark_time("S2")
        h = self.section_header("Dónde vive TCP · encapsulación")
        datos = device_box("DATOS", "aplicación", GREY_B, width=1.9,
                           height=0.7).move_to(UP * 0.05 + LEFT * 2.5)
        pkt = RoundedRectangle(corner_radius=0.12, width=9.6, height=3.4,
                               fill_color=BLUE_D, fill_opacity=0.12,
                               stroke_color=BLUE_D, stroke_width=3)
        pkt.move_to(DOWN * 0.9)
        seg = RoundedRectangle(corner_radius=0.12, width=6.6, height=1.5,
                               fill_color=GREEN_D, fill_opacity=0.15,
                               stroke_color=GREEN_D, stroke_width=2.5)
        seg.move_to(UP * 0.05)
        seg_h_box = RoundedRectangle(corner_radius=0.1, width=2.3,
                                     height=0.6, fill_color=GREEN_D,
                                     fill_opacity=0.35,
                                     stroke_color=GREEN_D, stroke_width=2)
        seg_h_box.move_to(seg.get_right() + LEFT * 1.35)
        seg_h_t = Text("CAB. TCP", font_size=15, weight=BOLD,
                       color=GREEN_D).move_to(seg_h_box)
        seg_h = VGroup(seg_h_box, seg_h_t)
        seg_d = Text("segmento", font_size=17,
                     color=GREY_A).move_to(seg.get_center() + LEFT * 0.2)
        ip_h = device_box("CAB. IP", None, BLUE_D, width=1.9,
                          height=0.6).move_to(DOWN * 1.75 + LEFT * 3.6)
        inner = Text("paquete", font_size=17, color=GREY_A).move_to(
            DOWN * 2.15 + RIGHT * 3.2)
        self.play(Create(pkt), FadeIn(ip_h), FadeIn(inner))
        self.play(Create(seg), FadeIn(seg_h), FadeIn(seg_d))
        self.play(FadeIn(datos))
        nota = Text("la cabecera IP llega al equipo · la TCP, a la aplicación",
                    font_size=24, color=ACCENT).next_to(pkt, UP, buff=0.3)
        self.play(Write(nota))
        rule = self.synth_rule(
            "veinte bytes mínimo · cada campo con un trabajo distinto")
        self.wait(20.6)
        self.play(FadeOut(h),
                  FadeOut(VGroup(datos, seg, seg_h, seg_d, pkt, ip_h, inner,
                                 nota, rule)))

        # ---------- S3. El mapa de campos (esquema: tabla RFC) ----------
        self.mark_time("S3")
        h = self.section_header("El mapa de la cabecera TCP · 32 bits por fila")
        table, ruler = field_table()
        self.play(Create(ruler))
        self.play(LaggedStart(*[FadeIn(f, scale=0.92) for f in table],
                              lag_ratio=0.08))
        leg = legend()
        self.play(FadeIn(leg, shift=UP * 0.2))
        # recorrida por grupos
        group_labels = {
            "pue": "1 · puertos", "conf": "2 · confiabilidad",
            "ctrl": "3 · control", "prot": "4 · protección",
            "extra": "5 · opcional",
        }
        for g in ("pue", "conf", "ctrl", "prot", "extra"):
            sel = VGroup(*[table[i] for i in FIELD_IDX[g]])
            rect = SurroundingRectangle(sel, color=GRP_COLOR[g], buff=0.08)
            lab = Text(group_labels[g], font_size=18, color=GRP_COLOR[g])
            lab.next_to(rect, RIGHT, buff=0.2).to_edge(RIGHT, buff=0.35)
            self.play(Create(rect), FadeIn(lab), run_time=0.8)
            self.wait(0.4)
            self.play(FadeOut(rect), FadeOut(lab), run_time=0.5)
        rule = self.synth_rule("mismo formato estándar que la cabecera IP")
        self.wait(15.8)
        self.play(FadeOut(h), FadeOut(VGroup(table, ruler, leg, rule)))

        # ---------- S4. Puertos (esquema con resaltado) ----------
        self.mark_time("S4")
        h = self.section_header("Puertos · la puerta de la aplicación")
        table, ruler = field_table(
            dim_groups=("conf", "ctrl", "prot", "extra"))
        self.play(FadeIn(VGroup(table, ruler)))
        hl = SurroundingRectangle(table[0], color=ACCENT, buff=0.1)
        self.play(Create(hl))
        notes = VGroup(
            Text("puerto origen y puerto destino: 16 bits cada uno",
                 font_size=21),
            Text("la IP llega al equipo · el puerto llega a la aplicación",
                 font_size=21),
            Text("navegador → 80 / 443  ·  acceso remoto → 22",
                 font_size=21),
        ).arrange(DOWN, buff=0.25).next_to(table, DOWN, buff=0.4)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.2) for n in notes],
                              lag_ratio=0.3))
        rule = self.synth_rule(
            "el puerto destino elige la puerta de entrada dentro del servidor")
        self.wait(19.6)
        self.play(FadeOut(h),
                  FadeOut(VGroup(table, ruler, hl, notes, rule)))

        # ---------- S5. Secuencia y confirmación (recorrido) ----------
        self.mark_time("S5")
        h = self.section_header("Secuencia y confirmación · la conversación")
        a, b, link = two_hosts()
        self.play(FadeIn(a), FadeIn(b), Create(link))
        m1 = msg_arrow(a, b, "seq = 1000 · datos 100 bytes", up=2.5)
        self.play(Create(m1))
        m2 = msg_arrow(b, a, "ack = 1100 · «mandame desde ahí»", color=GREEN_D,
                       up=1.7)
        self.play(Create(m2))
        lost = msg_arrow(a, b, "seq = 1100 · ¡se pierde!", color=RED_D, up=1.0)
        self.play(Create(lost))
        hueco = Text("hueco en el receptor → la confirmación no avanza",
                     font_size=22, color=RED_D).to_edge(UP, buff=1.15)
        self.play(Write(hueco))
        m3 = msg_arrow(a, b, "retransmisión de 1100", color=ORANGE, up=0.5)
        self.play(Create(m3))
        m4 = msg_arrow(b, a, "ack = 1200 · al día", color=GREEN_D, up=-0.5)
        self.play(Create(m4))
        rule = self.synth_rule(
            "orden, detección de pérdidas y recuperación con dos números")
        self.wait(22.3)
        self.play(FadeOut(h),
                  FadeOut(VGroup(a, b, link, m1, m2, lost, hueco, m3, m4,
                                 rule)))

        # ---------- S6. Las banderas (esquema con resaltado) ----------
        self.mark_time("S6")
        h = self.section_header("Las banderas · interruptores de control")
        table, ruler = field_table(
            dim_groups=("pue", "conf", "prot", "extra"))
        self.play(FadeIn(VGroup(table, ruler)))
        hl = SurroundingRectangle(table[FIELD_IDX["ctrl"][2]],
                                  color=ACCENT, buff=0.1)
        self.play(Create(hl))
        flags = VGroup()
        fdata = [("SYN", "abre la conexión", GREEN_D),
                 ("ACK", "confirmación válida", GREEN_D),
                 ("FIN", "terminé de hablar", ORANGE),
                 ("RST", "corte abrupto", RED_D)]
        for name, desc, col in fdata:
            box = RoundedRectangle(corner_radius=0.1, width=2.7, height=0.85,
                                   fill_color=col, fill_opacity=0.25,
                                   stroke_color=col, stroke_width=2)
            t1 = Text(name, font_size=24, weight=BOLD, color=col)
            t2 = Text(desc, font_size=15, color=GREY_A)
            t1.move_to(box.get_center() + UP * 0.14)
            t2.move_to(box.get_center() + DOWN * 0.2)
            flags.add(VGroup(box, t1, t2))
        flags.arrange(RIGHT, buff=0.35).move_to(DOWN * 2.45)
        self.play(LaggedStart(*[FadeIn(f, scale=0.9) for f in flags],
                              lag_ratio=0.2))
        rule = self.synth_rule(
            "con estas cuatro letras se gestiona toda la vida de la conexión")
        self.wait(25.7)
        self.play(FadeOut(h),
                  FadeOut(VGroup(table, ruler, hl, flags, rule)))

        # ---------- S7. Three-way handshake (recorrido paso a paso) ----------
        self.mark_time("S7")
        h = self.section_header("Three-way handshake · abrir la conexión")
        a, b, link = two_hosts()
        self.play(FadeIn(a), FadeIn(b), Create(link))
        s1 = msg_arrow(a, b, "SYN · mi seq arranca acá", up=2.5)
        self.play(Create(s1))
        s2 = msg_arrow(b, a, "SYN-ACK · acepto, mi seq es este", color=GREEN_D,
                       up=1.6)
        self.play(Create(s2))
        s3 = msg_arrow(a, b, "ACK · sincronizados", color=ORANGE, up=0.7)
        self.play(Create(s3))
        listo = Text("tres mensajes antes del primer byte de datos",
                     font_size=24, color=ACCENT).to_edge(DOWN, buff=1.25)
        self.play(Write(listo))
        rule = self.synth_rule("el apretón de manos de la red")
        self.wait(25.4)
        self.play(FadeOut(h),
                  FadeOut(VGroup(a, b, link, s1, s2, s3, listo, rule)))

        # ---------- S8. Cierre FIN y ventana (recorrido) ----------
        self.mark_time("S8")
        h = self.section_header("Cierre FIN y ventana · control de flujo")
        a, b, link = two_hosts()
        self.play(FadeIn(a), FadeIn(b), Create(link))
        c1 = msg_arrow(a, b, "FIN · terminé de enviar", up=2.6)
        self.play(Create(c1))
        c2 = msg_arrow(b, a, "ACK", color=GREEN_D, up=1.8)
        self.play(Create(c2))
        c3 = msg_arrow(b, a, "FIN del servidor", up=1.0)
        self.play(Create(c3))
        c4 = msg_arrow(a, b, "ACK · cerrado de ambos lados", color=GREEN_D,
                       up=0.2)
        self.play(Create(c4))
        ven = device_box("VENTANA", "cuánto puedo recibir", BLUE_D, width=2.9,
                         height=0.7).move_to(DOWN * 1.9)
        self.play(FadeIn(ven))
        flema = Text("receptor atrasado → baja la ventana → el emisor frena",
                     font_size=22, color=ACCENT).next_to(ven, DOWN, buff=0.3)
        self.play(Write(flema))
        rule = self.synth_rule("control de flujo: nadie ahoga a nadie")
        self.wait(19.6)
        self.play(FadeOut(h),
                  FadeOut(VGroup(a, b, link, c1, c2, c3, c4, ven, flema,
                                 rule)))

        # ---------- S9. TCP vs UDP (comparativa: columnas espejadas) ----------
        self.mark_time("S9")
        h = self.section_header("TCP vs UDP · dos columnas")
        col_w = 5.6
        tcol = RoundedRectangle(corner_radius=0.12, width=col_w, height=4.0,
                                fill_color=GREEN_D, fill_opacity=0.10,
                                stroke_color=GREEN_D, stroke_width=2.5)
        tcol.move_to(LEFT * 3.0 + UP * 0.2)
        ucol = RoundedRectangle(corner_radius=0.12, width=col_w, height=4.0,
                                fill_color=RED_D, fill_opacity=0.10,
                                stroke_color=RED_D, stroke_width=2.5)
        ucol.move_to(RIGHT * 3.0 + UP * 0.2)
        th = Text("TCP", font_size=30, weight=BOLD,
                  color=GREEN_D).move_to(tcol.get_top() + DOWN * 0.5)
        uh = Text("UDP", font_size=30, weight=BOLD,
                  color=RED_D).move_to(ucol.get_top() + DOWN * 0.5)
        trows = VGroup(
            Text("OK confiable: confirma", font_size=19),
            Text("OK reordena y retransmite", font_size=19),
            Text("OK control de flujo", font_size=19),
            Text("X apertura de conexión", font_size=19, color=RED_D),
            Text("X más sobrecarga", font_size=19, color=RED_D),
            Text("web · correo · transferencias", font_size=17,
                 color=GREY_A),
        ).arrange(DOWN, buff=0.18).next_to(th, DOWN, buff=0.3)
        urows = VGroup(
            Text("X sin confirmaciones", font_size=19, color=RED_D),
            Text("X sin orden", font_size=19, color=RED_D),
            Text("X sin apertura", font_size=19, color=RED_D),
            Text("OK envía y nada más", font_size=19),
            Text("OK mínimo sobrecosto", font_size=19),
            Text("juegos · videollamadas · voz", font_size=17,
                 color=GREY_A),
        ).arrange(DOWN, buff=0.18).next_to(uh, DOWN, buff=0.3)
        self.play(Create(tcol), Create(ucol), FadeIn(th), FadeIn(uh))
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in trows],
                              lag_ratio=0.12),
                  LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in urows],
                              lag_ratio=0.12))
        rule = self.synth_rule("ninguno es mejor: cada uno cobra lo que cuesta")
        self.wait(29.2)
        self.play(FadeOut(h),
                  FadeOut(VGroup(tcol, ucol, th, uh, trows, urows, rule)))

        # ---------- S10. Síntesis ----------
        self.mark_time("S10")
        table, ruler = field_table()
        grid = VGroup(table, ruler).scale(0.85).move_to(UP * 1.05)
        self.play(FadeIn(grid))
        leg = legend(y=-1.35)
        self.play(FadeIn(leg))
        closing = VGroup(
            Text("confiabilidad se paga · velocidad se elige", font_size=26,
                 color=ACCENT),
            Text("próximo tema: DNS", font_size=26),
        ).arrange(DOWN, buff=0.35).next_to(leg, DOWN, buff=0.3)
        self.play(LaggedStart(*[Write(t) for t in closing], lag_ratio=0.4))
        self.wait(17.8)
        self.play(FadeOut(VGroup(table, ruler, leg, closing)))
        self.wait(0.5)
