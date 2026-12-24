import os; os.environ['ESTACION']='primavera'
from magiscarf_painter import *
import sys; from PIL import ImageDraw,ImageFont
from scipy import ndimage as nd
# spring palette: warmer lawn, softer water, and two paler blossoms made from the sheet's own pink and mixed trees ------------------
def tinte(a,m):
    o=a.copy()
    for k,v in m.items(): o[(a[...,:3]==k).all(-1)&(a[...,3]>0),:3]=v
    return o
ROSA={(209,121,125):(231,172,178),(239,154,157):(248,204,206),(245,179,181):(252,222,222),(250,206,210):(255,238,238),(178,82,80):(208,136,142),(147,52,46):(178,104,110),(162,68,64):(192,116,120)}
MIX={(223,103,95):(239,154,157),(234,126,120):(245,179,181),(212,81,66):(209,121,125),(127,46,40):(147,52,46),(189,122,51):(222,158,164),(132,91,36):(190,116,122),(220,156,58):(240,190,194),(230,168,88):(248,204,206),(240,183,114):(252,222,222),(118,103,47):(57,123,84),(153,137,80):(93,146,101),(82,58,15):(120,70,74)}
VERDE={(131,200,126):(152,198,122),(149,216,145):(172,211,140),(124,186,119):(140,185,111),(73,184,85):(128,172,88),(59,159,198):(88,168,188),(86,175,209):(114,188,202),(35,134,177):(62,138,162),(57,123,84):(94,138,80),(93,146,101):(120,160,94)}
pal=tinte(P_[0:17*16,88*16:104*16],ROSA); mez=tinte(P_[8*16:12*16,68*16:72*16],MIX); pal_b=tinte(P_[37*16:40*16,88*16:92*16],ROSA)
pal,mez,pal_b=[Image.fromarray(tinte(z,VERDE)) for z in (pal,mez,pal_b)]; P_[:]=tinte(P_,VERDE)
W,H=56,54; F=lambda d:filas(d,W,H); Y_,X_=np.mgrid[0:H,0:W]
def rizo(M,sem,q=.38):
    """roughens an outline by one cell here and there, in runs of one or two"""
    r=np.random.default_rng(sem); o=M.copy()
    for A,B in ((M,o),(M.T,o.T)):
        for y in range(1,A.shape[0]):
            x=0
            while x<A.shape[1]:
                if A[y,x]!=A[y-1,x] and r.random()<q:
                    n=int(r.integers(1,3)); v=r.random()<.5; yy=y if v else y-1
                    B[yy,x:x+n]=A[y-1,x] if v else A[y,x]; x+=n+1
                else: x+=1
    return o

FOSO=F([((8,9),[(23,30)]),((10,11),[(20,32)]),((12,13),[(18,34)]),((14,15),[(12,36)]),((16,18),[(13,37)]),((19,21),[(15,39)]),((22,24),[(13,40)]),((25,28),[(10,40)]),((29,32),[(10,39)]),((33,34),[(13,38)]),((35,36),[(17,37)]),((37,38),[(20,35)]),((39,40),[(23,34)]),((41,43),[(29,34)]),((44,46),[(30,34)]),((47,53),[(31,34)])])|F([((0,7),[(24,29)]),((0,13),[(9,11)]),((14,15),[(9,12)])])
CERRO=F([((15,16),[(24,31)]),((17,18),[(21,33)]),((19,21),[(19,35)]),((22,25),[(18,36)]),((26,29),[(18,36)]),((30,31),[(18,35)]),((32,33),[(22,32)])])
WA=FOSO&~CERRO&~F([((35,37),[(31,33)])]); L1=~WA
NA=F([((0,7),[(0,23)]),((8,9),[(0,18)]),((10,13),[(0,15)]),((14,16),[(0,7)]),((17,18),[(0,5)])])
NB=F([((0,3),[(0,20)]),((4,4),[(0,18)]),((5,8),[(0,14)]),((9,10),[(0,5)]),((11,12),[(0,3)])])
NC=F([((0,1),[(12,17)]),((0,2),[(0,6)]),((3,4),[(0,4)])])
EA=F([((0,7),[(30,55)]),((8,9),[(37,55)]),((10,11),[(40,55)]),((12,14),[(43,55)]),((15,17),[(45,55)]),((18,20),[(46,55)]),((21,24),[(48,55)]),((25,28),[(47,55)])])
EB=F([((0,2),[(36,55)]),((3,4),[(39,55)]),((5,6),[(42,55)]),((7,9),[(45,55)]),((10,12),[(48,55)]),((13,16),[(50,55)]),((17,21),[(51,55)])])
EC=F([((0,1),[(43,55)]),((2,3),[(46,55)]),((4,5),[(49,55)]),((6,9),[(51,55)])])
IA=F([((17,18),[(25,30)]),((19,20),[(23,32)]),((21,24),[(21,34)]),((25,28),[(22,33)])]); IB=F([((18,19),[(26,30)]),((20,22),[(24,32)]),((23,25),[(25,31)])])
SA=F([((41,42),[(48,55)]),((43,45),[(46,55)]),((46,48),[(48,55)])]); SB=F([((42,44),[(51,55)])])
OA=F([((36,38),[(0,3)]),((39,42),[(0,5)]),((43,44),[(0,3)])])
M1=(NA|EA|IA|SA|OA)&L1; M2=(NB|EB|IB|SB)&L1; M3=(NC|EC)&L1
P=F([((0,2),[(32,34)]),((9,11),[(42,44)]),((13,16),[(47,48)]),((22,24),[(50,53)]),((30,32),[(48,52)]),((31,33),[(46,50)]),((37,39),[(43,46)]),((38,41),[(42,44)]),((27,29),[(0,3)]),((26,28),[(5,8)]),((21,23),[(4,7)]),((33,36),[(5,8)]),((41,43),[(12,15)]),
 ((43,46),[(17,20)]),((45,47),[(19,23)]),((50,53),[(24,27)]),((47,49),[(38,41)]),((29,31),[(26,28)]),((41,43),[(22,24)]),((44,46),[(41,44)])])
PV=F([((25,27),[(7,21)]),((29,30),[(26,29)]),((42,43),[(25,29)]),((44,44),[(26,28)]),((48,49),[(27,38)])])
TG=F([((3,5),[(31,35)]),((8,9),[(37,41)]),((16,18),[(46,49)]),((19,20),[(47,50)]),((29,30),[(48,53)]),((31,34),[(51,55)]),((34,36),[(44,49)]),((35,36),[(49,52)]),((30,32),[(1,6)]),((31,33),[(6,9)]),((17,20),[(6,9)]),((19,20),[(2,8)]),((44,46),[(6,11)]),((45,48),[(9,13)]),((47,49),[(13,19)]),((48,50),[(18,23)]),((38,40),[(8,13)]),((39,41),[(17,22)]),((51,53),[(19,23)]),((42,44),[(38,41)]),((24,26),[(18,20)]),((20,22),[(35,36)])])
SALTO=[(50,24,29),(37,38,43)]
FO=F([((-1,3),[(0,11)]),((2,8),[(0,8)]),((-1,6),[(13,22)]),((5,8),[(12,21)]),((8,9),[(15,18)]),((9,14),[(0,4)]),((12,16),[(0,3)]),((9,12),[(12,14)]),((17,26),[(0,2)]),((22,24),[(0,4)]),((32,40),[(0,4)]),((33,37),[(0,5)]),((35,38),[(8,13)]),((36,40),[(12,16)]),((40,53),[(0,6)]),((47,53),[(0,10)]),((49,53),[(0,17)]),((51,53),[(0,19)]),((21,24),[(8,9)]),
 ((-1,2),[(37,45)]),((3,6),[(39,43)]),((-1,6),[(46,55)]),((6,9),[(47,55)]),((10,14),[(54,55)]),((8,11),[(45,48)]),((14,20),[(54,55)]),((13,15),[(43,46)]),((17,21),[(44,45)]),((22,27),[(45,47)]),((21,27),[(54,55)]),((25,30),[(44,46)]),((35,41),[(53,55)]),((39,42),[(45,50)]),((40,41),[(38,41)]),((42,46),[(52,55)]),((44,53),[(45,47)]),((49,53),[(37,55)]),((50,53),[(35,55)]),((51,53),[(28,30)]),((44,47),[(26,29)]),((35,35),[(33,33)]),
 ((18,20),[(25,28)]),((20,22),[(24,26)]),((19,23),[(30,33)]),((23,27),[(33,36)]),((26,29),[(18,21)]),((28,31),[(31,35)]),((20,24),[(19,22)]),((30,32),[(22,24)]),((15,21),[(40,43)]),((22,24),[(42,44)]),((28,34),[(41,43)]),((35,37),[(39,40)]),((33,35),[(9,12)]),((9,12),[(5,8)]),((33,37),[(12,15)]),((41,43),[(18,21)]),((36,38),[(47,50)]),((30,33),[(53,55)]),((43,46),[(23,24)]),((12,16),[(38,39)]),((3,7),[(37,38)]),((19,21),[(9,11)]),((37,39),[(17,18)])])
NIV=[(L1,True),(M1,0),(M2,0),(M3,0)]
m=Mapa(W,H); Y2,X2=np.mgrid[0:P_.shape[0],0:P_.shape[1]]
for y in range(H):
    for x in range(W): m.p(T(89,51),x,y)
tip={}; OCU=set(); ESC={}
for M,ag in NIV: tip.update(m.nivel(M,bool(ag),39,72))
TI=np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)]); libre=TI=='suelo'
def dos(M):
    o=np.zeros_like(M)
    for y in range(H-1):
        for x in range(W-1):
            if M[y:y+2,x:x+2].all(): o[y:y+2,x:x+2]=1
    return o
PV2=dos(PV&libre); HI=dos((rizo(TG,3)|F([((36,38),[(44,46)])]))&libre&~PV2); P2=dos(rizo(P,8)&libre&~PV2&~HI)
m.anillo(P2,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True)
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(24,29,4); salto(9,11,5); salto(9,11,10)
PIN=PV2.copy(); PIN[24:29,9:20]=1; PIN[47:51,29:38]=1; m.empedrado(PIN)
g_=P_[49*16:54*16,32*16:38*16]; g_[...,:3]=(g_[...,:3]*.62+np.array((112,158,84))*.38).astype(np.uint8)          # the tall grass was louder than the blossom
P_[(RGBA[...,:3]==(118,103,47)).all(-1)&(X2<8*16)&(Y2<17*16),:3]=(94,138,80); P_[(RGBA[...,:3]==(153,137,80)).all(-1)&(X2<8*16)&(Y2<17*16),:3]=(120,160,94)
m.bloque(HI,32,50); REP=set()
for y,a,b in SALTO:
    for x in range(a,b+1): m.p(T(59 if x==a else 61 if x==b else 60,124),x,y); REP.add((x,y))
for x,y in ((27,23),(27,26),(50,26),(52,19)): m.p(T(60,71,3,3),x,y); ESC[x,y]=1
m.p(T(39,69,3,3),52,7)                                         # grotto at the head of the slope
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}
# west: arched bridge over eight columns; south: a plank bridge on the axis of the hill; south-east: the small stone one
for x in range(9,20): m.cosa(T(98,145),x,24,pie=24.8)
for x in (8,18): m.cosa(T(96,144,2,2),x,23,pie=25)
for x in range(10,18): m.cosa(T([102,103,99,100,101][(x-10)%5],151,1,5),x,28,pie=29)
for x in (9,18,19): m.cosa(T(98,147,1,1),x,28,pie=29)
for x in (8,18): m.cosa(T(96,147,2,2),x,28,pie=30)
for y in range(32,42): m.p(T(114,126 if y==32 else 128 if y==41 else 127,3,1),26,y)
m.cosa(T(98,168,7,2),29.4,46.4,pie=48); m.cosa(T(98,171,7,3),29.4,50,pie=51)
PU={(x,y) for x in range(9,20) for y in (25,26,27)}|{(x,y) for x in (26,27,28) for y in range(31,42)}|{(x,y) for x in range(29,38) for y in (48,49)}
RAIL={(x,y) for x in range(9,20) for y in (24,28)}|{(x,y) for x in range(30,37) for y in (47,50)}
agua_ok=False; MAL=[]
def c(b,x,y,w=1,h=1,camino=False):
    if not all(0<=x+a<W and (libre[y,x+a] or TI[y,x+a]=='esq') and (camino or not P2[y,x+a]) and not HI[y,x+a] and (x+a,y) not in REP and (x+a,y) not in OCU and (x+a,y) not in esc and (x+a,y) not in PU|RAIL for a in range(w)) and not agua_ok: MAL.append((x,y,b.size)); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})

S={'P':T(88,0,4,4),'p':T(88,8,4,4),'s':T(92,8,4,4),'Q':T(88,12,4,5),'E':T(92,12,4,5),'L':T(88,17,4,7),'N':T(92,17,4,7),'A':pal.crop((0,0,64,64)),'a':pal.crop((0,128,64,192)),'l':pal.crop((64,128,128,192)),'R':pal.crop((0,192,64,272)),'M':mez,
 'O':T(32,0,4,4),'o':T(32,8,4,4),'q':T(36,8,4,4),'X':T(32,12,4,5),'Z':T(0,0,4,4),'z':T(0,8,4,4),'y':T(4,8,4,4),'b':T(32,37,1,3),'B':T(88,37,1,3),'d2':T(91,37,1,3),'e':pal_b.crop((0,0,16,48)),'zz':T(0,37,1,3),'V':T(105,38,3,6)}
# the old cherry, alone on the top step of the hill
m.cosa(S['L'],26.5,14.9,pie=21.9); OCU.update({(28,21),(29,21),(28,20),(29,20)})
FAR=T(114,79,1,2)
for x,y in ((26,30),(30,30),(25,42),(7,30),(47,31),(38,47),(49,25),(24,23)): c(FAR,x,y)
c(T(104,69,2,2),36,39,2); c(T(104,73,2,2),23,36,2) if 0 else None
Rk=lambda k:{'v':T(82,75,2,2),'v2':T(84,75,2,2),'v3':T(88,74,2,3),'g':T(81,67,2,2),'g2':T(85,67,2,2),'l':T(88,67,1,2),'l2':T(89,67,1,2),'m':T(87,67),'c':T(81,71),'a':T(81,69,2,2),'a2':T(85,69,2,2),'la':T(88,69,1,2),'ma':T(87,69),'mv':T(81,74)}[k]
agua_ok=True
for k,x,y,w in (('a',22,10,2),('la',31,9,1),('ma',30,9,1),('a2',35,16,2),('la',14,16,1),('ma',13,16,1),('a',37,31,2),('ma',36,32,1),('la',14,33,1),('a2',21,37,2),('la',30,42,1),('ma',31,42,1),('a',34,45,2),('ma',39,24,1),('la',16,20,1)): c(Rk(k),x,y,w)
m.p(T(76,99,3,1),37,21); m.p(T(76,98,3,1),19,35)                  # drifting logs
for x,y in ((20,14),(32,13),(33,14),(15,30),(41,28),(24,34),(32,39),(14,21),(38,26)): m.p(T(108,83),x,y)
agua_ok=False
for k,x,y,w in (('l',44,17,1),('m',45,18,1),('l2',7,21,1),('mv',8,21,1),('g2',39,45,2),('v3',50,38,2),('c',52,38,1),('m',22,31,1),('v2',16,42,2),('l',47,47,1),('mv',9,41,1)): c(Rk(k),x,y,w)
dag=nd.distance_transform_edt(~WA); niv=np.zeros((H,W),int)
for k_,(M,_) in enumerate(NIV): niv[M]=k_+1
ARB=[]; AR=set(); CX=28
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU and (x,y) not in esc and (x,y-1) not in esc and (x,y) not in REP and (x,y-1) not in REP and (x,y) not in PU|RAIL
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))

def zona(x,y):
    """grey-green pines on the high rock, green on the way there, blossom everywhere else"""
    y_,x_=min(y,H-1),min(x,W-1); h=niv[y_,x_]
    if h>=4: return 2
    if h==3 and x_>30: return 2 if (x*3+y)%4 else 1
    if h==2 and x_>44 and y_<30: return 1 if (x+y*3)%3 else 0
    return 0
for y in range(0,H+2):
    for x in range(0,W+1):
        if (x+y)%2: continue
        cs=[(min(max(a,0),W-1),min(y,H-1)) for a in(x-1,x)]
        if not all(FO[b,a] and sirve(a,b) for a,b in cs): continue
        j=((x//2)+2*((y//2)%2))%4; k=(x//2+y//2)%2; z=zona(x,y)
        if z==0: t='AM'[k] if x%2==0 else 'psap'[j]
        elif z==1: t='Oo'[k] if x%2==0 else 'qoqa'[j]
        else: t='Zz'[k] if x%2==0 else 'yzoy'[j]
        arbol(t,x,y)
for t,x,y in (('E',10,34),('R',42,34),('Q',17,34),('O',8,24),('A',16,44),('Q',43,22),('p',24,46),('R',31,46),('P',40,44),('o',49,32),('X',8,16),('Q',38,38),('a',21,33),('R',18,23),('p',33,33),('M',14,40),('z',49,19),('A',41,12),('P',36,10),('q',40,8),('R',37,20)):
    if all(sirve(a,y) for a in(x-1,x)) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('B',9,23),('e',45,34),('d2',24,31),('b',47,29),('B',16,46),('e',29,37),('zz',49,16),('B',43,41),('e',7,38),('d2',42,43),('zz',44,12),('B',20,24),('e',32,24),('d2',21,46),('b',50,24),('B',4,25),('V',37,43)):
    w=3 if t=='V' else 1
    if all(sirve(x+a,y) and (x+a,y) not in AR for a in range(w)): c(S[t],x,y)
# flowers in small diagonal families; petals under the cherries
FL=[T(103,83),T(104,83),T(103,84),T(104,84),T(105,84),T(106,83),T(106,84),T(105,83)]; PET=[T(103,84),T(103,85)]
r=np.random.default_rng(14); puesto=set()
def flor(x,y,b):
    if sirve(x,y) and (x,y) not in AR and (x,y) not in puesto and all((x+a,y+d) not in OCU for a in(0,) for d in(0,)): m.p(b,x,y); puesto.add((x,y))
for _ in range(260):
    x,y=int(r.integers(1,W-1)),int(r.integers(2,H-1))
    if any(abs(x-a)+abs(y-b)<4 for a,b in puesto): continue
    k=int(r.integers(0,5)); fam=FL[k]
    if zona(x,y)==0: fam=FL[2] if r.random()<.6 else FL[0]
    s_=1 if r.random()<.5 else -1
    for i in range(int(r.integers(2,5))): flor(x+i*s_,y+i+(i>2),fam)
    flor(x+2*s_,y,FL[7 if r.random()<.5 else 5])
for x,y,t in ARB:
    if t in 'PpsQEAalRM':
        for a,b in ((1,1),(-2,0),(2,-1)):
            if r.random()<.35 and 0<=x+a<W and 0<=y+b<H: flor(x+a,y+b,PET[0] if r.random()<.7 else PET[1])
m.pinta()
TR={q for x,y,_ in ARB for q in ((x-1,y),(x,y))}; HIELO=set()
pas=lambda q: q in esc or q in PU or ((libre[q[1],q[0]] or TI[q[1],q[0]]=='esq') and q not in OCU and q not in TR and q not in RAIL)
def llega(a,hierba=True):
    v={a}; pl=[a]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if not(0<=q[0]<W and 0<=q[1]<H) or q in v or not pas(q) or (not hierba and HI[q[1],q[0]]) or (q in REP and y>q[1]): continue
            if ((x,y) in HIELO)!=(q in HIELO) and not((x,y) in esc or q in esc): continue
            v.add(q); pl.append(q)
    return v
def escape(a,b):
    pr={a:None}; pl=[a]
    while pl:
        p=pl.pop(0); x,y=p
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if not(0<=q[0]<W and 0<=q[1]<H) or q in pr or not pas(q) or HI[q[1],q[0]] or (q in REP and y>q[1]) or (((x,y) in HIELO)!=(q in HIELO) and not((x,y) in esc or q in esc)): continue
            pr[q]=p; pl.append(q)
    o=[]; p=b
    while p: o.append(p); p=pr.get(p)
    return o[::-1][::3]
def fuga(y,a,b):
    k=[x for x in range(a,b+1) if pas((x,y)) and pas((x,y+1))][0]; o=(k,y+1); f=(k,y); pr={o:None}; pl=[o]
    while pl:
        p=pl.pop(0); x,yy=p
        for q in((x+1,yy),(x-1,yy),(x,yy+1),(x,yy-1)):
            if not(0<=q[0]<W and 0<=q[1]<H) or q in pr or not pas(q) or HI[q[1],q[0]] or (q in REP and yy>q[1]): continue
            pr[q]=p; pl.append(q)
    l=[]; p=f if f in pr else None
    while p: l.append(p); p=pr[p]
    return l[::-1]
if __name__=='__main__':
    print('mal puesto',MAL)
    v=llega((25,53)); print({k:q in v for k,q in dict(oeste=(0,28),norte=(33,0),arbol=(28,22),este=(50,31),ladera=(51,23),gruta=(53,10),sureste=(39,48)).items()})
    for y,a,b in SALTO:
        k=[x for x in range(a,b+1) if pas((x,y)) and pas((x,y+1))]
        print('salto',y,('baja',(k[0],y+1) in llega((k[0],y),False)),('sube sin hierba',(k[0],y) in llega((k[0],y+1),False)),('sube',(k[0],y) in llega((k[0],y+1))) if k else 'tapado')
    im=m.im.convert('RGB'); im.resize((W*32,H*32),0).save('/tmp/m/s2.png')
    from map_rules_check import revisar; revisar(globals())
    for q in SALTO: print('fuga',q[0],fuga(*q)[::3])
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); G_=im.resize((im.width*2,im.height*2),0)
    V=[('El cerezo en lo alto de la isla',28,20),('El puente del oeste',14,27),('Las dos cascadas del arroyo',12,8),('La ladera y la gruta',50,11)]; o=Image.new('RGB',(G_.width+24,G_.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'La isla del cerezo, primavera, boceto 2',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64)); cw=G_.width//2
    for k,(t,x,y) in enumerate(V):
        X=12+k%2*cw+(cw-720)//2; Y=G_.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/isla_cerezo_boceto_2.png')
    r_=Image.open('/tmp/ref/full.png').resize((880,864),Image.LANCZOS) if os.path.exists('/tmp/ref/full.png') else None
    if r_: o=Image.new('RGB',(880+896+36,928),'#14161c'); d=ImageDraw.Draw(o); d.text((14,8),'La referencia',font=f(28),fill='#ffd24a'); d.text((906,8),'El nuestro, primavera 2',font=f(28),fill='#7fe3b0'); o.paste(r_,(12,52)); o.paste(im,(904,52)); o.save('/tmp/out/primavera_vs_referencia.png')
