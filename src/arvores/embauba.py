"""Embaúba (árvore pioneira da Mata Atlântica): tronco fino e claro com anéis, galhos em candelabro e, nas pontas,
guarda-chuvas de folhas recortadas caídas, verdes por cima e prateadas por baixo."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def guarda_chuva(pos, r, giro):
    """Folha palmada em leque: lóbulos inclinados para fora e para baixo, alternando verde e prata."""
    x, y, z = pos
    for i in range(9):
        cor = 'verde' if i % 3 else 'prata'
        L.caixa((0.075, 0.012, r), (x, y, z), cor, rot=(118 if i % 2 == 0 else 126, 0, giro + i * 40))
    L.cone(0.05, 0.05, (x, y, z - 0.01), 'verde_escuro', lados=5)


def construir():
    L.cilindro(0.32, 0.015, (0, 0, 0), 'grama', lados=10)
    # Tronco fino e claro, com anéis
    L.cano((0, 0, 0), (0.02, 0.0, 1.05), 0.045, 'concreto', lados=6)
    for z in (0.3, 0.55, 0.8):
        L.cilindro(0.052, 0.018, (0.02 * z / 1.05, 0, z), 'concreto_escuro', lados=6)
    # Galhos em candelabro: saem quase na horizontal e sobem
    base = (0.02, 0.0, 1.0)
    pontas = []
    for k, (ang, alt, dist) in enumerate(((20, 1.42, 0.32), (140, 1.34, 0.3), (260, 1.5, 0.28))):
        a = math.radians(ang)
        cot = (base[0] + dist * 0.8 * math.cos(a), base[1] + dist * 0.8 * math.sin(a), 1.12)
        ponta = (base[0] + dist * math.cos(a), base[1] + dist * math.sin(a), alt)
        L.cano(base, cot, 0.03, 'concreto', lados=5)
        L.cano(cot, ponta, 0.026, 'concreto', lados=5)
        pontas.append((ponta, ang))
    L.cano(base, (0.03, 0.0, 1.62), 0.03, 'concreto', lados=5)
    pontas.append(((0.03, 0.0, 1.62), 10))
    for (ponta, ang) in pontas:
        guarda_chuva(ponta, 0.3, ang)


L.principal(__file__, construir)
