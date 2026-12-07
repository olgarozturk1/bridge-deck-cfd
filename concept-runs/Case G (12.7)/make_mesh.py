#!/usr/bin/env python3
"""Generate the external two-dimensional mesh for Concept G (design §3.4)."""
import math
from pathlib import Path

CASE = Path(__file__).resolve().parent
BAND = 0.36
FIRST = 0.0025
LAYERS = 26
# Rectangle reached by rays following the fairing normals.
XBOX, BOTTOM, TOP = 28.0, -6.0, 15.4


def foam(values):
    return '(' + ' '.join(f'{v:.12g}' for v in values) + ')'


def graded_layers(total, first, count):
    lo, hi = 1., 2.
    for _ in range(64):
        ratio = (lo + hi) / 2
        if first * sum(ratio**i for i in range(count)) < total:
            lo = ratio
        else:
            hi = ratio
    return ratio**(count - 1)


def curve(upper, t):
    # Right-hand ellipse from the flat to the nose. t is in radians.
    a, b, x0, sign = (5., 3.8, 15., 1) if upper else (8.5, 5.6, 11.5, -1)
    x, z = x0 + a*math.sin(t), 5.6 + sign*b*math.cos(t)
    nx, nz = math.sin(t)/a, sign*math.cos(t)/b
    length = math.hypot(nx, nz)
    nx, nz = nx/length, nz/length
    dx = (XBOX-x)/nx if nx > 1e-12 else math.inf
    dz = ((TOP if upper else BOTTOM)-z)/nz if abs(nz) > 1e-12 else math.inf
    distance = min(dx, dz)
    return ((x,z), (x+BAND*nx,z+BAND*nz), (x+distance*nx,z+distance*nz))


def fairing_segments(upper, side):
    # Split precisely at the normal through the outer corner.
    lo, hi = 0., math.pi/2
    for _ in range(60):
        angle = (lo+hi)/2
        if curve(upper,angle)[2][0] < XBOX-1e-12:
            lo = angle
        else:
            hi = angle
    angles = sorted({i*math.pi/16 for i in range(9)} | {(lo+hi)/2})
    segments = []
    for start,end in zip(angles,angles[1:]):
        sample = []
        for j in range(17):
            sections = curve(upper,start+(end-start)*j/16)
            sample.append([(side*x,z) for x,z in sections])
        # Order each edge clockwise around the solid.
        if (upper and side < 0) or (not upper and side > 0):
            sample.reverse()
        segments.append(sample)
    return segments


def flat(x0, x1, z, sign):
    return [[(x,z), (x,z+sign*BAND), (x,TOP if sign>0 else BOTTOM)] for x in (x0,x1)]


def far_intervals(side):
    # (end coordinate, cells, last/first width), all going outwards.
    if side == 'outlet':
        return [(75.,255,1.45),(105.,92,2.),(165.,68,3.),(300.,52,2.)]
    if side == 'inlet':
        return [(-48.,69,2.7),(-80.,43,2.4),(-150.,36,2.4)]
    if side == 'top':
        return [(25.4,40,2.),(55.4,45,3.),(154.7,52,2.4)]
    return [(-16.,40,2.),(-46.,45,3.),(-145.3,52,2.4)]


def mesh():
    vertices, blocks, curves, outer_faces, ends = {}, [], [], {}, []
    cells = 0

    def vertex(p,y):
        key = (round(p[0],9),y,round(p[1],9))
        return vertices.setdefault(key,len(vertices))

    def block(points, n, m, g=1., h=1.):
        nonlocal cells
        a,b,c,d = points
        # Keep all local coordinate systems right-handed.
        cross = (b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0])
        if cross < 0:
            a,b,c,d = b,a,d,c
            g=1/g
        if abs(cross)<1e-10:
            raise ValueError(f'Degenerate block {points}')
        ids=[vertex(p,y) for p,y in [(a,0),(b,0),(b,1),(a,1),(d,0),(c,0),(c,1),(d,1)]]
        blocks.append(f'hex {foam(ids)} ({n} 1 {m}) simpleGrading {foam((g,1,h))}')
        cells += n*m
        for indices in [(0,3,2,1),(1,2,6,5),(4,5,6,7),(3,0,4,7)]:
            face=tuple(ids[i] for i in indices)
            key=tuple(sorted(face))
            if key in outer_faces:
                del outer_faces[key]
            else:
                outer_faces[key]=face
        ends.extend(tuple(ids[i] for i in indices) for indices in [(0,1,5,4),(3,7,6,2)])

    segments=[flat(-15,15,9.4,1),flat(11.5,-11.5,0,-1)]
    for side in (-1,1):
        for upper in (True,False):
            segments.extend(fairing_segments(upper,side))
    wall_keys = set()
    for sample in segments:
        wall0, ring0, box0 = sample[0]
        wall1, ring1, box1 = sample[-1]
        arc = sum(math.dist(a[0],b[0]) for a,b in zip(sample,sample[1:]))
        count = math.ceil(max(arc/.145, math.dist(box0,box1)/.19))
        block((wall0,wall1,ring1,ring0),count,LAYERS,h=graded_layers(BAND,FIRST,LAYERS))
        wall_keys.add(tuple(sorted(vertex(p,y) for p in (wall0,wall1) for y in (0,1))))
        block((ring0,ring1,box1,box0),count,66,h=3.)
        if len(sample)>2:
            for level in (0,1):
                for y in (0,1):
                    i,j=vertex(sample[0][level],y),vertex(sample[-1][level],y)
                    pts=' '.join(foam((row[level][0],y,row[level][1])) for row in sample[1:-1])
                    curves.append(f'polyLine {i} {j} ({pts})')
        if abs(box0[0]-box1[0])<1e-7:
            axis=0
            name='outlet' if box0[0]>0 else 'inlet'
        else:
            assert abs(box1[1]-box0[1])<1e-7
            axis=1
            name='top' if box0[1]>0 else 'bottom'
        a,b=box0,box1
        for stop,n,g in far_intervals(name):
            c=(stop,b[1]) if axis==0 else (b[0],stop)
            d=(stop,a[1]) if axis==0 else (a[0],stop)
            block((a,b,c,d),count,n,h=g)
            a,b=d,c

    for sx in (-1,1):
        for sz in (-1,1):
            x0=sx*XBOX
            for x,n,g in far_intervals('inlet' if sx<0 else 'outlet'):
                z0=TOP if sz>0 else BOTTOM
                for z,m,h in far_intervals('top' if sz>0 else 'bottom'):
                    block(((x0,z0),(x,z0),(x,z),(x0,z)),n,m,g,h)
                    z0=z
                x0=x

    points=list(vertices)
    patches={k:[] for k in ('inlet','outlet','top','bottom','bridge')}
    for key,face in outer_faces.items():
        if key in wall_keys:
            patches['bridge'].append(face)
            continue
        for name,axis,position in [('inlet',0,-150),('outlet',0,300),('top',2,154.7),('bottom',2,-145.3)]:
            if all(abs(points[i][axis]-position)<1e-7 for i in face):
                patches[name].append(face)
                break
        else:
            raise ValueError(f'Unmatched internal face {face}')
    assert len(patches['bridge'])==len(wall_keys)
    patches['frontAndBack']=ends
    types={'bridge':'wall','top':'symmetryPlane','bottom':'symmetryPlane','frontAndBack':'empty'}
    lines=['FoamFile { version 2.0; format ascii; class dictionary; object blockMeshDict; }','scale 1;',
           'vertices (',*map(foam,points),');','blocks (',*blocks,');','edges (',*curves,');','boundary (']
    for name,faces in patches.items():
        lines.extend([name,'{',f'    type {types.get(name,"patch")};','    faces (',*map(foam,faces),'    );','}'])
    (CASE/'system/blockMeshDict').write_text('\n'.join(lines+[');','mergePatchPairs ();','']))
    print(f'{cells:,} cells in {len(blocks)} blocks')


if __name__=='__main__':
    mesh()
