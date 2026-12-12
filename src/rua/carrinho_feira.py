"""Carrinho de feira de puxar: sacola de lona azul numa armação de ferro com duas rodinhas e o pezinho, com um pé
de alface e cheiro-verde aparecendo em cima."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    for x in (-0.11, 0.11):
        L.cilindro(0.06, 0.025, (x - 0.0125, 0.05, 0.052), 'escuro', lados=6, rot=(0, 90, 0))
    L.cano((-0.1, 0.05, 0.052), (0.1, 0.05, 0.052), 0.008, 'metal_escuro', lados=3)        # eixo
    L.caixa((0.19, 0.15, 0.015), (0, 0, 0.055), 'metal')                                  # fundo
    L.caixa((0.18, 0.14, 0.26), (0, 0, 0.07), 'telhado_azul')                             # sacola
    for x in (-0.095, 0.095):
        L.cano((x, 0.08, 0.06), (x * 0.95, 0.12, 0.52), 0.008, 'metal', lados=3)          # armação
    L.cano((-0.1, 0.12, 0.52), (0.1, 0.12, 0.52), 0.012, 'escuro', lados=4)               # alça
    L.cano((0, -0.07, 0.06), (0, -0.09, 0.0), 0.007, 'metal', lados=3)                    # pezinho
    L.esfera(0.06, (-0.03, -0.02, 0.34), 'folha', escala=(1.1, 1.0, 0.8))                 # alface
    for x, dx in ((0.04, 0.02), (0.06, -0.01)):
        L.cano((x, 0.03, 0.3), (x + dx, 0.04, 0.44), 0.008, 'verde_escuro', lados=3)      # cheiro-verde


L.principal(__file__, construir)
