# Video educativo animado: Funciones y ámbito local (Python)
# Fuente estricta: odd/tasks/guion-funciones-ambito-local.md (T1)
# Render: manim -r 854,480 --fps 30 funciones_ambito_local.py FuncionesAmbitoLocal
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


class FuncionesAmbitoLocal(Scene):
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
        self.title_card("Funciones y ámbito local",
                        "Python · Unidad 1: Fundamentos")
        intro = VGroup(
            Text("todo lo anterior vivió suelto en el programa",
                 font_size=25, color=GREY_A),
            Text("las funciones empaquetan instrucciones bajo un nombre",
                 font_size=25, color=WHITE),
            Text("se reutilizan mil veces", font_size=25, color=ACCENT),
            Text("y AISLAN sus variables del resto del código:",
                 font_size=25, color=ACCENT),
            Text("el ámbito local", font_size=25, color=GREEN),
            Text("definirlas, pasarles datos, recibir resultados",
                 font_size=25, color=GREY_A),
            Text("sin ensuciar el programa principal", font_size=25,
                 color=GREEN),
        ).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t2, shift=RIGHT * 0.3) for t2 in intro],
                              lag_ratio=0.15))
        self.wait(16.5)
        self.play(FadeOut(intro))

        # ---------- S2.S2 ¿Por qué funciones? ----------
        self.mark_time("S2")
        h = self.section_header("¿Por qué funciones?")
        cb = code_block(['total1 = precio1 * cant1   # venta A',
                         'total2 = precio2 * cant2   # venta B',
                         '# ... repetido en cinco lugares',
                         ' ',
                         '# mañana cambia la fórmula:',
                         '# hay que corregir CINCO lugares'],
                        font_size=19)
        cb.move_to(UP * 0.8).scale(0.85)
        self.play(Create(cb), run_time=2.0)
        self.wait(11.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("una función resuelve eso:", font_size=23, color=WHITE),
            Text("el cálculo se escribe UNA VEZ", font_size=23, color=ACCENT),
            Text("con un nombre que describe lo que hace",
                 font_size=23, color=GREY_A),
            Text("cada lugar que lo necesita lo llama", font_size=23,
                 color=GREY_A),
            Text("menos duplicación, menos errores", font_size=23,
                 color=GREEN),
            Text("código que se lee como frases:", font_size=23, color=WHITE),
            Text("calcular_total · validar_edad · mostrar_menu",
                 font_size=23, color=GREEN),
        ).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        rule = self.synth_rule("escribe una vez, llama donde haga falta")
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.3) for m in note],
                              lag_ratio=0.15))
        self.wait(14.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S3.S3 Definir y llamar ----------
        self.mark_time("S3")
        h = self.section_header("Definir y llamar")
        cb = code_block(['# definir con def: guardar, NO ejecutar',
                         'def saludar():',
                         '    print("Hola")',
                         ' ',
                         '# llamar con paréntesis: SÍ ejecuta',
                         'saludar()'],
                        font_size=20)
        cb.move_to(UP * 0.8).scale(0.85)
        self.play(Create(cb), run_time=2.0)
        self.wait(11.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("def + nombre + paréntesis + dos puntos",
                 font_size=23, color=WHITE),
            Text("el cuerpo va indentado, como todo bloque",
                 font_size=23, color=GREY_A),
            Text("definir GUARDA la función, no la ejecuta",
                 font_size=23, color=ACCENT),
            Text("solo se ejecuta cuando la llamamos:", font_size=23,
                 color=GREY_A),
            Text("nombre + paréntesis", font_size=23, color=ACCENT),
            Text("sin paréntesis, pá-i-ton la menciona", font_size=23,
                 color=ORANGE),
            Text("como objeto — no la ejecuta", font_size=23, color=ORANGE),
        ).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        rule = self.synth_rule("def guarda · nombre() ejecuta")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.15))
        self.wait(14.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S4.S4 Parámetros y argumentos ----------
        self.mark_time("S4")
        h = self.section_header("Parámetros y argumentos")
        cb = code_block(['# definición: PARÁMETROS',
                         'def saludar(nombre):',
                         '    print("Hola", nombre)',
                         ' ',
                         '# llamada: ARGUMENTOS',
                         'saludar("Ana")            # por posición',
                         'saludar(nombre="Ana")     # por nombre'],
                        font_size=19, buff=0.12)
        cb.move_to(UP * 0.8).scale(0.82)
        self.play(Create(cb), run_time=2.0)
        self.wait(14.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("parámetros: las variables que reciben entradas",
                 font_size=23, color=WHITE),
            Text("en la definición → parámetros", font_size=23,
                 color=ACCENT),
            Text("en la llamada → argumentos", font_size=23, color=ACCENT),
            Text("por posición o por nombre", font_size=23, color=GREY_A),
            Text("por nombre es más claro con varios", font_size=23,
                 color=GREY_A),
            Text("y pueden tener VALORES POR DEFECTO:", font_size=23,
                 color=ORANGE),
            Text("si la llamada no los manda, se usa el declarado",
                 font_size=23, color=ORANGE),
        ).arrange(DOWN, buff=0.25).move_to(ORIGIN)
        rule = self.synth_rule("def f(p) / f(a): parámetro en la definición, argumento en la llamada")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.15))
        self.wait(14.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S5.S5 Valores de retorno ----------
        self.mark_time("S5")
        h = self.section_header("Valores de retorno")
        cb = code_block(['def calcular_total(precio, cantidad):',
                         '    return precio * cantidad',
                         ' ',
                         'total = calcular_total(100, 3)',
                         '# la llamada se reemplaza por el valor',
                         ' ',
                         'def solo_mostrar():',
                         '    print("algo")   # sin return → None'],
                        font_size=18, buff=0.12)
        cb.move_to(UP * 0.8).scale(0.82)
        self.play(Create(cb), run_time=2.0)
        self.wait(12.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("return devuelve el resultado", font_size=23, color=WHITE),
            Text("la llamada se reemplaza, en ese lugar,", font_size=23,
                 color=ACCENT),
            Text("por el valor que devuelve", font_size=23, color=ACCENT),
            Text("sin return devuelve None:", font_size=23, color=GREY_A),
            Text("útil para acciones que solo muestran,", font_size=23,
                 color=GREY_A),
            Text("no para cálculos", font_size=23, color=GREY_A),
            Text("¡ojo! return además TERMINA la función ahí",
                 font_size=23, color=ORANGE),
        ).arrange(DOWN, buff=0.25).move_to(ORIGIN)
        rule = self.synth_rule("return precio * cantidad → la llamada vale ese valor")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.15))
        self.wait(13.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S6.S6 Ámbito local ----------
        self.mark_time("S6")
        h = self.section_header("Ámbito local")
        cb = code_block(['def venta_a():',
                         '    total = 100   # local de venta_a',
                         '    return total',
                         ' ',
                         'def venta_b():',
                         '    total = 250   # OTRA total, local de venta_b',
                         '    return total',
                         ' ',
                         '# al salir de la llamada, la local muere'],
                        font_size=17, buff=0.11)
        cb.move_to(UP * 0.85).scale(0.8)
        self.play(Create(cb), run_time=2.2)
        self.wait(15.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("el concepto central: el ÁMBITO", font_size=23,
                 color=ACCENT),
            Text("cada variable creada dentro es LOCAL:", font_size=23,
                 color=WHITE),
            Text("existe solo durante la llamada", font_size=23,
                 color=GREY_A),
            Text("dos totales = dos variables distintas, no se pisan",
                 font_size=23, color=GREEN),
            Text("las globales se pueden LEER desde adentro",
                 font_size=23, color=GREY_A),
            Text("crear una local igual nombrada no toca la global:",
                 font_size=23, color=ORANGE),
            Text("la sombra local vive solo dentro", font_size=23,
                 color=ORANGE),
        ).arrange(DOWN, buff=0.25).move_to(ORIGIN)
        rule = self.synth_rule("aislamiento = funciones seguras de reutilizar")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.15))
        self.wait(15.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S7.S7 Regla de oro ----------
        self.mark_time("S7")
        h = self.section_header("Regla de oro del diseño")
        cb = code_block(['# lo que NECESITA, entra por parámetros',
                         'def descuento(precio, porcentaje):',
                         '    return precio * (1 - porcentaje / 100)',
                         ' ',
                         '# NO modificar globales desde adentro:',
                         '# acopla el código (cambio oculto la rompe)'],
                        font_size=18, buff=0.12)
        cb.move_to(UP * 0.8).scale(0.82)
        self.play(Create(cb), run_time=2.0)
        self.wait(11.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("lo que la función necesita → parámetros",
                 font_size=23, color=ACCENT),
            Text("lo que produce → return", font_size=23, color=ACCENT),
            Text("tocar globales desde adentro funciona,", font_size=23,
                 color=GREY_A),
            Text("pero ACOPLA el código", font_size=23, color=ORANGE),
            Text("cualquier cambio en la global puede romperla",
                 font_size=23, color=ORANGE),
            Text("sin que se vea", font_size=23, color=ORANGE),
            Text("entradas → salidas: se prueban y entienden solas",
                 font_size=23, color=GREEN),
        ).arrange(DOWN, buff=0.25).move_to(ORIGIN)
        rule = self.synth_rule("entradas por parámetros · salidas por return")
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.15))
        self.wait(13.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S8.S8 Errores típicos ----------
        self.mark_time("S8")
        h = self.section_header("Errores típicos")
        cb = code_block(['def procesar():',
                         '    resultado = 42',
                         ' ',
                         'procesar()',
                         'print(resultado)  # X NameError',
                         '# la local murió al salir',
                         ' ',
                         'saludar   # X sin paréntesis: no ejecuta nada',
                         'saludar() # OK así sí se ejecuta'],
                        font_size=17, buff=0.11)
        cb.move_to(UP * 0.6).scale(0.8)
        self.play(Create(cb), run_time=2.2)
        self.wait(14.5)
        rule = self.synth_rule('"no hace nada"? revisá si falta la llamada')
        self.wait(7.5)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S9.S9 Síntesis ----------
        self.mark_time("S9")
        h = self.section_header("Síntesis")
        lines = VGroup(
            Text("def define · los paréntesis ejecutan", font_size=22,
                 color=ACCENT),
            Text("las entradas entran por parámetros", font_size=22,
                 color=GREY_A),
            Text("el resultado sale por return", font_size=22, color=GREY_A),
            Text("todo lo creado dentro es LOCAL:", font_size=22,
                 color=ORANGE),
            Text("nace con la llamada y muere al salir",
                 font_size=22, color=ORANGE),
            Text("entradas y salidas claras → piezas reutilizables",
                 font_size=22, color=GREEN),
            Text("Próximo tema: módulos y paquetes", font_size=22,
                 color=YELLOW),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.2))
        self.wait(22.5)
        self.play(FadeOut(h), FadeOut(lines))
        self.wait(0.5)
