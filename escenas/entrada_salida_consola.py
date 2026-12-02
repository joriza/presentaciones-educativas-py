# Video educativo animado: Entrada y salida por consola (Python)
# Fuente estricta: entradas/clase-05-entrada-y-salida-por-consola.md
# Render: manim -r 854,480 --fps 30 entrada_salida_consola.py EntradaSalidaConsola
from manim import (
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


def code_block(lines, width=None, font_size=21):
    """Monospace code block with dark panel, left-aligned.

    Never pass empty-string lines to Text: blank lines are skipped but
    counted for panel height.
    """
    items = [Text(line, font=CODE, font_size=font_size) if line.strip() else None
             for line in lines]
    placed = VGroup()
    prev = None
    for it in items:
        if it is None:
            continue
        if prev is not None:
            it.next_to(prev, DOWN, buff=0.13, aligned_edge=LEFT)
        placed.add(it)
        prev = it
    txt = placed
    txt.move_to(ORIGIN)
    w = width if width else max(t.width for t in txt) + 0.6
    h = len(lines) * (0.34 * font_size / 21) + 0.5
    panel = RoundedRectangle(corner_radius=0.08, width=w, height=h,
                             fill_color="#1e1e2e", fill_opacity=0.95,
                             stroke_color=GREY_B, stroke_width=1)
    panel.move_to(txt.get_center())
    return VGroup(panel, txt)


class EntradaSalidaConsola(Scene):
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

        # ---------- 1. Intro: el programa que escucha ----------
        self.mark_time("S1")
        self.title_card("Entrada y salida por consola",
                        "Python · Unidad 1: Fundamentos")
        intro = VGroup(
            Text("Hasta ahora el programa hablaba pero no escuchaba.",
                 font_size=24, color=WHITE),
            Text("Es como un recepcionista que dice siempre la misma frase",
                 font_size=24, color=GREY_A),
            Text("sin preguntar tu nombre.", font_size=24, color=GREY_A),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t2, shift=RIGHT * 0.3) for t2 in intro],
                              lag_ratio=0.3))
        self.wait(4.0)
        self.play(FadeOut(intro))
        goals = VGroup(
            Text("Leer datos con input()", font_size=23),
            Text("Convertir texto a número: int() · float()", font_size=23),
            Text("Armar mensajes con f-strings", font_size=23),
            Text("Formato numérico en pantalla", font_size=23),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.3) for g in goals],
                              lag_ratio=0.25))
        self.wait(5.5)
        self.play(FadeOut(goals))

        # ---------- 2. Leer datos con input() ----------
        self.mark_time("S2")
        h = self.section_header("Leer datos con input()")
        cb = code_block(['# input() siempre devuelve str',
                         'name = input("Como te llamas? ")',
                         'print("Hola,")',
                         'print(name)'])
        cb.move_to(UP * 0.9).scale(0.9)
        self.play(Create(cb), run_time=1.2)
        out = code_block(['Como te llamas? Martina',
                          'Hola,',
                          'Martina'])
        out.move_to(DOWN * 1.15).scale(0.75)
        out_lbl = Text("consola", font_size=16, color=GREEN).next_to(
            out, LEFT, buff=0.3)
        self.play(FadeIn(out, shift=UP * 0.2), FadeIn(out_lbl))
        rule = self.synth_rule(
            "input() siempre devuelve texto (str), tipee lo que tipee")
        self.wait(7.2)
        self.play(FadeOut(h), FadeOut(VGroup(cb, out, out_lbl, rule)))

        # ---------- 3. Convertir tipos: int() y float() ----------
        self.mark_time("S3")
        h = self.section_header("Convertir tipos: int() y float()")
        cb = code_block(['age_text = input("Cuantos anios tenes? ")',
                         'age = int(age_text)   # convierte "17" -> 17',
                         'next_year = age + 1',
                         'print("El anio que viene vas a tener:")',
                         'print(next_year)'])
        cb.move_to(UP * 0.9).scale(0.85)
        self.play(Create(cb), run_time=1.5)
        trap = Text('la trampa: int("diecisiete") lanza ValueError',
                    font_size=21, color=ORANGE).move_to(DOWN * 1.0)
        trap2 = Text("lo vemos con try/except más adelante · por ahora, tipeá bien",
                     font_size=18, color=GREY_A).next_to(trap, DOWN, buff=0.2)
        self.play(FadeIn(trap, shift=UP * 0.2), FadeIn(trap2))
        rule = self.synth_rule("para hacer cuentas, primero convertir a número")
        self.wait(11.7)
        self.play(FadeOut(h), FadeOut(VGroup(cb, trap, trap2, rule)))

        # ---------- 4. f-strings ----------
        self.mark_time("S4")
        h = self.section_header("f-strings: mensajes sin concatenar con +")
        bad = code_block(['print("Edad: " + age)'])
        bad_lbl = Text("TypeError: can only concatenate str",
                       font_size=18, color=ORANGE).next_to(
            bad, DOWN, buff=0.15)
        bad_grp = VGroup(bad, bad_lbl).move_to(UP * 1.3).scale(0.85)
        self.play(Create(bad), run_time=1.0)
        self.play(FadeIn(bad_lbl))
        self.wait(2.0)
        self.play(FadeOut(bad_grp))
        cb = code_block(['name = input("Como te llamas? ")',
                         'age = int(input("Cuantos anios tenes? "))',
                         ' ',
                         '# f-string: las variables van entre {}',
                         'print(f"Hola {name}, el anio que viene vas a tener {age + 1} anios.")'],
                        font_size=17)
        cb.move_to(DOWN * 0.6)
        self.play(Create(cb), run_time=1.5)
        rule = self.synth_rule('ponés una f antes de las comillas y {variables} adentro')
        self.wait(8.0)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- 5. Formato numérico con :.2f ----------
        self.mark_time("S5")
        h = self.section_header("Formato numérico: :.2f")
        cb = code_block(['price = 1250.5',
                         ' ',
                         '# :.2f muestra 2 decimales',
                         'print(f"El precio es ${price:.2f}")'])
        cb.move_to(UP * 0.8).scale(0.9)
        self.play(Create(cb), run_time=1.2)
        out = code_block(['El precio es $1250.50'])
        out.move_to(DOWN * 0.9).scale(0.8)
        self.play(FadeIn(out, shift=UP * 0.2))
        rule = self.synth_rule(":.2f dentro de la f-string controla los decimales")
        self.wait(5.7)
        self.play(FadeOut(h), FadeOut(VGroup(cb, out, rule)))

        # ---------- 6. Práctica guiada: calculadora_edad.py ----------
        self.mark_time("S6")
        h = self.section_header("Práctica guiada: calculadora_edad.py")
        cb = code_block(['# Entrada de datos',
                         'name = input("Como te llamas? ")',
                         'birth_year_text = input("En que anio naciste? ")',
                         ' ',
                         '# Conversion de str a int',
                         'birth_year = int(birth_year_text)',
                         ' ',
                         '# Anio actual (fijo para el ejemplo)',
                         'current_year = 2024',
                         ' ',
                         '# Calculo',
                         'age = current_year - birth_year',
                         ' ',
                         '# Salida con f-string',
                         'print(f"Hola {name}, este anio cumplis (o ya cumpliste) {age} anios.")'],
                        font_size=15)
        cb.move_to(UP * 0.75).scale(0.82)
        self.play(Create(cb), run_time=1.8)
        out = code_block(['Como te llamas? Martina',
                          'En que anio naciste? 2007',
                          'Hola Martina, este anio cumplis (o ya cumpliste) 17 anios.'],
                         font_size=15)
        out.move_to(DOWN * 1.5).scale(0.7)
        out_lbl = Text("salida esperada", font_size=15, color=GREEN).next_to(
            out, LEFT, buff=0.25)
        self.play(FadeIn(out, shift=UP * 0.2), FadeIn(out_lbl))
        rule = self.synth_rule("pista: int(input(...)) en una sola línea")
        self.wait(11.1)
        self.play(FadeOut(h), FadeOut(VGroup(cb, out, out_lbl, rule)))

        # ---------- 7. Ejercicio independiente: promedio.py ----------
        self.mark_time("S7")
        h = self.section_header("Ejercicio independiente: promedio.py")
        task = VGroup(
            Text("Pedí tres notas (float) una por una, una materia",
                 font_size=22, color=WHITE),
            Text("mostrá el promedio con exactamente 2 decimales",
                 font_size=22, color=WHITE),
            Text('"Tu promedio es 7.83"', font_size=22, color=GREEN),
        ).arrange(DOWN, buff=0.25).move_to(UP * 1.0)
        self.play(LaggedStart(*[FadeIn(t2, shift=RIGHT * 0.3) for t2 in task],
                              lag_ratio=0.3))
        self.wait(2.5)
        self.play(FadeOut(task))
        ext = VGroup(
            Text("Extensiones:", font_size=21, weight=BOLD, color=ACCENT),
            Text("promedio ponderado: (n1*p1 + n2*p2 + n3*p3) / (p1+p2+p3)",
                 font_size=19, color=GREY_A),
            Text("redondeo sin formato: print(round(promedio, 2))",
                 font_size=19, color=GREY_A),
            Text('nombre completo: "Alumno: Garcia, Martina — Promedio: 7.83"',
                 font_size=19, color=GREY_A),
        ).arrange(DOWN, buff=0.25).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(e, shift=RIGHT * 0.3) for e in ext],
                              lag_ratio=0.25))
        rule = self.synth_rule("pista: float(input(...)) · :.2f en la f-string")
        self.wait(8.6)
        self.play(FadeOut(h), FadeOut(VGroup(ext, rule)))

        # ---------- 8. Cierre ----------
        self.mark_time("S8")
        h = self.section_header("Qué te llevás")
        lines = VGroup(
            Text("input() lee todo como texto (str)", font_size=23, color=WHITE),
            Text("convertir con int() o float() para hacer cuentas",
                 font_size=23, color=ACCENT),
            Text("si la conversión falla, ValueError rompe el programa",
                 font_size=23, color=ORANGE),
            Text("f-strings arman mensajes sin concatenar con +", font_size=23,
                 color=GREEN),
            Text(":.2f controla los decimales que se muestran", font_size=23,
                 color=GREY_A),
            Text("Próximo tema: condicionales — if · elif · else",
                 font_size=23, color=YELLOW),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.2))
        self.wait(14.5)
        self.play(FadeOut(h), FadeOut(lines))
        self.wait(0.5)
