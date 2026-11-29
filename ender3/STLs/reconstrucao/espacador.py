# Espaçadores (calços) do BLTouch — medidas do Calcos_BLTouch original (G-code de 2026-10-22).
# Uso: python espacador.py <pasta_saida>
import trimesh,numpy as np,sys,os
OUT=sys.argv[1]
L,W=26.0,10.0                 # placa
FUROS=[(4.0,3.4),(22.0,3.4),(13.0,7.5)]   # (x, Ø): M3 a 18 mm + furo central
ESPESSURAS=[0.5,1.0,1.5,2.0]
for e in ESPESSURAS:
    m=trimesh.creation.box(extents=[L,W,e]);m.apply_translation([L/2,W/2,e/2])
    for x,d in FUROS:
        c=trimesh.creation.cylinder(radius=d/2,height=e+2,sections=64);c.apply_translation([x,W/2,e/2])
        m=trimesh.boolean.difference([m,c],engine='manifold')
    nome=os.path.join(OUT,f'Espacador_BLTouch_{str(e).replace(".",",")}mm.stl')
    m.export(nome);q=trimesh.load(nome)
    print(os.path.basename(nome),'| estanque',q.is_watertight,'| medidas',q.extents.round(2),'| volume',round(q.volume,1))
