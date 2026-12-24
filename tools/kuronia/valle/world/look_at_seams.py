import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=['x']
import probar as P; from juego import *; import numpy as np
from PIL import Image
P.G=G=Juego(); O=[]
def f(): O.append(G.foto().convert('RGB'))
def cruce(m,x,y,d,n=9):
    P.pon(m,x,y,fs={0x4000:0}); G.run(60)
    a=[]
    for i in range(20): G.run(1,K[d]); a.append(G.foto().convert('RGB'))
    return a
malos=[]
for m,x,y,d in(('OldaleTown',22,15,'D'),('OldaleTown',22,16,'U'),('OldaleTown',22,20,'D'),('OldaleTown',22,20,'U'),('OldaleTown',18,27,'D'),('OldaleTown',18,27,'U'),('Route101',17,0,'U'),('OldaleTown',17,33,'D'),('LittlerootTown',13,0,'U'),('Route101',15,27,'D')):
    a=cruce(m,x,y,d); z=[np.asarray(i).astype(int) for i in a]; s=1 if d=='D' else -1
    # each frame is the one before moved by a pixel or two: what does not fit is garbage
    pe=[]
    for p,q in zip(z,z[1:]):
        e=min(P.distintos(np.roll(p,-s*k,0)[6:-6],q[6:-6]).mean() for k in(0,1,2)); pe.append(round(float(e)*100,1))
    print(m,y,d,'peor salto %',max(pe),pe)
P.pon('LittlerootTown',8,11); G.run(60)
for i in range(60):
    G.run(1,K['U'] if i<20 else 0)
    if i in(6,12,18): f()
P.pon('LittlerootTown',20,13); G.run(60)
for i in range(60):
    G.run(1,K['U'] if i<20 else 0)
    if i in(12,): f()
P.pon('LittlerootTown',9,21); G.run(60)
for i in range(60):
    G.run(1,K['U'] if i<20 else 0)
    if i in(12,): f()
P.pon('OldaleTown',12,25); G.run(60)
for i in range(60):
    G.run(1,K['U'] if i<20 else 0)
    if i in(12,): f()
P.pon('OldaleTown',25,23); G.run(60)
for i in range(60):
    G.run(1,K['U'] if i<20 else 0)
    if i in(12,): f()
for m,x,y in(('Route101',12,13),('Route101',20,12),('LittlerootTown',19,14),('LittlerootTown',12,17),('LittlerootTown',14,25),('Route101',21,16),('Route101',18,4)):
    P.pon(m,x,y,vs={P.REPEL:250},fs={0x4000:0}); G.run(200); f()
for chica in(0,1):
    P.pon('InsideOfTruck',1,2,chica,0,0,{P.INTRO:0,P.CASA_A:0,P.CASA_B:0,P.RIVAL:0},{0x2F0:1,0x2F9:0,0x2FA:0,0x2F2:0,0x2F3:0})
    for _ in range(6):
        G.paso('R')
        if not G.libre() or G.donde()[0]==mapa('LittlerootTown'): break
    for i in range(4000):
        G.run(1,K['A'] if i%10<2 else 0)
        if G.objeto(P.MAMA) and G.donde()[0]==mapa('LittlerootTown'): G.run(60); f(); break
W=5; o=Image.new('RGB',(W*364,-(-len(O)//W)*244))
for i,q in enumerate(O): o.paste(q.resize((360,240),0),(i%W*364,i//W*244))
o.save('/tmp/rz/z.png')
