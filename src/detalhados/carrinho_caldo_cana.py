"""Carrinho de caldo de cana: carroceria verde sobre duas rodas, moenda de rolos com o volante vermelho e a
manivela do lado, feixe de canas encostado, jarra e copos de caldo e um montinho de bagaço no chão."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def volante(x, y, z, r, n=12, esp=0.014):
    """Volante da moenda no plano YZ: aro, quatro raios e a manivela de madeira para fora (+X)."""
    pts = [(x, y + r * math.sin(2 * math.pi * k / n), z + r * math.cos(2 * math.pi * k / n)) for k in range(n)]
    for k in range(n):
        L.cano(pts[k], pts[(k + 1) % n], esp, 'vermelho', lados=4)
    for k in range(0, n, n // 4):
        L.cano((x, y, z), pts[k], esp * 0.6, 'vermelho', lados=3)
    px, py, pz = pts[2]
    L.cano((px, py, pz), (px + 0.09, py, pz), 0.012, 'madeira', lados=4)
    L.cilindro(0.03, 0.03, (x - 0.03, y, z), 'metal_escuro', lados=6, rot=(0, 90, 0))


def construir():
    # Rodas e pés
    for x in (-0.285, 0.285):
        L.cilindro(0.13, 0.03, (x - 0.015, 0.06, 0.124), 'escuro', lados=10, rot=(0, 90, 0))
        L.cilindro(0.045, 0.034, (x - 0.017, 0.06, 0.124), 'metal', lados=6, rot=(0, 90, 0))
    L.cano((-0.27, 0.06, 0.124), (0.27, 0.06, 0.124), 0.014, 'metal_escuro', lados=4)
    for x in (-0.2, 0.2):
        L.cano((x, -0.12, 0.0), (x, -0.12, 0.17), 0.014, 'metal_escuro', lados=4)
    # Carroceria e tampo de inox
    L.caixa((0.5, 0.3, 0.2), (0, 0, 0.16), 'verde', chanfro=0.01)
    L.caixa((0.52, 0.32, 0.02), (0, 0, 0.36), 'metal', chanfro=0.004)
    # Puxadores atrás (+Y)
    for x in (-0.18, 0.18):
        L.cano((x, 0.15, 0.3), (x, 0.36, 0.34), 0.012, 'metal_escuro', lados=4)
    L.cano((-0.18, 0.36, 0.34), (0.18, 0.36, 0.34), 0.014, 'escuro', lados=4)
    # Moenda: duas placas, rolos, bica e volante
    for x in (-0.09, 0.09):
        L.caixa((0.025, 0.16, 0.2), (x, 0.0, 0.38), 'metal_escuro')
    for (y, z) in ((-0.03, 0.5), (0.035, 0.46)):
        L.cano((-0.08, y, z), (0.08, y, z), 0.035, 'metal', lados=8)
    L.caixa((0.18, 0.18, 0.03), (0, 0.0, 0.58), 'verde', chanfro=0.006)
    L.caixa((0.06, 0.1, 0.012), (0, -0.12, 0.42), 'metal', rot=(-15, 0, 0))
    volante(0.13, 0.0, 0.52, 0.16)
    # Canas deitadas no tampo, jarra e copos
    for i, (y, dx) in enumerate(((0.04, 0.0), (0.075, 0.02), (0.11, -0.01), (0.06, 0.035), (0.095, 0.05))):
        L.cano((-0.33 - dx * 0.3, y, 0.0), (-0.28 + dx, y + 0.01, 0.8 - i * 0.03), 0.016, 'cana', lados=5)   # feixe de canas encostado
    L.cano((-0.3, 0.02, 0.3), (-0.3, 0.13, 0.3), 0.012, 'madeira_escura', lados=3)                           # amarrilho
    L.cilindro(0.04, 0.09, (-0.17, -0.08, 0.38), 'cana_seca', lados=8)
    L.cano((-0.13, -0.08, 0.45), (-0.11, -0.08, 0.41), 0.008, 'cana_seca', lados=3)
    for x in (-0.06, 0.17):
        L.cilindro(0.022, 0.05, (x, -0.1, 0.38), 'cana_seca', lados=6, r_topo=0.027)
    # Bagaço no chão
    L.esfera(0.12, (-0.3, -0.24, 0.03), 'bagaco', escala=(1.0, 1.2, 0.5))


L.principal(__file__, construir)
