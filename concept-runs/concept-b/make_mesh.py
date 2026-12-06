#!/usr/bin/env python3
"""Create a conformal, single-layer blockMesh with a graded band around the deck."""
import math
from pathlib import Path

RADIUS = 0.36
FIRST = 0.004 / 1.4
LAYERS = 22
CASE = Path(__file__).resolve().parent


# In the drawing the plate coordinates are centreline dimensions. Offset each
# inclined face by half the plate thickness, mitre at the nose and trim the
# welded ends flush with the deck top and the underside of the bottom flange.
HALF_PLATE = 0.175
LOWER_SLOPE = (19 - 11.5) / 5.6
UPPER_SLOPE = (15 - 19) / (9.4 - 5.6)
BOTTOM_X = 11.5 + HALF_PLATE * math.hypot(1, LOWER_SLOPE)
TOP_X = 15 + HALF_PLATE * math.hypot(1, UPPER_SLOPE)
APEX_Z = (TOP_X - 9.4 * UPPER_SLOPE - BOTTOM_X) / (LOWER_SLOPE - UPPER_SLOPE)
SIDE = 15.0


def bridge():
    # Orthogonal template. The central recess follows the exposed faces of
    # the original flanges and webs. Fairing cavities are sealed.
    return [(-SIDE, 0), (-7.5, 0), (-7.5, .625), (-9.325, .625),
            (-9.325, 7.375), (-7.5, 7.375), (-7.5, 8),
            (7.5, 8), (7.5, 7.375), (9.325, 7.375), (9.325, .625),
            (7.5, .625), (7.5, 0), (SIDE, 0), (SIDE, APEX_Z),
            (SIDE, 9.4), (-SIDE, 9.4), (-SIDE, APEX_Z)]


def physical_x(x, z):
    # Continuous deformation, limited to a band around each fairing.
    if z < 0:
        shift = (BOTTOM_X - SIDE) * max(0, 1 + z / 12)
    elif z > 9.4:
        shift = (TOP_X - SIDE) * max(0, 1 - (z - 9.4) / 15)
    else:
        shift = min(BOTTOM_X + LOWER_SLOPE*z, TOP_X + UPPER_SLOPE*(z-9.4)) - SIDE
    a = abs(x)
    weight = max(0, min(1, (a-10)/(SIDE-10), (44-a)/(44-SIDE)))
    return x + math.copysign(1, x) * weight * shift


def outward(a, b):
    dx, dz = b[0]-a[0], b[1]-a[1]
    length = math.hypot(dx, dz)
    return dz / length, -dx / length


def inside(x, z, polygon):
    crossings = sum(a[0] > x and min(a[1], b[1]) < z < max(a[1], b[1])
                    for a, b in zip(polygon, polygon[1:] + polygon[:1]) if a[0] == b[0])
    return crossings % 2 == 1


def axis(coords, breaks, sizes):
    planes = sorted(set(coords).union(breaks))
    cells = {}
    ratios = {}
    def target(x):
        for lo, hi, h0, h1 in zip(breaks, breaks[1:], sizes, sizes[1:]):
            if lo <= x <= hi:
                return (h0 + (h1-h0)*(x-lo)/(hi-lo)) / 1.4
        raise ValueError(x)
    for a, b in zip(planes, planes[1:]):
        ha, hb = target(a), target(b)
        avg = ha if math.isclose(ha, hb) else (hb-ha)/math.log(hb/ha)
        cells[a,b] = math.ceil((b-a)/avg)
        ratios[a,b] = hb/ha
    return planes, cells, ratios


def mesh():
    wall = bridge()
    ring = []
    for i, p in enumerate(wall):
        n = outward(wall[i-1], p)
        m = outward(p, wall[(i+1) % len(wall)])
        ring.append(tuple(round(v + RADIUS*(u+w)/(1+n[0]*m[0]+n[1]*m[1]), 8) for v,u,w in zip(p,n,m)))
    x, nx, gx = axis([p[0] for p in ring], [-150,-44,-23,-16,16,25,39,90,300], [4,1.4,.55,.21,.21,.35,.65,1.5,4])
    z, nz, gz = axis([p[1] for p in ring], [-145.3,-12,-4,-1,10,14,24.4,154.7], [4,1.2,.50,.18,.18,.32,1.1,4])
    vertices, blocks, sides, ends = {}, [], {}, []
    def add(poly, n, k, g, h):
        a,b,c,d = poly
        def vertex(p,y):
            point = (round(physical_x(*p),8), y, round(p[1],8))
            return vertices.setdefault(point,len(vertices))
        ids = [vertex(p,y) for p,y in [(a,0),(b,0),(b,1),(a,1),(d,0),(c,0),(c,1),(d,1)]]
        physical = [(physical_x(*p), p[1]) for p in poly]
        for i, (px, pz) in enumerate(physical):
            ax, az = physical[i-1]
            bx, bz = physical[(i+1) % 4]
            if (px-ax)*(bz-pz) - (pz-az)*(bx-px) <= 0:
                raise ValueError(f"Folded block: {physical}")
        blocks.append(f'hex {foam(ids)} ({n} 1 {k}) simpleGrading ({g:.12g} 1 {h:.12g})')
        for face in [(0,3,2,1),(1,2,6,5),(4,5,6,7),(0,4,7,3)]:
            order = tuple(ids[i] for i in face)
            key = tuple(sorted(order))
            if key in sides:
                del sides[key]
            else:
                sides[key] = order
        ends.extend(tuple(ids[i] for i in face) for face in [(0,1,5,4),(3,7,6,2)])
    for a,b in zip(x,x[1:]):
        for c,d in zip(z,z[1:]):
            if not inside((a+b)/2,(c+d)/2,ring):
                add([(a,c),(b,c),(b,d),(a,d)],nx[a,b],nz[c,d],gx[a,b],gz[c,d])
    lo,hi = 1.,2.
    for _ in range(60):
        q=(lo+hi)/2
        if FIRST*sum(q**i for i in range(LAYERS)) < RADIUS:
            lo=q
        else:
            hi=q
    for i, a in enumerate(ring):
        j=(i+1)%len(ring)
        b=ring[j]
        dim=int(a[0]==b[0])
        planes,counts,ratios = (z,nz,gz) if dim else (x,nx,gx)
        start,stop=a[dim],b[dim]
        cuts=[v for v in planes if min(start,stop)<=v<=max(start,stop)]
        if start>stop:
            cuts.reverse()
        def interp(p1,p2,v):
            t=(v-start)/(stop-start)
            return tuple(s + t*(e-s) for s,e in zip(p1,p2))
        for u,v in zip(cuts,cuts[1:]):
            key=tuple(sorted((u,v)))
            g=ratios[key] if v<u else 1/ratios[key]
            add([interp(wall[i],wall[j],v),interp(wall[i],wall[j],u),
                 interp(a,b,u),interp(a,b,v)],counts[key],LAYERS,g,q**(LAYERS-1))
    points=list(vertices)
    patches={name: [] for name in ('inlet','outlet','bottom','top','bridge')}
    for face in sides.values():
        coords=[points[i] for i in face]
        for name,dim,value in [('inlet',0,x[0]),('outlet',0,x[-1]),('bottom',2,z[0]),('top',2,z[-1])]:
            if all(p[dim]==value for p in coords):
                break
        else:
            name='bridge'
        patches[name].append(face)
    patches['frontAndBack']=ends
    types={'bridge':'wall','bottom':'symmetryPlane','top':'symmetryPlane','frontAndBack':'empty'}
    lines=['FoamFile { version 2.0; format ascii; class dictionary; object blockMeshDict; }',
           'scale 1;', 'vertices (', *(foam(p) for p in points), ');','blocks (',*blocks,');','boundary (']
    for name,faces in patches.items():
        lines.extend([name, '{',f'type {types.get(name,"patch")};','faces (',*(foam(f) for f in faces),');','}'])
    (CASE/'system/blockMeshDict').write_text('\n'.join(lines+[');','mergePatchPairs ();','']))


def foam(items):
    return '('+' '.join(map(str,items))+')'


if __name__=='__main__':
    mesh()
