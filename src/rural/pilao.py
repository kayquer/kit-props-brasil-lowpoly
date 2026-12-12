"""Pilão de madeira de socar milho e café: tronco escavado em forma de ampulheta, a mão de pilão comprida
encostada e um montinho de milho no chão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.cilindro(0.085, 0.12, (0, 0, 0), 'madeira', lados=8, r_topo=0.055)
    L.cilindro(0.055, 0.15, (0, 0, 0.12), 'madeira', lados=8, r_topo=0.09)
    L.cilindro(0.07, 0.004, (0, 0, 0.27), 'madeira_escura', lados=8)                 # boca escavada
    L.cano((0.02, 0.0, 0.22), (0.13, 0.07, 0.78), 0.022, 'madeira_clara', lados=5)   # mão de pilão
    L.esfera(0.06, (0.15, -0.1, 0.0), 'amarelo', escala=(1.5, 1.2, 0.5))           # milho


L.principal(__file__, construir)
