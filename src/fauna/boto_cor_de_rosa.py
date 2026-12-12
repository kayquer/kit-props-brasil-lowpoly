"""Boto-cor-de-rosa subindo para respirar no rio: dorso rosado em arco fora da água, cabeça e bico comprido
mergulhando na frente, nadadeiras e espuma branca nas duas pontas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    # Corpo em arco: três trechos de cano, da cauda (ainda na água, +Y) até a cabeça (-Y)
    pts = [(0.0, 0.25, -0.01), (0.0, 0.13, 0.085), (0.0, -0.01, 0.125), (0.0, -0.13, 0.085)]
    for (a, b), r in zip(zip(pts, pts[1:]), (0.038, 0.055, 0.058)):
        L.cano(a, b, r, 'rosa', lados=6)
    L.esfera(0.06, (0.0, -0.15, 0.08), 'flor_rosa', escala=(0.95, 1.1, 1.0))    # testa (melão)
    L.cano((0.0, -0.19, 0.065), (0.0, -0.29, 0.01), 0.016, 'rosa', lados=4)      # bico comprido
    for s in (-1, 1):
        L.caixa((0.09, 0.04, 0.01), (s * 0.06, -0.06, 0.07), 'flor_rosa', rot=(0, s * 25, 0))   # nadadeiras
    L.cilindro(0.08, 0.006, (0.0, 0.25, 0.0), 'espuma', lados=5)
    L.cilindro(0.06, 0.006, (0.0, -0.27, 0.0), 'espuma', lados=5)

L.principal(__file__, construir)
