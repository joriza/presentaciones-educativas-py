# Video educativo animado: Condicionales y operadores (Python)
# Fuente estricta: entradas/clase-06-condicionales-y-operadores.md
# Render: manim -r 854,480 --fps 30 condicionales_operadores.py CondicionalesOperadores
from manim import (  # type: ignore[import-untyped]  # manim está en el env del proyecto, no en el del LSP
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


class CondicionalesOperadores(Scene):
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

        # ---------- 1. Intro: el semáforo ----------
        self.mark_time("S1")
        self.title_card("Condicionales y operadores",
                        "Python · Unidad 1: Fundamentos")
        intro = VGroup(
            Text("El semáforo decide: si está verde, pasás.", font_size=24,
                 color=GREEN),
            Text("si está rojo, parás; si está amarillo, preparate.",
                 font_size=24, color=GREY_A),
            Text("Tu programa necesita hacer lo mismo.", font_size=24,
                 color=WHITE),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t2, shift=RIGHT * 0.3) for t2 in intro],
                              lag_ratio=0.3))
        self.wait(7.0)
        self.play(FadeOut(intro))
        conds = VGroup(
            Text("Las condiciones son preguntas de sí o no:", font_size=23,
                 color=WHITE),
            Text("el programa las evalúa como True o False.", font_size=23,
                 color=ACCENT),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in conds],
                              lag_ratio=0.3))
        self.wait(6.5)
        self.play(FadeOut(conds))
        goals = VGroup(
            Text("Comparar valores con == != < >", font_size=23),
            Text("Combinar condiciones con and · or · not", font_size=23),
            Text("Decidir con if / elif / else", font_size=23),
            Text("Validar entrada con try/except", font_size=23),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.3) for g in goals],
                              lag_ratio=0.25))
        self.wait(4.6)
        self.play(FadeOut(goals))

        # ---------- 2. Operadores de comparación ----------
        self.mark_time("S2")
        h = self.section_header("Operadores de comparación")
        cb = code_block(['age = 17',
                         ' ',
                         'print(age == 18)    # False (es igual?)',
                         'print(age != 18)    # True  (es distinto?)',
                         'print(age < 18)     # True  (es menor que?)',
                         'print(age >= 18)    # False (es mayor o igual?)'])
        cb.move_to(UP * 0.5).scale(0.85)
        self.play(Create(cb), run_time=1.5)
        rule = self.synth_rule("cada comparación devuelve True o False")
        self.wait(29.3)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- 3. Operadores lógicos ----------
        self.mark_time("S3")
        h = self.section_header("Operadores lógicos: and · or · not")
        cb = code_block(['has_license = True',
                         'age = 20',
                         ' ',
                         '# and: ambas deben ser True',
                         'print(age >= 18 and has_license)  # True',
                         ' ',
                         '# or: al menos una debe ser True',
                         'has_permission = False',
                         'print(age >= 18 or has_permission)  # True',
                         ' ',
                         '# not: invierte el valor',
                         'print(not has_license)  # False'],
                        font_size=18)
        cb.move_to(UP * 0.4).scale(0.85)
        self.play(Create(cb), run_time=1.8)
        rule = self.synth_rule("and exige todas · or alcanza con una · not invierte")
        self.wait(22.0)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- 4. if / elif / else ----------
        self.mark_time("S4")
        h = self.section_header("if / elif / else: la estructura que decide")
        cb = code_block(['age = int(input("Que edad tenes? "))',
                         ' ',
                         'if age >= 18:',
                         '    print("Sos mayor de edad.")',
                         'else:',
                         '    print("Sos menor de edad.")'])
        cb.move_to(UP * 1.0).scale(0.8)
        self.play(Create(cb), run_time=1.5)
        self.wait(15.0)
        self.play(FadeOut(cb))
        cb2 = code_block(['grade = float(input("Nota del examen: "))',
                          ' ',
                          'if grade >= 8:',
                          '    print("Muy bien, aprobaste con excelente.")',
                          'elif grade >= 6:',
                          '    print("Aprobaste.")',
                          'elif grade >= 4:',
                          '    print("Aprobaste con lo justo.")',
                          'else:',
                          '    print("Desaprobaste.")'],
                         font_size=18)
        cb2.move_to(UP * 0.55).scale(0.85)
        self.play(Create(cb2), run_time=1.8)
        rule = self.synth_rule("el orden de los elif importa: el primero True gana")
        self.wait(25.7)
        self.play(FadeOut(h), FadeOut(VGroup(cb2, rule)))

        # ---------- 5. Validación con try/except ----------
        self.mark_time("S5")
        h = self.section_header("Validación con try/except")
        cb = code_block(['while True:',
                         '    try:',
                         '        age = int(input("Edad: "))',
                         '        break  # sale del while si la conversion salio bien',
                         '    except ValueError:',
                         '        print("Eso no es un numero entero; intenta de nuevo.")',
                         ' ',
                         'if age >= 18:',
                         '    print("Mayor de edad.")',
                         'else:',
                         '    print("Menor de edad.")'],
                        font_size=17)
        cb.move_to(UP * 0.45).scale(0.85)
        self.play(Create(cb), run_time=1.8)
        rule = self.synth_rule("int() con letras lanza ValueError: se atrapa y se vuelve a pedir")
        self.wait(25.5)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- 6. Práctica guiada: clasificador_notas.py ----------
        self.mark_time("S6")
        h = self.section_header("Práctica guiada: clasificador_notas.py")
        cb = code_block(['# Clasifica una nota numerica en categorias',
                         'while True:',
                         '    try:',
                         '        grade = float(input("Ingresa la nota (0 a 10): "))',
                         '        if grade >= 0 and grade <= 10:',
                         '            break',
                         '        else:',
                         '            print("La nota debe estar entre 0 y 10.")',
                         '    except ValueError:',
                         '        print("Eso no es un numero; intenta de nuevo.")',
                         ' ',
                         'if grade >= 9:',
                         '    category = "Excelente"',
                         'elif grade >= 7:',
                         '    category = "Bueno"',
                         'elif grade >= 5:',
                         '    category = "Regular"',
                         'elif grade >= 3:',
                         '    category = "Insuficiente"',
                         'else:',
                         '    category = "Malo"',
                         ' ',
                         'print(f"Nota: {grade:.1f} — Categoria: {category}")'],
                        font_size=14, buff=0.10)
        cb.move_to(UP * 0.95).scale(0.56)
        self.play(Create(cb), run_time=2.0)
        out = code_block(['Ingresa la nota (0 a 10): 8.5',
                          'Nota: 8.5 — Categoria: Bueno',
                          ' ',
                          'Ingresa la nota (0 a 10): once',
                          'Eso no es un numero; intenta de nuevo.',
                          'Ingresa la nota (0 a 10): 11',
                          'La nota debe estar entre 0 y 10.',
                          'Ingresa la nota (0 a 10): 4',
                          'Nota: 4.0 — Categoria: Insuficiente'],
                         font_size=14)
        out.move_to(DOWN * 1.85).scale(0.5)
        out_lbl = Text("salida esperada", font_size=13, color=GREEN).next_to(
            out, LEFT, buff=0.2)
        self.play(FadeIn(out, shift=UP * 0.2), FadeIn(out_lbl))
        rule = self.synth_rule("primero validar (0 a 10), después clasificar con elif")
        self.wait(31.7)
        self.play(FadeOut(h), FadeOut(VGroup(cb, out, out_lbl, rule)))

        # ---------- 7. Ejercicio independiente: bisiesto.py ----------
        self.mark_time("S7")
        h = self.section_header("Ejercicio independiente: bisiesto.py")
        task = VGroup(
            Text("Pedí un año (entero positivo) y decidí si es bisiesto:",
                 font_size=22, color=WHITE),
            Text("divisible por 4 y no por 100, o divisible por 400",
                 font_size=22, color=GREY_A),
            Text("Validá con try/except · mostrá con f-string", font_size=22,
                 color=GREEN),
            Text("pista: anio % 4 == 0", font_size=22, color=ACCENT),
        ).arrange(DOWN, buff=0.28).move_to(UP * 0.9)
        self.play(LaggedStart(*[FadeIn(t2, shift=RIGHT * 0.3) for t2 in task],
                              lag_ratio=0.3))
        self.wait(25.0)
        self.play(FadeOut(task))
        ext = VGroup(
            Text("Extensiones:", font_size=21, weight=BOLD, color=ACCENT),
            Text("tres números: el mayor sin usar max()", font_size=19,
                 color=GREY_A),
            Text("día de la semana: número 1..7 → if/elif/else", font_size=19,
                 color=GREY_A),
            Text("calculadora simple: + - * / y validá la división por cero",
                 font_size=19, color=GREY_A),
        ).arrange(DOWN, buff=0.25).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(e, shift=RIGHT * 0.3) for e in ext],
                              lag_ratio=0.25))
        rule = self.synth_rule("condiciones compuestas con and / or")
        self.wait(1.5)
        self.play(FadeOut(h), FadeOut(VGroup(ext, rule)))

        # ---------- 8. Cierre ----------
        self.mark_time("S8")
        h = self.section_header("Qué te llevás")
        lines = VGroup(
            Text("Las comparaciones devuelven True o False", font_size=22,
                 color=WHITE),
            Text("and exige todas True · or alcanza con una", font_size=22,
                 color=ACCENT),
            Text("if / elif / else elige qué bloque ejecutar", font_size=22,
                 color=WHITE),
            Text("el orden de los elif importa", font_size=22, color=ORANGE),
            Text("try/except ValueError evita el crasheo", font_size=22,
                 color=GREEN),
            Text("Próximo tema: bucles for y while", font_size=22, color=YELLOW),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.2))
        self.wait(28.0)
        self.play(FadeOut(h), FadeOut(lines))
        self.wait(0.5)
