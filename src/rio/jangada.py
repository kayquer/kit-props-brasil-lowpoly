"""Jangada de pescador do Nordeste boiando: cinco troncos amarrados, mastro com a vela triangular branca, retranca
e o banquinho na popa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    for i, x in enumerate((-0.14, -0.07, 0.0, 0.07, 0.14)):
        frente = 0.4 if i in (1, 2, 3) else 0.36          # os do meio vão mais à frente (-Y)
        L.cilindro(0.035, 0.38 + frente, (x, 0.38, 0.008), 'madeira_clara', lados=5, rot=(90, 0, 0))
    L.caixa((0.33, 0.04, 0.02), (0, 0.24, 0.035), 'madeira_escura')                # travessa
    L.caixa((0.12, 0.08, 0.06), (0.06, 0.3, 0.04), 'madeira')                       # banquinho
    L.cano((0, -0.08, 0.03), (0, -0.08, 0.78), 0.012, 'madeira_escura', lados=4)    # mastro
    L.cano((0, -0.08, 0.1), (0, 0.33, 0.1), 0.009, 'madeira_escura', lados=3)       # retranca
    L.prisma([(-0.075, 0.12), (-0.075, 0.76), (0.32, 0.12)], 0.008, (0, 0, 0), 'parede', eixo='X')   # vela


L.principal(__file__, construir)
