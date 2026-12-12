"""Mata-burro na entrada do sítio: vala escura atravessada por cinco trilhos redondos entre duas vigas de
concreto, com um mourão de cerca de cada lado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.caixa((0.5, 0.42, 0.006), (0, 0, 0), 'escuro')                                  # vala
    for x in (-0.28, 0.28):
        L.caixa((0.06, 0.46, 0.05), (x, 0, 0), 'concreto')                            # vigas
    for i in range(5):
        y = -0.16 + i * 0.08
        L.cano((-0.27, y, 0.035), (0.27, y, 0.035), 0.017, 'metal_escuro', lados=4)
    for x in (-0.36, 0.36):
        L.caixa((0.06, 0.06, 0.36), (x, 0.0, 0), 'madeira_escura')                    # mourões


L.principal(__file__, construir)
