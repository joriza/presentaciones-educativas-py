# Video educativo animado: Cabecera IP (IPv4)
# Fuente estricta: odd/tasks/guion-cabecera-ip.md (T1)
# Render: manim -r 854,480 --fps 30 cabecera_ip.py CabeceraIP
from manim import (  # type: ignore[import-untyped]
    BOLD,
    DOWN,
    GREEN,
    GREY_A,
    GREY_B,
    ITALIC,
    LEFT,
    ORANGE,
    ORIGIN,
    RIGHT,
    UP,
    WHITE,
    YELLOW,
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
CODE = "Consolas"


def code_block(lines, width=None, font_size=21, buff=0.13):
    """Monospace code block with dark panel, left-aligned.

    Pango strips leading spaces (plain and NBSP): indentation is applied
    geometrically, shifting each line by its leading-space count times the
    monospace char width. Blank lines are skipped for layout; the panel is
    sized from the real text height so it always contains the code.
    """
    cw = Text("0", font=CODE, font_size=font_size).width
    placed = VGroup()
    for line in lines:
        if line.strip():
            placed.add(Text(line.strip(), font=CODE, font_size=font_size))
    placed.arrange(DOWN, buff=buff)
    idx = 0
    for line in lines:
        if not line.strip():
            continue
        n = len(line) - len(line.lstrip(" "))
        placed[idx].align_to(placed[0], LEFT)
        placed[idx].shift(RIGHT * cw * n)
        idx += 1
    txt = placed
    txt.move_to(ORIGIN)
    w = width if width else max(t.width for t in txt) + 0.6
    h = txt.height + 0.4
    panel = RoundedRectangle(corner_radius=0.08, width=w, height=h,
                             fill_color="#1e1e2e", fill_opacity=0.95,
                             stroke_color=GREY_B, stroke_width=1)
    panel.move_to(txt.get_center())
    return VGroup(panel, txt)


class CabeceraIP(Scene):
    # Ventanas = audio (TTS+DSP) + ~1.5 s (+0.2 margen)
    W = {"S1": 19.0, "S2": 27.8, "S3": 28.8, "S4": 25.7, "S5": 31.5,
         "S6": 31.7, "S7": 28.5, "S8": 23.6, "S9": 20.3}

    def mark_time(self, tag):
        import sys
        print(f"MARK {tag} {self.renderer.time:.3f}", file=sys.stderr)

    def title_card(self, txt, sub=None):
        t = Text(txt, weight=BOLD).scale(0.8)
        s = Text(sub, slant=ITALIC).scale(0.5) if sub else None
        grp = VGroup(t)
        if s is not None:
            s.next_to(t, DOWN, buff=0.35)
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
        r = Text(txt, font_size=23, color=GREY_A).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(r))
        return r

    def construct(self):
        # ---------- 0. Carta de apertura (silenciosa, sin narración) ----------
        l1 = Text("Este video es una síntesis del tema.",
                  weight=BOLD, font_size=30, color=WHITE)
        l2 = Text("De ninguna manera reemplaza el material didáctico",
                  font_size=24, color=GREY_A)
        l3 = Text("ni las clases guiadas por el docente.",
                  font_size=24, color=GREY_A)
        card = VGroup(l1, l2, l3).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(FadeIn(card, shift=UP * 0.2))
        self.wait(4.5)
        self.play(FadeOut(card))

        # ---------- S1. Portada ----------
        self.mark_time("S1")
        self.title_card("La cabecera IP", "Redes · Fundamentos")
        intro = VGroup(
            Text("cada paquete lleva una cabecera:", font_size=25,
                 color=GREY_A),
            Text("quiénes son · hacia dónde van", font_size=25, color=WHITE),
            Text("cuánto aguantan", font_size=25, color=WHITE),
            Text("hoy: campo por campo, la cabecera IPv4", font_size=25,
                 color=ACCENT),
            Text("veinte bytes que cruzan el mundo", font_size=25,
                 color=GREEN),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in intro],
                              lag_ratio=0.15))
        self.wait(self.W["S1"] - 7.0)
        self.play(FadeOut(intro))

        # ---------- S2. ¿Qué es la cabecera IP? ----------
        self.mark_time("S2")
        h = self.section_header("¿Qué es la cabecera IP?")
        cb = code_block(['encapsulación:',
                         '  aplicación  →  datos',
                         '  transporte  →  segmentos',
                         '  red         →  paquetes',
                         ' ',
                         'cabecera IP = 20 bytes fijos',
                         '             antes de los datos',
                         ' ',
                         'cada router la lee para decidir',
                         'el sobre postal del paquete:',
                         '  destino · origen',
                         '  prioridad · cuánto puede viajar'],
                        font_size=19, buff=0.12)
        cb.move_to(UP * 0.5).scale(0.82)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("la cabecera IP es el sobre postal del paquete")
        self.wait(self.W["S2"] - 4.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S3. Versión e IHL ----------
        self.mark_time("S3")
        h = self.section_header("Versión e IHL")
        cb = code_block(['primeros 4 bits  →  versión',
                         '   4 = IPv4   ·   6 = IPv6',
                         ' ',
                         'siguientes 4 bits  →  IHL',
                         '   longitud de la cabecera',
                         '   se mide en palabras de 32 bits',
                         ' ',
                         'IHL mínimo = 5',
                         '   5 x 4 bytes = 20 bytes',
                         'con opciones, el IHL crece',
                         '   el router sabe dónde terminan los datos'],
                        font_size=18, buff=0.12)
        cb.move_to(UP * 0.5).scale(0.82)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("versión = formato · IHL = dónde terminan los 20 bytes")
        self.wait(self.W["S3"] - 4.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S4. Tipo de servicio y longitud total ----------
        self.mark_time("S4")
        h = self.section_header("Tipo de servicio y longitud total")
        cb = code_block(['tipo de servicio:  8 bits',
                         '  hoy: DSCP (marcar prioridad)',
                         '  videollamada viaja antes',
                         '  que una descarga grande',
                         ' ',
                         'longitud total:  16 bits',
                         '  paquete completo:',
                         '  cabecera + datos',
                         ' ',
                         'máximo: 2^16 - 1 = 65535 bytes'],
                        font_size=18, buff=0.12)
        cb.move_to(UP * 0.55).scale(0.82)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("DSCP marca prioridad · la longitud total delimita el paquete")
        self.wait(self.W["S4"] - 4.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S5. Identificación, flags y fragmentación ----------
        self.mark_time("S5")
        h = self.section_header("Identificación, flags y fragmentación")
        cb = code_block(['paquete > MTU del enlace  →  fragmentar',
                         ' ',
                         'identificación:  16 bits',
                         '  nombra al paquete original',
                         '  el destino rearma las piezas',
                         ' ',
                         'flags:',
                         '  DF (don\'t fragment)  prohíbe dividir',
                         '      si no entra → descarta y avisa',
                         '  MF (more fragments)  vienen más piezas',
                         ' ',
                         'desplazamiento: dónde encaja cada una'],
                        font_size=17, buff=0.12)
        cb.move_to(UP * 0.55).scale(0.8)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("identificación + flags + desplazamiento = reensamblado")
        self.wait(self.W["S5"] - 4.4)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S6. TTL ----------
        self.mark_time("S6")
        h = self.section_header("TTL — time to live")
        cb = code_block(['cada paquete nace con un número',
                         '  típico: 64',
                         ' ',
                         'cada router que lo toca  →  resta 1',
                         'llega a 0  →  descartado',
                         '            el router avisa al origen',
                         ' ',
                         'sin TTL, un bucle de rutas',
                         '  (routers que se lo pasan en círculos)',
                         '  viajaría para siempre',
                         ' ',
                         'límite de VIDA (saltos), no de tiempo'],
                        font_size=17, buff=0.12)
        cb.move_to(UP * 0.55).scale(0.8)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("TTL = límite de saltos · corta los bucles de rutas")
        self.wait(self.W["S6"] - 4.4)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S7. Protocolo y checksum ----------
        self.mark_time("S7")
        h = self.section_header("Protocolo y checksum")
        cb = code_block(['protocolo:  ¿quién recibe los datos?',
                         '  6  →  TCP',
                         '  17 →  UDP',
                         ' ',
                         'checksum: protege la cabecera',
                         '  emisor calcula sobre los bytes',
                         '  cada router lo verifica',
                         '  bit dañado → no cuadra → descarta',
                         ' ',
                         'X  solo protege la cabecera',
                         '   los datos: protocolos de transporte'],
                        font_size=17, buff=0.12)
        cb.move_to(UP * 0.55).scale(0.8)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("protocolo entrega adentro · checksum cuida la cabecera")
        self.wait(self.W["S7"] - 4.4)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S8. Origen y destino ----------
        self.mark_time("S8")
        h = self.section_header("Origen y destino")
        cb = code_block(['dirección IP de ORIGEN:    32 bits',
                         'dirección IP de DESTINO:   32 bits',
                         ' ',
                         'DESTINO → ruteo',
                         '  cada router consulta su tabla',
                         '  decide hacia dónde reenviar',
                         ' ',
                         'ORIGEN → respuesta y aviso de errores',
                         ' ',
                         'origen + destino + TTL',
                         '  = el viaje completo de un paquete'],
                        font_size=17, buff=0.12)
        cb.move_to(UP * 0.55).scale(0.8)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("el destino guía el ruteo · el origen permite responder")
        self.wait(self.W["S8"] - 4.4)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S9. Síntesis ----------
        self.mark_time("S9")
        h = self.section_header("Síntesis")
        lines = VGroup(
            Text("el mapa de los veinte bytes:", font_size=22, color=ACCENT),
            Text("versión y longitud (IHL)", font_size=22, color=GREY_A),
            Text("tipo de servicio y longitud total", font_size=22,
                 color=GREY_A),
            Text("identificación · flags · desplazamiento", font_size=22,
                 color=GREY_A),
            Text("TTL que cuenta saltos", font_size=22, color=GREY_A),
            Text("protocolo y checksum que protegen", font_size=22,
                 color=ORANGE),
            Text("origen y destino que dirigen", font_size=22, color=GREY_A),
            Text("Próximo tema: TCP y UDP", font_size=22, color=YELLOW),
        ).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t) for t in lines], lag_ratio=0.15))
        self.wait(self.W["S9"] - 7.0)
        self.play(FadeOut(h), FadeOut(lines))
        self.wait(0.5)
