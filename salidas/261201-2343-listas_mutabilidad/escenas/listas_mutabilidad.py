# Video educativo animado: Listas y mutabilidad (Python)
# Fuente estricta: odd/tasks/guion-listas-mutabilidad.md (T1)
# Render: manim -r 854,480 --fps 30 listas_mutabilidad.py ListasMutabilidad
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


class ListasMutabilidad(Scene):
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
        self.title_card("Listas y mutabilidad",
                        "Python · Unidad 1: Fundamentos")
        intro = VGroup(
            Text("La estructura de datos más usada de Python",
                 font_size=25, color=WHITE),
            Text("su rasgo clave: la mutabilidad", font_size=25,
                 color=ACCENT),
            Text("pueden cambiar después de creadas", font_size=25,
                 color=GREY_A),
            Text("qué significa eso en la práctica", font_size=25,
                 color=GREY_A),
            Text("las trampas clásicas que provoca", font_size=25,
                 color=ORANGE),
            Text("y cuándo conviene una tupla, que no cambia",
                 font_size=25, color=GREEN),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(t2, shift=RIGHT * 0.3) for t2 in intro],
                              lag_ratio=0.2))
        self.wait(12.0)
        self.play(FadeOut(intro))

        # ---------- S2. ¿Qué es una lista? ----------
        self.mark_time("S2")
        h = self.section_header("¿Qué es una lista?")
        cb = code_block(['# colección ordenada, entre corchetes',
                         'notas = [10, 20, 30]',
                         ' ',
                         '# mixta: números, textos, otras listas',
                         'datos = [3, "hola", [1, 2]]'],
                        font_size=19)
        cb.move_to(UP * 1.0).scale(0.8)
        self.play(Create(cb), run_time=1.5)
        self.wait(12.0)
        self.play(FadeOut(cb))
        idxv = VGroup(
            Text("los elementos se numeran desde cero:", font_size=23,
                 color=WHITE),
            code_block(['  [10, 20, 30]',
                        'pos: 0   1   2'], font_size=20).scale(0.8),
            Text("posición 0 → diez · posición 1 → veinte", font_size=23,
                 color=GREY_A),
            Text("¡ojo! arrancan de cero, no de uno:", font_size=23,
                 color=ORANGE),
            Text("el error más común de quien empieza", font_size=23,
                 color=ORANGE),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        rule = self.synth_rule("índices de una lista de N elementos: 0 … N-1")
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.3) for m in idxv],
                              lag_ratio=0.2))
        self.wait(14.5)
        self.play(FadeOut(h), FadeOut(VGroup(idxv, rule)))

        # ---------- S3. Índices y slicing ----------
        self.mark_time("S3")
        h = self.section_header("Índices y slicing")
        cb = code_block(['notas = [10, 20, 30]',
                         'notas[-1]    # 30 → el último',
                         'notas[1:3]   # [20, 30]',
                         '             # de la pos 1 a la 3,',
                         '             # SIN incluir la 3'],
                        font_size=19)
        cb.move_to(UP * 0.7).scale(0.85)
        self.play(Create(cb), run_time=1.8)
        self.wait(14.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("índices negativos: cuentan desde el final",
                 font_size=23, color=WHITE),
            Text("el slicing toma una rebanada", font_size=23, color=ACCENT),
            Text("mismo patrón que range:", font_size=23, color=GREY_A),
            Text("el límite final queda excluido", font_size=23,
                 color=GREY_A),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.25))
        rule = self.synth_rule("lista[a:b] → de a hasta b-1 · lista[-1] → último")
        self.wait(9.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S4. Mutabilidad ----------
        self.mark_time("S4")
        h = self.section_header("Mutabilidad")
        cb = code_block(['notas = [10, 20, 30]',
                         ' ',
                         'notas[1] = 99',
                         ' ',
                         '# ahora: [10, 99, 30]',
                         '# misma lista, modificada en el sitio'],
                        font_size=19)
        cb.move_to(UP * 0.8).scale(0.85)
        self.play(Create(cb), run_time=1.8)
        self.wait(13.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("no se crea una lista nueva:", font_size=23, color=WHITE),
            Text("es la misma, modificada en el sitio", font_size=23,
                 color=ACCENT),
            Text('los strings son inmutables:', font_size=23, color=ORANGE),
            Text('para "cambiar" un texto,', font_size=23, color=GREY_A),
            Text("Python construye uno nuevo", font_size=23, color=GREY_A),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.25))
        rule = self.synth_rule("lista[i] = valor → cambia EN EL SITIO")
        self.wait(11.5)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S5. Métodos que mutan ----------
        self.mark_time("S5")
        h = self.section_header("Métodos que mutan")
        cb = code_block(['notas.append(4)      # agrega al final',
                         'notas.insert(0, 7)   # agrega en la posición',
                         'notas.remove(20)     # quita el 1er valor 20',
                         'x = notas.pop(2)     # saca y DEVUELVE',
                         'notas.sort()         # ordena en el sitio'],
                        font_size=18, buff=0.11)
        cb.move_to(UP * 0.9).scale(0.85)
        self.play(Create(cb), run_time=2.0)
        self.wait(14.0)
        self.play(FadeOut(cb))
        warn = VGroup(
            Text("ninguno devuelve una lista nueva:", font_size=23,
                 color=WHITE),
            Text("modifican la que ya tenemos", font_size=23, color=GREY_A),
            Text('si esperás que sort() devuelva la lista ordenada,',
                 font_size=23, color=ORANGE),
            Text('vas a recibir "None" — trampa clásica', font_size=23,
                 color=ORANGE),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        rule = self.synth_rule("los métodos de lista mutan: no devuelven la lista")
        self.play(LaggedStart(*[FadeIn(w, shift=RIGHT * 0.3) for w in warn],
                              lag_ratio=0.2))
        self.wait(15.5)
        self.play(FadeOut(h), FadeOut(VGroup(warn, rule)))

        # ---------- S6. ¡Cuidado con la copia! ----------
        self.mark_time("S6")
        h = self.section_header("¡Cuidado con la copia!")
        cb = code_block(['a = [1, 2, 3]',
                         'b = a            # ¡NO copia!',
                         'b.append(4)',
                         'print(a)  # [1, 2, 3, 4]  😱',
                         ' ',
                         'copia = list(a)      # copia real',
                         'copia = a[:]         # copia real'],
                        font_size=18, buff=0.11)
        cb.move_to(UP * 0.8).scale(0.85)
        self.play(Create(cb), run_time=2.0)
        self.wait(15.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("igualar no es copiar:", font_size=23, color=ACCENT),
            Text("b = a pone un segundo nombre", font_size=23, color=WHITE),
            Text("sobre la MISMA lista en memoria", font_size=23,
                 color=GREY_A),
            Text("cambiar por b se ve en a", font_size=23, color=GREY_A),
        ).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.25))
        rule = self.synth_rule("regla para recordar: igualar no es copiar")
        self.wait(10.0)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S7. Listas vs tuplas ----------
        self.mark_time("S7")
        h = self.section_header("Listas vs tuplas")
        cb = code_block(['dias = ("lun", "mar", "mie")',
                         ' ',
                         'dias.append("jue")  # X TypeError',
                         'dias[0] = "x"       # X TypeError',
                         ' ',
                         '# inmutable: no cambia nunca'],
                        font_size=18, buff=0.11)
        cb.move_to(UP * 0.8).scale(0.85)
        self.play(Create(cb), run_time=2.0)
        self.wait(13.0)
        self.play(FadeOut(cb))
        note = VGroup(
            Text("tupla = paréntesis, lista = corchetes", font_size=23,
                 color=WHITE),
            Text("para lo que no debe cambiar nunca:", font_size=23,
                 color=GREY_A),
            Text("días de la semana, coordenadas", font_size=23,
                 color=GREY_A),
            Text('comunican intención: "esto no va a cambiar"',
                 font_size=23, color=ACCENT),
            Text("y son más livianas en memoria", font_size=23, color=GREEN),
        ).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in note],
                              lag_ratio=0.2))
        rule = self.synth_rule("debe cambiar → lista · no debe cambiar → tupla")
        self.wait(8.5)
        self.play(FadeOut(h), FadeOut(VGroup(note, rule)))

        # ---------- S8. Errores típicos ----------
        self.mark_time("S8")
        h = self.section_header("Errores típicos")
        cb = code_block(['# 1: IndexError',
                         'lista = [10, 20, 30]',
                         'lista[3]   # X solo hay 0, 1, 2',
                         ' ',
                         '# 2: mutar mientras la recorro',
                         'for x in lista:',
                         '    lista.append(x)  # X se salta elementos',
                         ' ',
                         'for x in lista[:]:   # OK recorré una copia',
                         '    lista.append(x)'],
                        font_size=17, buff=0.11)
        cb.move_to(UP * 0.6).scale(0.8)
        self.play(Create(cb), run_time=2.0)
        self.wait(20.0)
        rule = self.synth_rule("¿modificar mientras recorrés? recorré una copia: lista[:]")
        self.wait(9.0)
        self.play(FadeOut(h), FadeOut(VGroup(cb, rule)))

        # ---------- S9. Síntesis ----------
        self.mark_time("S9")
        h = self.section_header("Síntesis")
        lines = VGroup(
            Text("listas: ordenadas y MUTABLES", font_size=22, color=ACCENT),
            Text("cambian en el sitio: asignación por índice o métodos",
                 font_size=22, color=GREY_A),
            Text("igualar no es copiar: dos nombres, la misma lista",
                 font_size=22, color=ORANGE),
            Text("si no debe cambiar nunca → tupla", font_size=22,
                 color=GREEN),
            Text("Próximo tema: diccionarios", font_size=22, color=YELLOW),
        ).arrange(DOWN, buff=0.32).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(t2) for t2 in lines], lag_ratio=0.2))
        self.wait(19.0)
        self.play(FadeOut(h), FadeOut(lines))
        self.wait(0.5)
