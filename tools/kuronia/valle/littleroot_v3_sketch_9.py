import os; os.environ['ESTACION']='verano'
"""Littleroot Town redone with what the seasonal maps taught: a stream falls between the two houses and makes the laboratory's pond."""
from magiscarf_painter import *
import seaside_pieces as PR
from PIL import ImageDraw,ImageFont
from scipy import ndimage as nd
def tinte(a,m):
    o=a.copy()
    for k,v in m.items(): o[(a[...,:3]==k).all(-1)&(a[...,3]>0),:3]=v
    return o
# family: warm grey-brown stone, fresh green, deep green wood, clear water; accents: the two roofs and the old golden tree
piedra()
P_[:]=tinte(P_,{(153,148,134):(196,176,148),(125,119,106):(164,142,116),(96,90,77):(126,104,84),(80,74,61):(100,80,66),(106,100,87):(140,118,96),
 (131,200,126):(142,204,120),(149,216,145):(160,218,134),(124,186,119):(128,188,108),(73,184,85):(96,176,84),(137,136,82):(88,128,70),(182,199,131):(150,186,104),(161,176,106):(116,158,84),
 (59,159,198):(70,166,208),(86,175,209):(104,190,220)})
P_[88*16:90*16,119*16:120*16]=np.concatenate([P_[51*16:52*16,89*16:90*16]]*2)
W,H=39,34; F=lambda d:filas(d,W,H); Y_,X_=np.mgrid[0:H,0:W]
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

RIO=np.zeros((H,W),bool)
MAR=F([((17,18),[(18,19)]),((19,20),[(18,22)]),((21,22),[(17,25)])])
IS=np.zeros((H,W),bool)
TIERRA=~MAR&~RIO|IS; PLAYA=np.zeros((H,W),bool); WA=~TIERRA
NA=F([((0,4),[(0,19)]),((0,6),[(20,38)]),((5,6),[(0,9)]),((7,9),[(0,8)]),((10,12),[(0,7)]),((13,15),[(0,7)]),((16,18),[(0,6)]),((19,21),[(0,5)]),((7,8),[(30,38)]),((9,11),[(31,38)]),((12,15),[(32,38)]),((16,19),[(33,38)]),((20,22),[(33,38)])])
NB=F([((0,2),[(0,11),(27,38)]),((3,4),[(0,8),(30,38)]),((5,7),[(0,6),(32,38)]),((8,10),[(0,5),(34,38)]),((11,13),[(0,4)]),((14,16),[(0,3)])])
SA=F([((22,24),[(0,5)]),((25,33),[(0,6)]),((23,25),[(32,38)]),((26,33),[(31,38)])])
NIV=[(TIERRA,True),((NA|SA)&TIERRA,0),(NB&TIERRA,0)]
FO=F([((-1,2),[(0,14)]),((3,6),[(0,8)]),((7,10),[(0,7)]),((11,16),[(0,6)]),((17,22),[(0,6)]),((22,34),[(0,6)]),((30,34),[(0,38)]),((29,34),[(14,38)]),((27,34),[(27,38)]),((29,30),[(0,13)]),((3,6),[(9,10)]),((4,10),[(0,8)]),((5,11),[(31,38)]),((26,30),[(28,38)]),((25,30),[(0,7)]),((-1,1),[(24,38)]),((-1,5),[(29,38)]),((6,12),[(32,38)]),((12,34),[(33,38)]),((24,34),[(31,38)]),((-1,1),[(20,21)])])
P=F([((0,9),[(17,18)]),((8,11),[(17,19)]),((10,11),[(12,13)]),((10,12),[(16,19)]),((11,13),[(11,14)]),((12,13),[(10,21)]),((13,14),[(16,25)]),((12,13),[(23,24)]),((14,15),[(21,27)]),((15,16),[(22,28)]),((17,18),[(24,29)]),((18,19),[(26,30)]),((19,21),[(27,30)]),((21,22),[(28,31)]),((22,23),[(27,30)]),((20,20),[(13,14)]),((23,24),[(26,29)]),((24,25),[(23,28)]),((25,26),[(17,25)]),((24,25),[(13,18)]),((23,24),[(12,15)]),((21,22),[(12,15)])])
m=Mapa(W,H); Y2_,X2_=np.mgrid[0:P_.shape[0],0:P_.shape[1]]
for y in range(H):
    for x in range(W): m.p(T(89,51),x,y)
SUB=nd.binary_opening(nd.binary_dilation(TIERRA,np.ones((3,3)))&(Y_>8),np.ones((3,3)))|TIERRA
m.nivel(SUB,False,0,119,lambda x,y:88)
for y in range(H):
    for x in range(W):
        if RIO[y,x]: m.p(T(89,51),x,y)
tip={}; OCU=set(); ESC={}; mar=nd.binary_dilation(WA,np.ones((3,3)))
for k_,(M,ag) in enumerate(NIV): tip.update(m.nivel(M,False,39,72,(lambda x,y:84 if mar[y,x] else 76) if k_==0 else None))
TI=np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)],dtype='<U6'); libre=TI=='suelo'; ARENA=np.zeros((H,W),bool)
def dos(M):
    o=np.zeros_like(M)
    for y in range(H-1):
        for x in range(W-1):
            if M[y:y+2,x:x+2].all(): o[y:y+2,x:x+2]=1
    return o

DX,DVX=21,317
CASAS=[('a',178,192,12,10),('b',370,224,24,12),('lab',158,336,13,20)]; IMG={n:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{n}.png').convert('RGBA') for n in 'a b lab verde rosa'.split()}
ES={}; PARED=set()
for n,px,py,dx,dy in CASAS:
    b=IMG[n]
    for y in range(H):
        for x in range(W):
            c0=np.array(b.crop((x*16-px,y*16-(py-b.height),x*16-px+16,y*16-(py-b.height)+16)))[...,3]
            if (c0>0).mean()>.35: PARED.add((x,y))
    PARED|={(dx-1,dy)}
PUERTA={(x,y) for *_,x,y in CASAS}
OCU|=PARED|{(9,12),(10,10)}
PC=np.array([[(x,y) in PARED for x in range(W)] for y in range(H)])
PV2=np.zeros((H,W),bool); HI=F([((23,24),[(9,10)])])
BAJO=F([((2,4),[(17,18)]),((10,10),[(12,13)]),((12,12),[(23,24)]),((12,12),[(25,26)]),((20,20),[(13,14)]),((21,21),[(13,14)])])
P2=dos(P&(libre&~PC|BAJO)&~HI)
z_=P_[88*16:92*16,74*16:75*16]; z_[...,:3]=(z_[...,:3]*.28+np.array((244,222,158))*.72).astype(np.uint8)
m.anillo(P2,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True)
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
m.bloque(HI,32,50); REP=set()
# the way north: steps four cells wide
for k,cx in enumerate((60,61,61,62)): m.p(T(cx,71,1,3),16+k,2); [ESC.__setitem__((16+k,y),1) for y in (2,3,4)]
esc=set(ESC)
PU=set(); RAIL=set(); P2&=~BAJO|libre
MAL=[]; AR=set(); ARB=[]
def c(b,x,y,w=1,h=1,camino=False,agua=False):
    if b is S.get('zz') and 'ROMF' in globals() and fresco(x,y): b=ROMF['fino']
    ok=all(0<=x+a<W and (WA[y,x+a] if agua else (libre[y,x+a] or TI[y,x+a]=='esq')) and (camino or not P2[y,x+a]) and not HI[y,x+a] and (x+a,y) not in OCU|esc|PU|RAIL|PUERTA for a in range(w))
    if not ok: MAL.append((x,y,b.size)); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})
for n,px,py,dx,dy in CASAS:
    b=IMG[n]; sh=np.array(b)[...,3]>0; q=np.zeros((b.height+8,b.width+14,4),np.uint8)
    for k in range(1,9): v=np.zeros_like(q[...,0],bool); v[k//2:k//2+b.height,k:k+b.width]=sh; q[v]=(40,60,40,80)
    m.im.alpha_composite(Image.fromarray(q),(px,py-b.height)); m.cosa(b,px/16,(py-b.height)/16,pie=py/16)
S={'g':T(32,0,4,4),'g2':T(36,0,4,4),'h':T(32,8,4,4),'h2':T(36,8,4,4),'X':T(32,12,4,5),'Y':T(36,12,4,5),'zz':T(32,37,1,3),'b':T(33,37,2,3),'d':T(35,37,1,3),'V':T(48,17,4,7),'A':T(32,17,4,7),'B':T(36,17,4,7)}
def hondo(a,c0,f):
    o=np.array(a).astype(float); q_=(o[...,3]>200)&(o[...,1]>o[...,0]+12); o[q_,:3]=o[q_,:3]*(1-f)+np.array(c0)*f; return Image.fromarray(o.clip(0,255).astype(np.uint8))
def oscuro(a,f):
    o=np.array(a).astype(float); q_=(o[...,3]>200); o[q_,:3]=o[q_,:3]*np.array(f); return Image.fromarray(o.clip(0,255).astype(np.uint8))
CLARO=os.environ.get('ARBOL')=='claro'         # the trees of the first five sketches
for k_ in ('g','g2','h','h2','X','Y','A','B'):
    if CLARO: S[k_+'s']=hondo(S[k_],(168,206,104),.22); S[k_]=hondo(S[k_],(44,112,84),.20)
    else: S[k_+'s']=oscuro(hondo(S[k_],(150,190,90),.18),(.76,.78,.70)); S[k_]=oscuro(hondo(S[k_],(44,112,84),.20),(.70,.74,.72))
for k_ in ('zz','d','b'):
    if not CLARO: S[k_]=oscuro(S[k_],(.72,.76,.72))
for k_ in list(S):
    o_=np.array(S[k_]); o_[(o_[...,:3].min(-1)>140)&(o_[...,:3].max(-1).astype(int)-o_[...,:3].min(-1)<22)&(o_[...,3]>0)]=0; S[k_]=Image.fromarray(o_)
if os.environ.get('TONO'):
    for k_ in list(S):
        if k_.endswith('s') and k_[:-1] in S: S[k_]=S[k_[:-1]]
if os.environ.get('TONO')=='2':
    for k_ in ('g','g2','h','h2'):
        S[k_]=S[k_+'s']=S['h']
if os.environ.get('TONO')=='3':
    S['g2']=S['g2s']=S['g']; S['h2']=S['h2s']=S['h']
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU|esc|PU|RAIL|PUERTA and not {(x,y-1),(x,y-2)}&(esc|PUERTA|PARED)
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))
# ---- what each house is about ------------------------------------------------------------------------------------------------
FAR=T(114,79,1,2); BZ=lambda b:b
c(S['V'],22,24,1) if 0 else None        # the old golden tree, alone on its islet
# blue house: flower boxes and firewood
c(T(99,67,3,2),14,13,3) if 0 else None
c(T(108,92,2,2),9,11,2); c(T(110,91,2,2),9,13,1); c(T(103,75,2,2),10,14,1) if 0 else None
c(T(109,67,1,2),11,14); c(T(109,67,1,2),12,14); c(T(106,67,3,2),13,14,3)
# red house: a kitchen garden behind a white fence
c(T(106,69,3,2),29,14,3) if 0 else None
c(T(109,69,1,2),25,13) if 0 else None
c(T(99,69,3,2),31,16,3) if 0 else None
c(T(103,77,3,3),29,14,3); c(T(116,80,1,2),32,14) if 0 else None
# laboratory: samples of tall grass behind a fence, crates, a bench facing the pond
for x in range(8,12):
    for y in (22,23,24,25):
        if x in(8,11) or y in(22,25): cx=94+(0 if x==8 else 2 if x==11 else 1); cy=93+(0 if y==22 else 2 if y==25 else 1); c(T(cx,cy),x,y)
c(T(112,95,1,2),17,16) if 0 else None
c(T(112,92,2,3),8,20,2);
c(T(112,69,2,2),18,26,2) if 0 else None
None; c(FAR,16,20) if 0 else None;  c(FAR,20,13) if 0 else None; c(FAR,23,17) if 0 else None; c(T(103,75,1,2),24,13); c(T(110,67,2,2),21,27,2) if 0 else  c(T(109,69,1,2),29,24) if 0 else None;  c(T(110,67,2,2),14,15,2); c(FAR,25,12) if 0 else None; c(FAR,16,8) if 0 else None
c(T(103,75,1,2),16,10) if 0 else None
c(T(104,75,2,2),14,16,2) if 0 else None
def Bz(n):
    q=Image.new('RGBA',(16,32)); i_=Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{n}.png').convert('RGBA'); q.paste(i_,((16-i_.width)//2,31-i_.height)); return q
c(T(103,75,1,2),10,21); c(T(103,75,1,2),16,15); c(Bz('buzon_azul'),10,14); c(Bz('buzon_rojo'),28,14)
None
for b,x,y,w in ((T(103,77,3,2),31,27,3) if 0 else (T(106,69,3,2),21,16,2) if 0 else (T(109,69,1,2),21,16,1),(T(110,67,2,2),31,19,2),(T(81,67,2,2),27,8,2) if 0 else (T(109,69,1,2),26,17,1)): c(b,x,y,w) if b.width<48 or w==3 else None
for k,x,y,w in ((T(81,69,2,2),23,22,2),(T(87,69),22,22,1),(T(108,83),18,18,1),(T(108,83),18,20,1),(T(108,83),21,20,1),(T(108,83),17,22,1),(T(108,83),18,22,1)): c(k,x,y,w,agua=True)
# the wood: the trees of the game's own Routes 102 and 103, on their grid of two by two, the same for both maps
import json
CL=os.environ.get('VERDE','')          # '' the game's greens; 1 the light ones; 2 light and cool, mixed
abre=lambda k,t:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/trees/{k}.png' if not CL else f'/home/claude/pokeemeraldTest/tools/kuronia/valle/trees_light/{k}_{t}.png').convert('RGBA')
ROMT={k:abre(k,'c') for k in('grande','debajo','fino')}; ROMF={k:abre(k,{'2':'f','3':'p','4':'z'}.get(CL,'c')) for k in ROMT}; DY_=28
def fresco(x,y):                                       # drifts of the cool green, the same on both sides of the seam
    X,Y=(x-2)//2,(y+DY_)//2; return CL in('2','3','4') and np.sin(X*1.1+Y*.7+1)+np.sin(Y*1.3-X*.6+2)+np.sin(X*2.3+Y*2.9)>.1
TAL=set(); S['r']=ROMT['grande']; S['zz']=ROMT['fino']
def arbol(t,x,y):
    q={(x-1,y),(x,y),(x-1,y-1),(x,y-1)}; AR.update(q); TAL.update(q); ARB.append((x,y,'r'))
    for a,d in q:                                      # a rock wall that enters the wood is lost in it
        if 0<=a<W and 0<=d<H and TI[d,a]!='suelo': m.p(T(72,88),a,d)
limpio=lambda a,d:(a,d) not in OCU|esc|PUERTA|TAL and not P2[d,a] and not HI[d,a] and not WA[d,a]
def cabe(x,y,todo=True):
    cs=[(min(max(a,0),W-1),min(max(d,0),H-1)) for a in(x-1,x) for d in(y-1,y)]
    if any((a,d) in TAL for a in(x-1,x) for d in(y-1,y)): return False
    if any((a,y-2) in OCU for a in(x-1,x)): return False
    if not todo: return all(sirve(a,d) for a,d in cs)
    return sum(bool(FO[d,a]) for a,d in cs)>=MIN and all(limpio(a,d) and (FO[d,a] or sirve(a,d)) for a,d in cs)
for MIN in (3,2):
    for y in range(0,H+2):
        for x in range(0,W+2):
            if x%2==1 and y%2==0 and cabe(x,y): arbol('r',x,y)
FIN=[]
for y in range(H):                                     # what is left of the wood: a thin tree here and there, at its edge
    for x in range(W):
        if FO[y,x] and sirve(x,y) and (x,y) not in AR and (x,y-1) not in OCU and (x*7+y*3)%5<2 and not {(x-1,y),(x+1,y)}&set(FIN): c(S['zz'],x,y); AR.add((x,y)); FIN.append((x,y))
# scraps of wall between the trees
muro=np.array([[TI[d,a] not in('suelo','agua') and (a,d) not in TAL for a in range(W)] for d in range(H)]); lb,nl=nd.label(muro,np.ones((3,3)))
for q in range(1,nl+1):
    if (lb==q).sum()<13 and not (mar&(lb==q)).any() and not any(lb[d,a]==q for a,d in esc):
        for d,a in zip(*np.where(lb==q)): m.p(T(72,88),a,d); TI[d,a]='suelo'; libre[d,a]=True
json.dump([('r',x-2,y+28) for x,y,_ in ARB if y<=2]+[('f',x-2,y+28) for x,y in FIN if y<=1],open('/home/claude/pokeemeraldTest/tools/kuronia/valle/littleroot_seam_trees_2.json','w'))
for t,x,y in (('Xs',9,17),('hs',21,1),('g',24,3),('gs',26,3),('h2',13,2),('h',8,13),('h2s',22,3),('hs',28,3),('gs',22,7),('g',21,9),('hs',22,11),('hs',30,10),('g',7,19),('h',7,24),('gs',33,20),('Y',32,24),('gs',10,28),('hs',34,12),('X',33,15)):
    if cabe(x,y,False): arbol(t,x,y)
for t,x,y in (('zz',10,8),('zz',16,5),('zz',10,17),('zz',28,8),('zz',29,11),('zz',12,27),('zz',15,8),('zz',25,27)):
    if sirve(x,y) and (x,y) not in AR: c(S[t],x,y)
# between four trees the ground is in deep shade, the same whatever their tones; at the edge of the wood it is lawn
PIES={(x,y) for x,y,_ in ARB}; BAJO_=lambda x,y:(x,y) in PIES or y>=H-1 and any((x,y-2*k) in PIES for k in(1,2)) or x<0 or x>W
for x,y in PIES:
    for lado in(-1,1):
        if BAJO_(x+2*lado,y) and BAJO_(x,y+2) and BAJO_(x+2*lado,y+2):
            m.im.paste((38,98,62,255),(int(x*16-(16 if lado<0 else 0)),int(y*16+2),int(x*16+(0 if lado<0 else 16)),int(y*16+16)))
for x,y,_ in ARB: m.cosa((ROMF if fresco(x,y) else ROMT)['grande'],x-2,y+1-3,pie=y+1)
FL=[T(103,83),T(104,83),T(103,84),T(104,84),T(105,84),T(106,83),T(106,84),T(105,83)]; r=np.random.default_rng(11); puesto=set()
def suelto(x,y,b):
    if sirve(x,y) and (x,y) not in AR and (x,y+1) not in AR|OCU and (x,y) not in puesto: m.p(b,x,y); puesto.add((x,y))
base_=nd.binary_dilation(~libre|P2|PC,np.ones((3,3)))
for _ in range(260):
    x,y=int(r.integers(1,W-1)),int(r.integers(1,H-1))
    if any(abs(x-a)+abs(y-b)<7 for a,b in puesto): continue
    fam=FL[int(r.choice([0,2,4,3]))]; s_=1 if r.random()<.5 else -1
    for i in range(int(r.integers(2,5))): suelto(x+i*s_,y+(i>1),fam)
    suelto(x+s_,y+1,FL[int(r.choice([5,6,7]))])
for n_,L_,lej in ((16,FL[5:],2),(7,[T(81,71),T(82,71),T(84,71)],2),(3,[T(107,83),T(107,84)],2)):
    n=0
    for _ in range(900):
        x,y=int(r.integers(1,W-1)),int(r.integers(1,H-1))
        if not sirve(x,y) or not base_[y,x] or (x,y) in AR or any(abs(x-a)+abs(y-b)<lej for a,b in puesto): continue
        suelto(x,y,L_[int(r.integers(len(L_)))]); n+=1
        if n==n_: break
BASE=np.array(m.im.convert('RGB')); PROPS=[b for _,_,b,_,_ in m.sp]; m.pinta()
TR={q for x,y,_ in ARB for q in ((x-1,y),(x,y))}; HIELO=set()
pas=lambda q: q in PUERTA or q in esc or q in PU or (TI[q[1],q[0]] in ('suelo','esq','orilla') and q not in OCU and q not in TR and q not in RAIL)
def llega(a,hierba=True):
    v={a}; pl=[a]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if not(0<=q[0]<W and 0<=q[1]<H) or q in v or not pas(q) or (not hierba and HI[q[1],q[0]]) or (q in REP and y>q[1]): continue
            if ((x,y) in HIELO)!=(q in HIELO) and not((x,y) in esc or q in esc): continue
            v.add(q); pl.append(q)
    return v

if __name__=='__main__':
    print('mal puesto',MAL)
    v=llega((17,0)); print({k:q in v for k,q in dict(azul=(12,10),roja=(24,12),lab=(13,20),plaza=(21,14),este=(28,19),vuelta=(22,24),sur=(16,23),gatillo=(17,6)).items()}, 'filas 5-6 pisables:',[x for x in range(10,24) if (x,5) in v],[x for x in range(10,24) if (x,6) in v],'fila 12:',[x for x in range(9,24) if (x,12) in v])
    X0,Y0,W1,H1=4,0,32,29; im=m.im.convert('RGB').crop((X0*16,Y0*16,(X0+W1)*16,(Y0+H1)*16)); im.resize((W1*48,H1*48),0).save('/tmp/m/r9.png')
    g=dict(globals()); g.update(W=W1,H=H1,NIV=[(M[Y0:Y0+H1,X0:X0+W1],k) for M,k in NIV],ARB=[(x-X0,y-Y0,t) for x,y,t in ARB if -1<x-X0<W1+2 and y-Y0<H1+3],OCU={(x-X0,y-Y0) for x,y in OCU},puesto={(x-X0,y-Y0) for x,y in puesto if X0<=x<X0+W1 and Y0<=y<Y0+H1})
    for k in 'P2 HI WA libre PV2 TI PC'.split(): g[k]=globals()[k][Y0:Y0+H1,X0:X0+W1]
    g.pop('ARENA'); from map_rules_check import revisar; revisar(g,pueblo=True)
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); R='/home/claude/pokeemeraldTest/previews/mapa/'; G_=im.resize((W1*48,H1*48),0)
    o=Image.new('RGB',(G_.width+24,G_.height+64+520),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Villa Raíz, boceto 9: los árboles de la Ruta 102',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64))
    for k,(t,x,y) in enumerate((('La plaza',20,13),('La bajada junto al estanque',24,19))):
        X=12+k*720; Y=G_.height+70; a=min(max((x-X0)*16-112,0),im.width-240); b=min(max((y-Y0)*16-72,0),im.height-160); d.text((X,Y+4),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((708,472),0),(X,Y+38))
    o.save(R+'villa_raiz_v3_boceto_9.png')
