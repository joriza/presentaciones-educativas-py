# Video educativo animado: Diccionarios (Python)
# Fuente estricta: odd/tasks/guion-diccionarios.md (T1)
# Render: manim -r 854,480 --fps 30 diccionarios.py Diccionarios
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


class Diccionarios(Scene):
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

        # ---------- S1.S1 Portada ----------
        self.mark_time("S1")
        self.title_card("Diccionarios",
                        "Python · Unidad 1: Fundamentos")
        intro = VGroup(
            Text("las listas guardan valores por posición",
                 font_size=25, color=GREY_A),
            Text("los diccionarios los guardan por NOMBRE",
                 font_size=25, color=ACCENT),
            Text("cada dato tiene una etiqueta natural:", font_size=25,
                 color=WHITE),
            Text("la edad de una persona, el precio de un producto,",
                 font_size=25, color=GREY_A),
            Text("la nota de un alumno", font_size=25, color=GREY_A),
            Text("crear, acceder, modificar y recorrer, sin trampas",
                 font_size=25, color=GREEN),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t2, shift=RIGHT * 0.3) for t2 in intro],
                              lag_ratio=0.2))
        self.wait(14.0)
        self.play(FadeOut(intro))

        # ---------- S2.S2 ¿Qué es un diccionario? ----------
        self.mark_time("S2")
        h = self.section_header("¿Qué es un diccionario?")
        cb = code_block(['# pares clave-valor, entre llaves',
                         'agenda = {',
                         '  "nombre": "Ana",',
                         '  "edad": 22,',
                         '  "ciudad": "Mendoza",',
                         '}'],
                        font_size=19)
        cb.move_to(UP * 0.8).scale(0.85)
        self.play(Create(cb), run_time=2.0)
        self.wait(9.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("cada clave apunta a su valor:", font_size=23,
                 color=WHITE),
            Text("nombre → Ana · edad → 22 · ciudad → Mendoza",
                 font_size=23, color=GREY_A),
            Text("la clave es una ETIQUETA:", font_size=23, color=ACCENT),
            Text("no importa el orden, importa el nombre", font_size=23,
                 color=GREY_A),
            Text("no hay posiciones 0, 1, 2:", font_size=23, color=ORANGE),
            Text("el acceso es directo por clave", font_size=23,
                 color=ORANGE),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        rule = self.synth_rule("diccionario: clave única → valor · acceso por nombre")
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.3) for m in note],
                              lag_ratio=0.2))
        self.wait(11.5)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S3.S3 Acceder por clave ----------
        self.mark_time("S3")
        h = self.section_header("Acceder por clave")
        cb = code_block(['agenda["nombre"]',
                         '# → "Ana"',
                         ' ',
                         '# clave única: la última pisa a la anterior',
                         'agenda["edad"] = 23   # sobrescribe'],
                        font_size=19)
        cb.move_to(UP * 0.8).scale(0.85)
        self.play(Create(cb), run_time=1.8)
        self.wait(7.5)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("leemos con la clave entre corchetes", font_size=23,
                 color=WHITE),
            Text("las claves son ÚNICAS:", font_size=23, color=ACCENT),
            Text("si hay dos entradas con la misma clave,", font_size=23,
                 color=GREY_A),
            Text("solo queda una", font_size=23, color=GREY_A),
            Text("también son mutables:", font_size=23, color=ORANGE),
            Text("asignar sobre una clave existente la cambia",
                 font_size=23, color=ORANGE),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        rule = self.synth_rule("agenda[clave] → valor directo, sin posiciones")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.2))
        self.wait(8.5)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S4.S4 Agregar y modificar ----------
        self.mark_time("S4")
        h = self.section_header("Agregar y modificar")
        cb = code_block(['# nueva clave: se crea',
                         'agenda["teléfono"] = 2615551234',
                         ' ',
                         '# clave existente: se sobrescribe',
                         'agenda["edad"] = 23',
                         ' ',
                         '# copia real (igualar NO copia)',
                         'copia = agenda.copy()'],
                        font_size=19, buff=0.12)
        cb.move_to(UP * 0.7).scale(0.8)
        self.play(Create(cb), run_time=2.0)
        self.wait(9.5)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("no hay método especial para agregar:", font_size=23,
                 color=WHITE),
            Text("la asignación por clave hace las dos cosas",
                 font_size=23, color=ACCENT),
            Text("¡ojo! igualar un diccionario a otro NO copia",
                 font_size=23, color=ORANGE),
            Text("dos nombres sobre la misma estructura", font_size=23,
                 color=ORANGE),
            Text("para copia real: el método .copy()", font_size=23,
                 color=GREEN),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        rule = self.synth_rule("agenda[clave_nueva] = valor → crear o sobrescribir")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.2))
        self.wait(10.5)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S5.S5 Métodos principales ----------
        self.mark_time("S5")
        h = self.section_header("Métodos principales")
        cb = code_block(['agenda.get("nombre")',
                         '# → "Ana" · si no existe: lo que pidamos',
                         '#   o None si no pasamos nada',
                         'agenda.keys()    # las claves',
                         'agenda.values()  # los valores',
                         'agenda.items()   # pares como tuplas'],
                        font_size=18, buff=0.12)
        cb.move_to(UP * 0.9).scale(0.85)
        self.play(Create(cb), run_time=2.0)
        self.wait(11.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("get no rompe si la clave no existe:", font_size=23,
                 color=WHITE),
            Text("devuelve el valor por defecto (o None)",
                 font_size=23, color=GREY_A),
            Text("items devuelve pares: clave y valor juntos",
                 font_size=23, color=ACCENT),
            Text("con estos cuatro ya se puede trabajar", font_size=23,
                 color=GREY_A),
            Text("un diccionario completo sin tocar índices",
                 font_size=23, color=GREEN),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        rule = self.synth_rule("get · keys · values · items: el kit completo")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.2))
        self.wait(10.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S6.S6 Recorrer un diccionario ----------
        self.mark_time("S6")
        h = self.section_header("Recorrer un diccionario")
        cb = code_block(['for clave, valor in agenda.items():',
                         '  print(clave, valor)',
                         ' ',
                         '# vuelta 1: clave="nombre" valor="Ana"',
                         '# vuelta 2: clave="edad"   valor=22'],
                        font_size=18, buff=0.12)
        cb.move_to(UP * 0.9).scale(0.85)
        self.play(Create(cb), run_time=2.0)
        self.wait(9.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("el for de los bucles + items", font_size=23,
                 color=WHITE),
            Text("cada vuelta entrega un par (tupla)", font_size=23,
                 color=ACCENT),
            Text("pá-i-ton lo desempaqueta en dos variables",
                 font_size=23, color=GREY_A),
            Text("mismo desempaquetado de tuplas de siempre",
                 font_size=23, color=GREY_A),
            Text("solo claves → recorran keys()", font_size=23,
                 color=ORANGE),
            Text("solo valores → recorran values()", font_size=23,
                 color=ORANGE),
        ).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        rule = self.synth_rule("for clave, valor in agenda.items():")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.2))
        self.wait(8.7)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S7.S7 Eliminar y verificar ----------
        self.mark_time("S7")
        h = self.section_header("Eliminar y verificar")
        cb = code_block(['del agenda["ciudad"]',
                         'valor = agenda.pop("teléfono")',
                         ' ',
                         'if "teléfono" in agenda:',
                         '  # verificar ANTES de usar'],
                        font_size=19, buff=0.13)
        cb.move_to(UP * 0.9).scale(0.85)
        self.play(Create(cb), run_time=1.8)
        self.wait(9.5)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("del elimina · pop elimina y DEVUELVE", font_size=23,
                 color=WHITE),
            Text('el operador "in" verifica si la clave existe',
                 font_size=23, color=ACCENT),
            Text("verificación en TIEMPO CONSTANTE:", font_size=23,
                 color=GREEN),
            Text("diez o diez mil contactos, tarda lo mismo",
                 font_size=23, color=GREY_A),
            Text("gran ventaja frente a buscar en una lista",
                 font_size=23, color=GREY_A),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        rule = self.synth_rule('"clave in agenda" → tiempo constante, O(1)')
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.2))
        self.wait(8.5)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S8.S8 Errores típicos ----------
        self.mark_time("S8")
        h = self.section_header("Errores típicos")
        cb = code_block(['# 1: KeyError',
                         'agenda["dirección"]  # X no existe',
                         ' ',
                         '# defensa A: verificar con in',
                         '# defensa B: get con valor por defecto',
                         'agenda.get("dirección", "sin dato")',
                         ' ',
                         '# 2: creer que hay orden de posición  # X',
                         'sorted(agenda.keys())  # si el orden importa'],
                        font_size=17, buff=0.11)
        cb.move_to(UP * 0.6).scale(0.8)
        self.play(Create(cb), run_time=2.0)
        self.wait(14.0)
        rule = self.synth_rule("clave inexistente → KeyError · usá get o in")
        self.wait(8.0)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S9.S9 Síntesis ----------
        self.mark_time("S9")
        h = self.section_header("Síntesis")
        lines = VGroup(
            Text("un diccionario mapea claves únicas a valores",
                 font_size=22, color=ACCENT),
            Text("acceso directo por nombre · mutabilidad como las listas",
                 font_size=22, color=GREY_A),
            Text("búsqueda en tiempo constante", font_size=22,
                 color=GREEN),
            Text("acceso seguro: get con valor por defecto", font_size=22,
                 color=ORANGE),
            Text("recorrido: items con el for de dos variables",
                 font_size=22, color=GREY_A),
            Text("Próximo tema: funciones", font_size=22, color=YELLOW),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.2))
        self.wait(18.0)
        self.play(FadeOut(h), FadeOut(lines))
        self.wait(0.5)
