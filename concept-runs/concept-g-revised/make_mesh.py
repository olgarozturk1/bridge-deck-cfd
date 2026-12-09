"""Build the Concept G external, one-cell-span OpenFOAM mesh (Python 3 + NumPy)."""
import gzip
from pathlib import Path

import numpy as np

CASE = Path(__file__).resolve().parent
R = 1.4
BAND, FIRST, LAYERS = .36, .004/R, round(16*R)
X = np.array([-150, -44, -23, -16, 16, 25, 39, 90, 300])
HX = np.array([4, 1.4, .55, .21, .21, .35, .65, 1.5, 4])/R
Z = np.array([-145.3, -12, -4, -1, 10, 14, 24.4, 154.7])
HZ = np.array([4, 1.2, .50, .18, .18, .32, 1.1, 4])/R
BOX, FLOOR, ROOF = 28., -6., 15.4


def axis(start, stops, locations, sizes):
    coords = [start, *stops]
    sections = []
    for a,b in zip(coords, coords[1:]):
        h0,h1 = np.interp([a,b], locations, sizes)
        avg = h0 if np.isclose(h0,h1) else (h1-h0)/np.log(h1/h0)
        sections.append(a+(b-a)*fractions(int(np.ceil(abs(b-a)/avg)), h1/h0))
    return sections


def fractions(n, ratio):
    widths = np.geomspace(1, ratio, n)
    return np.r_[0, widths.cumsum()/widths.sum()]


def surface(t, upper, side):
    a,b,c,sign = (5.,3.8,15.,1) if upper else (8.5,5.6,11.5,-1)
    wall = np.column_stack((c+a*np.sin(t), 5.6+sign*b*np.cos(t)))
    norm = np.column_stack((np.sin(t)/a, sign*np.cos(t)/b))
    norm /= np.linalg.norm(norm, axis=1)[:, None]
    length_x = (BOX-wall[:,0])/np.maximum(norm[:,0], 1e-14)
    height = ROOF if upper else FLOOR
    length_z = abs(height-wall[:,1])/np.maximum(abs(norm[:,1]), 1e-14)
    box = wall + norm*np.minimum(length_x,length_z)[:, None]
    return tuple(p*[side,1] for p in (wall,wall+BAND*norm,box))


def along(curve):
    mid = (curve[1:]+curve[:-1])/2
    widths = np.column_stack((np.interp(mid[:,0],X,HX),np.interp(mid[:,1],Z,HZ)))
    return np.linalg.norm(np.diff(curve,axis=0)/widths,axis=1).sum()


def panels():
    for upper in [True,False]:
        wide, z, sign = (15.,9.4,1) if upper else (11.5,0.,-1)
        count = int(np.ceil(2*wide/np.interp(0,X,HX)))
        flat = np.column_stack((np.linspace(-wide,wide,count+1),np.full(count+1,z)))
        yield flat,flat+[0,sign*BAND],flat+[0,(ROOF if upper else FLOOR)-z]
        for side in [-1,1]:
            # Split where a wall normal reaches a corner of the transition rectangle.
            lo,hi=0.,np.pi/2
            for _ in range(55):
                t=(lo+hi)/2
                if abs(surface(np.array([t]),upper,side)[2][0,0]) < BOX-1e-12:
                    lo=t
                else:
                    hi=t
            # Two panels meet at the corner of the transition rectangle. Map
            # both by arc length so neighboring wall faces have similar widths.
            corner=(lo+hi)/2
            for a,b in [(0.,corner),(corner,np.pi/2)]:
                angles=np.linspace(a,b,1001)
                arc,_,box=surface(angles,upper,side)
                lengths=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(arc,axis=0),axis=1))]
                count=max(1,int(np.ceil(max(along(arc),along(box)))))
                # Match physical widths across the panel joins, even where the
                # far-field spacing requests a different average panel density.
                end_widths=(2*wide/(len(flat)-1), .065) if a==0 else (.065, .08)
                idx=np.arange(count)
                left=np.exp(-idx/3.0)
                right=np.exp(-(count-1-idx)/3.0)
                core=1-left-right
                nominal=(lengths[-1]-end_widths[0]*left.sum()-end_widths[1]*right.sum())/core.sum()
                widths=end_widths[0]*left+nominal*core+end_widths[1]*right
                t=np.interp(np.r_[0,np.cumsum(widths)],lengths,angles)
                wall,ring,box=surface(t,upper,side)
                yield wall,ring,np.linspace(box[0],box[-1],count+1)


def strip(a,b,f):
    return a[None,:,:]+f[:,None,None]*(b-a)[None,:,:]


def blocks():
    lo,hi=1.,2.
    for _ in range(60):
        q=(lo+hi)/2
        if FIRST*np.sum(q**np.arange(LAYERS))<BAND: lo=q
        else: hi=q
    layers=fractions(LAYERS,((lo+hi)/2)**(LAYERS-1))
    assert abs(layers[1]*BAND-FIRST)<1e-12
    far_x = {-1:axis(-BOX,[-44,-150],X,HX), 1:axis(BOX,[39,90,300],X,HX)}
    far_z = {-1:axis(FLOOR,[-12,-145.3],Z,HZ), 1:axis(ROOF,[24.4,154.7],Z,HZ)}
    for wall,ring,box in panels():
        yield strip(wall,ring,layers)
        # A common radial count gives conformal joins between all curved panels.
        distance=np.linalg.norm(box-ring,axis=1)
        first=BAND*(layers[-1]-layers[-2])*1.1
        low=np.ones_like(distance)*0.8
        high=np.ones_like(distance)*1.25
        power=np.arange(52)[:,None]
        for _ in range(40):
            q=(low+high)/2
            short=first*np.sum(q**power,axis=0)<distance
            low=np.where(short,q,low)
            high=np.where(short,high,q)
        widths=((low+high)/2)**power
        frac=np.vstack([np.zeros_like(distance),np.cumsum(widths,axis=0)/widths.sum(axis=0)])
        yield ring+frac[:,:,None]*(box-ring)
        dim=0 if np.ptp(box[:,0])<1e-8 else 1
        intervals=(far_x if dim==0 else far_z)[int(np.sign(box[0,dim]))]
        for coords in intervals:
            grid=np.broadcast_to(box,(len(coords),*box.shape)).copy()
            grid[:,:,dim]=coords[:,None]
            yield grid
    for xs in far_x.values():
        for zs in far_z.values():
            for x in xs:
                for z in zs:
                    yield np.stack(np.meshgrid(x,z),axis=-1)


def section():
    all_points,all_quads=[],[]
    offset=0
    for grid in blocks():
        n,m=grid.shape[:2]
        ids=np.arange(n*m).reshape(n,m)+offset
        quad=np.stack([ids[:-1,:-1],ids[:-1,1:],ids[1:,1:],ids[1:,:-1]],axis=-1).reshape(-1,4)
        pts=grid.reshape(-1,2)
        edges=np.roll(pts[quad-offset],-1,axis=1)-pts[quad-offset]
        turns=edges[:,:,0]*np.roll(edges[:,:,1],-1,axis=1)-edges[:,:,1]*np.roll(edges[:,:,0],-1,axis=1)
        if np.all(turns<0): quad=quad[:,::-1]
        elif not np.all(turns>0): raise ValueError("Non-convex or inverted mesh cell")
        all_points.append(pts);all_quads.append(quad);offset+=len(pts)
    pts,unique=np.unique(np.round(np.concatenate(all_points),9),axis=0,return_inverse=True)
    return pts,unique.reshape(-1)[np.concatenate(all_quads)]


def table(folder,name,kind,data,fmt):
    header=f'FoamFile\n{{\n version 2.0;\n format ascii;\n class {kind};\n location "constant/polyMesh";\n object {name};\n}}\n'
    with gzip.open(folder/(name+'.gz'),'wt',compresslevel=3) as f:
        f.write(f'{header}\n{len(data)}\n(\n')
        np.savetxt(f,data,fmt=fmt)
        f.write(')\n')


def write_mesh(folder,p,quad):
    n=len(p); nc=len(quad)
    # Quadrilaterals run counterclockwise in x-z, giving the front plane normal -y.
    directed=np.stack([quad,np.roll(quad,-1,axis=1)],axis=-1).reshape(-1,2)
    _,first,indices,uses=np.unique(np.sort(directed,axis=1),axis=0,return_index=True,return_inverse=True,return_counts=True)
    if max(uses)>2: raise ValueError("Non-manifold edge")
    owner=first//4
    other=np.zeros_like(first)
    np.maximum.at(other,indices.reshape(-1),np.arange(len(directed))//4)
    a,b=directed[first].T
    inner=np.where(uses==2)[0]
    inner=inner[np.lexsort((other[inner],owner[inner]))]
    outer=np.where(uses==1)[0]
    nb=other[inner]
    outer_pos=p[directed[first[outer]]]
    patches={}
    remaining=np.ones(len(outer),dtype=bool)
    for name,dim,target in [('inlet',0,-150),('outlet',0,300),('bottom',1,-145.3),('top',1,154.7)]:
        where=(outer_pos[:,:,dim]==target).all(axis=1)
        patches[name]=outer[where]
        remaining &= ~where
    patches['bridge']=outer[remaining]
    wall_ids=np.unique(np.r_[a[patches['bridge']],b[patches['bridge']]])
    wall=sum(len(panel[0])-1 for panel in panels())
    if len(patches['bridge'])!=wall or len(wall_ids)!=wall: raise ValueError("Unexpected open interface or wall")
    order=np.concatenate([inner,*patches.values()])
    faces=np.column_stack((a[order],a[order]+n,b[order]+n,b[order]))
    faces=np.vstack((faces,quad,quad[:,::-1]+n))
    points=np.column_stack((np.tile(p[:,0],2),np.repeat([0,1],n),np.tile(p[:,1],2)))
    table(folder,'points','vectorField',points,'(%.10g %.1f %.10g)')
    table(folder,'faces','faceList',faces,'4(%d %d %d %d)')
    table(folder,'owner','labelList',np.r_[owner[order],np.arange(nc),np.arange(nc)],'%d')
    table(folder,'neighbour','labelList',nb,'%d')
    sizes={name:len(edges) for name,edges in patches.items()}
    sizes['frontAndBack']=2*nc
    types={'top':'symmetryPlane','bottom':'symmetryPlane','bridge':'wall','frontAndBack':'empty'}
    with (folder/'boundary').open('w') as f:
        f.write('FoamFile { version 2.0; format ascii; class polyBoundaryMesh; location "constant/polyMesh"; object boundary; }\n6\n(\n')
        start=len(inner)
        for name,size in sizes.items():
            f.write(f'{name}\n{{ type {types.get(name,"patch")}; nFaces {size}; startFace {start}; }}\n')
            start+=size
        f.write(')\n')
    print(f'{nc:,} hexahedra; {wall} bridge faces; {len(inner):,} internal faces.')


if __name__=='__main__':
    from tempfile import TemporaryDirectory
    dest=CASE/'constant/polyMesh'
    if dest.exists(): raise SystemExit(f'Mesh already exists at {dest}')
    with TemporaryDirectory(dir=dest.parent) as tmp:
        mesh=Path(tmp)/'polyMesh';mesh.mkdir()
        write_mesh(mesh,*section())
        mesh.rename(dest)
