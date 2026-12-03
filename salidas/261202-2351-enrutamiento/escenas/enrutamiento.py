# Video educativo animado: Conceptos de Enrutamiento / Tablas de Ruteo
# Estilo: mixto con predominio esquema (topología, tabla de ruteo dibujada,
#         recorrido de un paquete) + consola show ip route
# Render: manim -q m -r 854,480 --fps 30 \
#           --media_dir salidas/261202-2351-enrutamiento/.manim_media \
#         salidas/261202-2351-enrutamiento/escenas/enrutamiento.py \
#         Enrutamiento 2> salidas/261202-2351-enrutamiento/marks.log
# Sincronización: MarkTime emite "MARK <tag> <t>" a stderr AL INICIO de cada
#   sección; NO eliminar (referencia de adelay de scripts/mezclar.py).

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from manim import (
    BOLD,
    DOWN,
    ITALIC,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
    FadeIn,
    FadeOut,
    Scene,
    Text,
    VGroup,
    Write,
)

from core.componentes import (
    MarkTime,
    chip,
    packet,
    section_header,
    title_card,
)
from core.diseno import (
    ACCENT,
    C_ADVERTENCIA,
    C_ERROR,
    C_NEUTRO,
    C_PRIMARIO,
    C_SECUNDARIO,
    CODE_FONT,
)

AZUL = "#58C4DD"
VERDE = "#4CAF50"
CONSOLA = "#1B1B1B"


def consola(lineas, w=6.8, x=0.0, y=0.0, font=17):
    """Bloque de consola IOS; la caja se dimensiona desde el texto."""
    from manim import RoundedRectangle

    textos = VGroup(*[Text(ln, font=CODE_FONT, font_size=font,
                           color=color_de_linea(ln)) for ln in lineas if ln])
    textos.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    ancho = max(w, textos.width + 0.6)
    caja = RoundedRectangle(corner_radius=0.1, width=ancho,
                            height=max(textos.height + 0.45, 0.9),
                            stroke_color=C_SECUNDARIO, stroke_width=1.5,
                            fill_color=CONSOLA, fill_opacity=0.95)
    caja.move_to((x, y, 0))
    textos.move_to(caja)
    return VGroup(caja, textos)


def color_de_linea(ln):
    if ln[:2] in ("C ", "S ", "O ", "R ", "D ") or ln.startswith("Gateway"):
        return ACCENT
    return None


class Enrutamiento(Scene):
    def construct(self) -> None:
        mark = MarkTime(self)

        # ---------------- S1: apertura (sin audio) ----------------
        titulo = title_card(self, "Conceptos de Enrutamiento",
                            sub="cómo piensa un router: la tabla de ruteo")
        self.wait(4.0)
        self.play(FadeOut(titulo))

        # Carta de aviso silenciosa (obligatoria: REPLICA-VIDEO-EDUCATIVO.md)
        aviso = Text("Este video es una síntesis del tema.\n"
                     "No reemplaza el material didáctico ni las clases\n"
                     "guiadas por el docente.",
                     font_size=24, color=C_NEUTRO).move_to(ORIGIN)
        self.play(FadeIn(aviso, shift=UP * 0.2))
        self.wait(5.0)
        self.play(FadeOut(aviso))

        # ---------------- S2: el problema del router ----------------
        h = section_header(self, "El problema del router")
        paq = packet(color=ACCENT, side=0.4).shift(LEFT * 3.0).shift(UP * 0.5)
        lbl = Text("¿por dónde salgo?", font_size=22).next_to(paq, DOWN, buff=0.3)
        salidas = VGroup(chip("internet", w=2.2, font=16, color=C_PRIMARIO),
                         chip("sucursal", w=2.2, font=16, color=C_PRIMARIO),
                         chip("otra área", w=2.2, font=16, color=C_PRIMARIO))
        salidas.arrange(RIGHT, buff=0.3).shift(DOWN * 1.2)
        mark.t("S2")
        self.play(FadeIn(paq), Write(lbl))
        self.play(FadeIn(salidas[0]), FadeIn(salidas[1]), FadeIn(salidas[2]))
        self.wait(42.3)
        self.play(FadeOut(VGroup(h, paq, lbl, salidas)))

        # ---------------- S3: qué es una ruta ----------------
        h = section_header(self, "Qué es una ruta")
        datos = VGroup(
            chip("destino\nred + máscara", w=2.9, h=1.0, font=16, color=ACCENT),
            chip("next hop\na quién entregar", w=2.9, h=1.0, font=16, color=C_PRIMARIO),
            chip("interfaz\npor dónde sale", w=2.9, h=1.0, font=16, color=C_PRIMARIO),
            chip("métrica\ncuán buena es", w=2.9, h=1.0, font=16, color=C_ADVERTENCIA),
        ).arrange(RIGHT, buff=0.25).shift(UP * 0.6)
        idea = chip("el router no piensa: consulta", w=4.2, font=18,
                    color=C_NEUTRO).shift(DOWN * 1.4)
        mark.t("S3")
        self.play(FadeIn(datos[0]), FadeIn(datos[1]))
        self.play(FadeIn(datos[2]), FadeIn(datos[3]))
        self.play(FadeIn(idea, shift=UP * 0.2))
        self.wait(36.4)
        self.play(FadeOut(VGroup(h, datos, idea)))

        # ---------------- S4: la tabla y sus códigos ----------------
        h = section_header(self, "La tabla de ruteo · show ip route")
        bloq = consola([
            "Gateway of last resort is not set",
            "C    10.1.1.0/24 is directly connected, Fa0/0",
            "S    0.0.0.0/0 [1/0] via 203.0.113.1",
            "R    10.2.0.0/16 [120/1] via 10.1.1.2",
            "O    10.3.4.0/24 [110/20] via 10.1.1.3",
            "D    10.4.0.0/16 [90/2195456] via 10.1.1.4",
        ], w=7.4, y=0.6)
        codigos = VGroup(
            chip("C · conectada (0)", w=2.3, font=15, color=ACCENT),
            chip("S · estática (1)", w=2.3, font=15, color=C_PRIMARIO),
            chip("R/O/D · dinámicas", w=2.6, font=15, color=C_SECUNDARIO),
        ).arrange(RIGHT, buff=0.25).shift(DOWN * 2.1)
        mark.t("S4")
        self.play(FadeIn(bloq))
        self.play(FadeIn(codigos[0]), FadeIn(codigos[1]), FadeIn(codigos[2]))
        self.wait(41.5)
        self.play(FadeOut(VGroup(h, bloq, codigos)))

        # ---------------- S5: mejor ruta ----------------
        h = section_header(self, "Cómo se elige la mejor ruta")
        f1 = chip("1 · longest prefix match\nla máscara más larga gana", w=4.6, h=1.0,
                  font=16, color=ACCENT).shift(UP * 1.4)
        f2 = chip("2 · distancia administrativa\nconfianza en el origen", w=4.6, h=1.0,
                  font=16, color=C_PRIMARIO).shift(ORIGIN)
        f3 = chip("3 · métrica\ncosto según el protocolo", w=4.6, h=1.0,
                  font=16, color=C_SECUNDARIO).shift(DOWN * 1.4)
        mark.t("S5")
        self.play(FadeIn(f1, shift=DOWN * 0.2))
        self.play(FadeIn(f2, shift=DOWN * 0.2))
        self.play(FadeIn(f3, shift=DOWN * 0.2))
        self.wait(38.0)
        self.play(FadeOut(VGroup(h, f1, f2, f3)))

        # ---------------- S6: recorrido de un paquete ----------------
        h = section_header(self, "Recorrido: 10.0.2.5")
        bloq = consola([
            "C    10.1.1.0/24 ...      ! no coincide",
            "O    10.3.4.0/24 ...      ! no coincide",
            "S    10.0.0.0/8 ...       ! coincide",
            "D    10.0.2.0/24 ...      ! coincide · GANA (más larga)",
        ], w=7.2, y=0.7)
        salida = chip("sale hacia el next hop de la /24", w=4.6, font=17,
                      color=VERDE).shift(DOWN * 1.5)
        sin = chip("sin coincidencia → descarta + ICMP inalcanzable",
                   w=5.2, font=17, color=C_ERROR).shift(DOWN * 2.3)
        mark.t("S6")
        self.play(FadeIn(bloq))
        self.play(FadeIn(salida, shift=UP * 0.2), FadeIn(sin, shift=UP * 0.2))
        self.wait(43.2)
        self.play(FadeOut(VGroup(h, bloq, salida, sin)))

        # ---------------- S7: estáticas vs dinámicas ----------------
        h = section_header(self, "Estáticas vs dinámicas")
        e = chip("estáticas · control total\nno se adaptan solas", w=4.4, h=1.0,
                 font=16, color=C_PRIMARIO).to_edge(LEFT, buff=0.6).shift(UP * 0.7)
        d = chip("dinámicas · aprenden solas\nreaccionan a cambios (complejas)",
                 w=4.6, h=1.0, font=16, color=ACCENT).to_edge(RIGHT, buff=0.6).shift(UP * 0.7)
        mixto = chip("en la práctica conviven: dinámico al centro,\n"
                     "estáticas y default en los bordes",
                     w=5.4, h=1.0, font=16, color=C_NEUTRO).shift(DOWN * 1.3)
        mark.t("S7")
        self.play(FadeIn(e, shift=RIGHT * 0.3), FadeIn(d, shift=LEFT * 0.3))
        self.play(FadeIn(mixto, shift=UP * 0.2))
        self.wait(37.7)
        self.play(FadeOut(VGroup(h, e, d, mixto)))

        # ---------------- S8: quiz (2 preguntas) ----------------
        h = section_header(self, "Quiz · dos preguntas")

        q1 = Text("1. ¿/8 y /24 alcanzan el destino: ¿cuál gana?",
                  weight=BOLD, font_size=24).shift(UP * 0.9)
        o1 = VGroup(Text("A · la /8, por ser más confiable", font_size=22),
                    Text("B · la /24, por ser más específica", font_size=22),
                    Text("C · se balancean", font_size=22))
        o1.arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(q1, DOWN, buff=0.5)
        mark.t("S8Q1")
        self.play(Write(q1), FadeIn(o1))
        self.wait(10.5)
        r1 = Text("Respuesta: B — primero gana el longest prefix match,\n"
                  "sin importar el origen de la ruta.",
                  font_size=21, color=ACCENT).shift(DOWN * 1.6)
        mark.t("S8A1")
        self.play(FadeIn(r1))
        self.wait(9.3)
        self.play(FadeOut(VGroup(q1, o1, r1)))

        q2 = Text("2. Ninguna entrada coincide: ¿qué hace el router?",
                  weight=BOLD, font_size=24).shift(UP * 0.9)
        mark.t("S8Q2")
        self.play(Write(q2))
        self.wait(10.0)
        r2 = Text("Respuesta: descarta el paquete y avisa con ICMP\n"
                  "destino inalcanzable; por eso existe la ruta por defecto.",
                  font_size=21, color=ACCENT).shift(DOWN * 1.6)
        mark.t("S8A2")
        self.play(FadeIn(r2))
        self.wait(9.1)
        self.play(FadeOut(VGroup(h, q2, r2)))

        # ---------------- S9: cierre ----------------
        h = section_header(self, "Cierre")
        s1 = Text("la tabla de ruteo es la brújula del router:", font_size=23).shift(UP * 1.1)
        s2 = Text("destino → next hop → interfaz → métrica", font_size=23, color=ACCENT).shift(ORIGIN)
        s3 = Text("longest match · confianza · costo — o default",
                  font_size=23, color=C_NEUTRO).shift(DOWN * 1.1)
        mark.t("S9")
        self.play(Write(s1), Write(s2), FadeIn(s3))
        prox = Text("Próximo tema: rutas estáticas y default route en configuración",
                    slant=ITALIC, font_size=21, color=C_PRIMARIO).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(prox))
        self.wait(28.5)
        self.play(*[FadeOut(m) for m in VGroup(h, s1, s2, s3, prox)])
