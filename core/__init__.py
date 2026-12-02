"""Paquete base compartido para las escenas Manim del proyecto.

Las escenas de generaciones futuras importan desde aquí en lugar de
redefinir paleta, tipografía y componentes:

    from core.diseno import ACCENT, CODE, FUENTE_TITULO
    from core.componentes import chip, packet, MarkTime

Ver references/plantilla_escena.py para la firma y el uso mínimo.
Las escenas ya entregadas en salidas/ permanecen autocontenidas y no se
modifican (decisión 2026-12-02: refactor precaución).
"""
