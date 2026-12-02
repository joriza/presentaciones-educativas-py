# Video educativo animado: La cabecera IP (IPv4) — ESTILO ESQUEMA
# Diagramas: tabla RFC de campos, encapsulación, fragmentación, TTL y ruta.
# Render: cd escenas && manim -r 854,480 --fps 30 cabecera_ip_esquema.py CabeceraIpEsquema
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
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    Rectangle,
    RoundedRectangle,
    Scene,
    SurroundingRectangle,
    Text,
    Transform,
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


# Grupos de la tabla: marco / fragmentación / vida-protección / direcciones
GRP_COLOR = {"marco": BLUE_D, "frag": ORANGE, "vida": GREEN_D, "dir": RED_D}
GRP_NAME = {"marco": "marco", "frag": "fragmentación",
            "vida": "vida y protección", "dir": "direcciones"}

# Campos: (bit_ini, bit_fin, etiqueta, grupo) por fila de 32 bits
HEADER_ROWS = [
    [(0, 4, "Ver", "marco"), (4, 8, "IHL", "marco"),
     (8, 16, "Tipo de servicio", "marco"), (16, 32, "Longitud total", "marco")],
    [(0, 16, "Identificación", "frag"), (16, 19, "Frágs", "frag"),
     (19, 32, "Desplazamiento", "frag")],
    [(0, 8, "TTL", "vida"), (8, 16, "Protocolo", "vida"),
     (16, 32, "Checksum", "vida")],
    [(0, 32, "Dirección de origen", "dir")],
    [(0, 32, "Dirección de destino", "dir")],
]

CELL_W = 0.3875   # 12.4 / 32
ROW_H = 0.58
ROW_GAP = 0.14
GRID_LEFT = -6.2


def field_table(dim_groups=()):
    """Grilla de campos estilo RFC: 5 filas × 32 celdas de bit.
    dim_groups: grupos que se dibujan atenuados. Devuelve (tabla, regla_bits)."""
    table = VGroup()
    fields = {g: VGroup() for g in GRP_COLOR}
    y = 2.3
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
            RIGHT * (GRID_LEFT + i * CELL_W + CELL_W / 2) + UP * (2.3 + 0.45)))
    return table, ruler


def legend(x=0, y=-2.35):
    items = VGroup()
    entries = [(GRP_COLOR[g], GRP_NAME[g]) for g in
               ("marco", "frag", "vida", "dir")]
    gap = 3.4
    x0 = x - gap * 1.5
    for i, (color, name) in enumerate(entries):
        sw = Rectangle(width=0.28, height=0.28)
        sw.set_fill(color, 0.6).set_stroke(color, 2)
        t = Text(name, font_size=17, color=GREY_A)
        sw.move_to(RIGHT * x0 + RIGHT * (i * gap) + UP * y)
        t.next_to(sw, RIGHT, buff=0.15)
        items.add(VGroup(sw, t))
    return items


GROUP_ROWS = {"marco": [0], "frag": [1], "vida": [2], "dir": [3, 4]}
ROW_START = [0, 4, 7, 10, 11]  # índice del primer campo de cada fila física
ROW_SPAN = [4, 3, 3, 1, 1]


class CabeceraIpEsquema(Scene):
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
        self.title_card("La cabecera IP", "Redes · Fundamentos")
        # mini tabla teaser
        teaser, truler = field_table()
        teaser.scale(0.85).move_to(ORIGIN)
        self.play(Create(truler))
        self.play(LaggedStart(*[FadeIn(f, scale=0.9) for f in teaser],
                              lag_ratio=0.12))
        self.wait(14.5)
        self.play(FadeOut(VGroup(teaser, truler)))

        # ---------- S2. Encapsulación ----------
        self.mark_time("S2")
        h = self.section_header("Dónde vive la cabecera · encapsulación")
        datos = device_box("DATOS", "aplicación", GREY_B, width=1.9,
                           height=0.7).move_to(UP * 0.05 + LEFT * 2.5)
        pkt = RoundedRectangle(corner_radius=0.12, width=9.6, height=3.4,
                               fill_color=BLUE_D, fill_opacity=0.12,
                               stroke_color=BLUE_D, stroke_width=3)
        pkt.move_to(DOWN * 0.9)
        seg = RoundedRectangle(corner_radius=0.12, width=6.4, height=1.5,
                               fill_color=GREEN_D, fill_opacity=0.15,
                               stroke_color=GREEN_D, stroke_width=2.5)
        seg.move_to(UP * 0.05)
        seg_h_box = RoundedRectangle(corner_radius=0.1, width=2.2,
                                     height=0.6, fill_color=GREEN_D,
                                     fill_opacity=0.35,
                                     stroke_color=GREEN_D, stroke_width=2)
        seg_h_box.move_to(seg.get_right() + LEFT * 1.3)
        seg_h_t = Text("CAB. TRANSPORTE", font_size=14, weight=BOLD,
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
        nota = Text("cajas dentro de cajas: datos ⊂ segmento ⊂ paquete",
                    font_size=24, color=ACCENT).next_to(pkt, UP, buff=0.3)
        self.play(Write(nota))
        rule = self.synth_rule(
            "cada rrauter lee la cabecera IP para decidir qué hacer")
        self.wait(20.5)
        self.play(FadeOut(h),
                  FadeOut(VGroup(datos, seg, seg_h, seg_d, pkt, ip_h, inner,
                                 nota, rule)))

        # ---------- S3. El mapa completo ----------
        self.mark_time("S3")
        h = self.section_header("La cabecera completa · 5 filas de 32 bits")
        table, ruler = field_table()
        self.play(Create(ruler))
        self.play(LaggedStart(*[FadeIn(f, scale=0.92) for f in table],
                              lag_ratio=0.08))
        leg = legend()
        self.play(FadeIn(leg, shift=UP * 0.2))
        # recorrida por grupos: rectángulo por fila física de cada grupo
        group_labels = {
            "marco": "1 · marco", "frag": "2 · fragmentación",
            "vida": "3 · vida y protección", "dir": "4 · direcciones",
        }
        for g in ("marco", "frag", "vida", "dir"):
            sel = VGroup(*[table[ROW_START[r]:ROW_START[r] + ROW_SPAN[r]]
                           for r in GROUP_ROWS[g]])
            rect = SurroundingRectangle(sel, color=GRP_COLOR[g], buff=0.08)
            lab = Text(group_labels[g], font_size=18, color=GRP_COLOR[g])
            lab.next_to(rect, RIGHT, buff=0.2).to_edge(RIGHT, buff=0.35)
            self.play(Create(rect), FadeIn(lab), run_time=0.8)
            self.wait(0.4)
            self.play(FadeOut(rect), FadeOut(lab), run_time=0.5)
        rule = self.synth_rule("veinte bytes = 5 filas × 4 bytes")
        self.wait(17.0)
        self.play(FadeOut(h), FadeOut(VGroup(table, ruler, leg, rule)))

        # ---------- S4. Versión e IHL ----------
        self.mark_time("S4")
        h = self.section_header("Primera fila · versión e IHL")
        table, ruler = field_table(dim_groups=("frag", "vida", "dir"))
        self.play(FadeIn(VGroup(table, ruler)))
        hl = SurroundingRectangle(table[0], color=ACCENT, buff=0.1)
        self.play(Create(hl))
        notes = VGroup(
            Text("versión = 4  (si fuera 6, otro formato de lectura)",
                 font_size=22),
            Text("IHL = longitud de la cabecera, en palabras de 32 bits",
                 font_size=22),
            Text("IHL = 5 → 5 × 4 = 20 bytes · con opciones, crece",
                 font_size=22),
        ).arrange(DOWN, buff=0.3).next_to(table, DOWN, buff=0.75)
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.2) for n in notes],
                              lag_ratio=0.3))
        rule = self.synth_rule(
            "el rrauter sabe exactamente dónde terminan los datos")
        self.wait(22.8)
        self.play(FadeOut(h), FadeOut(VGroup(table, ruler, hl, notes, rule)))

        # ---------- S5. Fragmentación ----------
        self.mark_time("S5")
        h = self.section_header("Fragmentación · el paquete y su e-me-tu")
        pkt = device_box("PAQUETE", "datos 4000 bytes", BLUE_D, width=3.2,
                         height=0.9).move_to(UP * 1.6 + LEFT * 3.2)
        mtu = device_box("ENLACE", "límite 1500 bytes", ORANGE, width=2.6,
                         height=0.9).move_to(UP * 1.6 + RIGHT * 3.6)
        arr = Arrow(pkt.get_right(), mtu.get_left(), stroke_width=4,
                    color=GREY_A)
        self.play(FadeIn(pkt), FadeIn(mtu), Create(arr))
        frs = VGroup()
        offs = ["despl. 0", "despl. 185", "despl. 370"]
        mfs = ["MF = 1", "MF = 1", "MF = 0"]
        for i in range(3):
            box = RoundedRectangle(corner_radius=0.1, width=3.4, height=1.1,
                                   fill_color=ORANGE, fill_opacity=0.25,
                                   stroke_color=ORANGE, stroke_width=2)
            box.move_to(RIGHT * (-4.6 + i * 4.6) + DOWN * 0.2)
            head = Text("CAB. IP", font_size=15, weight=BOLD,
                        color=BLUE_D).move_to(box.get_left() + RIGHT * 0.75)
            body = Text(f"fragmento {i + 1}", font_size=17).move_to(
                box.get_center() + RIGHT * 0.9)
            g = VGroup(box, head, body)
            lab = VGroup(
                Text("ID = 777", font_size=17, color=ORANGE),
                Text(offs[i], font_size=17, color=GREY_A),
                Text(mfs[i], font_size=17, color=GREY_A),
            ).arrange(DOWN, buff=0.12).next_to(box, DOWN, buff=0.25)
            frs.add(VGroup(g, lab))
        self.play(LaggedStart(*[FadeIn(f, scale=0.9) for f in frs],
                              lag_ratio=0.25))
        idn = Text("misma identificación: todas las piezas del mismo paquete",
                   font_size=22, color=ACCENT).to_edge(DOWN, buff=1.15)
        self.play(Write(idn))
        rule = self.synth_rule(
            "don't fragment prohíbe dividir · more fragments anuncia más piezas")
        self.wait(24.0)
        self.play(FadeOut(h),
                  FadeOut(VGroup(pkt, mtu, arr, frs, idn, rule)))

        # ---------- S6. TTL ----------
        self.mark_time("S6")
        h = self.section_header("TTL · el contador de vida")
        ttl_big = Text("TTL = 64", font_size=40, weight=BOLD,
                       color=GREEN_D).move_to(UP * 2.0)
        self.play(FadeIn(ttl_big))
        orig = computer("origen").move_to(LEFT * 6.4 + DOWN * 0.5)
        dest = computer("destino").move_to(RIGHT * 6.4 + DOWN * 0.5)
        rts = VGroup(*[
            device_box(f"R{i}", None, BLUE_D, width=1.2, height=0.7).move_to(
                pos + DOWN * 0.5)
            for i, pos in zip((1, 2, 3),
                              (LEFT * 4.4, ORIGIN, RIGHT * 4.4), strict=True)])
        prev = orig
        links = VGroup()
        for r in list(rts) + [dest]:
            links.add(Line(prev.get_right(), r.get_left(), stroke_width=3,
                           color=GREY_D))
            prev = r
        self.play(FadeIn(orig), FadeIn(dest))
        self.play(Create(rts), Create(links))
        pkt = Dot(color=ACCENT, radius=0.14).move_to(orig.get_right())
        self.play(FadeIn(pkt))
        hops = [rts[0], rts[1], rts[2], dest]
        for i, tgt in enumerate(hops):
            self.play(pkt.animate.move_to(tgt.get_center()), run_time=0.7)
            if i < 3:
                new_ttl = Text(f"TTL = {64 - i - 1}", font_size=40,
                               weight=BOLD, color=GREEN_D).move_to(UP * 2.0)
                self.play(Transform(ttl_big, new_ttl), run_time=0.8)
        zero = Text("si llega a 0 → se descarta y avisa al origen",
                    font_size=24, color=RED_D).next_to(ttl_big, DOWN, buff=0.5)
        self.play(FadeIn(zero, shift=DOWN * 0.2))
        rule = self.synth_rule("no es tiempo: son saltos · defensa contra bucles")
        self.wait(14.0)
        self.play(FadeOut(h),
                  FadeOut(VGroup(ttl_big, orig, dest, rts, links, pkt, zero,
                                 rule)))

        # ---------- S7. Protocolo y checksum ----------
        self.mark_time("S7")
        h = self.section_header("Protocolo y checksum")
        row3 = field_table(dim_groups=("marco", "frag", "dir"))
        tbl3, ruler3 = row3
        hl = SurroundingRectangle(tbl3[2], color=GREEN_D, buff=0.1)
        self.play(FadeIn(VGroup(tbl3, ruler3)))
        self.play(Create(hl))
        mapa = Text("protocolo:  6 → TCP   ·   17 → UDP",
                    font_size=24).next_to(tbl3, DOWN, buff=0.5)
        self.play(FadeIn(mapa, shift=UP * 0.2))
        scope = device_box("CABECERA IP", "verificada por el chécsom",
                           GREEN_D, width=3.2, height=0.7).move_to(
            DOWN * 2.55 + LEFT * 2.6)
        data = device_box("DATOS", "no protegidos", GREY_B, width=3.2,
                          height=0.7).move_to(DOWN * 2.55 + RIGHT * 2.6)
        self.play(FadeIn(scope), FadeIn(data))
        rule = self.synth_rule(
            "el chécsom cubre solo la cabecera · bit dañado → paquete descartado")
        self.wait(21.0)
        self.play(FadeOut(h),
                  FadeOut(VGroup(tbl3, ruler3, hl, mapa, scope, data, rule)))

        # ---------- S8. Origen y destino ----------
        self.mark_time("S8")
        h = self.section_header("Origen y destino · la ruta")
        o = computer("origen").move_to(LEFT * 6.2 + DOWN * 0.3)
        d = computer("destino").move_to(RIGHT * 6.2 + DOWN * 0.3)
        o_ip = Text("192.168.1.10", font_size=18,
                    color=GREY_A).next_to(o, DOWN, buff=0.2)
        d_ip = Text("10.0.0.8", font_size=18,
                    color=GREY_A).next_to(d, DOWN, buff=0.2)
        rts = VGroup(*[
            device_box(f"R{i}", None, BLUE_D, width=1.2, height=0.7).move_to(
                pos + DOWN * 0.3)
            for i, pos in zip((1, 2, 3),
                              (LEFT * 4.4, ORIGIN, RIGHT * 4.4), strict=True)])
        prev = o
        links = VGroup()
        for r in list(rts) + [d]:
            links.add(Line(prev.get_right(), r.get_left(), stroke_width=3,
                           color=GREY_D))
            prev = r
        self.play(FadeIn(o), FadeIn(d), FadeIn(o_ip), FadeIn(d_ip))
        self.play(Create(rts), Create(links))
        pkt = Dot(color=ACCENT, radius=0.14).move_to(o.get_right())
        self.play(FadeIn(pkt))
        guia = Text("la dirección de destino guía cada salto",
                    font_size=22, color=ACCENT).to_edge(UP, buff=1.2)
        self.play(Write(guia))
        for i, tgt in enumerate(list(rts) + [d]):
            self.play(pkt.animate.move_to(tgt.get_center()), run_time=0.6)
            if i < 3:
                self.play(Indicate(rts[i], color=ACCENT), run_time=0.6)
        resp = Text("el origen permite la respuesta y los avisos de error",
                    font_size=22, color=GREY_A).to_edge(DOWN, buff=1.6)
        self.play(FadeIn(resp))
        rule = self.synth_rule("32 bits cada una · el envío y el remitente")
        self.wait(6.7)
        self.play(FadeOut(h),
                  FadeOut(VGroup(o, d, o_ip, d_ip, rts, links, pkt, guia,
                                 resp, rule)))

        # ---------- S9. Síntesis ----------
        self.mark_time("S9")
        table, ruler = field_table()
        self.play(FadeIn(VGroup(table, ruler)))
        leg = legend()
        self.play(FadeIn(leg))
        closing = VGroup(
            Text("veinte bytes que hacen viajar los datos", font_size=26,
                 color=ACCENT),
            Text("próximo tema: TCP y UDP", font_size=26),
        ).arrange(DOWN, buff=0.35).next_to(leg, DOWN, buff=0.6)
        self.play(LaggedStart(*[Write(t) for t in closing], lag_ratio=0.4))
        self.wait(19.5)
        self.play(FadeOut(VGroup(table, ruler, leg, closing)))
        self.wait(0.5)
