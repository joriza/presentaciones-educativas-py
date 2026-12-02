# Video educativo animado: Bucles for y while (Python)
# Fuente estricta: odd/tasks/guion-bucles-for-while.md (T1)
# Render: manim -r 854,480 --fps 30 bucles_for_while.py BuclesForWhile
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


class BuclesForWhile(Scene):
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
        self.title_card("Bucles for y while",
                        "Python · Unidad 1: Fundamentos")
        intro = VGroup(
            Text("Los bucles convierten tareas repetitivas", font_size=25,
                 color=WHITE),
            Text("en una sola instrucción.", font_size=25, color=WHITE),
            Text('hoy: el "for" y el "while"', font_size=25, color=ACCENT),
            Text("cuándo usar cada uno y cómo evitar", font_size=25,
                 color=GREY_A),
            Text("el error más clásico: el bucle infinito", font_size=25,
                 color=ORANGE),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t2, shift=RIGHT * 0.3) for t2 in intro],
                              lag_ratio=0.25))
        self.wait(12.0)
        self.play(FadeOut(intro))

        # ---------- S2. ¿Por qué bucles? ----------
        self.mark_time("S2")
        h = self.section_header("¿Por qué bucles?")
        cb = code_block(['print(1)',
                         'print(2)',
                         'print(3)',
                         '# ... y así hasta 10: diez líneas',
                         '# con 100 números: cien líneas',
                         '# del 1 al 1000: inviable'],
                        font_size=19)
        cb.move_to(UP * 1.0).scale(0.8)
        self.play(Create(cb), run_time=1.5)
        self.wait(15.0)
        self.play(FadeOut(cb))
        cb2 = code_block(['# la acción se escribe UNA vez',
                          'for numero in range(1, 11):',
                          '    print(numero)'],
                         font_size=20)
        cb2.move_to(UP * 0.5).scale(0.85)
        self.play(Create(cb2), run_time=1.5)
        rule = self.synth_rule(
            "una sola línea reemplaza a todas las demás")
        self.wait(12.0)
        self.play(FadeOut(h), FadeOut(VGroup(cb2, rule)))

        # ---------- S3. for con range ----------
        self.mark_time("S3")
        h = self.section_header("for con range")
        cb = code_block(['for i in range(1, 11):',
                         '    print(i)',
                         ' ',
                         '# genera: 1, 2, 3, ... hasta 10',
                         '# el límite final (11) queda EXCLUIDO',
                         '# range llega hasta uno menos'],
                        font_size=19)
        cb.move_to(UP * 0.6).scale(0.85)
        self.play(Create(cb), run_time=1.8)
        self.wait(19.5)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("En cada vuelta la variable i toma", font_size=23,
                 color=WHITE),
            Text("el siguiente valor de la secuencia.", font_size=23,
                 color=WHITE),
            Text("El cuerpo, indentado como con los condicionales,",
                 font_size=23, color=GREY_A),
            Text("se ejecuta con ese valor.", font_size=23, color=GREY_A),
            Text("Cuando la secuencia se agota, el bucle termina solo.",
                 font_size=23, color=ACCENT),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.25))
        rule = self.synth_rule("range(1, 11) va de 1 a 10: el extremo no se incluye")
        self.wait(10.5)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S4. Recorrer listas ----------
        self.mark_time("S4")
        h = self.section_header('Recorrer listas con "for"')
        cb = code_block(['frutas = ["manzana", "banana", "naranja"]',
                         ' ',
                         'for fruta in frutas:',
                         '    print(fruta)'],
                        font_size=19)
        cb.move_to(UP * 0.9).scale(0.85)
        self.play(Create(cb), run_time=1.5)
        self.wait(13.5)
        self.play(FadeOut(cb))
        steps = VGroup(
            Text("vuelta 1: fruta vale manzana", font_size=23, color=WHITE),
            Text("vuelta 2: fruta vale banana", font_size=23, color=WHITE),
            Text("vuelta 3: fruta vale naranja", font_size=23, color=WHITE),
            Text("sin índices ni contar nada:", font_size=23, color=GREY_A),
            Text("el lenguaje recorre solo", font_size=23, color=ACCENT),
            Text("el uso más idiomático del for: colecciones",
                 font_size=23, color=GREEN),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(s2, shift=RIGHT * 0.3) for s2 in steps],
                              lag_ratio=0.25))
        rule = self.synth_rule("for elemento in coleccion: es la forma natural")
        self.wait(14.5)
        self.play(FadeOut(h), FadeOut(VGroup(steps, rule)))

        # ---------- S5. while ----------
        self.mark_time("S5")
        h = self.section_header("while: repetir mientras la condición sea verdadera")
        cb = code_block(['contador = 1           # inicializar ANTES',
                         ' ',
                         'while contador <= 10:   # condición',
                         '    print(contador)',
                         '    contador += 1       # actualizar DENTRO'],
                        font_size=19)
        cb.move_to(UP * 0.85).scale(0.85)
        self.play(Create(cb), run_time=1.8)
        self.wait(16.0)
        self.play(FadeOut(cb))
        flow = VGroup(
            Text("Antes de cada vuelta se evalúa la condición:",
                 font_size=23, color=WHITE),
            Text("si es verdadera, se ejecuta el cuerpo y se vuelve a preguntar",
                 font_size=21, color=GREY_A),
            Text("si es falsa, se sale del bucle", font_size=23, color=GREY_A),
            Text("la variable la manejamos nosotros:", font_size=23,
                 color=ORANGE),
            Text("sin actualizar el contador, la condición nunca cambia",
                 font_size=21, color=ORANGE),
            Text("... y el bucle no termina nunca", font_size=23,
                 color=ACCENT),
        ).arrange(DOWN, buff=0.26).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(f2, shift=RIGHT * 0.3) for f2 in flow],
                              lag_ratio=0.25))
        rule = self.synth_rule("inicializar antes · evaluar en cada vuelta · actualizar dentro")
        self.wait(11.0)
        self.play(FadeOut(h), FadeOut(VGroup(flow, rule)))

        # ---------- S6. for vs while ----------
        self.mark_time("S6")
        h = self.section_header("¿Cuándo usar cada uno?")
        forcase = VGroup(
            Text('"for": cantidad conocida de antemano', font_size=23,
                 color=ACCENT),
            Text("diez vueltas · los elementos de una lista", font_size=21,
                 color=GREY_A),
            Text("más corto y más claro", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.26)
        whilecase = VGroup(
            Text('"while": la condición se decide al momento', font_size=23,
                 color=ORANGE),
            Text('repetir hasta que el usuario escriba "salir"', font_size=21,
                 color=GREY_A),
            Text("hasta que un valor llegue a cero", font_size=21,
                 color=GREY_A),
        ).arrange(DOWN, buff=0.26)
        whilecase.next_to(forcase, DOWN, buff=0.55)
        panel = VGroup(forcase, whilecase).move_to(UP * 0.6)
        self.play(LaggedStart(
            *[FadeIn(m, shift=RIGHT * 0.3) for m in [*forcase, *whilecase]],
            lag_ratio=0.2))
        self.wait(18.0)
        self.play(FadeOut(panel))
        rule = self.synth_rule("cantidad conocida → for · condición en el momento → while")
        self.wait(13.0)
        self.play(FadeOut(h), FadeOut(rule))

        # ---------- S7. break y continue ----------
        self.mark_time("S7")
        h = self.section_header("break y continue")
        cb = code_block(['# break: corta el bucle completo',
                         'for elemento in lista:',
                         '    if elemento == buscado:',
                         '        encontrado = True',
                         '        break   # no seguir buscando',
                         ' ',
                         '# continue: salta solo esta vuelta',
                         'for i in range(1, 11):',
                         '    if i % 2 == 0:',
                         '        continue    # solo pasan los impares'],
                        font_size=17, buff=0.11)
        cb.move_to(UP * 0.7).scale(0.8)
        self.play(Create(cb), run_time=2.0)
        self.wait(16.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("break: sale inmediatamente, aunque queden vueltas",
                 font_size=23, color=ORANGE),
            Text("continue: salta la vuelta actual y pasa a la siguiente",
                 font_size=23, color=ACCENT),
            Text("con cualquiera de los dos, el código que sigue", font_size=23,
                 color=GREY_A),
            Text("dentro del bucle, en esa vuelta, no se ejecuta",
                 font_size=23, color=GREY_A),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.25))
        rule = self.synth_rule("break corta todo · continue salta una vuelta")
        self.wait(15.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S8. Errores típicos ----------
        self.mark_time("S8")
        h = self.section_header("Errores típicos")
        cb = code_block(['# 1: el bucle infinito',
                         'contador = 1',
                         'while contador <= 10:',
                         '    print(contador)',
                         '    # falta: contador += 1',
                         ' ',
                         '# 2: el error de uno ("off by one")',
                         '# range(1, 10) NO llega al 10',
                         '# para llegar al 10: range(1, 11)'],
                        font_size=17, buff=0.11)
        cb.move_to(UP * 0.7).scale(0.8)
        self.play(Create(cb), run_time=1.8)
        self.wait(15.0)
        self.play(FadeOut(cb))
        rule = self.synth_rule("range nunca incluye su extremo superior: memorizalo")
        self.wait(13.5)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S9. Síntesis ----------
        self.mark_time("S9")
        h = self.section_header("Síntesis")
        lines = VGroup(
            Text('cantidad conocida de repeticiones → "for"', font_size=22,
                 color=ACCENT),
            Text("con range o sobre la colección", font_size=22,
                 color=GREY_A),
            Text('condición evaluada en el momento → "while"', font_size=22,
                 color=ORANGE),
            Text("contador inicializado antes y actualizado dentro",
                 font_size=22, color=GREY_A),
            Text("programa que no responde → ¿bucle infinito?",
                 font_size=22, color=WHITE),
            Text("Próximo tema: funciones", font_size=22, color=YELLOW),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.2))
        self.wait(21.0)
        self.play(FadeOut(h), FadeOut(lines))
        self.wait(0.5)
