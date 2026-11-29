import pickle,sys,math
from collections import defaultdict
from shapely.geometry import LineString,Polygon,MultiPolygon,Point
from shapely.ops import linemerge,unary_union
segs=pickle.load(open(sys.argv[1],'rb'))
obj=[o for o in set(s[0] for s in segs) if o.startswith(sys.argv[2])][0]
L=defaultdict(list); Zs={}
for o,l,z,t,w,x0,y0,x1,y1 in segs:
    if o!=obj: continue
    Zs[l]=z
    if t in('Outer wall','Overhang wall'): L[l].append(((x0,y0),(x1,y1)))
def rings(lines):
    ls=[LineString(p) for p in lines]
    m=linemerge(ls)
    geoms=[m] if m.geom_type=='LineString' else list(m.geoms)
    out=[]
    for g in geoms:
        c=list(g.coords)
        if len(c)<4: continue
        if math.dist(c[0],c[-1])>1.0: continue   # aberto: ignora
        if c[0]!=c[-1]: c.append(c[0])
        p=Polygon(c)
        if not p.is_valid: p=p.buffer(0)
        if p.area>0.2: out.append(p)
    return out
layers={}
for l in sorted(L):
    rs=rings(L[l]); rs.sort(key=lambda p:-p.area)
    solid=None
    for i,p in enumerate(rs):
        depth=sum(1 for q in rs[:i] if q.contains(p.representative_point()))
        solid = p if solid is None else (solid.union(p) if depth%2==0 else solid.difference(p))
    # centerline da parede externa -> superfície real = +meia largura
    solid=solid.buffer(0.21,join_style=2,mitre_limit=2) if solid is not None else None
    layers[l]=(Zs[l],solid)
pickle.dump(layers,open(sys.argv[3],'wb'))
h=[0.2]+[0.25]*(len(layers)-1)
vol=sum(s.area*0.25 for z,s in layers.values() if s)
print(obj,len(layers),'camadas; zmax',max(z for z,_ in layers.values()),'vol mm3 ~',round(vol))
for l in list(layers)[:3]+list(layers)[-2:]:
    z,s=layers[l]; print(l,z,s.geom_type,round(s.area,1),[round(v,1) for v in s.bounds],len(getattr(s,'geoms',[s])),'furos',sum(len(g.interiors) for g in getattr(s,'geoms',[s])))
# volume de filamento do objeto
r=(1.75/2)**2*math.pi; fil=0
