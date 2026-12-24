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
P_[:]=tinte(P_,{(153,148,134):(196,176,148),(125,119,106):(164,142,116),(96,90,77):(126,104,84),(80,74,61):(100,80,66),(106,100,87):(140,118,96),
 (131,200,126):(142,204,120),(149,216,145):(160,218,134),(124,186,119):(128,188,108),(73,184,85):(96,176,84),(137,136,82):(128,142,78),(182,199,131):(190,206,132),(161,176,106):(158,184,104),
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

RIO=F([((0,6),[(22,24)])])
MAR=F([((7,8),[(21,25)]),((9,10),[(20,24)]),((11,12),[(21,24)]),((13,18),[(21,23)]),((19,20),[(20,27)]),((21,22),[(20,28)]),((23,26),[(19,28)]),((27,31),[(25,28)]),((32,33),[(26,29)])])
IS=F([((21,25),[(22,26)])])
TIERRA=~MAR&~RIO|IS; PLAYA=np.zeros((H,W),bool); WA=~TIERRA
NA=F([((0,4),[(0,19)]),((0,6),[(20,21),(25,38)]),((5,6),[(0,9)]),((7,9),[(0,8)]),((10,12),[(0,7)]),((13,15),[(0,6)]),((16,18),[(0,5)]),((19,21),[(0,4)]),((22,24),[(0,3)]),((7,8),[(32,38)]),((9,11),[(33,38)]),((12,14),[(34,38)]),((15,17),[(35,38)]),((18,20),[(36,38)]),((21,23),[(37,38)])])
NB=F([((0,2),[(0,11),(30,38)]),((3,4),[(0,8),(32,38)]),((5,7),[(0,6),(34,38)]),((8,10),[(0,5),(36,38)]),((11,13),[(0,3)]),((14,16),[(0,2)])])
SA=F([((26,28),[(0,3)]),((29,30),[(0,5)]),((31,33),[(0,8)]),((27,29),[(35,38)]),((30,33),[(33,38)])])
NIV=[(TIERRA,True),((NA|SA)&TIERRA,0),(NB&TIERRA,0)]
FO=F([((-1,2),[(0,14)]),((3,6),[(0,8)]),((7,10),[(0,7)]),((11,16),[(0,5)]),((17,22),[(0,4)]),((22,34),[(0,3)]),((26,34),[(0,6)]),((31,34),[(0,6)]),((33,34),[(0,23)]),((-1,1),[(27,38)]),((-1,5),[(31,38)]),((6,12),[(34,38)]),((12,34),[(36,38)]),((24,34),[(35,38)]),((32,34),[(31,38)]),((-1,1),[(20,21)])])
P=F([((0,8),[(17,18)]),((5,11),[(17,18)]),((10,13),[(12,13)]),((11,13),[(11,13)]),((12,13),[(11,19)]),((14,15),[(16,20)]),((12,13),[(25,26)]),((13,13),[(25,27)]),((14,15),[(23,29)]),((16,17),[(28,30)]),((17,19),[(30,32)]),((17,18),[(29,31)]),((18,20),[(30,32)]),((21,24),[(31,32)]),((25,27),[(31,33)]),((28,29),[(29,33)]),((28,29),[(15,24)]),((25,27),[(14,17)]),((23,24),[(13,16)]),((20,22),[(13,15)]),((21,22),[(12,17)]),((16,20),[(17,18)]),((21,21),[(12,18)])])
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

CASAS=[('a',178,192,12,10),('b',402,224,26,12),('lab',158,336,13,20)]; IMG={n:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{n}.png').convert('RGBA') for n in 'a b lab'.split()}
ES={}; PARED=set()
for n,px,py,dx,dy in CASAS:
    b=IMG[n]
    for y in range(H):
        for x in range(W):
            c0=np.array(b.crop((x*16-px,y*16-(py-b.height),x*16-px+16,y*16-(py-b.height)+16)))[...,3]
            if (c0>0).mean()>.25: PARED.add((x,y))
    PARED|={(dx-1,dy)}
PUERTA={(x,y) for *_,x,y in CASAS}
OCU|=PARED
PC=np.array([[(x,y) in PARED for x in range(W)] for y in range(H)])
PV2=np.zeros((H,W),bool); HI=F([((25,26),[(9,10)])])
BAJO=F([((2,4),[(17,18)]),((14,15),[(19,20),(23,24)]),((10,10),[(12,13)]),((12,12),[(25,26)]),((20,20),[(13,14)]),((28,29),[(24,24),(29,29)]),((18,20),[(17,18)])])
P2=dos(P&(libre&~PC|BAJO)&~HI)
z_=P_[88*16:92*16,74*16:75*16]; z_[...,:3]=(z_[...,:3]*.35+np.array((234,212,160))*.65).astype(np.uint8)
m.anillo(P2,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True)
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(22,24,4); m.bloque(HI,32,50); REP=set()
# the way north: steps four cells wide
for k,cx in enumerate((60,61,61,62)): m.p(T(cx,71,1,3),16+k,2); [ESC.__setitem__((16+k,y),1) for y in (2,3,4)]
esc=set(ESC)
# bridge between the two houses, and planks where the pond leaves
P2&=~BAJO
for y in range(13,18):
    for x in range(19,25): m.p(T(78,88+((x*3+y)%2)),x,y) if (y in(14,15) or y in(13,16) and x<24) else None
ca=lambda b:Image.fromarray(np.dstack([np.clip(np.array(b)[...,:3]*np.array((1,.95,.86)),0,255).astype(np.uint8),np.array(b)[...,3]]))
m.cosa(ca(T(98,201,7,2)),18,11.9,pie=13.6); m.cosa(ca(T(98,204,7,3)),18,15.8,pie=17.4)
tb=T(114,126,3,1),T(114,127,3,1),T(114,128,3,1); R9=lambda b:Image.fromarray(np.rot90(np.array(b)).copy())
for x in range(24,30): m.p(R9(tb[0] if x==24 else tb[2] if x==29 else tb[1]),x,27.5)
PU={(x,y) for x in range(19,25) for y in (14,15)}|{(x,y) for x in range(24,30) for y in (28,29)}; RAIL={(x,y) for x in range(18,25) for y in (13,16,17)}|{(x,y) for x in range(25,29) for y in (27,30)}
MAL=[]; AR=set(); ARB=[]
def c(b,x,y,w=1,h=1,camino=False,agua=False):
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
for k_ in ('g','g2','h','h2','X','Y','A','B'): S[k_+'s']=hondo(S[k_],(168,206,104),.22); S[k_]=hondo(S[k_],(44,112,84),.20)
for k_ in list(S):
    o_=np.array(S[k_]); o_[(o_[...,:3].min(-1)>215)&(o_[...,3]>0)]=0; S[k_]=Image.fromarray(o_)
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU|esc|PU|RAIL|PUERTA and not {(x,y-1),(x,y-2)}&(esc|PUERTA|PARED)
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))
# ---- what each house is about ------------------------------------------------------------------------------------------------
FAR=T(114,79,1,2); BZ=lambda b:b
c(S['V'],22,24,1) if 0 else m.cosa(S['V'],22,17,pie=24); OCU|={(23,23),(24,23),(23,22),(24,22)}; ARB.append((24,23,'V'))        # the old golden tree, alone on its islet
# blue house: flower boxes and firewood
c(T(99,67,3,2),14,13,3) if 0 else None
c(T(108,92,2,2),9,11,2); c(T(110,91,2,2),9,13,1); c(T(103,75,2,2),10,14,1) if 0 else None
c(T(109,67,1,2),11,14); c(T(109,67,1,2),12,14); c(T(106,67,3,2),13,14,3)
# red house: a kitchen garden behind a white fence
c(T(106,69,3,2),29,14,3) if 0 else None
c(T(109,69,1,2),25,13) if 0 else None
c(T(99,69,3,2),31,16,3) if 0 else None
c(T(103,77,3,3),31,16,3); c(T(116,77,1,2),31,13); c(T(117,77,1,2),32,13); c(T(115,77,1,2),24,13); c(T(116,80,1,2),32,14) if 0 else None
# laboratory: samples of tall grass behind a fence, crates, a bench facing the pond
for x in range(8,12):
    for y in (24,25,26,27):
        if x in(8,11) or y in(24,27): cx=94+(0 if x==8 else 2 if x==11 else 1); cy=93+(0 if y==24 else 2 if y==27 else 1); c(T(cx,cy),x,y)
c(T(112,95,1,2),17,16) if 0 else None
c(T(112,92,2,3),8,22,2); c(T(110,93,2,2),10,22,1)
c(T(112,69,2,2),18,26,2) if 0 else None
c(FAR,19,8); c(FAR,16,20) if 0 else None; c(T(99,81,3,2),7,30,3); c(T(99,83,3,2),11,30,3); c(FAR,22,30); c(T(109,69,1,2),29,24) if 0 else None; m.cosa(T(90,87,5,5),30,21.4,pie=25.6); OCU.update({(30,25),(34,25)}); c(T(110,67,2,2),14,15,2); c(FAR,25,12) if 0 else None; c(FAR,16,8) if 0 else None
c(T(103,75,1,2),16,10) if 0 else None
c(T(104,75,2,2),14,16,2) if 0 else None
c(T(103,75,1,2),10,21); c(T(103,75,1,2),16,12)
None
for b,x,y,w in ((T(106,69,3,2),25,16,3),(T(109,69,1,2),19,18,1),(T(109,69,1,2),30,27,1),(T(81,67,2,2),27,8,2) if 0 else (T(109,67,1,2),19,11,1)): c(b,x,y,w) if b.width<48 or w==3 else None
for k,x,y,w in ((T(81,69,2,2),24,8,2),(T(88,69,1,2),21,9,1),(T(81,69,2,2),20,24,2),(T(87,69),20,25,1),(T(108,83),20,20,1),(T(108,83),21,20,1),(T(108,83),19,22,1),(T(108,83),26,24,1),(T(108,83),27,24,1),(T(108,83),24,26,1),(T(108,83),23,26,1),(T(108,83),26,33,1),(T(108,83),20,10,1)): c(k,x,y,w,agua=True)
# the wood
for y in range(0,H+2):
    for x in range(0,W+1):
        if (x+y)%2: continue
        cs=[(min(max(a,0),W-1),min(y,H-1)) for a in(x-1,x)]
        if not all(FO[b,a] and sirve(a,b) for a,b in cs): continue
        k=(x//2+y//2)%2; j=((x//2)+2*((y//2)%2))%4
        arbol(('h','hs')[k] if x%2==0 else ('h2','gs','g','h2s')[j],x,y)
for t,x,y in (('Xs',9,17),('X',35,20),('hs',21,1),('g',26,3),('gs',29,3),('h2',13,2),('hs',8,20),('Xs',34,31),('h',21,29) if 0 else ('h',8,13),('hs',20,33),('g',34,17),('h2s',7,24),('hs',17,33),('h',32,11),('gs',24,33)):
    if all(sirve(a,y) for a in(x-1,x)) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('zz',10,8),('zz',16,5),('zz',10,17),('d',17,14) if 0 else ('zz',31,12),('zz',20,6) if 0 else ('zz',9,16),('zz',28,25),('zz',10,25),('zz',19,31),('zz',24,31),('d',33,30),('zz',26,8),('zz',30,7)):
    if sirve(x,y) and (x,y) not in AR: c(S[t],x,y)
FL=[T(103,83),T(104,83),T(103,84),T(104,84),T(105,84),T(106,83),T(106,84),T(105,83)]; r=np.random.default_rng(11); puesto=set()
def suelto(x,y,b):
    if sirve(x,y) and (x,y) not in AR and (x,y) not in puesto: m.p(b,x,y); puesto.add((x,y))
base_=nd.binary_dilation(~libre|P2|PC,np.ones((3,3)))
for _ in range(260):
    x,y=int(r.integers(1,W-1)),int(r.integers(1,H-1))
    if any(abs(x-a)+abs(y-b)<4 for a,b in puesto): continue
    fam=FL[int(r.choice([0,2,4,3]))]; s_=1 if r.random()<.5 else -1
    for i in range(int(r.integers(2,5))): suelto(x+i*s_,y+(i>1),fam)
    suelto(x+s_,y+1,FL[int(r.choice([5,6,7]))])
for n_,L_,lej in ((26,FL[5:],1),(16,[T(81,71),T(82,71),T(84,71)],2),(9,[T(107,83),T(107,84)],2)):
    n=0
    for _ in range(900):
        x,y=int(r.integers(1,W-1)),int(r.integers(1,H-1))
        if not sirve(x,y) or not base_[y,x] or (x,y) in AR or any(abs(x-a)+abs(y-b)<lej for a,b in puesto): continue
        suelto(x,y,L_[int(r.integers(len(L_)))]); n+=1
        if n==n_: break
m.pinta()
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
    v=llega((17,0)); print({k:q in v for k,q in dict(azul=(12,10),roja=(26,12),lab=(13,20),puente=(21,14),este=(31,24),tablas=(26,28),sur=(16,28),gatillo=(17,6)).items()}, 'filas 5-6 pisables:',[x for x in range(10,24) if (x,5) in v],[x for x in range(10,24) if (x,6) in v],'fila 12:',[x for x in range(9,24) if (x,12) in v])
    im=m.im.convert('RGB'); im.resize((W*48,H*48),0).save('/tmp/m/r1.png')
    from map_rules_check import revisar; revisar(globals(),pueblo=True)
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); R='/home/claude/pokeemeraldTest/previews/mapa/'; G_=im.resize((W*48,H*48),0)
    o=Image.new('RGB',(G_.width+24,G_.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Villa Raíz, rehecha con lo aprendido (boceto 1)',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64)); cw=G_.width//2
    for k,(t,x,y) in enumerate((('Al llegar del norte',18,6),('El puente entre las dos casas',22,14),('El laboratorio y sus muestras de hierba',13,22),('El árbol viejo del estanque',25,22))):
        X=12+k%2*cw+(cw-720)//2; Y=G_.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    o.save(R+'villa_raiz_v3_boceto_1.png')
