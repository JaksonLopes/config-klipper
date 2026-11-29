import re,sys,pickle,math
F=sys.argv[1]
segs=[]  # (obj,layer,z,type,width,x0,y0,x1,y1)
x=y=z=0.0;e=0.0;rel_e=True;abs_xy=True;obj=None;typ=None;w=0.42;layer=-1
types=set()
rx=re.compile(r'([XYZEF])(-?\d*\.?\d+)')
for line in open(F,encoding='utf8',errors='ignore'):
    if line.startswith(';'):
        if line.startswith(';LAYER_CHANGE'): layer+=1
        elif line.startswith(';Z:'): z=float(line[3:])
        elif line.startswith(';TYPE:'): typ=line[6:].strip(); types.add(typ)
        elif line.startswith(';WIDTH:'): w=float(line[7:])
        continue
    if line.startswith('EXCLUDE_OBJECT_START'): obj=line.split('NAME=')[1].strip(); continue
    if line.startswith('EXCLUDE_OBJECT_END'): obj=None; continue
    if line.startswith('M82'): rel_e=False; continue
    if line.startswith('M83'): rel_e=True; continue
    if line.startswith('G90'): abs_xy=True; continue
    if line.startswith('G91'): abs_xy=False; continue
    if line.startswith('G92'):
        m=dict(rx.findall(line)); 
        if 'E' in m: e=float(m['E'])
        continue
    if line[:3] in('G1 ','G0 '):
        p=dict(rx.findall(line)); nx=x;ny=y
        if 'X' in p: nx=float(p['X'])+(0 if abs_xy else x)
        if 'Y' in p: ny=float(p['Y'])+(0 if abs_xy else y)
        de=0
        if 'E' in p:
            v=float(p['E']); de=v if rel_e else v-e
            e=e+v if rel_e else v
        if 'Z' in p: z=float(p['Z']) if 'G1 ' in line[:3] and False else z
        if de>0 and obj and (nx!=x or ny!=y):
            segs.append((obj,layer,z,typ,w,x,y,nx,ny))
        x,y=nx,ny
pickle.dump(segs,open(sys.argv[2],'wb'))
print(len(segs),types)
from collections import Counter
print(Counter(s[0] for s in segs))
print(Counter((s[0][:12],s[3]) for s in segs if s[0].startswith('Carro')))
