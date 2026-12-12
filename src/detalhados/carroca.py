"""Carroça de madeira parada, sem o animal: caixa de tábuas sobre duas rodas grandes de raios, varais apoiados no
chão na frente e a carga de sacos e uma melancia."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

Y0 = 0.22          # centro da caixa em Y (os varais vão para a frente, -Y)


def roda(x, y, r, n=12, raios=6, esp=0.018):
    """Roda de raios em pé no plano YZ (eixo em X): aro em segmentos, raios e cubo."""
    cz = r + esp * 0.4
    pts = [(x, y + r * math.sin(2 * math.pi * k / n), cz + r * math.cos(2 * math.pi * k / n)) for k in range(n)]
    for k in range(n):
        L.cano(pts[k], pts[(k + 1) % n], esp, 'madeira_escura', lados=4)
    for k in range(raios):
        L.cano((x, y, cz), pts[k * n // raios], esp * 0.55, 'madeira', lados=3)
    L.cilindro(r * 0.2, 0.07, (x - 0.035, y, cz), 'metal_escuro', lados=6, rot=(0, 90, 0))
    return cz


def construir():
    cz = 0
    for x in (-0.31, 0.31):
        cz = roda(x, Y0, 0.21)
    L.cano((-0.33, Y0, cz), (0.33, Y0, cz), 0.02, 'madeira_escura', lados=4)          # eixo
    # Caixa de tábuas
    zb = cz + 0.025
    L.caixa((0.5, 0.7, 0.025), (0, Y0, zb), 'madeira')
    for x in (-0.2375, 0.2375):
        L.caixa((0.025, 0.7, 0.11), (x, Y0, zb + 0.025), 'madeira')
    for y in (Y0 - 0.3375, Y0 + 0.3375):
        L.caixa((0.45, 0.025, 0.11), (0, y, zb + 0.025), 'madeira_escura')
    # Varais apoiados no chão, com a travessa
    for s in (-1, 1):
        L.cano((s * 0.17, Y0 - 0.2, zb + 0.01), (s * 0.15, Y0 - 0.92, 0.02), 0.018, 'madeira_escura', lados=4)
    L.cano((-0.155, Y0 - 0.78, 0.07), (0.155, Y0 - 0.78, 0.07), 0.014, 'madeira_escura', lados=4)
    # Carga: sacos e uma melancia
    L.caixa((0.18, 0.13, 0.15), (-0.1, Y0 + 0.16, zb + 0.025), 'creme', chanfro=0.025, rot=(0, 0, 12))
    L.caixa((0.18, 0.13, 0.13), (0.1, Y0 + 0.14, zb + 0.025), 'serragem', chanfro=0.025, rot=(0, 0, -10))
    L.caixa((0.17, 0.12, 0.12), (-0.02, Y0 + 0.17, zb + 0.16), 'creme', chanfro=0.025, rot=(0, 0, 4))
    L.esfera(0.075, (0.09, Y0 - 0.14, zb + 0.085), 'verde_escuro', escala=(1.35, 1, 0.95))


L.principal(__file__, construir)
