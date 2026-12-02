# Video educativo animado: Sistema binario y direccionamiento de red
# Fuente estricta: odd/tasks/guion-sistema-binario.md (T1)
# Render: manim -r 854,480 --fps 30 sistema_binario_direccionamiento.py SistemaBinarioDireccionamiento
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


class SistemaBinarioDireccionamiento(Scene):
    # Ventanas = audio (TTS+DSP) + ~1.5s
    W = {"S1": 20.0, "S2": 25.7, "S3": 32.6, "S4": 26.0, "S5": 31.8,
         "S6": 36.3, "S7": 33.1, "S8": 29.4, "S9": 24.3}

    def mark_time(self, tag):
        import sys
        print(f"MARK {tag} {self.renderer.time:.3f}", file=sys.stderr)

    def title_card(self, txt, sub=None):
        t = Text(txt, weight=BOLD).scale(0.85)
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
        self.title_card("Sistema binario y direccionamiento de red",
                        "Redes · Fundamentos")
        intro = VGroup(
            Text("detrás de cada dirección IP hay números binarios",
                 font_size=25, color=GREY_A),
            Text("treinta y dos ceros y unos", font_size=25, color=WHITE),
            Text("que las computadoras sí entienden", font_size=25,
                 color=ACCENT),
            Text("hoy bajamos a ese nivel:", font_size=25, color=GREEN),
            Text("el sistema binario", font_size=25, color=GREEN),
            Text("qué es una IP · la máscara de subred", font_size=25,
                 color=GREY_A),
            Text("cuántos hosts tiene una red", font_size=25, color=GREY_A),
        ).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in intro],
                              lag_ratio=0.15))
        self.wait(self.W["S1"] - 7.0)
        self.play(FadeOut(intro))

        # ---------- S2. ¿Por qué binario? ----------
        self.mark_time("S2")
        h = self.section_header("¿Por qué binario?")
        cb = code_block(['estados físicos:  tensión / sin tensión',
                         '                 1     /   0',
                         ' ',
                         '1 bit   = un dígito binario',
                         '1 byte  = 8 bits',
                         'rango de un byte:  0 a 255',
                         ' ',
                         '2^8 = 256 valores  →  todo en redes',
                         '                    viene en grupos de 8'],
                        font_size=19, buff=0.12)
        cb.move_to(UP * 0.6).scale(0.82)
        self.play(Create(cb), run_time=2.0)
        rule = self.synth_rule("el bit es la unidad · el byte, el paquete natural de las redes")
        self.wait(self.W["S2"] - 4.0)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S3. De binario a decimal ----------
        self.mark_time("S3")
        h = self.section_header("De binario a decimal")
        cb = code_block(['posición → potencia de 2 (derecha a izquierda)',
                         '128   64   32   16   8   4   2   1',
                         ' 1    1    0    0    0   0   0   0',
                         ' ',
                         '11000000 = 128 + 64 = 192',
                         ' ',
                         'regla:  bit encendido → suma su potencia',
                         '        bit apagado   → suma 0'],
                        font_size=18, buff=0.12)
        cb.move_to(UP * 0.6).scale(0.82)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("encendido suma su potencia · apagado suma cero")
        self.wait(self.W["S3"] - 4.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S4. La dirección IP ----------
        self.mark_time("S4")
        h = self.section_header("La dirección IP")
        cb = code_block(['IPv4 = 32 bits  →  4 octetos en decimal',
                         ' ',
                         '192 . 168 . 1 . 10',
                         '11000000 . 10101000 . 00000001 . 00001010',
                         ' ',
                         'cada octeto:  0 a 255  (8 bits)',
                         ' ',
                         'rol 1: identifica la RED del equipo',
                         'rol 2: identifica al EQUIPO en esa red'],
                        font_size=17, buff=0.11)
        cb.move_to(UP * 0.6).scale(0.82)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("la IP habla dos idiomas: decimal para nosotros, bits para la máquina")
        self.wait(self.W["S4"] - 4.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S5. Máscara de subred ----------
        self.mark_time("S5")
        h = self.section_header("Máscara de subred")
        cb = code_block(['255 . 255 . 255 . 0',
                         '11111111 . 11111111 . 11111111 . 00000000',
                         ' ←────── red ──────→  ←── host ──→',
                         ' ',
                         '24 unos  →  se escribe  /24',
                         ' ',
                         'IP + máscara separan:  porción de RED | porción de HOST'],
                        font_size=17, buff=0.12)
        cb.move_to(UP * 0.7).scale(0.82)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("unos = red · ceros = host · /24 = 24 bits de red")
        self.wait(self.W["S5"] - 4.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S6. Red, broadcast y hosts ----------
        self.mark_time("S6")
        h = self.section_header("Red, broadcast y hosts")
        cb = code_block(['IP 192.168.1.37  +  máscara /24',
                         ' ',
                         'dirección de RED:      192.168.1.0    (host en 0s)',
                         'dirección de BROADCAST: 192.168.1.255 (host en 1s)',
                         'hosts útiles: entre medio',
                         ' ',
                         'hosts = 2^(bits de host) - 2',
                         '      = 2^8 - 2 = 256 - 2 = 254'],
                        font_size=17, buff=0.12)
        cb.move_to(UP * 0.7).scale(0.82)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("red y broadcast están reservadas · nunca se asignan a equipos")
        self.wait(self.W["S6"] - 4.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S7. Rangos privados ----------
        self.mark_time("S7")
        h = self.section_header("Rangos privados")
        cb = code_block(['RFC 1918 — direcciones privadas',
                         ' ',
                         '10.0.0.0      a  10.255.255.255',
                         '172.16.0.0    a  172.31.255.255',
                         '192.168.0.0   a  192.168.255.255',
                         ' ',
                         'no salen a internet → el router las traduce con NAT',
                         'por eso tu red de casa empieza en 192.168'],
                        font_size=17, buff=0.12)
        cb.move_to(UP * 0.7).scale(0.82)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule("privada adentro · NAT traduce hacia afuera")
        self.wait(self.W["S7"] - 4.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S8. Errores típicos ----------
        self.mark_time("S8")
        h = self.section_header("Errores típicos")
        cb = code_block(['X  confundir la máscara con la IP',
                         '     la máscara no identifica a nadie:',
                         '     solo separa red de host',
                         ' ',
                         'X  asignar como host la dirección de red',
                         '     o la de broadcast → están RESERVADAS',
                         ' ',
                         'X  "/24" = 24 hosts',
                         '     la barra cuenta bits de RED, no de host:',
                         '     hosts = 2^(32-24) - 2 = 254'],
                        font_size=17, buff=0.11)
        cb.move_to(UP * 0.55).scale(0.8)
        self.play(Create(cb), run_time=2.2)
        rule = self.synth_rule('"/24" son bits de red — los hosts salen de restar')
        self.wait(self.W["S8"] - 4.4)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S9. Síntesis ----------
        self.mark_time("S9")
        h = self.section_header("Síntesis")
        lines = VGroup(
            Text("convertí los octetos con potencias de dos",
                 font_size=22, color=ACCENT),
            Text("bits de red = los unos de la máscara",
                 font_size=22, color=GREY_A),
            Text("dirección de red = host en ceros", font_size=22,
                 color=GREY_A),
            Text("broadcast = host en unos", font_size=22, color=GREY_A),
            Text("hosts útiles = 2^(bits de host) - 2", font_size=22,
                 color=ORANGE),
            Text("con esto, cualquier subred se calcula a mano",
                 font_size=22, color=GREEN),
            Text("Próximo tema: el modelo OSI", font_size=22, color=YELLOW),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t) for t in lines], lag_ratio=0.2))
        self.wait(self.W["S9"] - 6.0)
        self.play(FadeOut(h), FadeOut(lines))
        self.wait(0.5)
