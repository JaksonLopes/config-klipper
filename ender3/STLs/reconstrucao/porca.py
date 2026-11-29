# Carro A4T v22: remove as meias-luas (insertos M3) da frente e abre cavidade de porca quadrada M3.
# Uso: python porca.py Carro_VRoller_A4T_v22.stl saida.stl
import trimesh,numpy as np,pymeshfix,sys,os,tempfile
SRC,DST=sys.argv[1],sys.argv[2]
# --- parâmetros ---
T_TOPO=18.95          # face de cima da placa (onde a A4T desliza)
Y_FACE=53.54          # face reta da frente
Z_CIL=10.45           # topo das meias-luas antigas -> topo da porca fica faceado aqui
CX=(36.74,67.74); CY=50.44
PORCA_L,PORCA_E=5.5,1.8   # porca quadrada M3 DIN 562 (lado, espessura)
FOLGA_L,FOLGA_E=0.1,0.4   # folga por lado na largura (5,5 -> 5,7) / total na altura
COMP,CABECA,VAO=20.0,3.0,4.5   # M3x20, cabeça 3 mm, cabeça 4,5 mm acima da face de cima
# rebaixos para arruela + porca dos eixos das roldanas (lado de cima, no degrau z=6,95)
REBAIXOS=[(24.74,46.67),(79.74,46.67),(52.24,6.47)]   # frente-esq, frente-dir, trás (excêntrico)
REB_D,REB_H,Z_PISO=10.5,2.0,6.95
# --- derivados ---
ponta=T_TOPO-(COMP-CABECA-VAO)
sl_z1=Z_CIL; sl_z0=Z_CIL-(PORCA_E+FOLGA_E); h=PORCA_L/2+FOLGA_L
print(f'ponta do parafuso z={ponta:.2f} | cavidade z={sl_z0:.2f}..{sl_z1:.2f} | largura {2*h:.2f} | rosca passa {sl_z0-ponta:.2f} mm abaixo da porca')
assert ponta < sl_z0, 'parafuso não atravessa a porca'
M=trimesh.load(SRC)
def cyl(x,y,r,z0,z1):
    c=trimesh.creation.cylinder(radius=r,height=z1-z0,sections=64);c.apply_translation([x,y,(z0+z1)/2]);return c
def box(x0,x1,y0,y1,z0,z1):
    b=trimesh.creation.box(extents=[x1-x0,y1-y0,z1-z0]);b.apply_translation([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);return b
U=lambda a,b:trimesh.boolean.union([a,b],engine='manifold')
D=lambda a,b:trimesh.boolean.difference([a,b],engine='manifold')
for x in CX:
    M=D(M,box(x-6.5,x+6.5,Y_FACE-0.01,Y_FACE+6,-1,Z_CIL+0.5))   # remove a meia-lua: frente reta
    M=U(M,cyl(x,CY,2.65,0.0,6.3))                              # tapa o bolso do inserto Ø4,6
    M=D(M,cyl(x,CY,1.7,ponta-0.65,T_TOPO+1))                   # furo Ø3,4 cego por baixo
    M=D(M,box(x-h,x+h,CY-h,Y_FACE+3,sl_z0,sl_z1))              # cavidade da porca, aberta na frente
for (x,y) in REBAIXOS:
    M=D(M,cyl(x,y,REB_D/2,Z_PISO-REB_H,Z_PISO+0.05))         # rebaixo Ø10,5 x 2 mm
tmp=os.path.join(tempfile.gettempdir(),'_porca_tmp.stl'); M.export(tmp); T=trimesh.load(tmp); os.remove(tmp)
f=pymeshfix.MeshFix(T.vertices.copy(),T.faces.copy());f.repair()
R=trimesh.Trimesh(np.asarray(f.points),np.asarray(f.faces).reshape(-1,3));R.export(DST)
Q=trimesh.load(DST);print('watertight',Q.is_watertight,'winding',Q.is_winding_consistent,'vol',round(Q.volume),'bbox',Q.extents.round(2))
