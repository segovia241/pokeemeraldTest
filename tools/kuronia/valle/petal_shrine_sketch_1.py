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
VERDE={(131,200,126):(233,207,196),(149,216,145):(243,222,213),(124,186,119):(221,190,181),(73,184,85):(205,160,150),(59,159,198):(104,158,190),(86,175,209):(134,182,206),(35,134,177):(78,126,164),(57,123,84):(190,146,144),(93,146,101):(210,170,164),(61,127,88):(190,146,144),(97,150,105):(210,170,164),
 (137,136,82):(178,132,122),(182,199,131):(214,176,162),(161,176,106):(196,152,140),(64,109,129):(84,108,140),(74,117,134):(96,120,148),(182,150,100):(182,150,100)}
pal=tinte(P_[0:17*16,88*16:104*16],ROSA); mez=tinte(P_[8*16:12*16,68*16:72*16],MIX); pal_b=tinte(P_[37*16:40*16,88*16:92*16],ROSA)
pal,mez,pal_b=[Image.fromarray(tinte(z,VERDE)) for z in (pal,mez,pal_b)]; P_[:]=tinte(P_,VERDE)
z_=P_[88*16:92*16,74*16:75*16]; z_[...,:3]=(z_[...,:3]*.45+np.array((244,226,200))*.55).astype(np.uint8)      # pale swept sand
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

WA=F([((0,3),[(12,15)]),((4,5),[(9,17)]),((6,6),[(11,16)]),((7,14),[(12,15)]),((15,16),[(11,15)]),((17,18),[(12,19)]),((19,20),[(14,22)]),((21,25),[(18,22)]),((26,28),[(14,22)]),((29,30),[(16,27)]),((31,36),[(23,28)]),((37,38),[(20,28)]),((39,40),[(18,29)]),((41,41),[(18,38)]),((42,44),[(19,41)]),((45,46),[(22,42)]),((47,48),[(27,41)]),((49,53),[(35,38)])])
WA&=~F([((42,45),[(26,29)]),((44,46),[(35,37)])]); L1=~WA
T4=F([((0,4),[(0,29)]),((5,6),[(0,27)]),((7,8),[(0,25)]),((9,10),[(0,23)]),((11,14),[(0,20)]),((15,16),[(0,9)]),((17,18),[(0,5)])])
T3=F([((0,3),[(0,41)]),((4,5),[(0,39)]),((6,8),[(0,37)]),((9,10),[(0,35)]),((11,13),[(0,33)]),((14,15),[(0,31)]),((16,18),[(0,29)]),((19,25),[(0,27)]),((26,28),[(0,12)]),((29,30),[(0,9)]),((31,32),[(0,5)])])
T2=F([((0,4),[(0,51)]),((5,7),[(0,49)]),((8,10),[(0,47)]),((11,13),[(0,45)]),((14,16),[(0,43)]),((17,19),[(0,41)]),((20,22),[(0,39)]),((23,26),[(0,37)]),((27,29),[(0,35)]),((30,36),[(0,33)]),((37,39),[(0,16)]),((40,41),[(0,12)]),((42,43),[(0,7)])])
T5=F([((0,1),[(0,7)]),((2,4),[(0,5)]),((5,8),[(0,3)])])
SE=F([((26,27),[(50,55)]),((28,30),[(48,55)]),((31,34),[(47,55)]),((35,37),[(49,55)])]); SE2=F([((28,31),[(51,55)]),((32,33),[(53,55)])]); SO=F([((47,48),[(0,4)]),((49,50),[(0,2)])])
M1=(T2|SE|SO)&L1; M2=(T3|SE2)&L1; M3=T4&L1; M4=T5&L1
P=F([((51,53),[(10,13)]),((49,50),[(11,15)]),((43,46),[(8,11)]),((34,36),[(5,8)]),((32,34),[(7,11)]),((22,25),[(5,8)]),((20,22),[(7,10)]),((10,12),[(5,8)]),((8,9),[(18,21)]),((28,29),[(24,27)]),((38,41),[(40,43)]),((41,43),[(43,46)]),((21,24),[(44,47)]),((23,25),[(46,50)]),
 ((49,51),[(43,47)]),((52,53),[(28,31)]),((50,51),[(26,29)]),((2,4),[(44,47)]),((9,11),[(41,43)]),((14,16),[(38,40)]),((17,20),[(23,25)]),((31,33),[(30,32)]),((30,32),[(40,43)]),((38,39),[(13,14)]),((12,14),[(28,30)])])
PV=F([((7,9),[(9,19)]),((50,51),[(32,41)]),((37,38),[(30,33)]),((42,42),[(9,11)]),((26,27),[(24,26)]),((14,15),[(17,19)]),((31,32),[(6,8)]),((17,18),[(7,9)]),((0,2),[(20,25)])])
TG=F([((45,48),[(5,9)]),((48,49),[(6,9)]),((47,50),[(17,24)]),((51,51),[(18,23)]),((35,37),[(9,15)]),((26,28),[(1,5)]),((23,24),[(9,14)]),((24,26),[(10,13)]),((12,14),[(1,6)]),((3,5),[(31,36)]),((6,7),[(32,34)]),((15,17),[(24,27)]),((22,25),[(34,36)]),((26,28),[(30,34)]),((5,7),[(44,48)]),((18,21),[(48,53)]),((26,30),[(44,47)]),((33,36),[(38,44)]),((34,37),[(43,48)]),((46,49),[(47,52)]),((1,3),[(50,51)])])
SALTO=[(47,10,16),(34,33+1,37)]
FO=F([((-1,3),[(0,10)]),((4,10),[(0,5)]),((11,13),[(0,2)]),((15,20),[(0,4)]),((19,23),[(0,3)]),((29,31),[(0,5)]),((31,36),[(0,3)]),((37,40),[(0,6)]),((41,46),[(0,5)]),((47,53),[(0,5)]),((50,53),[(0,8)]),((43,45),[(13,20)]),((53,53),[(14,26)]),((40,43),[(14,17)]),((36,38),[(16,19)]),((28,32),[(12,15)]),
 ((-1,2),[(26,33)]),((-1,1),[(33,43)]),((4,7),[(26,30)]),((3,5),[(37,38)]),((8,13),[(24,27)]),((10,12),[(30,33)]),((14,17),[(20,22)]),((6,8),[(38,39)]),((13,15),[(33,35)]),((16,20),[(30,33)]),((21,25),[(28,32)]),((22,24),[(38,39)]),((23,26),[(24,24)]),((-1,3),[(48,49)]),((-1,10),[(52,55)]),((5,17),[(51,55)]),((9,16),[(49,55)]),((12,19),[(46,50)]),((18,22),[(42,45)]),((17,19),[(53,55)]),((20,28),[(53,55)]),
 ((26,33),[(37,39)]),((27,29),[(39,42)]),((31,34),[(29,32)]),((29,31),[(18,20)]),((31,34),[(18,21)]),((28,37),[(53,55)]),((29,33),[(49,50)]),((38,47),[(52,55)]),((38,41),[(47,55)]),((45,48),[(43,46)]),((46,47),[(41,44)]),((51,53),[(43,55)]),((48,53),[(50,55)]),((52,53),[(39,55)]),((51,53),[(30,34)]),((47,50),[(24,26)]),((42,44),[(42,43)])])
NIV=[(L1,True),(M1,0),(M2,0),(M3,0),(M4,0)]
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
PV2=dos(PV&libre); HI=dos((rizo(rizo(TG,3,.55),5,.45)|F([((47,50),[(17,20)]),((33,36),[(38,40)])]))&libre&~PV2); P2=dos(rizo(P,8)&libre&~PV2&~HI)
m.anillo(P2,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True)
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(12,15,11); salto(18,22,22); salto(23,28,33)
PIN=PV2.copy(); PIN[6:10,11:17]=1; PIN[49:53,34:40]=1; m.empedrado(PIN)
g_=P_[49*16:54*16,32*16:38*16]; q_=g_[...,:3].astype(float); l_=(q_.max(-1)-q_.min())/(q_.max()-q_.min()); l_=(l_-l_.min())/(l_.max()-l_.min()); g_[...,:3]=(np.array((158,104,132))+(np.array((226,166,184))-np.array((158,104,132)))*l_[...,None]).astype(np.uint8)      # heather mauve: neither green nor taken for earth
m.bloque(HI,32,50); REP=set()
for y,a,b in SALTO:
    for x in range(a,b+1): m.p(T(59 if x==a else 61 if x==b else 60,124),x,y); REP.add((x,y))
for x,y in ((9,39),(6,28),(7,14),(30,34),(24,23),(17,12),(51,35)): m.p(T(60,71,3,3),x,y); ESC[x,y]=1
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}
m.cosa(T(98,168,7,2),10,5.4,pie=7); m.cosa(T(98,171,7,3),10,9,pie=10)
m.cosa(T(98,168,7,2),33,48.4,pie=50); m.cosa(T(98,171,7,3),33,52,pie=53)
PU={(x,y) for x in range(10,18) for y in (7,8)}|{(x,y) for x in range(33,41) for y in (50,51)}; RAIL={(x,y) for x in range(11,17) for y in (6,9)}|{(x,y) for x in range(34,40) for y in (49,52)}
agua_ok=False; MAL=[]
def c(b,x,y,w=1,h=1,camino=False):
    if not all(0<=x+a<W and (libre[y,x+a] or TI[y,x+a]=='esq') and (camino or not P2[y,x+a]) and not HI[y,x+a] and (x+a,y) not in REP and (x+a,y) not in OCU and (x+a,y) not in esc and (x+a,y) not in PU|RAIL for a in range(w)) and not agua_ok: MAL.append((x,y,b.size)); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})

S={'P':T(88,0,4,4),'p':T(88,8,4,4),'s':T(92,8,4,4),'Q':T(88,12,4,5),'E':T(92,12,4,5),'L':T(88,17,4,7),'N':T(92,17,4,7),'A':pal.crop((0,0,64,64)),'a':pal.crop((0,128,64,192)),'l':pal.crop((64,128,128,192)),'R':pal.crop((0,192,64,272)),'M':mez,
 'O':T(32,0,4,4),'o':T(32,8,4,4),'q':T(36,8,4,4),'X':T(32,12,4,5),'Z':T(0,0,4,4),'z':T(0,8,4,4),'y':T(4,8,4,4),'b':T(32,37,1,3),'B':T(88,37,1,3),'d2':T(91,37,1,3),'e':pal_b.crop((0,0,16,48)),'zz':T(0,37,1,3),'V':T(105,38,3,6)}
def torii(x,y):
    """small gate; its posts stand on x and x+3, so the way (three wide with the stair) passes between them"""
    m.cosa(T(8,140,8,8),x-1.45,y-5.75,pie=y+.9); OCU.update({(x,y),(x+3,y)})
torii(9,44); torii(6,33); torii(7,19); torii(17,17) if 0 else None
m.cosa(T(0,140,8,9),18,.8,pie=7.9); OCU.update({(19,7),(23,7)})
m.cosa(S['L'],25.5,37.4,pie=44.4); OCU.update({(27,44),(28,44),(27,43),(28,43)})          # the old tree, alone on its islet
m.cosa(S['N'],22.6,2.2,pie=9.2) if 0 else None
m.cosa(S['L'],7.4-4.4,3.9,pie=10.9) if 0 else None
FAR=T(114,79,1,2)
for x,y in ((13,46),(8,37),(6,18),(21,15),(28,26),(18,9),(9,11),(25,5),(50,38),(33,37),(29,38)): c(FAR,x,y)
c(T(104,69,2,2),42,40,2); Rk=lambda k:{'v':T(82,75,2,2),'v2':T(84,75,2,2),'v3':T(88,74,2,3),'g':T(81,67,2,2),'g2':T(85,67,2,2),'l':T(88,67,1,2),'l2':T(89,67,1,2),'m':T(87,67),'c':T(81,71),'a':T(81,69,2,2),'a2':T(85,69,2,2),'la':T(88,69,1,2),'ma':T(87,69),'mv':T(81,74)}[k]
agua_ok=True
for k,x,y,w in (('a',9,6,2),('ma',11,6,1),('la',12,16,1),('ma',17,18,1),('a2',19,27,2),('la',17,27,1),('la',23,38,1),('a',31,41,2),('ma',33,41,1),('a2',37,43,2),('la',21,42,1),('ma',22,42,1),('a',38,47,2),('ma',31,46,1)): c(Rk(k),x,y,w)
m.p(T(76,99,3,1),31,45); m.p(T(76,98,3,1),22,43)
# petals on the still water, gathered against the banks
rp=np.random.default_rng(4); d_=nd.distance_transform_edt(np.kron(WA,np.ones((16,16)))); a_=np.array(m.im)
for _ in range(16000):
    x,y=int(rp.integers(1,W*16-3)),int(rp.integers(1,H*16-2))
    if d_[y,x]>6 and rp.random()<np.exp(-d_[y,x]/22) and not any(fx*16<=x<(fx2+1)*16 and fy*16-8<=y<(fy+5)*16 for fx,fx2,fy in ((12,15,11),(18,22,22),(23,28,33))): a_[y,x:x+2]=(248,206,214,255); a_[y+1,x]=(226,150,166,255)
m.im=Image.fromarray(a_)
agua_ok=False
for k,x,y,w in (('g',51,25,2),('l',38,38,1),('m',39,38,1),('l',11,22,1),('l2',40,17,1),('m',22,12,1),('g',36,28,2),('m',4,25,1)): c(Rk(k),x,y,w)
dag=nd.distance_transform_edt(~WA); niv=np.zeros((H,W),int)
for k_,(M,_) in enumerate(NIV): niv[M]=k_+1
ARB=[]; AR=set(); CX=28
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU and (x,y) not in esc and (x,y-1) not in esc and (x,y) not in REP and (x,y-1) not in REP and (x,y) not in PU|RAIL
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))

def zona(x,y):
    """blossom everywhere; a dark pine now and then on the highest rock"""
    y_,x_=min(y,H-1),min(x,W-1)
    return 0
for y in range(0,H+2):
    for x in range(0,W+1):
        if (x+y)%2: continue
        cs=[(min(max(a,0),W-1),min(y,H-1)) for a in(x-1,x)]
        if not all(FO[b,a] and sirve(a,b) for a,b in cs): continue
        j=((x//2)+2*((y//2)%2))%4; k=(x//2+y//2)%2; z=zona(x,y)
        if z==0: t='PM'[k] if x%2==0 else 'apsa'[j]
        elif z==1: t='Oo'[k] if x%2==0 else 'qoqa'[j]
        else: t='Zz'[k] if x%2==0 else 'yzoy'[j]
        if z==0 and (x*5+y*3)%14==0: t='A'
        arbol(t,x,y)
for t,x,y in (('Q',25,30),('R',36,40),('P',31,46),('M',12,32),('E',42,37),('Q',40,26),('A',16,22),('p',26,19),('M',47,43),('R',20,53),('P',9,26),('a',48,33),('A',44,8),('A',34,12),('Q',24,44),('p',12,51),('R',24,8),('A',36,46)):
    if all(sirve(a,y) for a in(x-1,x)) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('B',14,44),('e',5,37),('d2',12,35),('B',11,30),('e',10,20),('B',28,17),('d2',21,18),('e',33,26),('B',36,31),('e',42,34),('B',48,26),('d2',45,18),('e',29,34),('B',41,20),('e',25,48),('B',46,51),('d2',9,49)):
    if sirve(x,y) and (x,y) not in AR: c(S[t],x,y)
# flowers in small diagonal families; petals under the cherries
FL=[T(103,83),T(103,84),T(103,84),T(103,85),T(105,84),T(103,84),T(103,84),T(103,84)]; PET=[T(103,84),T(103,85)]
r=np.random.default_rng(14); puesto=set()
def flor(x,y,b):
    if sirve(x,y) and (x,y) not in AR and (x,y) not in puesto and all((x+a,y+d) not in OCU for a in(0,) for d in(0,)): m.p(b,x,y); puesto.add((x,y))
for _ in range(110):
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
# fallen petals: four tiles, thicker the nearer the canopies
tr_=np.zeros((H*16,W*16),bool)
for x,y,t in ARB+[(28,44,'L')]:
    z_=np.array(S[t])[...,3]>200; X_1,Y_1=(x-2)*16,(y+1)*16-z_.shape[0]; y0,x0=max(Y_1,0),max(X_1,0); q_=z_[y0-Y_1:H*16-Y_1,x0-X_1:W*16-X_1]; tr_[y0:y0+q_.shape[0],x0:x0+q_.shape[1]]|=q_
cop=tr_.reshape(H,16,W,16).mean((1,3))>.3; lej=nd.distance_transform_edt(~cop); rq=np.random.default_rng(31); PT=[]
for n in (5,9,14,20):
    t=np.zeros((16,16,4),np.uint8)
    for _ in range(n):
        x,y=int(rq.integers(0,14)),int(rq.integers(0,15)); t[y,x:x+2]=(250,176,192,255) if rq.random()<.6 else (255,238,238,255); t[y+1,x]=(206,132,146,255)
    PT.append(Image.fromarray(t))
for y in range(H):
    for x in range(W):
        if not libre[y,x] or HI[y,x] or (x,y) in puesto: continue
        k=3-int(lej[y,x]+rq.random()*1.6-.3)
        if P2[y,x] or PV2[y,x]: k-=2
        if k>=0: m.p(PT[min(k,3)],x,y)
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
    v=llega((11,53)); print({k:q in v for k,q in dict(t2=(8,36),t3=(6,24),t4=(6,11),santuario=(21,4),fuente=(8,9),derecha=(30,27),norte=(46,0),este=(48,22),sur=(29,53)).items()})
    for y,a,b in SALTO:
        k=[x for x in range(a,b+1) if pas((x,y)) and pas((x,y+1))]
        print('salto',y,('baja',(k[0],y+1) in llega((k[0],y),False)),('sube sin hierba',(k[0],y) in llega((k[0],y+1),False)),('sube',(k[0],y) in llega((k[0],y+1))) if k else 'tapado')
    im=m.im.convert('RGB'); im.resize((W*32,H*32),0).save('/tmp/m/k.png')
    from map_rules_check import revisar; revisar(globals())
    for q in SALTO: print('fuga',q[0],fuga(*q)[::3])
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); G_=im.resize((im.width*2,im.height*2),0)
    V=[('El santuario junto a la fuente',20,5),('Los torii suben con el camino',9,41),('El segundo salto de agua',20,24),('El cerezo viejo en su islote',28,41)]; o=Image.new('RGB',(G_.width+24,G_.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Santuario de los pétalos, boceto 1 (sakura)',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64)); cw=G_.width//2
    for k,(t,x,y) in enumerate(V):
        X=12+k%2*cw+(cw-720)//2; Y=G_.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/santuario_petalos_boceto_1.png')
    r_=Image.open('/tmp/ref/full.png').resize((880,864),Image.LANCZOS) if os.path.exists('/tmp/ref/full.png') else None
    if r_: o=Image.new('RGB',(880+896+36,928),'#14161c'); d=ImageDraw.Draw(o); d.text((14,8),'La referencia',font=f(28),fill='#ffd24a'); d.text((906,8),'El nuestro, sakura',font=f(28),fill='#7fe3b0'); o.paste(r_,(12,52)); o.paste(im,(904,52)); o.save('/tmp/out/sakura_vs_referencia.png')
