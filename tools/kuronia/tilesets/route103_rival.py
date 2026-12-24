# aura103.py : the rival's scene on Route 103: the cells the player can talk from, and the way she leaves by, over the ledge
import sys; sys.path[:0]=['/tmp/kt']
from ruta103 import *
A=AURA; COL=20 if EV=='A' else 18
def salida(jug):
    """steps from her place to the lower path, going round the player"""
    from collections import deque
    s=solido()|{jug}|{tuple(g[-2:]) for g in GENTE if tuple(g[-2:]) not in (A,(11,19))}; q=deque([(A,[A])]); v={A}
    while q:
        (x,y),c=q.popleft()
        if y==14: return c
        for dx,dy in ((0,1),(1,0),(-1,0),(0,-1)):
            n=(x+dx,y+dy)
            if n in LEDGE:
                if dy!=1: continue
                n=(n[0],n[1]+1)
            if n in s or n in v or n in Q.GRASS: continue
            v.add(n); q.append((n,c+[n]))
monta(); r=alcance((11,22)); lados=[(A[0]+a,A[1]+b) for a,b in ((-1,0),(0,1),(1,0),(0,-1)) if (A[0]+a,A[1]+b) in r and (A[0]+a,A[1]+b) not in solido()]
for p in lados: c=salida(p); print(EV,'hablas desde',p,'| se va en',len(c)-1,'pasos | salto visible',next(b[1] for a,b in zip(c,c[1:]) if b[1]-a[1]==2)<=p[1]+5)
mz=[(mon(p)[q][0],x,y) for p,q,x,y in MONS]; monta(GENTE+mz); m=shots(*M.town('KV','x'),3,-1,23,19); m=m.resize((m.width*3,m.height*3),0); d=ImageDraw.Draw(m,'RGBA'); C=lambda p:((p[0]-3)*48+24,(p[1]+1)*48+24)
for p in lados: x,y=C(p); d.rectangle((x-22,y-22,x+21,y+21),outline=(90,200,255,255),width=4)
c=[C(p) for p in salida(lados[0])]; d.line(c,fill=(255,70,60,255),width=7); x,y=c[-1]; d.polygon([(x-14,y),(x+14,y),(x,y+18)],fill=(255,70,60,255)); m.save(f'/tmp/ref/aura_{EV}.png')
