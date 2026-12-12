"""Bicicleta cargueira de entregas: quadro azul, roda da frente pequena sob o bagageiro grande com um caixote de
laranjas, descanso duplo abaixado para ficar em pé."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

QUADRO = 'telhado_azul'


def roda(y, r, n=10, esp=0.012):
    """Roda no plano YZ (x = 0): pneu em segmentos, quatro raios e cubo."""
    cz = r + esp * 0.4
    pts = [(0, y + r * math.sin(2 * math.pi * k / n), cz + r * math.cos(2 * math.pi * k / n)) for k in range(n)]
    for k in range(n):
        L.cano(pts[k], pts[(k + 1) % n], esp, 'escuro', lados=4)
    for k in range(0, n, n // 4 if n % 4 == 0 else 2):
        L.cano((0, y, cz), pts[k], 0.004, 'metal', lados=3)
    L.cilindro(0.018, 0.04, (-0.02, y, cz), 'metal_escuro', lados=6, rot=(0, 90, 0))
    return (0, y, cz)


def construir():
    tras = roda(0.3, 0.13)
    frente = roda(-0.37, 0.085)
    pedal = (0, 0.08, 0.1)
    selim = (0, 0.13, 0.42)
    guidao = (0, -0.12, 0.38)
    for a, b in ((tras, pedal), (pedal, selim), (tras, (0, 0.12, 0.38)), (pedal, guidao),
                 ((0, 0.12, 0.37), guidao)):
        L.cano(a, b, 0.014, QUADRO, lados=4)
    L.cano(guidao, frente, 0.012, QUADRO, lados=4)                                     # garfo
    # Guidão e selim
    L.cano(guidao, (0, -0.1, 0.47), 0.01, 'metal', lados=3)
    L.cano((-0.13, -0.1, 0.47), (0.13, -0.1, 0.47), 0.011, 'escuro', lados=4)
    L.caixa((0.07, 0.12, 0.025), (0, selim[1], selim[2]), 'escuro')
    # Pedivela e pedais
    L.cilindro(0.04, 0.016, (0.016, pedal[1], pedal[2]), 'metal_escuro', lados=8, rot=(0, 90, 0))
    L.cano((0.035, pedal[1] - 0.05, pedal[2] - 0.03), (0.035, pedal[1] + 0.05, pedal[2] + 0.03), 0.008, 'metal', lados=3)
    L.caixa((0.06, 0.03, 0.012), (0.065, pedal[1] - 0.05, pedal[2] - 0.036), 'escuro')
    # Bagageiro da frente, preso no quadro e no eixo da roda pequena
    zb = 0.23
    L.caixa((0.24, 0.26, 0.014), (0, -0.37, zb), 'metal_escuro')
    L.cano((0, -0.15, 0.33), (0, -0.245, zb), 0.01, 'metal_escuro', lados=3)
    for x in (-0.1, 0.1):
        L.cano((x, -0.48, zb), (0, frente[1], frente[2]), 0.008, 'metal_escuro', lados=3)
    # Caixote de laranjas
    L.caixa((0.22, 0.24, 0.11), (0, -0.37, zb + 0.014), 'madeira')
    for (x, y) in ((-0.05, -0.42), (0.05, -0.41), (0.0, -0.32), (-0.06, -0.31), (0.06, -0.33)):
        L.esfera(0.04, (x, y, zb + 0.125), 'laranja')
    # Descanso duplo abaixado
    for x in (-0.07, 0.07):
        L.cano((0, 0.18, 0.11), (x, 0.2, 0.0), 0.008, 'metal_escuro', lados=3)


L.principal(__file__, construir)
