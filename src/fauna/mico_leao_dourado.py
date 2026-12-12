"""Mico-leão-dourado sentado num galho baixo: pelo laranja-dourado, juba em volta da cara escura e a cauda comprida
caindo para baixo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.cano((-0.16, 0.02, 0.0), (-0.11, 0.02, 0.3), 0.022, 'madeira_escura', lados=4)   # galho
    L.cano((-0.13, 0.02, 0.27), (0.17, 0.02, 0.3), 0.018, 'madeira_escura', lados=4)
    L.esfera(0.05, (0.02, 0.03, 0.355), 'dourado', escala=(0.95, 0.9, 1.15))            # corpo
    L.esfera(0.048, (0.02, -0.02, 0.44), 'laranja')                                       # juba
    L.caixa((0.034, 0.02, 0.04), (0.02, -0.065, 0.415), 'escuro')                        # cara
    for dx in (-0.03, 0.03):
        L.cano((0.02 + dx, -0.01, 0.35), (0.02 + dx * 1.2, -0.01, 0.3), 0.01, 'dourado', lados=3)   # braços
        L.cano((0.02 + dx, 0.05, 0.33), (0.02 + dx * 1.4, 0.03, 0.3), 0.012, 'dourado', lados=3)    # pernas
    L.cano((0.02, 0.07, 0.32), (0.04, 0.09, 0.17), 0.011, 'dourado', lados=3)           # cauda
    L.cano((0.04, 0.09, 0.17), (0.07, 0.07, 0.05), 0.01, 'laranja', lados=3)


L.principal(__file__, construir)
