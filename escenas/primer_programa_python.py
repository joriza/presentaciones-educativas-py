# Video educativo animado: Primer programa y variables (Python)
# Fuente estricta: entradas/clase-04-primer-programa-y-variables.md
# Render: manim -r 854,480 --fps 30 primer_programa_python.py PrimerProgramaPython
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


class PrimerProgramaPython(Scene):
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

        # ---------- 1. Intro ----------
        self.mark_time("S1")
        self.title_card("Primer programa y variables",
                        "Python · Unidad 1 · sin requisitos previos")
        goals = VGroup(
            Text("Escribir y ejecutar tu primer programa", font_size=23),
            Text("Variables: int · float · str · bool", font_size=23),
            Text("Operadores aritméticos y comentarios", font_size=23),
        ).arrange(DOWN, buff=0.35).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.3) for g in goals],
                              lag_ratio=0.25))
        self.wait(11.5)
        self.play(FadeOut(goals))

        # ---------- 2. print() y comentarios ----------
        self.mark_time("S2")
        h = self.section_header("El primer programa: print()")
        cb = code_block(['# Muestra un mensaje en la consola',
                         'print("Hola, mundo!")'])
        cb.move_to(UP * 1.0).scale(0.9)
        self.play(Create(cb), run_time=1.2)
        out = code_block(['Hola, mundo!'])
        out.move_to(DOWN * 1.1)
        out_lbl = Text("consola", font_size=16, color=GREEN).next_to(
            out, LEFT, buff=0.3)
        self.play(FadeIn(out, shift=UP * 0.2), FadeIn(out_lbl))
        rule = self.synth_rule("# inicia un comentario: Python lo ignora")
        self.wait(13.7)
        self.play(FadeOut(h), FadeOut(VGroup(cb, out, out_lbl, rule)))

        # ---------- 3. Variables y tipos ----------
        self.mark_time("S3")
        h = self.section_header("Variables: un nombre para un valor")
        cb = code_block(['age = 17          # int   (entero)',
                         'price = 12.5      # float (real)',
                         'name = "Ana"      # str   (texto, comillas dobles)',
                         'active = True     # bool  (True o False)'])
        self.play(Create(cb), run_time=1.5)
        rule = self.synth_rule(
            "nombres en inglés · snake_case · sin tildes ni eñes")
        self.wait(22.5)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- 4. Operadores ----------
        self.mark_time("S4")
        h = self.section_header("Operadores aritméticos  ·  a = 10, b = 3")
        ops = [
            ("a + b", "13", "suma"),
            ("a - b", "7", "resta"),
            ("a * b", "30", "multiplicación"),
            ("a / b", "3.333...", "división real (siempre float)"),
            ("a // b", "3", "división entera (trunca)"),
            ("a % b", "1", "módulo (resto)"),
            ("a ** b", "1000", "potencia"),
        ]
        rows = VGroup()
        for i, (expr, res, name) in enumerate(ops):
            e = Text(expr, font=CODE, font_size=21, color=ACCENT).move_to(
                LEFT * 2.4 + UP * (1.35 - i * 0.44))
            r = Text(res, font=CODE, font_size=21, color=WHITE).move_to(
                LEFT * 0.6 + UP * (1.35 - i * 0.44))
            n = Text(name, font_size=17, color=GREY_A).move_to(
                RIGHT * 2.6 + UP * (1.35 - i * 0.44))
            rows.add(VGroup(e, r, n))
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rows],
                              lag_ratio=0.12))
        rule = self.synth_rule(
            "orden matemático: * y / antes que + y - · paréntesis para asegurar")
        self.wait(26.5)
        self.play(FadeOut(h), FadeOut(rows), FadeOut(rule))

        # ---------- 5. Práctica guiada edad.py ----------
        self.mark_time("S5")
        h = self.section_header("Práctica guiada: edad.py")
        cb = code_block(['name = "Luis"',
                         'age = 17',
                         'days_per_year = 365   hours_per_day = 24',
                         'minutes_per_hour = 60',
                         ' ',
                         'total_days = age * days_per_year',
                         'total_hours = total_days * hours_per_day',
                         'total_minutes = total_hours * minutes_per_hour'],
                        font_size=19)
        cb.move_to(UP * 1.05).scale(0.8)
        self.play(Create(cb), run_time=1.8)
        out = code_block(['Dias vividos (aprox):',
                          '6205',
                          'Horas vividas (aprox):',
                          '148920',
                          'Minutos vividos (aprox):',
                          '8935200'], font_size=19)
        out.move_to(DOWN * 1.45).scale(0.6)
        self.play(FadeIn(out, shift=UP * 0.2))
        rule = self.synth_rule(
            "desafío: tus datos + weeks_per_year = 52 → total_weeks")
        self.wait(40.5)
        self.play(FadeOut(h), FadeOut(VGroup(cb, out, rule)))

        # ---------- 6. Errores comunes ----------
        self.mark_time("S6")
        h = self.section_header("Errores comunes")
        err = code_block(['print "hola"     # SyntaxError',
                          'print("hola")    # OK: con paréntesis',
                          'age = 17  ...  print(edad)  # NameError',
                          '7 / 2   -> 3.5        # división real',
                          '7 // 2  -> 3          # división entera'])
        err.move_to(UP * 0.4)
        self.play(Create(err), run_time=1.5)
        rule = self.synth_rule(
            "usar siempre el nombre exacto · identificadores en inglés")
        self.wait(17.8)
        self.play(FadeOut(h), FadeOut(VGroup(err, rule)))

        # ---------- 7. Síntesis ----------
        self.mark_time("S7")
        lines = VGroup(
            Text("Python ejecuta de arriba a abajo", font_size=25, color=WHITE),
            Text("variables: nombre + tipo", font_size=25, color=ACCENT),
            Text("/ siempre da float · // trunca", font_size=25,
                 color=ORANGE),
            Text("los comentarios explican, no ejecutan", font_size=25,
                 color=GREY_A),
            Text("próximo tema: input() y f-strings", font_size=25,
                 color=GREEN),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.25))
        self.wait(21.3)
        self.play(FadeOut(lines))
        self.wait(0.5)
