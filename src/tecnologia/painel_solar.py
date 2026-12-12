"""Placa solar no chão: painel azul-escuro inclinado em moldura de alumínio, pés sobre duas sapatas de concreto e a
caixinha do inversor com o cabo descendo."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

INC = 25                                    # inclinação: a borda de trás (+Y) sobe


def no_painel(y, dz):
    """Ponto no plano do painel: y ao longo da inclinação, dz acima da face de cima da moldura."""
    a = math.radians(INC)
    return (y * math.cos(a) - dz * math.sin(a), 0.12 + y * math.sin(a) + dz * math.cos(a))


def construir():
    for x in (-0.25, 0.25):
        L.caixa((0.06, 0.36, 0.02), (x, 0, 0), 'concreto')
    a = math.radians(INC)
    for x in (-0.25, 0.25):
        L.cano((x, -0.14, 0.02), (x, -0.14, 0.12 - 0.14 * math.tan(a)), 0.01, 'metal_escuro', lados=3)
        L.cano((x, 0.14, 0.02), (x, 0.14, 0.12 + 0.14 * math.tan(a)), 0.01, 'metal_escuro', lados=3)
    y, z = no_painel(0, -0.012)
    L.caixa((0.64, 0.38, 0.012), (0, y, z), 'metal', rot=(INC, 0, 0))                 # moldura
    y, z = no_painel(0, 0)
    L.caixa((0.6, 0.34, 0.014), (0, y, z), 'painel_solar', rot=(INC, 0, 0))
    for x in (-0.1, 0.1):                                                                # divisões das células
        y, z = no_painel(0, 0.014)
        L.caixa((0.008, 0.34, 0.003), (x, y, z), 'metal', rot=(INC, 0, 0))
    y, z = no_painel(0, 0.014)
    L.caixa((0.6, 0.008, 0.003), (0, y, z), 'metal', rot=(INC, 0, 0))
    L.caixa((0.08, 0.035, 0.1), (0.25, 0.165, 0.03), 'parede')                         # inversor
    L.cano((0.25, 0.165, 0.03), (0.25, 0.2, 0.0), 0.006, 'escuro', lados=3)


L.principal(__file__, construir)
