"""Bica de bambu na mina d'água: o cano de bambu sai do barranco com musgo, apoiado numa forquilha, e o fio de água
cai numa poça rasa com uma pedra."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.cupula(0.21, (0.0, 0.2, 0.0), 'terra', lados=7, aneis=2)                  # barranco
    L.esfera(0.08, (-0.05, 0.17, 0.15), 'musgo', escala=(1.6, 1.0, 0.5))
    L.cilindro(0.13, 0.012, (0.0, -0.14, 0.0), 'agua', lados=7)                 # poça
    L.esfera(0.06, (0.13, -0.1, 0.012), 'pedra', escala=(1.2, 1.0, 0.7))
    L.cano((0.0, 0.17, 0.15), (0.0, -0.14, 0.125), 0.018, 'cana', lados=5)      # bica de bambu
    for x in (-0.04, 0.04):
        L.cano((x, -0.08, 0.0), (-x * 0.3, -0.08, 0.13), 0.008, 'madeira_escura', lados=3)
    L.caixa((0.02, 0.012, 0.11), (0.0, -0.15, 0.012), 'agua')                   # fio de água


L.principal(__file__, construir)
