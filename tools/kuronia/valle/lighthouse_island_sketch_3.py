import os; os.environ['ESTACION']='verano'
from magiscarf_painter import *
import seaside_pieces as PR
import sys; from PIL import ImageDraw,ImageFont
from scipy import ndimage as nd
def tinte(a,m):
    o=a.copy()
    for k,v in m.items(): o[(a[...,:3]==k).all(-1)&(a[...,3]>0),:3]=v
    return o
# one family of colours: cream stone, pale sage ground, blue-green pines, soft turquoise sea ------------------------------------------
P_[:]=tinte(P_,{(153,148,134):(216,206,184),(125,119,106):(186,172,150),(96,90,77):(146,130,114),(80,74,61):(118,102,92),(106,100,87):(158,142,124),
 (59,159,198):(82,174,192),(86,175,209):(116,196,206),(35,134,177):(54,140,168),(64,109,129):(84,140,154),(74,117,134):(100,156,164),(95,139,150):(140,186,184),
 (131,200,126):(188,206,154),(149,216,145):(202,217,170),(124,186,119):(174,192,142),(73,184,85):(160,176,118),(137,136,82):(168,158,116),(182,199,131):(204,204,156),(161,176,106):(186,184,136),
 (57,123,84):(140,164,126),(93,146,101):(162,184,142),(61,127,88):(140,164,126),(97,150,105):(162,184,142)})
P_[88*16:90*16,119*16:120*16]=np.concatenate([P_[51*16:52*16,89*16:90*16]]*2)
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

RIO=F([((0,7),[(22,25)])])
MAR=F([((8,9),[(20,26)]),((10,11),[(17,26)]),((12,13),[(15,44)]),((14,15),[(14,48)]),((16,18),[(13,50)]),((19,21),[(12,51)]),((22,25),[(13,52)]),((26,29),[(12,53)]),((30,32),[(11,55)]),((33,35),[(10,55)]),((36,38),[(11,55)]),((39,41),[(13,55)]),((42,44),[(16,53)]),((45,47),[(19,50)]),((48,50),[(22,47)]),((51,53),[(24,45)])])
IS=F([((14,15),[(26,38)]),((16,18),[(24,41)]),((19,22),[(23,43)]),((23,28),[(23,44)]),((29,31),[(24,43)]),((32,34),[(27,41)]),((35,36),[(30,38)])])
IS2=F([((45,48),[(29,31)]),((49,51),[(36,39)]),((40,42),[(44,48)]),((43,44),[(45,47)]),((17,19),[(17,19)])])
PLAYA=F([((30,32),[(5,10)]),((33,35),[(5,9)]),((36,38),[(5,10)]),((39,41),[(6,12)]),((42,44),[(8,15)]),((45,47),[(11,18)]),((48,50),[(13,21)]),((51,53),[(15,23)])])
PLAYA&=~F([((37,37),[(31,37)])]); PLAYA&=~IS
TIERRA=~MAR&~RIO&~PLAYA|IS|IS2; PLAYA&=~TIERRA
SAND=(PLAYA|(TIERRA&nd.binary_dilation(PLAYA,np.ones((3,3)),2)))&~RIO; WA=~(TIERRA|PLAYA)
NA=F([((0,7),[(0,21)]),((8,9),[(0,12)]),((10,12),[(0,11)]),((13,15),[(0,9)]),((16,19),[(0,7)]),((20,24),[(0,6)]),((25,30),[(0,5)]),((31,36),[(0,4)]),((37,41),[(0,5)]),((42,44),[(0,7)]),((45,47),[(0,10)]),((48,50),[(0,12)]),((51,53),[(0,14)])])
NB=F([((0,3),[(0,17)]),((4,5),[(0,14)]),((6,7),[(0,11)]),((8,10),[(0,8)]),((11,13),[(0,6)]),((14,17),[(0,4)]),((18,20),[(0,2)])]); NC=F([((0,1),[(0,11)]),((2,3),[(0,8)]),((4,6),[(0,5)]),((7,9),[(0,3)])])
SA=F([((44,46),[(0,3)]),((47,49),[(0,6)]),((50,53),[(0,8)])])
EA=F([((0,7),[(26,55)]),((8,9),[(36,55)]),((10,11),[(42,55)]),((12,13),[(47,55)]),((14,16),[(51,55)]),((17,20),[(53,55)])])
EB=F([((0,1),[(34,55)]),((2,3),[(37,55)]),((4,5),[(41,55)]),((6,7),[(44,55)]),((8,9),[(47,55)]),((10,12),[(50,55)]),((13,15),[(54,55)])]); EC=F([((0,1),[(43,55)]),((2,3),[(47,55)]),((4,6),[(51,55)])])
IA=F([((15,16),[(30,37)]),((17,19),[(28,40)]),((20,24),[(26,41)]),((25,28),[(27,40)]),((29,30),[(29,38)])]); IB=F([((16,17),[(31,36)]),((18,22),[(29,38)]),((23,25),[(30,37)])])
SE=F([((46,48),[(53,55)]),((49,53),[(50,55)])])
NIV=[(TIERRA,True),((NA|EA|IA|SE)&TIERRA,0),((NB|EB|IB|SA)&TIERRA,0),((NC|EC)&TIERRA,0)]
P=F([((9,11),[(37,40)]),((6,7),[(46,49)]),((1,2),[(38,40)]),((18,20),[(38,40)]),((29,31),[(42,43)]),((14,15),[(10,12)]),((0,2),[(28,31)]),((8,9),[(36,40)]),((9,11),[(14,17)]),((12,14),[(11,13)]),((17,19),[(9,11)]),((24,26),[(8,11)]),((26,28),[(8,11)]),((31,33),[(33,35)]),((3,5),[(18,20)]),((26,27),[(35,38)]),((21,23),[(27,28)])])
TG=F([((26,30),[(24,26)]),((12,15),[(10,13)]),((8,10),[(45,48)]),((4,7),[(19,21)]),((21,24),[(25,28)]),((2,3),[(38,42)]),((16,17),[(24,25)]),((19,21),[(7,8)]),((14,16),[(10,12)]),((5,6),[(26,29)]),((1,3),[(18,20)]),((29,32),[(25,27)]),((20,23),[(40,41)]),((24,28),[(42,43)]),((8,9),[(30,35)]),((0,3),[(32,33)]),((26,28),[(6,8)]),((17,19),[(38,40)]),((8,9),[(32,35)]),((29,31),[(25,27)]),((26,29),[(39,42)]),((5,6),[(18,21)]),((4,5),[(34,37)]),((6,7),[(38,41)]),((12,14),[(48,51)]),((22,24),[(7,8)]),((29,31),[(39,42)]),((28,32),[(26,28)]),((19,23),[(26,28)]),((11,14),[(12,14)])])
SALTO=[(21,9,10)]
FO=F([((1,3),[(38,42)]),((13,18),[(51,53)]),((6,8),[(42,46)]),((2,4),[(14,17)]),((25,28),[(5,6)]),((20,24),[(52,55)]),((-1,7),[(0,8)]),((-1,3),[(9,14)]),((3,6),[(12,15)]),((5,9),[(9,12)]),((8,13),[(0,9)]),((12,18),[(0,6)]),((18,29),[(0,4)]),((29,36),[(0,3)]),((36,41),[(0,3)]),((41,53),[(0,6)]),((45,53),[(5,9)]),((49,53),[(8,12)]),((11,13),[(10,11)]),((17,18),[(8,8)]),
 ((-1,1),[(36,43)]),((-1,2),[(40,46)]),((-1,5),[(46,55)]),((3,5),[(43,47)]),((5,9),[(48,55)]),((8,12),[(44,48)]),((9,13),[(51,55)]),((13,20),[(52,55)]),((19,29),[(54,55)]),((44,53),[(53,55)]),((47,53),[(49,55)]),((50,53),[(47,55)]),((9,10),[(42,43)]),
 ((19,20),[(24,25)]),((19,23),[(42,43)]),((25,28),[(28,29)]),((26,28),[(38,40)]),((32,33),[(38,40)]),((16,18),[(37,40)]),((41,42),[(45,47)]),((18,18),[(17,19)])])
m=Mapa(W,H); Y2_,X2_=np.mgrid[0:P_.shape[0],0:P_.shape[1]]
for y in range(H):
    for x in range(W): m.p(T(89,51),x,y)
# the sea floor: two drowned shelves that follow the coast, then the sand, then the cliffs
dl=nd.distance_transform_edt(WA&~RIO); lejos=nd.gaussian_filter(dl,1.1)
SUB=F([((43,46),[(33,40)]),((47,49),[(35,42)]),((43,49),[(27,33)]),((49,53),[(34,41)])])|rizo(nd.binary_opening((lejos<2.4)&(Y_>7),np.ones((3,3))),4,.3)|TIERRA|PLAYA; SUB2=nd.binary_opening(rizo((lejos<4.9)&(Y_>7),6,.3)|SUB,np.ones((3,3)))
SUB=nd.binary_opening(SUB,np.ones((3,3))); m.nivel(SUB2,False,0,119,lambda x,y:92); m.nivel(SUB,False,0,119,lambda x,y:88)
for y in range(H):
    for x in range(W):
        if RIO[y,x]: m.p(T(89,51),x,y)
def arena(M):
    I=lambda x,y:m.dentro(M,x,y); fuera=lambda x,y:WA[min(max(y,0),H-1),min(max(x,0),W-1)]
    m.anillo(M|(TIERRA&~PLAYA),lambda x,y:T(73,51),72,50,75,50,False)
arena(SAND)
tip={}; OCU=set(); ESC={}; mar=nd.binary_dilation(WA,np.ones((3,3)))&~nd.binary_dilation(PLAYA,np.ones((3,3)))
for k_,(M,ag) in enumerate(NIV): tip.update(m.nivel(M,False,39,72,(lambda x,y:84 if mar[y,x] else 76) if k_==0 else None))
TI=np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)],dtype='<U6')
seco=nd.binary_erosion(PLAYA|TIERRA,np.ones((3,3)),border_value=1)
for y in range(H):
    for x in range(W):
        if TI[y,x]=='agua' and PLAYA[y,x]: TI[y,x]='suelo' if seco[y,x] else 'orilla'
libre=TI=='suelo'; ARENA=PLAYA&libre
def dos(M):
    o=np.zeros_like(M)
    for y in range(H-1):
        for x in range(W-1):
            if M[y:y+2,x:x+2].all(): o[y:y+2,x:x+2]=1
    return o
PV2=F([((25,26),[(9,12),(23,26)]),((8,9),[(29,31)])])&libre&~(TI=='esq'); HI=dos((rizo(rizo(TG,3),5,.3)|F([((1,4),[(33,36)]),((3,5),[(36,38)]),((4,6),[(40,43)]),((0,3),[(18,20)]),((13,16),[(40,40)]),((28,31),[(40,42)]),((12,14),[(12,13)]),((22,24),[(7,8)]),((19,22),[(7,8)]),((8,9),[(32,35)]),((6,8),[(37,41)]),((26,30),[(24,26)]),((23,28),[(41,42)]),((16,18),[(24,26)]),((12,15),[(10,12)]),((0,4),[(18,20)]),((9,12),[(45,48)]),((14,18),[(49,52)]),((32,33),[(37,39)]),((21,24),[(39,41)])]))&libre&~ARENA&~PV2&~F([((19,24),[(9,11)]),((26,28),[(8,10)]),((14,16),[(10,11)]),((17,18),[(25,26)]),((21,23),[(40,41)]),((2,3),[(18,19)]),((6,7),[(38,39)]),((31,33),[(30,37)]),((8,8),[(34,34)])])); P2=dos((rizo(P,8)|F([((10,11),[(13,14)]),((17,18),[(10,11)]),((26,27),[(28,30)]),((19,20),[(24,26)]),((3,4),[(27,30)]),((4,5),[(42,44)]),((29,30),[(40,42)]),((33,34),[(33,34)]),((14,16),[(10,11)]),((10,11),[(13,14)]),((17,18),[(25,26)]),((24,25),[(24,25)]),((31,32),[(32,34)]),((21,23),[(40,41)]),((2,3),[(18,19)]),((26,27),[(33,35)]),((6,7),[(38,39)]),((26,27),[(8,10)]),((5,6),[(47,49)])]))&libre&~HI&~ARENA&~PV2)
z_=P_[88*16:92*16,74*16:75*16]; z_[...,:3]=(z_[...,:3]*.35+np.array((236,220,184))*.65).astype(np.uint8)
m.anillo(P2,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True)
def mojada():
    g=np.array(m.im); sc=np.unique(np.array(T(73,51))[...,:3].reshape(-1,3),axis=0); es=np.zeros(g.shape[:2],bool)
    for q in sc: es|=(g[...,:3]==q).all(-1)
    es|=(g[...,:3]==(240,238,204)).all(-1); g[(g[...,:3]==(240,238,204)).all(-1),:3]=(236,234,197)
    pl=np.kron(PLAYA,np.ones((16,16),bool)); wa=np.kron(WA,np.ones((16,16),bool)); d=nd.distance_transform_edt(~wa); es&=pl
    b=es&(d<19); g[b,:3]=(g[b,:3]*np.array((.91,.89,.83))).astype(np.uint8); l=es&(d>=19)&(d<22); g[l,:3]=(g[l,:3]*np.array((.96,.95,.92))).astype(np.uint8); m.im=Image.fromarray(g)
mojada()
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(22,25,4)
g_=P_[49*16:54*16,32*16:38*16]; g_[...,:3]=(g_[...,:3]*.45+np.array((134,176,146))*.55).astype(np.uint8)
m.bloque(HI,32,50); REP=set()
for y,a,b in SALTO:
    for x in range(a,b+1): m.p(T(59 if x==a else 61 if x==b else 60,124),x,y); REP.add((x,y))
for x,y in ((16,5),(31,5),(32,23),(32,28),(8,27)): m.p(T(60,71,3,3),x,y); ESC[x,y]=1
m.p(T(39,69,3,3),27,5)
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}
for y in range(34,42): m.p(T(114,126 if y==34 else 128 if y==41 else 127,3,1),33,y)          # the jetty, where the boat calls
for y in range(10,16): m.p(T(114,126 if y==10 else 128 if y==15 else 127,3,1),28,y)           # planks to the north shore
PIN=PV2.copy(); PIN[23:28,11:25]=1; m.empedrado(PIN)
for x in range(12,24): m.cosa(T(98,145),x,23,pie=23.8)
for x in (11,17,22): m.cosa(T(96,144,2,2),x,22,pie=24)
for x in range(13,23): m.cosa(T([102,103,99,100,101][(x-13)%5],151,1,5),x,27,pie=28)
for x in (12,23): m.cosa(T(98,147,1,1),x,27,pie=28)
for x in (11,23): m.cosa(T(96,147,2,2),x,27,pie=29)
PU={(x,y) for x in range(11,25) for y in (24,25,26)}|{(x,y) for x in (33,34,35) for y in range(34,42)}|{(x,y) for x in (28,29,30) for y in range(10,16)}; RAIL={(x,y) for x in range(11,24) for y in (23,27)}
agua_ok=False; MAL=[]; CUEVA={(x,y) for x in (27,28,29) for y in (5,6,7)}
def c(b,x,y,w=1,h=1,camino=False):
    if not all(0<=x+a<W and (libre[y,x+a] or TI[y,x+a]=='esq') and (camino or not P2[y,x+a]) and not HI[y,x+a] and (x+a,y) not in REP and (x+a,y) not in OCU and (x+a,y) not in esc and (x+a,y) not in PU|RAIL for a in range(w)) and not agua_ok: MAL.append((x,y,b.size)); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})


def muelle(b,x,y): m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.add((x,y))
c(T(73,194,5,10),31,21,5,3)                                            # the lighthouse, on the top step of its rock
FAR=T(114,79,1,2)
for x,y in ((31,26),(35,26),(31,31),(10,23),(25,23),(25,28),(15,8),(35,8),(35,31),(12,52)): c(FAR,x,y)
c(T(110,91,2,2),31,33); c(T(112,95,2,2),36,33); c(T(110,95,2,2),37,32)          # cargo for the boat

for x,y,k in ((27,24,69),(36,28,69),(35,4,69)): c(T(106,k,3,2),x,y,3)     # oleanders
Rk=lambda k:{'v':T(82,75,2,2),'v2':T(84,75,2,2),'v3':T(88,74,2,3),'g':T(81,67,2,2),'g2':T(85,67,2,2),'l':T(88,67,1,2),'l2':T(89,67,1,2),'m':T(87,67),'c':T(81,71),'a':T(81,69,2,2),'a2':T(85,69,2,2),'la':T(88,69,1,2),'ma':T(87,69),'mv':T(81,74)}[k]
agua_ok=True
for k,x,y,w in (('a',20,12,2),('ma',22,12,1),('la',27,12,1),('la',19,21,1),('a2',46,18,2),('ma',48,19,1),('la',22,33,1),('a',18,36,2),('ma',20,36,1),('a2',42,36,2),('la',44,35,1),('la',28,40,1),('ma',29,40,1),('la',25,48,1),('a2',47,27,2),('ma',46,27,1),('la',50,33,1),('ma',14,34,1),('a',26,45,2),('ma',33,50,1),('la',34,45,1),('ma',35,46,1),('la',41,52,1)): c(Rk(k),x,y,w)
agua_ok=False
for k,x,y,w in (('ma' and 'l2',40,24,1),('l2',30,19,1)): c(Rk(k),x,y,w)
# ---- detail pass: what lives in each place -----------------------------------------------------------------------------------
def tono(b,fn,sel):
    o=np.array(b).astype(float); q=(o[...,3]>0)&sel(o); o[q,:3]=fn(o[q,:3]); return Image.fromarray(o.clip(0,255).astype(np.uint8))
verde=lambda o:(o[...,1]>o[...,0]+12)&(o[...,1]>o[...,2]+8)
SV=lambda b:tono(b,lambda q:q*.6+np.array((150,190,140))*.4,verde)                                # greens brought to the sage of the map
MD=lambda b:tono(b,lambda q:q*.72+np.array((190,170,140))*.28,lambda o:o[...,0]>60)                # timber bleached by the sea
PZ=lambda b:tono(b,lambda q:q*.45+np.array((206,190,164))*.55,lambda o:(o[...,0]>o[...,2]+18)&(o[...,0]>70))   # brown rims to cream stone
TZ=lambda b:tono(b,lambda q:q[:,[2,1,0]]*.5+np.array((70,150,170))*.5,lambda o:o[...,0]>o[...,1]+50)        # red cloth to sea blue
AZ=lambda b:tono(b,lambda q:np.where(q.sum(-1,keepdims=True)>560,q,np.array((54,140,168.))),lambda o:(o[...,2]>o[...,0]+40))
def en_agua(b,x,y,w,h=1):
    q=[(x+a,y) for a in range(w)]
    if not all(0<=a<W and WA[y,a] and (a,y) not in PU|OCU for a,_ in q): MAL.append(('agua',x,y)); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update(q)
# the drowned temple: columns of the same white stone as the lighthouse
for x,y in ((49,23),(45,25),(50,30)): en_agua(AZ(T(111,181,2,4)),x,y,2)
# an older jetty of which only the posts are left, and the timber it lost
P1,P2_,P3=[MD(AZ(T(k,98,1,3))) for k in (79,80,81)]
for b,x,y in ((P2_,17,42),(P1,19,42),(P3,21,43),(P2_,17,40),(P3,20,40),(P1,32,39),(P1,36,36),(P2_,32,43),(P2_,36,43)): en_agua(b,x,y,1)
en_agua(MD(AZ(T(76,98,3,1))),23,38,3); en_agua(MD(AZ(T(76,100,3,1))),23,44,3); en_agua(MD(AZ(T(76,99,3,1))),42,47,3); en_agua(MD(AZ(T(76,98,3,1))),21,14,3)
en_agua(PR.BOTE,36,40,3)
for x,y in ((40,36),(29,42),(47,37)): en_agua(PR.BOYA,x,y,1)
# reeds at the foot of the shore, in clumps
ra=np.random.default_rng(3); JU=SV(AZ(T(108,83))); cer=nd.binary_dilation(TIERRA|PLAYA,np.ones((3,3)))&WA&~RIO&~nd.binary_dilation(nd.binary_dilation(TIERRA,np.array([[0,0,0],[0,0,0],[0,1,0]])),np.ones((1,1)))
for bx_,by_ in ((14,12),(16,19),(22,21),(40,13),(48,14),(52,23),(42,33),(52,45),(48,51),(49,41),(40,50),(29,36)):
    n=0
    for _ in range(40):
        x,y=bx_+int(ra.integers(-2,3)),by_+int(ra.integers(-2,3))
        if 0<=x<W and 0<=y<H and WA[y,x] and nd.binary_dilation(TIERRA|PLAYA,np.ones((3,3)))[y,x] and (x,y) not in PU|OCU|RAIL and not RIO[y,x]:
            en_agua(JU,x,y,1); n+=1
            if n==2+bx_%3: break
# the beach: a tide pool, nets put out to dry, what the sea leaves
def sobre(b,x,y):          # flat things lie on the sand and are walked over
    if ARENA[y,x] and (x,y) not in OCU: m.p(b,x,y); LLANO.add((x,y))
LLANO=set(); HU=[]
# 1. the shape of the sand: wind ripples in drifts, never one by one
for x0,y0,n_,k0 in ((6,31,3,0),(6,35,3,1),(8,39,3,0),(10,43,3,1),(13,45,3,0),(17,46,2,1),(15,51,4,0),(20,52,2,1),(18,49,2,2)):
    for i in range(n_): sobre(PR.ONDAS[(k0+i)%3],x0+i,y0+(i==2))
for x,y,k_ in ((9,30,'v'),(9,31,'v'),(9,32,'v'),(8,33,'v'),(7,36,'v'),(9,38,'v'),(9,39,'v'),(9,40,'v'),(10,41,'v'),(10,42,'v'),(14,48,'v'),(15,49,'v'),(17,49,'h'),(18,48,'h')): (LLANO.add((x,y)),HU.append((x,y,k_)))
# 2. the tide mark: weed, pebbles and shells two cells in from the water
mar_=nd.distance_transform_cdt(~WA,'chessboard'); rt=np.random.default_rng(8); marea=[(x,y) for y in range(30,54) for x in range(4,24) if ARENA[y,x] and mar_[y,x]==2]
for i,(x,y) in enumerate(marea):
    if i%2==0 and (x,y) not in LLANO: sobre((PR.ALGA+PR.CHINAS+[PR.CONCHA,PR.CARACOL])[int(rt.choice(6,p=[.28,.26,.12,.10,.13,.11]))],x,y)
# 3. somebody was here: two families' umbrellas, a castle, and the way they walked in
c(PR.SOMBRILLA2,5,35,2,2); c(PR.TOALLA2,8,35); c(T(116,70,2,3),6,39,2); c(PR.CUBO,8,39)
c(PZ(T(23,177,3,3)),11,46,3,3); c(PR.CASTILLO,15,47,2)
c(PR.SOMBRILLA,16,52,2,2); c(PR.TOALLA,19,51); c(TZ(T(112,97,5,4)),14,49,5) if 0 else None
c(T(112,95,1,2),5,31); c(T(110,91,2,2),6,31)
c(MD(T(82,98,3,1)),8,43,3); c(MD(T(82,99,3,1)),20,53,3)
c(PR.CANGREJO,14,43); c(PR.CANGREJO,20,50); m.p(PR.HOYO,13,43); m.p(PR.HOYO,18,50)
c(PR.ESTRELLA,9,37); c(PR.ESTRELLA,17,46)
for x,y,k_ in HU:
    if ARENA[y,x] and (x,y) not in OCU: m.p(PR.HUELLA_V if k_=='v' else PR.HUELLA_H,x,y)
# 4. dune grass where the sand meets the rock
HB=lambda b:tono(b,lambda q:q*0+np.array((212,200,152)),lambda o:(np.mgrid[0:o.shape[0],0:o.shape[1]][0]>=13)&(o[...,1]<175))
HD=HB(tono(SV(T(108,84)),lambda q:q*.6+np.array((190,196,140))*.4,verde))
for x,y in ((5,33),(5,36),(5,39),(6,40),(7,41),(8,42),(8,44),(9,44),(11,47),(12,47),(13,49),(13,50),(15,53)):
    if libre[y,x] and (x,y) not in OCU: c(HD,x,y)
sirve2=lambda x,y: 0<=x<W and 1<=y<H and libre[y,x] and not ARENA[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and not FO[y,x] and not any((x,y+d) in esc for d in (-2,-1,0,1)) and not any((x+a,y+d) in OCU|PU|REP for a in (-1,0,1) for d in (-1,0,1))
# dry land
for b,x,y,w in ((T(4,29,2,2),7,19,2),(MD(T(107,92,1,2)),24,3,1) if 0 else (T(0,29,2,2),49,6,2),(MD(T(108,92,2,2)),34,3,2),(MD(T(106,94,2,3)),30,3,2) if 0 else (T(4,29,2,2),43,8,2),
  (SV(T(86,72,2,2)),41,31,2),(SV(T(86,72,2,2)),38,9,2),(SV(T(86,72,2,2)),49,8,2),(T(88,72,2,2),39,21,2),(T(88,72,2,2),19,7,2) if 0 else 
  (T(118,178,1,3),36,24,1),(T(118,178,1,3),30,24,1),(T(118,178,1,3),40,7,1),(T(118,178,1,3),43,6,1),(T(97,187,1,1),41,8,1),(T(97,186,1,1),42,7,1),(T(82,75,2,2),7,29,2) if 0 else (T(97,187,1,1),37,25,1)):
    q=[(abs(a)+abs(d),a,d) for a in range(-3,4) for d in range(-3,4)]
    for _,a,d in sorted(q):
        if all(sirve2(x+a+i,y+d) for i in range(w)): c(b,x+a,y+d,w); break
rp=np.random.default_rng(21); PI=[T(81,71),T(82,71),T(83,71),T(84,71)]; ST=[SV(T(105,83)),SV(T(106,83)),SV(T(106,84)),SV(T(107,84)),SV(T(107,83))]
niv=np.zeros((H,W),int)
for k_,(M,_) in enumerate(NIV): niv[M]=k_+1
S={'O':T(32,0,4,4),'o':T(32,8,4,4),'q':T(36,8,4,4),'D':T(36,0,4,4),'X':T(32,12,4,5),'Y':T(36,12,4,5),'Z':T(0,0,4,4),'z':T(0,8,4,4),'y':T(4,8,4,4),'b':T(32,37,1,3),'d':T(35,37,1,3),'zz':T(19,37,1,3),'V':T(105,38,3,6),'t':T(16,0,4,4),'n':T(16,8,4,4),'u':T(20,8,4,4),'U':T(20,0,4,4),'Q':T(16,12,4,5),'R':T(88,0,4,4),'r':T(88,8,4,4),'e':T(91,37,1,3)}
for a_,b_ in (((118,103,47),(96,140,86)),((153,137,80),(118,162,98))): P_[(RGBA[...,:3]==a_).all(-1)&(Y2_<17*16)&(X2_<8*16),:3]=b_
S.update(Z=T(0,0,4,4),z=T(0,8,4,4),y=T(4,8,4,4))
# a second, warmer green and trees half of each, so the wood is not one flat colour
G1_={(120,0,0):(0,0,0)}
def calido(a):
    o=np.array(a).astype(float); m_=(o[...,3]>0)&(o[...,1]>o[...,0]+12)&(o[...,1]>o[...,2]); o[m_,0]=o[m_,0]*1.0+22; o[m_,1]*=.985; o[m_,2]*=.82; return Image.fromarray(o.clip(0,255).astype(np.uint8))
def frio(a):
    o=np.array(a).astype(float); m_=(o[...,3]>0)&(o[...,1]>o[...,0]+12)&(o[...,1]>o[...,2]); o[m_,0]*=.80; o[m_,1]*=.90; o[m_,2]=o[m_,2]*.98+8; return Image.fromarray(o.clip(0,255).astype(np.uint8))
# pines: the sheet's blue-green, and a paler sage one, alternating
def salvia(a):
    o=np.array(a).astype(float); q_=(o[...,3]>0)&(o[...,1]>o[...,0]+12); o[q_,:3]=o[q_,:3]*.62+np.array((176,196,150))*.38; return Image.fromarray(o.clip(0,255).astype(np.uint8))
def hondo(a):
    o=np.array(a).astype(float); q_=(o[...,3]>0)&(o[...,1]>o[...,0]+12); o[q_,:3]=o[q_,:3]*.80+np.array((60,110,104))*.20; return Image.fromarray(o.clip(0,255).astype(np.uint8))
for k_ in 'tnuUQ': S[k_+'s']=salvia(S[k_]); S[k_]=hondo(S[k_])
ARB=[]; AR=set()
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU and (x,y) not in esc and (x,y-1) not in esc and (x,y) not in REP and (x,y-1) not in REP and (x,y) not in PU|RAIL and not ARENA[y,x]
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))


for y in range(0,H+2):
    for x in range(0,W+1):
        if (x+y)%2: continue
        cs=[(min(max(a,0),W-1),min(y,H-1)) for a in(x-1,x)]
        if not all(FO[b,a] and sirve(a,b) for a,b in cs): continue
        j=((x//2)+2*((y//2)%2))%4; k=(x//2+y//2)%2; h_=niv[cs[0][1],cs[0][0]]
        t=('t','ts')[k] if x%2==0 else ('n','us','u','ns')[j]
        if h_==4: t='Zz'[0] if x%2==0 else 'yz'[k]
        arbol(t,x,y)
for t,x,y in (('Q',12,29) ,('R',26,24),('r',41,25),('Q',19,10),('Qs',14,49),('R',39,9),('t',18,49),('ns',9,16),('Q',28,2),('r',7,44),('R',13,19),('t',29,20),('ns',38,19),('ts',42,30),('n',38,34),('R',20,6),('ts',36,8)):
    if all(sirve(a,y) for a in(x-1,x)) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('zz',29,20),('zz',38,24),('zz',28,29),('zz',39,28),('zz',13,13),('zz',12,21),('e',10,13),('zz',27,3),('zz',34,8),('e',43,21),('zz',39,32),('e',30,33),('zz',9,24),('zz',47,14)):
    w=3 if t=='V' else 1
    if all(sirve(x+a,y) and (x+a,y) not in AR for a in range(w)): c(S[t],x,y)
FL=[T(103,83),T(104,83),T(103,84),T(104,84),T(105,84),T(106,83),T(106,84),T(105,83)]; r=np.random.default_rng(14); puesto=set()
def flor(x,y,b):
    if sirve(x,y) and (x,y) not in AR and (x,y) not in puesto: m.p(b,x,y); puesto.add((x,y))
for _ in range(200):
    x,y=int(r.integers(1,W-1)),int(r.integers(2,H-1))
    if any(abs(x-a)+abs(y-b)<4 for a,b in puesto): continue
    fam=FL[int(r.choice([0,2,4]))]; s_=1 if r.random()<.5 else -1
    for i in range(int(r.integers(2,5))): flor(x+i*s_,y+i+(i>2),fam)
    flor(x+2*s_,y,FL[7 if r.random()<.5 else 5])
# loose detail: pebbles by the walls, toadstools under the trees
base_=nd.binary_dilation(~libre,np.ones((3,3)))
for k_,(n_,L_) in enumerate(((34,PI),(12,[T(107,84),T(107,83)]),(40,ST[:3]))):
    n=0
    for _ in range(900):
        x,y=int(rp.integers(1,W-1)),int(rp.integers(1,H-1))
        if not sirve(x,y) or (x,y) in puesto or not base_[y,x] or any(abs(x-a)+abs(y-b)<2 for a,b in puesto): continue
        if ((x,y) in AR) or (k_==1 and not any((x+a,y+b) in AR for a in(-1,0,1) for b in(-1,0,1))): continue
        m.p(L_[int(rp.integers(len(L_)))],x,y); puesto.add((x,y)); n+=1
        if n==n_: break
m.pinta()
TR={q for x,y,_ in ARB for q in ((x-1,y),(x,y))}; HIELO=set()
pas=lambda q: q in esc or q in PU or (TI[q[1],q[0]] in ('suelo','esq','orilla') and q not in OCU and q not in TR and q not in RAIL)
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
    v=llega((29,0)); print({k:q in v for k,q in dict(orilla=(33,8),faro=(33,22),muelle=(34,40),puente=(17,25),oeste=(9,25),noroeste=(16,8),alto=(19,4),playa=(8,33),sur=(18,53)).items()})
    for y,a,b in SALTO:
        k=[x for x in range(a,b+1) if pas((x,y)) and pas((x,y+1))]
        print('salto',y,('baja',(k[0],y+1) in llega((k[0],y),False)),('sube sin hierba',(k[0],y) in llega((k[0],y+1),False)),('sube',(k[0],y) in llega((k[0],y+1))) if k else 'tapado')
    im=m.im.convert('RGB'); im.resize((W*32,H*32),0).save('/tmp/m/c3.png')
    from map_rules_check import revisar; revisar(globals(),costa=True)
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); G_=im.resize((im.width*2,im.height*2),0)
    V=[('La playa norte: sombrilla y huellas',9,36),('El muelle con su bote',36,38),('La playa sur: poza, castillo y toallas',15,48),('Las columnas hundidas',48,26)]; o=Image.new('RGB',(G_.width+24,G_.height+64+2*536+12+250),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'La isla del faro, boceto 3 (más detalle)',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64)); cw=G_.width//2
    for k,(t,x,y) in enumerate(V):
        X=12+k%2*cw+(cw-720)//2; Y=G_.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    PZS=[PR.SOMBRILLA,PR.SOMBRILLA2,PR.TOALLA,PR.TOALLA2,PR.BOTE,PR.CASTILLO,PR.CUBO,PR.CANGREJO,PR.ESTRELLA,PR.CONCHA,PR.CARACOL,PR.BOYA]+PR.ONDAS[:2]+[PR.HUELLA_V]+PR.ALGA+[PR.CHINAS[0],PR.HOYO]
    y0=o.height-250; d.text((14,y0),'Dibujadas por mí (la hoja no las trae): apruébalas o márcame las que no',font=f(24),fill='#ffd24a'); d.rectangle((12,y0+44,o.width-13,y0+230),fill=(238,232,192)); x0=30
    for b in PZS:
        b=b.crop(b.getbbox()); z=b.resize((b.width*3,b.height*3),0); o.paste(z,(x0,y0+137-z.height//2),z); x0+=z.width+26
    print('ancho piezas',x0,o.width)
    o.save('/home/claude/pokeemeraldTest/previews/mapa/isla_faro_boceto_3.png')
