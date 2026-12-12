"""Antena parabólica de quintal: prato branco inclinado para o céu num poste curto sobre bloco de concreto, com o
braço e o receptor na frente."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.caixa((0.16, 0.16, 0.04), (0, 0.04, 0), 'concreto')
    L.cano((0, 0.04, 0.04), (0, 0.04, 0.3), 0.018, 'metal_escuro', lados=5)
    base = (0, 0.0, 0.33)
    L.cano((0, 0.04, 0.3), base, 0.016, 'metal_escuro', lados=4)
    inc = 55                                                   # prato virado para -Y e para cima
    ay, az = -math.sin(math.radians(inc)), math.cos(math.radians(inc))
    L.cilindro(0.03, 0.07, base, 'parede', lados=10, r_topo=0.23, rot=(inc, 0, 0))
    # Braço até o receptor no foco
    foco = (0, base[1] + ay * 0.26, base[2] + az * 0.26)
    py, pz = az, -ay                                           # perpendicular "para baixo" no plano YZ
    borda = (0, base[1] + ay * 0.07 - py * 0.2, base[2] + az * 0.07 - pz * 0.2)
    L.cano(borda, foco, 0.007, 'metal', lados=3)
    L.caixa((0.035, 0.035, 0.05), (foco[0], foco[1], foco[2] - 0.025), 'escuro')


L.principal(__file__, construir)
