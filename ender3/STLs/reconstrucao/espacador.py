# Espaçadores do BLTouch com o contorno arredondado da aba do carro A4T v22.
# Contorno: orelhas R4,6 em volta dos furos M3 (18 mm) + topo reto a 6,2 mm do eixo dos furos,
# cantos R1, simétrico em cima e embaixo. Furos do calço original: Ø3,4 (M3) e Ø7,5 central.
# Uso: python espacador.py <pasta_saida>
import trimesh,numpy as np,sys,os
from shapely.geometry import Point,MultiPoint
from shapely.ops import unary_union
OUT=sys.argv[1]
PASSO=18.0          # distância entre furos M3
R_ORELHA=4.6        # raio das orelhas
MEIA_ALT=6.2        # do eixo dos furos até o topo reto
X_RETO=4.6          # meia largura do trecho reto (x 9..18,2 na aba)
R_CANTO=1.0
D_M3,D_CENTRO=3.4,7.5
ESPESSURAS=[0.5,1.0,1.5,2.0]
def circ(x,y,r): return Point(x,y).buffer(r,resolution=64)
h=PASSO/2
partes=[circ(-h,0,R_ORELHA),circ(h,0,R_ORELHA)]
for sx in (-1,1):
    for sy in (-1,1):
        partes.append(circ(sx*(X_RETO-R_CANTO),sy*(MEIA_ALT-R_CANTO),R_CANTO))
contorno=unary_union(partes).convex_hull
furos=unary_union([circ(-h,0,D_M3/2),circ(h,0,D_M3/2),circ(0,0,D_CENTRO/2)])
forma=contorno.difference(furos)
b=forma.bounds; print(f'contorno: {b[2]-b[0]:.2f} x {b[3]-b[1]:.2f} mm, área {forma.area:.1f} mm²')
for e in ESPESSURAS:
    m=trimesh.creation.extrude_polygon(forma,e); m.apply_translation([-b[0],-b[1],0])
    nome=os.path.join(OUT,f'Espacador_BLTouch_{str(e).replace(".",",")}mm.stl'); m.export(nome); q=trimesh.load(nome)
    print(os.path.basename(nome),'| estanque',q.is_watertight,'| medidas',q.extents.round(2),'| volume',round(q.volume,1))
if len(sys.argv)>2:
    import pickle; pickle.dump(forma,open(sys.argv[2],'wb'))
