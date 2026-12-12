"""Cadeira de fio de área ou de calçada: assento e encosto redondos de fio de plástico azul trançado, armação de
ferro fino com quatro pés e os braços curvos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

FERRO = 'metal_escuro'


def construir():
    for dx in (-0.1, 0.1):
        L.cano((dx * 1.2, -0.11, 0), (dx, -0.08, 0.2), 0.008, FERRO, lados=3)            # pés da frente
        L.cano((dx * 1.2, 0.13, 0), (dx, 0.09, 0.2), 0.008, FERRO, lados=3)              # pés de trás
        L.cano((dx, 0.1, 0.2), (dx * 1.02, 0.16, 0.45), 0.008, FERRO, lados=3)            # hastes do encosto
        L.cano((dx * 1.25, -0.07, 0.21), (dx * 1.25, 0.1, 0.32), 0.009, FERRO, lados=3)  # braços
    L.cilindro(0.15, 0.02, (0, 0, 0.2), 'azul_arara', lados=8)                         # assento
    L.cilindro(0.15, 0.02, (0, 0.14, 0.36), 'azul_arara', lados=8, rot=(75, 0, 0))     # encosto
    L.cilindro(0.06, 0.022, (0, 0, 0.2), 'telhado_azul', lados=6)                       # miolo do trançado


L.principal(__file__, construir)
