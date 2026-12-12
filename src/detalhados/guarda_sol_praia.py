"""Canto de praia: guarda-sol de gomos amarelos e azuis fincado na areia, duas cadeiras de praia baixas, caixa
de isopor com um coco em cima e uma canga estendida."""
import math
import os
import sys

import bmesh

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def gomo(a, b, c, cor, esp=0.012):
    """Gomo triangular do guarda-sol com uma espessurinha (fica visível por baixo também)."""
    bm = bmesh.new()
    cima = [bm.verts.new(p) for p in (a, b, c)]
    baixo = [bm.verts.new((p[0], p[1], p[2] - esp)) for p in (a, b, c)]
    bm.faces.new(cima)
    bm.faces.new(list(reversed(baixo)))
    for i in range(3):
        j = (i + 1) % 3
        bm.faces.new((cima[i], baixo[i], baixo[j], cima[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return L._objeto(bm, cor, 'gomo')


def cadeira(x, y, cor):
    """Cadeira de praia baixa de frente para -Y: lona do assento e do encosto em armação de alumínio."""
    for dx in (-0.085, 0.085):
        L.cano((x + dx, y - 0.08, 0), (x + dx, y - 0.08, 0.1), 0.008, 'metal', lados=3)
        L.cano((x + dx, y + 0.1, 0), (x + dx, y + 0.06, 0.09), 0.008, 'metal', lados=3)
        L.cano((x + dx, y + 0.06, 0.09), (x + dx, y + 0.15, 0.3), 0.008, 'metal', lados=3)
    L.caixa((0.17, 0.16, 0.012), (x, y - 0.01, 0.085), cor, rot=(-8, 0, 0))
    L.caixa((0.17, 0.012, 0.22), (x, y + 0.065, 0.09), cor, rot=(-24, 0, 0))


def construir():
    L.cilindro(0.52, 0.015, (0, 0, 0), 'areia', lados=10)
    # Guarda-sol
    topo = (0.04, 0.1, 0.8)
    L.cano((0.04, 0.1, 0.0), topo, 0.012, 'parede', lados=4)
    apice = (topo[0], topo[1], topo[2] + 0.05)
    n, r = 8, 0.46
    borda = [(topo[0] + r * math.cos(2 * math.pi * k / n), topo[1] + r * math.sin(2 * math.pi * k / n), topo[2] - 0.1)
             for k in range(n)]
    for k in range(n):
        gomo(apice, borda[k], borda[(k + 1) % n], 'amarelo' if k % 2 else 'telhado_azul')
    L.cone(0.02, 0.04, apice, 'parede', lados=4)
    # Cadeiras, isopor com coco, canga
    cadeira(-0.18, -0.12, 'vermelho')
    cadeira(0.17, -0.16, 'verde')
    L.caixa((0.15, 0.11, 0.1), (0.33, 0.14, 0.015), 'branco', chanfro=0.008)
    L.caixa((0.16, 0.12, 0.022), (0.33, 0.14, 0.115), 'telhado_azul', chanfro=0.006)
    L.esfera(0.042, (0.33, 0.13, 0.172), 'verde', escala=(1, 1, 0.9))
    L.cano((0.33, 0.13, 0.2), (0.35, 0.12, 0.25), 0.004, 'vermelho', lados=3)
    L.caixa((0.22, 0.36, 0.004), (-0.28, 0.22, 0.015), 'flor_rosa', rot=(0, 0, 18))


L.principal(__file__, construir)
