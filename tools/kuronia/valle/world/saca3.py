# saca3.py : Oldale and Routes 102 and 103 (with the cave shut and open) as the compiler wants them
import sys,pickle; sys.path[:0]=['/tmp/kt/mg','/tmp/rz']; sys.argv=['x']
import tres_mapas as t, alturas102, numpy as np
t.ruta102=lambda:alturas102.ruta102h(1)[0]
for k,n,a in(('O','escaso',()),('A','ruta102',()),('B','ruta103',(False,)),('C','ruta103',())):
    m=getattr(t,n)(*a); pas={(x,y) for y in range(m.H) for x in range(m.W) if m.pasa(x,y)}
    d=dict(W=m.W,H=m.H,base=m.base,sp=m.hojas,im=np.array(m.im.convert('RGB')),HI=m.HI,WA=m.WA,OCU=m.OCU,REP=m.REP,P2=m.P2,pas=pas|m.REP,PARED=m.PARED,arboles=m.arboles,PUERTA={tuple(v) for v in t.base(k if k!='C' else 'B')['ev']['puertas'].values()} if k=='O' else set())
    pickle.dump(d,open(f'/tmp/rz/std_{k}.pk','wb'))
