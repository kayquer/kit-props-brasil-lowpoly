"""Cajueiro (árvore do litoral do Nordeste): tronco curto e torto, galhos abertos rente ao chão, copa larga e baixa
de tufos verde-escuros e cajus vermelhos e amarelos pendurados com a castanha embaixo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def caju(x, y, z, cor):
    """Pedúnculo (o "caju") com a castanha cinza-marrom pendurada embaixo; z = topo do caju."""
    L.cano((x, y, z + 0.05), (x, y, z), 0.006, 'madeira_escura', lados=3)
    L.cilindro(0.03, 0.075, (x, y, z - 0.075), cor, lados=5, r_topo=0.042)
    L.cilindro(0.022, 0.045, (x, y, z - 0.075), 'cavaco', lados=4, r_topo=0.0, rot=(180, 0, 0))


def construir():
    L.cilindro(0.48, 0.015, (0, 0, 0), 'grama', lados=10)
    # Tronco torto e curto
    pts = [(0, 0, 0.0), (0.09, 0.03, 0.28), (0.02, -0.02, 0.48)]
    for (a, b), r in zip(zip(pts, pts[1:]), (0.065, 0.055)):
        L.cano(a, b, r, 'madeira_escura', lados=6)
    # Galhos abertos, quase na horizontal
    topo = pts[-1]
    pontas = [(0.46, 0.06, 0.6), (-0.44, 0.1, 0.62), (0.06, -0.42, 0.58), (-0.1, 0.4, 0.66)]
    for p in pontas:
        L.cano(topo, p, 0.032, 'madeira_escura', lados=5)
    L.cano((0.06, 0.01, 0.3), (0.3, -0.22, 0.52), 0.028, 'madeira_escura', lados=5)
    # Copa larga e baixa
    tufos = [((0.48, 0.06, 0.7), 0.2, 'verde_escuro'), ((-0.46, 0.1, 0.72), 0.2, 'verde'),
             ((0.06, -0.44, 0.68), 0.19, 'verde'), ((-0.1, 0.42, 0.76), 0.2, 'verde_escuro'),
             ((0.0, 0.0, 0.86), 0.24, 'verde'), ((0.32, -0.26, 0.66), 0.16, 'verde_escuro')]
    for pos, r, cor in tufos:
        L.esfera(r, pos, cor, escala=(1.3, 1.3, 0.55))
    # Cajus pendurados por baixo dos tufos
    for (x, y, z, cor) in ((0.52, -0.08, 0.6, 'vermelho'), (0.36, 0.14, 0.61, 'amarelo'),
                           (-0.5, -0.02, 0.62, 'vermelho'), (-0.36, 0.22, 0.63, 'amarelo'),
                           (0.14, -0.5, 0.59, 'vermelho'), (-0.04, -0.36, 0.6, 'amarelo'),
                           (0.34, -0.32, 0.58, 'vermelho'), (-0.02, 0.5, 0.67, 'vermelho')):
        caju(x, y, z, cor)


L.principal(__file__, construir)
