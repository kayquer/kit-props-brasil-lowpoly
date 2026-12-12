"""Fogão a lenha de quintal: corpo de tijolo com a chapa de ferro, panela numa boca, a fornalha acesa na frente,
chaminé de lata e duas achas de lenha no chão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.caixa((0.36, 0.22, 0.2), (0, 0, 0), 'tijolo')
    L.caixa((0.38, 0.24, 0.02), (0, 0, 0.2), 'escuro')                               # chapa
    L.cilindro(0.05, 0.008, (0.07, -0.03, 0.22), 'metal_escuro', lados=6)            # boca livre
    L.cilindro(0.065, 0.06, (-0.08, -0.02, 0.22), 'metal', lados=6, r_topo=0.07)     # panela
    L.cano((-0.15, -0.02, 0.27), (-0.2, -0.02, 0.27), 0.008, 'escuro', lados=3)
    L.caixa((0.12, 0.012, 0.08), (0.06, -0.113, 0.04), 'escuro')                     # fornalha
    L.caixa((0.08, 0.012, 0.035), (0.06, -0.117, 0.045), 'laranja')                  # brasa
    L.cano((0.14, 0.08, 0.22), (0.14, 0.08, 0.56), 0.025, 'metal_escuro', lados=4)   # chaminé
    L.cano((0.1, -0.2, 0.015), (0.28, -0.16, 0.015), 0.015, 'madeira', lados=4)      # lenha
    L.cano((0.12, -0.26, 0.015), (0.3, -0.25, 0.04), 0.015, 'madeira_escura', lados=4)


L.principal(__file__, construir)
