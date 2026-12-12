"""Aerogerador pequeno de sítio: mastro fino sobre base de concreto, gerador com três pás brancas de frente para -Y,
leme azul atrás e a caixa da bateria no pé."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.cilindro(0.08, 0.03, (0, 0, 0), 'concreto', lados=6)
    L.cano((0, 0, 0.03), (0, 0, 0.95), 0.018, 'metal', lados=5)
    zc = 0.97
    L.cilindro(0.035, 0.15, (0, 0.08, zc), 'parede', lados=6, rot=(90, 0, 0))          # gerador (até y = -0.07)
    L.cilindro(0.035, 0.05, (0, -0.07, zc), 'metal_escuro', lados=6, r_topo=0.0, rot=(90, 0, 0))   # nariz
    for ang in (0, 120, 240):
        L.caixa((0.05, 0.012, 0.38), (0, -0.085, zc), 'parede', rot=(0, ang, 0))
    L.cano((0, 0.08, zc), (0, 0.3, zc + 0.03), 0.008, 'metal', lados=3)
    L.caixa((0.01, 0.14, 0.13), (0, 0.32, zc - 0.05), 'telhado_azul')                  # leme
    L.caixa((0.12, 0.08, 0.1), (0.13, 0.1, 0), 'escuro')                               # bateria


L.principal(__file__, construir)
