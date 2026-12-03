# Video educativo animado: Configuración Básica de Switch
# Estilo: mixto con predominio lección (consola IOS, bloques de comando,
#         tarjetas de texto, comparativa, quiz)
# Render: manim -q m -r 854,480 --fps 30 \
#           --media_dir salidas/261202-1628-config_basica_switch/.manim_media \
#         salidas/261202-1628-config_basica_switch/escenas/config_basica_switch.py \
#         ConfigBasicaSwitch 2> salidas/261202-1628-config_basica_switch/marks.log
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
    section_header,
    title_card,
)
from core.diseno import (
    ACCENT,
    C_ERROR,
    C_NEUTRO,
    C_PRIMARIO,
    C_SECUNDARIO,
    CODE_FONT,
)

AZUL = "#58C4DD"
CONSOLA = "#1B1B1B"


def consola(lineas, w=6.6, x=0.0, y=0.0, font=19):
    """Bloque de consola IOS: caja oscura + líneas monoespaciadas.

    La caja se dimensiona desde el texto (mínimo w de ancho): nada desborda.
    """
    from manim import RoundedRectangle, Text

    textos = VGroup(*[Text(ln, font=CODE_FONT, font_size=font,
                           color=linea_color(ln)) for ln in lineas if ln])
    textos.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    ancho = max(w, textos.width + 0.6)
    caja = RoundedRectangle(corner_radius=0.1, width=ancho,
                            height=max(textos.height + 0.45, 0.9),
                            stroke_color=C_SECUNDARIO, stroke_width=1.5,
                            fill_color=CONSOLA, fill_opacity=0.95)
    caja.move_to((x, y, 0))
    textos.move_to(caja)
    return VGroup(caja, textos)


def linea_color(ln):
    """Comandos en blanco; prompt de config global en celeste; comentarios gris."""
    if ln.startswith("!"):
        return C_NEUTRO
    if "(config" in ln or ln.startswith("S1"):
        return AZUL
    return None


class ConfigBasicaSwitch(Scene):
    def construct(self) -> None:
        mark = MarkTime(self)

        # ---------------- S1: apertura (sin audio) ----------------
        titulo = title_card(self, "Configuración Básica de Switch",
                            sub="nombre, contraseñas y banners en Cisco IOS")
        self.wait(4.0)
        self.play(FadeOut(titulo))

        # ---------------- S2: por qué configurar ----------------
        h = section_header(self, "¿Por qué configurar?")
        anon = chip("switch de fábrica\nanónimo · sin contraseñas · sin registro",
                    w=5.2, h=1.0, color=C_ERROR, font=18)
        gana = VGroup(chip("trazabilidad", w=2.6, font=18, color=C_PRIMARIO),
                      chip("control de acceso", w=2.6, font=18, color=C_PRIMARIO),
                      chip("aviso legal", w=2.6, font=18, color=C_PRIMARIO))
        gana.arrange(RIGHT, buff=0.3).shift(DOWN * 1.0)
        anon.shift(UP * 0.8)
        mark.t("S2")
        self.play(FadeIn(anon, shift=UP * 0.2))
        self.play(FadeIn(gana[0]), FadeIn(gana[1]), FadeIn(gana[2]))
        self.wait(34.3)
        self.play(FadeOut(VGroup(h, anon, gana)))

        # ---------------- S3: modos de configuración ----------------
        h = section_header(self, "Los modos de configuración")
        bloq = consola([
            "Switch> enable",
            "Switch# configure terminal",
            "Switch(config)#",
        ], y=0.7)
        etiquetas = VGroup(
            chip("usuario · observa", w=2.6, font=16, color=C_SECUNDARIO),
            chip("privilegiado · administra", w=2.8, font=16, color=ACCENT),
            chip("global · cambia todo", w=2.8, font=16, color=AZUL),
        ).arrange(RIGHT, buff=0.35).shift(DOWN * 1.3)
        mark.t("S3")
        self.play(FadeIn(bloq))
        self.play(FadeIn(etiquetas[0]), FadeIn(etiquetas[1]), FadeIn(etiquetas[2]))
        self.wait(37.0)
        self.play(FadeOut(VGroup(h, bloq, etiquetas)))

        # ---------------- S4: hostname ----------------
        h = section_header(self, "Asignar el nombre")
        bloq = consola([
            "Switch(config)# hostname S1",
            "S1(config)#",
        ], w=5.6, y=0.7)
        por = chip("identidad en logs · sesiones · diagramas", w=5.4, font=18).shift(DOWN * 1.1)
        regla = chip("corto · sin espacios · ubicación y función", w=5.4, font=18,
                     color=C_NEUTRO).shift(DOWN * 2.0)
        mark.t("S4")
        self.play(FadeIn(bloq))
        self.play(FadeIn(por, shift=UP * 0.2), FadeIn(regla, shift=UP * 0.2))
        self.wait(39.7)
        self.play(FadeOut(VGroup(h, bloq, por, regla)))

        # ---------------- S5: contraseñas ----------------
        h = section_header(self, "Las contraseñas")
        bloq = consola([
            "S1(config)# enable secret clase123",
            "S1(config)# line console 0",
            "S1(config-line)# password cisco",
            "S1(config-line)# login",
            "S1(config)# service password-encryption",
        ], w=6.6, y=0.6)
        notas = VGroup(
            chip("secret = hash · protege el modo privilegiado", w=4.9, font=16, color=C_PRIMARIO),
            chip("login activa la petición · sin él nadie la pide", w=4.9, font=16, color=ACCENT),
            chip("ofuscado simple · mejor que texto claro", w=4.9, font=16, color=C_NEUTRO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 1.9)
        mark.t("S5")
        self.play(FadeIn(bloq))
        self.play(FadeIn(notas[0]), run_time=0.4)
        self.play(FadeIn(notas[1]), FadeIn(notas[2]), run_time=0.6)
        self.wait(44.2)
        self.play(FadeOut(VGroup(h, bloq, notas)))

        # ---------------- S6: banner motd ----------------
        h = section_header(self, "El banner MOTD")
        bloq = consola([
            "S1(config)# banner motd #Acceso restringido#",
            "",
            "! aparece ANTES de la petición de contraseña",
        ], w=6.4, y=0.6)
        ok_b = chip("declara restricción y registro · aviso legal", w=5.0, font=17,
                    color=C_PRIMARIO).to_edge(LEFT, buff=0.5).shift(DOWN * 1.4)
        mal = chip("no da la bienvenida: puede leerse como autorización",
                   w=5.0, font=17, color=C_ERROR).to_edge(RIGHT, buff=0.5).shift(DOWN * 1.4)
        mark.t("S6")
        self.play(FadeIn(bloq))
        self.play(FadeIn(ok_b, shift=UP * 0.2), FadeIn(mal, shift=UP * 0.2))
        self.wait(37.7)
        self.play(FadeOut(VGroup(h, bloq, ok_b, mal)))

        # ---------------- S7: verificar y guardar ----------------
        h = section_header(self, "Verificar y guardar")
        bloq = consola([
            "S1# show running-config",
            "S1# copy running-config startup-config",
            "",
            "! running-config vive en RAM",
            "! un reinicio lo borra sin guardar",
        ], w=6.6, y=0.5)
        alerta = chip("sin guardar, todo el trabajo se pierde al reiniciar",
                      w=5.6, font=18, color=C_ERROR).shift(DOWN * 2.0)
        mark.t("S7")
        self.play(FadeIn(bloq))
        self.play(FadeIn(alerta, shift=UP * 0.2))
        self.wait(31.9)
        self.play(FadeOut(VGroup(h, bloq, alerta)))

        # ---------------- S8: quiz (2 preguntas) ----------------
        h = section_header(self, "Quiz · dos preguntas")

        q1 = Text("1. ¿Por qué se prefiere enable secret sobre enable password?",
                  weight=BOLD, font_size=23).shift(UP * 0.9)
        o1 = VGroup(Text("A · secret guarda un hash", font_size=22),
                    Text("B · password es más rápida", font_size=22),
                    Text("C · son equivalentes", font_size=22))
        o1.arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(q1, DOWN, buff=0.5)
        mark.t("S8Q1")
        self.play(Write(q1), FadeIn(o1))
        self.wait(7.5)
        r1 = Text("Respuesta: A — password queda en texto plano legible\n"
                  "dentro de la configuración; secret, no.",
                  font_size=21, color=ACCENT).shift(DOWN * 1.6)
        mark.t("S8A1")
        self.play(FadeIn(r1))
        self.wait(9.2)
        self.play(FadeOut(VGroup(q1, o1, r1)))

        q2 = Text("2. Configuré todo, no guardé: ¿qué pasa al reiniciar?",
                  weight=BOLD, font_size=23).shift(UP * 0.9)
        mark.t("S8Q2")
        self.play(Write(q2))
        self.wait(10.7)
        r2 = Text("Respuesta: se pierde todo — la configuración vive en RAM;\n"
                  "sin copiarla al startup, vuelve al estado de fábrica.",
                  font_size=21, color=ACCENT).shift(DOWN * 1.6)
        mark.t("S8A2")
        self.play(FadeIn(r2))
        self.wait(11.1)
        self.play(FadeOut(VGroup(h, q2, r2)))

        # ---------------- S9: cierre ----------------
        h = section_header(self, "Cierre")
        s1 = Text("modos: > observa · # administra · (config)# cambia", font_size=23).shift(UP * 1.1)
        s2 = Text("nombre · secret · consola · banner", font_size=23, color=ACCENT).shift(ORIGIN)
        s3 = Text("verificar con show run · guardar con copy run start",
                  font_size=23, color=C_NEUTRO).shift(DOWN * 1.1)
        mark.t("S9")
        self.play(Write(s1), Write(s2), FadeIn(s3))
        prox = Text("Próximo tema: direcciones de administración y SSH",
                    slant=ITALIC, font_size=22, color=C_PRIMARIO).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(prox))
        self.wait(27.5)
        self.play(*[FadeOut(m) for m in VGroup(h, s1, s2, s3, prox)])
