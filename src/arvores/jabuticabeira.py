"""Jabuticabeira carregada: vários troncos lisos saindo do pé, copa redonda e fechada e as jabuticabas
roxo-escuras grudadas direto nos troncos."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.cilindro(0.42, 0.015, (0, 0, 0), 'grama', lados=10)
    L.cilindro(0.1, 0.06, (0, 0, 0), 'capivara', lados=6, r_topo=0.07)   # pé de onde saem os troncos
    troncos = []
    for k in range(5):
        a = math.radians(k * 72 + 15)
        c, s = math.cos(a), math.sin(a)
        p0 = (0.04 * c, 0.04 * s, 0.03)
        p1 = (0.15 * c + 0.02 * s, 0.15 * s - 0.02 * c, 0.42)
        p2 = (0.27 * c, 0.27 * s, 0.82)
        L.cano(p0, p1, 0.038, 'capivara', lados=6)
        L.cano(p1, p2, 0.032, 'capivara', lados=6)
        troncos.append((p0, p1, p2, c, s))
    # Copa redonda, fechada
    L.esfera(0.44, (0, 0, 1.08), 'verde_escuro', escala=(1.1, 1.1, 0.55), sub=2)
    for k in range(5):
        a = math.radians(k * 72 + 51)
        L.esfera(0.19, (0.4 * math.cos(a), 0.4 * math.sin(a), 0.98), 'verde', escala=(1.2, 1.2, 0.6))
    # Frutas grudadas nos troncos (do pé até a copa)
    for (p0, p1, p2, c, s) in troncos:
        for i, t in enumerate((0.25, 0.55, 0.85, 0.3, 0.7, 0.45, 0.8)):
            a, b, r = (p0, p1, 0.038) if i < 3 else (p1, p2, 0.032)
            x = a[0] + (b[0] - a[0]) * t
            y = a[1] + (b[1] - a[1]) * t
            z = a[2] + (b[2] - a[2]) * t
            lado = (-1) ** i * 0.6
            dx, dy = c - lado * s, s + lado * c          # para fora do tronco, alternando os lados
            n = math.hypot(dx, dy)
            d = r + 0.016
            L.esfera(0.026, (x + dx / n * d, y + dy / n * d, z), 'jabuticaba')


L.principal(__file__, construir)
