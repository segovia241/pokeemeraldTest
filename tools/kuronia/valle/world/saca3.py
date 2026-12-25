# saca3.py : Oldale and Routes 102 and 103 (with the cave shut and open) as the compiler wants them
import sys,pickle; sys.path[:0]=['/tmp/kt/mg','/tmp/rz']; sys.argv=['x']
import tres_mapas as t, alturas102, numpy as np
t.ruta102=lambda:alturas102.ruta102h(1)[0]
import petalia_rom; t.petalia=petalia_rom.petalia_rom
for k,n,a in(('P','petalia',()),('O','escaso',()),('A','ruta102',()),('B','ruta103',(False,)),('C','ruta103',())):
    m=getattr(t,n)(*a); pas={(x,y) for y in range(m.H) for x in range(m.W) if m.pasa(x,y)}
    if k=='P': petalia=m
    if k=='A':                                              # and Petalburg's last trees lean over the route's edge, under its own
        from estandar import ARBOL,Image; m.hojas+=[(y-4,-1000+y,np.array(ARBOL['p' if petalia.tono(37,y) else 'c']),-3,y-7) for x,y in petalia.arboles if x==37]
        im=m.base.copy(); g=Image.new('RGBA',(im.width+256,im.height+256)); g.paste(im,(128,128))
        for pie,i,b,x,y in sorted(m.hojas,key=lambda t:t[:2]):
            X,Y=int(x*16)+128,int(y*16)+128
            if 0<=Y<=g.height-48 and X>=0: g.alpha_composite(Image.fromarray(b),(X,Y))
        m.im=g.crop((128,128,128+im.width,128+im.height))
    d=dict(W=m.W,H=m.H,base=m.base,sp=m.hojas,im=np.array(m.im.convert('RGB')),HI=m.HI,WA=m.WA,OCU=m.OCU,REP=m.REP,P2=m.P2,pas=pas|m.REP,PARED=m.PARED,arboles=m.arboles,PUERTA={tuple(v) for v in t.base(k if k!='C' else 'B')['ev']['puertas'].values()} if k=='O' else m.PUERTA if k=='P' else set(),CASAS=getattr(m,'CASAS_',None),SP={(7,y):99 for y in range(10,14)} if k=='P' else {})
    pickle.dump(d,open(f'/tmp/rz/std_{k}.pk','wb'))
