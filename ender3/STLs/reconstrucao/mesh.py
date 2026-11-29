import pickle,sys,math,numpy as np,trimesh
from shapely import affinity
from shapely.geometry import Polygon
layers=pickle.load(open(sys.argv[1],'rb')); out=sys.argv[2]; align=sys.argv[3]=='align'
ks=sorted(layers)
polys=[(layers[k][0],layers[k][1]) for k in ks]
ang=0
if align:
    # ângulo da maior aresta do corpo (camada 60) via retângulo mínimo
    body=polys[60][1]; body=max(getattr(body,'geoms',[body]),key=lambda p:p.area)
    mrr=body.minimum_rotated_rectangle; c=list(mrr.exterior.coords)
    e=[(c[i+1][0]-c[i][0],c[i+1][1]-c[i][1]) for i in range(2)]
    ang=math.degrees(math.atan2(*max(e,key=lambda v:math.hypot(*v))[::-1]))
    ang=ang-90*round(ang/90)   # alinhar ao eixo mais próximo
    ang=-ang
    print('rotação aplicada (graus):',round(ang,2))
allp=[p for _,p in polys if p]
cx,cy=allp[0].centroid.x,allp[0].centroid.y
tp=[]
for z,p in polys:
    q=affinity.rotate(p,ang,origin=(cx,cy)) if align else p
    tp.append((z,q.simplify(0.02)))
minx=min(q.bounds[0] for _,q in tp);miny=min(q.bounds[1] for _,q in tp)
from shapely import set_precision
tp=[(z,set_precision(affinity.translate(q,-minx,-miny),0.001)) for z,q in tp]
# agrupar camadas iguais
runs=[];z0=0.0
for z,q in tp:
    if runs and runs[-1][2].symmetric_difference(q).area<0.15: runs[-1][1]=z
    else: runs.append([z0,z,q])
    z0=z
meshes=[]
for a,b,q in runs:
    for g in getattr(q,'geoms',[q]):
        if g.area<0.05: continue
        m=trimesh.creation.extrude_polygon(g,b-a); m.apply_translation([0,0,a]); meshes.append(m)
import manifold3d as m3d
ms=[m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(m.vertices,dtype=np.float32),tri_verts=np.asarray(m.faces,dtype=np.uint32))) for m in meshes]
U=m3d.Manifold.batch_boolean(ms,m3d.OpType.Add)
mm=U.to_mesh()
V=np.asarray(mm.vert_properties)[:,:3]
M=trimesh.Trimesh(V,np.asarray(mm.tri_verts),process=False)
pass
M.remove_unreferenced_vertices()
print('manifold status',U.status(),'| faces',len(M.faces))
print('blocos',len(runs),'| watertight',M.is_watertight,'| volume mm3',round(M.volume),'| bbox',np.round(M.extents,2))
M.export(out)
