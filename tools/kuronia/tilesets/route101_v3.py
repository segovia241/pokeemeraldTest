# ruta3.py : Route 101 after comparing with Adventures: smaller, more grass in lighter single plants, a grove, trees in rows, a calmer lawn.
import sys; sys.path[:0]=['/tmp/kt']
from ruta import *; import ruta as Q, villa as V, cesped
DC,DR={12},{5,22}
mp=lambda p:None if p[0] in DC or p[1] in DR else (p[0]-sum(d<p[0] for d in DC),p[1]-sum(d<p[1] for d in DR)); mm=lambda s:{q for q in map(mp,s) if q}
GR=[(10,10),(12,10)] if 0 else []
Q.OPEN=mm(OPEN)|{(x,y) for x in (9,10) for y in range(20,42)}|{(x,y) for x in range(8,12) for y in range(36,42)}
Q.sandR=mm(sandR)|{(9,y) for y in range(36,42)}|{(10,y) for y in range(36,42)}; Q.lakeR=mm(lakeR)
Q.TR=wood(); GROVE=[(10,8),(12,9)]; Q.TR=sorted(Q.TR+GROVE,key=lambda t:(t[1],t[0])); Q.tcR={(x+a,y+b) for x,y in Q.TR for a in (0,1) for b in (0,1)}
Q.LEDGE=[(x,12) for x in range(4,9)]+[(x,13) for x in range(10,13)]
g=R_({2:[(15,18)],3:[(15,19)],4:[(16,20)],5:[(17,20)],6:[(18,20)],7:[(19,21)],8:[(20,21)],9:[(1,3)],10:[(0,4)],11:[(0,3)],12:[(0,3)],13:[(0,4)],14:[(0,3)],15:[(0,2)],16:[(0,2)],17:[(1,2)],18:[(1,3)],19:[(2,4)],20:[(4,7)],21:[(6,7)]})
g|=R_({4:[(6,8)],5:[(5,6)],6:[(4,5)],7:[(4,4)],10:[(6,8)],11:[(6,9)],15:[(17,21)],16:[(17,21)],17:[(15,20)],18:[(14,20)],19:[(12,18)],20:[(12,16)]}); g-={(15,4),(18,3),(1,16),(19,16),(16,18),(13,20),(3,18),(7,10),(0,9)}
Q.GRASS=g
Q.SLR=[(9,12),(8,2),(9,2),(16,1),(17,1),(4,4),(5,4),(13,13),(13,12),(20,11),(20,12),(20,13),(14,4),(14,5),(3,7),(8,21),(13,21),(14,21),(3,6)]
Q.BUR=[(18,1),(2,8),(15,15),(21,14),(11,21),(14,7)]; Q.ROR=[(5,13),(15,3),(19,13),(11,22)]
Q.FLR=dict(o=[(9,3),(6,8),(16,15),(21,17)],b=[(15,1),(8,8),(14,15),(3,20)],w=[(12,11),(6,17),(20,1)],r=[])
Q.LOG=[(6,3),(12,19)]; Q.STUMP=[(3,17)] if 0 else [(16,17)]; Q.SIGNS=[(11,2),(7,16)]; Q.GRASS-={(16,17),(12,19),(13,19)}
Q.LILYR={(15,10):39,(17,12):40,(16,9):41}
def warm(b):
    a=np.array(b); q=a[...,:3].astype(float); l=q.mean(-1); m=a[...,3]>200; ramp=np.array([[70,42,30],[136,86,54],[190,134,86],[228,184,130],[250,226,180]],float); t=np.clip((l-40)/150,0,1)*4; i=np.clip(t.astype(int),0,3); f=(t-i)[...,None]; c=ramp[i]*(1-f)+ramp[i+1]*f; a[m,:3]=c[m]; return Image.fromarray(a)
kz0=Q.kz
Q.kz=lambda *b:warm(kz0(*b)) if b[:2] in ((81,209),(97,193)) else kz0(*b)
def plant():
    """the same plant, lighter, with the lawn showing round it"""
    a=np.array(tall(.6)).astype(float); a[...,:3]=np.clip(a[...,:3]*np.array([1.12,1.06,1.05])+np.array([14,14,6]),0,255); return Image.fromarray(a.astype(np.uint8))
STAMPS=dict(on=True)
def groundC(im): return cesped.detail(G0(im),2,avoid=Q.used_()|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(Q.STUMP)|{(x+a,y) for x,y in Q.LOG for a in (0,1)}|{(x,y) for l in V.BD.values() for x,y in l},gold=[],lean=True,calm=True,stamps=STAMPS['on'])
def setup3(people=()):
    V.TONE['ground']=groundC; W=setupR(plant(),people); return W
GENTE=[(who('nate'),9,18),(who('youngster'),13,3),(who('lass'),12,16)]; MONS=[('taillow','R',7,7),('taillow','L',14,2),('wurmple','R',18,14),('lotad','D',17,10),('zigzagoon','R',5,8),('poochyena','L',6,14)]
if __name__=='__main__':
    setup3(); sur,nor=(9,25),(12,-2); r=reach(sur); land={p for p in r if 0<=p[1]<=22}; G=Q.GRASS
    print('sube',nor in r,'| sin hierba',nor in reach(sur,G),'| baja sin hierba',sur in reach(nor,G),'| hierba %.0f%%'%(100*len(G&land)/len(land)),len(land),'libre',len(land-G-Q.sandR),'| fuera',sorted(G-r),[p[-2:] for p in GENTE+MONS if tuple(p[-2:]) not in r|Q.lakeR],'slims perdidos',[p for p in Q.SLR if p not in V.SL])
    setup3(GENTE+[(mon(p)[d][0],x,y) for p,d,x,y in MONS]); U=M.town('KV','x'); P='/home/claude/pokeemeraldTest/previews/mapa/'
    m=shots(*U,-6,-4,33,30); m.resize((m.width*3,m.height*3),0).save(P+'ruta101_v3_boceto.png')
    A=Image.open('/tmp/ref/r101.png').convert('RGB').crop((0,0,640,640)); B=Image.open(P+'ruta101_v2_boceto.png'); B=B.resize((B.width//3,B.height//3),0).crop((80,64,80+384,64+400)); C=shots(*U,-1,0,23,23)
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); o=Image.new('RGB',(2170,860),'#14161c'); d=ImageDraw.Draw(o)
    for x,t,i in ((8,'Adventures',A),(660,'1  La que te envié',B.resize((768,800),0)),(1436,'2  Corregida',C.resize((736,736),0))): d.text((x,8),t,font=F_(26),fill='#ffd24a'); o.paste(i,(x,48))
    o.save('/tmp/out/ruta101_vs_adventures.png')
