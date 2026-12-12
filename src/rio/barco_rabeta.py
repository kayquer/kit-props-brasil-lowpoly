"""Barco ribeirinho de rabeta boiando: casco azul de popa reta com a borda branca, dois bancos e o motor de rabeta
com o eixo comprido saindo para trás."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def casco(escala, z, h, cor):
    """Contorno com proa pontuda (-Y) e popa reta (+Y), extrudado de z até z + h."""
    pts = [(0, -0.46), (0.13, -0.22), (0.15, 0.32), (-0.15, 0.32), (-0.13, -0.22)]
    L.prisma([(x * escala, y * escala) for x, y in pts], h, (0, 0, z), cor, eixo='Z')


def construir():
    casco(1.0, -0.03, 0.08, 'telhado_azul')
    casco(1.06, 0.05, 0.04, 'parede')
    casco(0.88, 0.055, 0.038, 'madeira')
    for y in (-0.12, 0.12):
        L.caixa((0.25, 0.05, 0.015), (0, y, 0.093), 'madeira_escura')
    # Motor de rabeta na popa
    L.caixa((0.07, 0.08, 0.06), (0.0, 0.3, 0.09), 'vermelho')
    L.cano((0.0, 0.33, 0.12), (0.0, 0.72, -0.02), 0.01, 'metal', lados=4)
    L.cano((0.0, 0.27, 0.14), (0.04, 0.14, 0.19), 0.008, 'metal_escuro', lados=3)
    L.caixa((0.05, 0.012, 0.03), (0.0, 0.71, -0.035), 'metal_escuro')


L.principal(__file__, construir)
