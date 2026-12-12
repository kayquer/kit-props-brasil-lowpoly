"""Samambaia no chão da mata: touceira de cinco folhas compridas dobradas no meio, subindo em arco e caindo nas
pontas, verdes por cima e verde-escuras por baixo."""
import math
import os
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def folha(ang, comp, alt):
    """Fronde em arco ao longo da direção `ang` (graus): seção em V (nervura no alto), quatro trechos e a ponta."""
    a = math.radians(ang)
    fx, fy = math.cos(a), math.sin(a)          # para fora
    lx, ly = -fy, fx                           # para o lado
    secoes = []
    for t in (0.0, 0.25, 0.5, 0.75, 1.0):
        d = comp * t
        z = 0.03 + alt * (2.4 * t - 2.1 * t * t)
        w = 0.05 * math.sin(math.pi * (0.15 + 0.85 * t))
        c = Vector((fx * d, fy * d, z))
        lado = Vector((lx * w, ly * w, -0.35 * w))
        lado2 = Vector((-lx * w, -ly * w, -0.35 * w))
        secoes.append((c + lado, c, c + lado2))
    for cor, dz, de_cima in (('verde', 0.0, True), ('verde_escuro', -0.005, False)):
        bm = bmesh.new()
        vs = [[bm.verts.new(p + Vector((0, 0, dz))) for p in s] for s in secoes[:-1]]
        ponta = bm.verts.new(secoes[-1][1] + Vector((0, 0, dz)))
        faces = []
        for i in range(len(vs) - 1):
            e, m, d = vs[i]
            e2, m2, d2 = vs[i + 1]
            faces += [(e, e2, m2, m), (m, m2, d2, d)]
        e, m, d = vs[-1]
        faces += [(e, ponta, m), (m, ponta, d)]
        for f in faces:
            face = bm.faces.new(f)
            face.normal_update()
            if (face.normal.z > 0) != de_cima:
                face.normal_flip()
        L._objeto(bm, cor, 'folha')


def construir():
    L.cone(0.045, 0.06, (0, 0, 0), 'madeira_escura', lados=5)
    for i, (comp, alt) in enumerate(((0.3, 0.22), (0.26, 0.26), (0.32, 0.2), (0.27, 0.24), (0.29, 0.23))):
        folha(i * 72 + 20, comp, alt)


L.principal(__file__, construir)
