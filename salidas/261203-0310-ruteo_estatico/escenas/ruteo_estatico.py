# Video educativo animado: Ruteo Estático — configuración y verificación
# Estilo: mixto con predominio esquema (topología de routers, consola CLI,
#         tarjetas de variantes, quiz en bloque)
# Render: manim -r 854,480 --fps 30 --media_dir salidas/261203-0310-ruteo_estatico/.manim_media \
#           salidas/261203-0310-ruteo_estatico/escenas/ruteo_estatico.py \
#           RuteoEstatico 2> salidas/261203-0310-ruteo_estatico/marks.log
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
    Line,
    Scene,
    Text,
    VGroup,
    Write,
)

from core.componentes import (
    MarkTime,
    chip,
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

CONSOLA = "#1B1B1B"


def consola(lineas, w=6.8, x=0.0, y=0.0, font=17):
    """Bloque de consola IOS; la caja se dimensiona desde el texto."""
    from manim import RoundedRectangle

    textos = VGroup(*[Text(ln, font=CODE_FONT, font_size=font)
                      for ln in lineas if ln])
    textos.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    ancho = max(w, textos.width + 0.6)
    caja = RoundedRectangle(corner_radius=0.1, width=ancho,
                            height=max(textos.height + 0.45, 0.9),
                            stroke_color=C_SECUNDARIO, stroke_width=1.5,
                            fill_color=CONSOLA, fill_opacity=0.95)
    caja.move_to((x, y, 0))
    textos.move_to(caja)
    return VGroup(caja, textos)


def router(nombre, x=0.0, y=0.0, color=C_PRIMARIO):
    """Cajita de router con etiqueta (diagrama de topología)."""
    from manim import RoundedRectangle

    caja = RoundedRectangle(corner_radius=0.12, width=1.1, height=0.7,
                            stroke_color=color, stroke_width=2.5,
                            fill_color=color, fill_opacity=0.25)
    caja.move_to((x, y, 0))
    t = Text(nombre, weight=BOLD, font_size=26, color=color).move_to(caja)
    return VGroup(caja, t)


def red_lbl(txt, color=ACCENT):
    """Etiqueta de red para el diagrama."""
    return Text(txt, font=CODE_FONT, font_size=17, color=color)


class RuteoEstatico(Scene):
    def construct(self) -> None:
        mark = MarkTime(self)

        # ---------------- S1: apertura (sin audio) ----------------
        titulo = title_card(self, "Ruteo Estático",
                            sub="configuración de rutas y verificación de alcance")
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

        # ---------------- S2: por qué rutas estáticas ----------------
        h = section_header(self, "Por qué rutas estáticas")
        cuando = VGroup(
            chip("red chica y estable", w=3.2, font=17, color=C_PRIMARIO),
            chip("camino único y predecible", w=3.4, font=17, color=C_PRIMARIO),
            chip("bordes de una red dinámica", w=3.4, font=17, color=C_PRIMARIO),
        ).arrange(DOWN, buff=0.25).shift(UP * 0.9)
        mano = chip("rutas cargadas a mano · una línea por destino",
                    w=4.8, font=17, color=ACCENT).shift(DOWN * 0.6)
        precio = chip("si la topología cambia, la ruta no se entera sola",
                      w=5.4, font=17, color=C_ADVERTENCIA).shift(DOWN * 1.6)
        mark.t("S2")
        self.play(FadeIn(cuando[0]), FadeIn(cuando[1]))
        self.play(FadeIn(cuando[2]), FadeIn(mano, shift=UP * 0.2))
        self.play(FadeIn(precio, shift=UP * 0.2))
        self.wait(38.0)
        self.play(FadeOut(VGroup(h, cuando, mano, precio)))

        # ---------------- S3: la sintaxis ip route ----------------
        h = section_header(self, "La sintaxis · ip route")
        bloq = consola([
            "Router(config)# ip route <red> <máscara> <next-hop|interfaz>",
            "Router(config)# ip route 192.168.2.0 255.255.255.0 10.0.0.2",
        ], w=7.6, y=1.1, font=16)
        piezas = VGroup(
            chip("red de destino\n192.168.2.0", w=2.8, h=0.9, font=16, color=ACCENT),
            chip("máscara\n255.255.255.0", w=2.8, h=0.9, font=16, color=ACCENT),
            chip("next hop\nel vecino que sigue", w=2.8, h=0.9, font=16, color=C_PRIMARIO),
            chip("interfaz de salida\npor dónde sale", w=2.8, h=0.9, font=16, color=C_PRIMARIO),
        ).arrange(RIGHT, buff=0.25).shift(DOWN * 0.7)
        nota = chip("una línea, una ruta · código S en la tabla", w=4.6, font=17,
                    color=C_NEUTRO).shift(DOWN * 2.1)
        mark.t("S3")
        self.play(FadeIn(bloq))
        self.play(FadeIn(piezas[0]), FadeIn(piezas[1]))
        self.play(FadeIn(piezas[2]), FadeIn(piezas[3]))
        self.play(FadeIn(nota, shift=UP * 0.2))
        self.wait(43.5)
        self.play(FadeOut(VGroup(h, bloq, piezas, nota)))

        # ---------------- S4: variantes (default y flotantes) ----------------
        h = section_header(self, "Variantes · default y flotantes")
        dflt = chip("default\nip route 0.0.0.0 0.0.0.0 <next-hop>\natrapa cualquier destino desconocido\n→ la típica ruta hacia internet",
                    w=6.4, h=1.6, font=16, color=C_PRIMARIO).shift(UP * 1.2)
        flot = chip("flotante\nuna estática normal tiene AD 1\ncon AD mayor (ej. 90) queda como respaldo\n→ entra solo si la principal cae",
                    w=6.4, h=1.6, font=16, color=C_ADVERTENCIA).shift(DOWN * 0.4)
        nh = chip("next hop → búsqueda recursiva\ninterfaz de salida → lo decide de una\nmultipunto → se prefiere next hop",
                  w=5.4, h=1.3, font=15, color=C_NEUTRO).shift(DOWN * 2.2)
        mark.t("S4")
        self.play(FadeIn(dflt, shift=DOWN * 0.2))
        self.play(FadeIn(flot, shift=DOWN * 0.2))
        self.play(FadeIn(nh, shift=UP * 0.2))
        self.wait(54.5)
        self.play(FadeOut(VGroup(h, dflt, flot, nh)))

        # ---------------- S5: ejemplo sobre topología ----------------
        h = section_header(self, "Ejemplo completo · 2 routers")

        # Topología: R1 -- 10.0.0.0/30 -- R2, LANs colgando
        r1 = router("R1", x=-3.2, y=0.3)
        r2 = router("R2", x=3.2, y=0.3)
        enlace = Line(r1.get_right(), r2.get_left(), stroke_width=2.5,
                      color=C_SECUNDARIO)
        wan = red_lbl("10.0.0.0/30").next_to(enlace, UP, buff=0.15)
        lan1 = chip("LAN 192.168.1.0/24", w=2.6, font=14, color=ACCENT)
        lan1.next_to(r1, DOWN, buff=0.5)
        lin1 = Line(r1.get_bottom(), lan1.get_top(), stroke_width=2,
                    color=C_SECUNDARIO)
        lan2 = chip("LAN 192.168.2.0/24", w=2.6, font=14, color=ACCENT)
        lan2.next_to(r2, DOWN, buff=0.5)
        lin2 = Line(r2.get_bottom(), lan2.get_top(), stroke_width=2,
                    color=C_SECUNDARIO)
        topo = VGroup(r1, r2, enlace, wan, lan1, lin1, lan2, lin2)
        topo.shift(UP * 1.0)

        cfg = consola([
            "R1(config)# ip route 192.168.2.0 255.255.255.0 10.0.0.2",
            "R2(config)# ip route 192.168.1.0 255.255.255.0 10.0.0.1",
        ], w=7.6, y=-1.3, font=16)
        ojo = chip("el ruteo es bidireccional: cada router necesita la vuelta",
                   w=5.8, font=16, color=C_ERROR).shift(DOWN * 2.6)
        mark.t("S5")
        self.play(FadeIn(r1), FadeIn(r2), FadeIn(enlace), FadeIn(wan))
        self.play(FadeIn(lan1), FadeIn(lin1), FadeIn(lan2), FadeIn(lin2))
        self.play(FadeIn(cfg, shift=UP * 0.2))
        self.play(FadeIn(ojo, shift=UP * 0.2))
        self.wait(75.0)
        self.play(FadeOut(VGroup(h, topo, cfg, ojo)))

        # ---------------- S6: verificación ----------------
        h = section_header(self, "Verificación · show ip route")
        bloq = consola([
            "R1# show ip route",
            "C    10.0.0.0/30 is directly connected, Se0/0/0",
            "C    192.168.1.0/24 is directly connected, Fa0/0",
            "S    192.168.2.0/24 [1/0] via 10.0.0.2",
            "S*   0.0.0.0/0 [1/0] via 203.0.113.1",
        ], w=7.4, y=0.9, font=16)
        prueba = VGroup(
            chip("ping · punta a punta\nLAN origen → LAN destino", w=3.4, h=0.9,
                 font=15, color=C_PRIMARIO),
            chip("traceroute · salto por salto\ndonde se corta, está el problema", w=3.6, h=0.9,
                 font=15, color=ACCENT),
        ).arrange(RIGHT, buff=0.3).shift(DOWN * 1.4)
        tabla = chip("show running-config | section ip route → qué se escribió",
                     w=5.6, font=15, color=C_NEUTRO).shift(DOWN * 2.5)
        mark.t("S6")
        self.play(FadeIn(bloq))
        self.play(FadeIn(prueba[0]), FadeIn(prueba[1]))
        self.play(FadeIn(tabla, shift=UP * 0.2))
        self.wait(41.0)
        self.play(FadeOut(VGroup(h, bloq, prueba, tabla)))

        # ---------------- S7: cuando la ruta no alcanza ----------------
        h = section_header(self, "Cuando la ruta no alcanza")
        f1 = chip("next hop inalcanzable\nel IOS no la instala (o la marca inválida)\nverificar que exista ruta hacia el next hop",
                  w=6.0, h=1.1, font=15, color=C_ERROR).shift(UP * 1.4)
        f2 = chip("interfaz de salida cae\nla ruta desaparece de la tabla\nel tráfico deja de salir",
                  w=6.0, h=1.1, font=15, color=C_ERROR).shift(ORIGIN)
        f3 = chip("ruta mal escrita\nred o máscara equivocada: el router obedece\nel error está en el dedo, no en el protocolo",
                  w=6.0, h=1.1, font=15, color=C_ADVERTENCIA).shift(DOWN * 1.4)
        mark.t("S7")
        self.play(FadeIn(f1, shift=DOWN * 0.2))
        self.play(FadeIn(f2, shift=DOWN * 0.2))
        self.play(FadeIn(f3, shift=DOWN * 0.2))
        self.wait(50.0)
        self.play(FadeOut(VGroup(h, f1, f2, f3)))

        # ---------------- S8: quiz (2 preguntas) ----------------
        h = section_header(self, "Quiz · dos preguntas")

        q1 = Text("1. ¿Qué configuro para alcanzar cualquier destino\n"
                  "desconocido a través del proveedor?",
                  weight=BOLD, font_size=22).shift(UP * 0.9)
        mark.t("S8Q1")
        self.play(Write(q1))
        self.wait(9.5)
        r1 = Text("Respuesta: la ruta por defecto\n"
                  "ip route 0.0.0.0 0.0.0.0 <next hop del proveedor>\n"
                  "la /0 que atrapa todo lo demás.",
                  font_size=20, color=ACCENT).shift(DOWN * 1.4)
        mark.t("S8A1")
        self.play(FadeIn(r1))
        self.wait(11.5)
        self.play(FadeOut(VGroup(q1, r1)))

        q2 = Text("2. show ip route muestra mi ruta estática,\n"
                  "pero el ping de la LAN A a la LAN B falla. ¿Qué verifico?",
                  weight=BOLD, font_size=22).shift(UP * 0.9)
        mark.t("S8Q2")
        self.play(Write(q2))
        self.wait(9.9)
        r2 = Text("Respuesta: la ruta de vuelta en el otro router\n"
                  "y el alcance real: ping punta a punta\n"
                  "y traceroute para ubicar el salto donde se corta.",
                  font_size=20, color=ACCENT).shift(DOWN * 1.4)
        mark.t("S8A2")
        self.play(FadeIn(r2))
        self.wait(8.7)
        self.play(FadeOut(VGroup(h, q2, r2)))

        # ---------------- S9: cierre ----------------
        h = section_header(self, "Cierre")
        s1 = Text("ruteo estático = una línea por destino:", font_size=23).shift(UP * 1.1)
        s2 = Text("ip route · red · máscara · next hop o interfaz de salida",
                  font_size=23, color=ACCENT).shift(ORIGIN)
        s3 = Text("default para lo desconocido · flotantes para respaldo",
                  font_size=23, color=C_NEUTRO).shift(DOWN * 1.1)
        mark.t("S9")
        self.play(Write(s1), Write(s2), FadeIn(s3))
        prox = Text("Próximo tema: protocolos de ruteo dinámico",
                    slant=ITALIC, font_size=21, color=C_PRIMARIO).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(prox))
        self.wait(30.2)
        self.play(*[FadeOut(m) for m in VGroup(h, s1, s2, s3, prox)])
