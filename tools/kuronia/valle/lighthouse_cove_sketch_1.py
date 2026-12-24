import os; os.environ['ESTACION']='verano'
from magiscarf_painter import *
import sys; from PIL import ImageDraw,ImageFont
from scipy import ndimage as nd
def tinte(a,m):
    o=a.copy()
    for k,v in m.items(): o[(a[...,:3]==k).all(-1)&(a[...,3]>0),:3]=v
    return o
# limestone, turquoise and a warmer lawn, all from the sheet's own pieces
P_[:]=tinte(P_,{(153,148,134):(212,204,184),(125,119,106):(184,172,150),(96,90,77):(144,130,112),(80,74,61):(116,102,88),(106,100,87):(156,142,122),
 (59,159,198):(62,174,204),(86,175,209):(100,196,216),(35,134,177):(38,140,184),(64,109,129):(92,150,160),(74,117,134):(108,164,170),(95,139,150):(140,190,188),
 (131,200,126):(146,204,120),(149,216,145):(166,218,138),(124,186,119):(134,190,110)})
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

RIO=F([((0,16),[(18,21)])])
G1=F([((0,12),[(0,55)]),((13,16),[(0,17),(22,55)]),((17,18),[(0,16),(28,55)]),((19,20),[(0,11),(28,55)]),((21,23),[(0,10),(28,55)]),((24,25),[(0,9),(28,43),(47,55)]),((26,27),[(0,8),(28,42),(48,55)]),((28,30),[(0,7),(28,42),(49,55)]),((31,33),[(0,6),(28,42),(49,55)]),((34,35),[(0,5),(29,41),(50,55)]),((36,37),[(0,4),(31,39),(50,55)]),
 ((38,41),[(0,3),(49,55)]),((42,43),[(0,5),(47,55)]),((44,45),[(0,7),(46,55)]),((46,46),[(0,7),(51,55)]),((47,49),[(0,9),(51,55)]),((50,53),[(0,10),(50,55)])])&~RIO
IS=F([((38,39),[(22,25)]),((40,42),[(21,27)]),((43,44),[(22,26)]),((44,47),[(34,36)]),((33,35),[(18,20)])])
PLAYA=F([((17,18),[(22,27)]),((19,20),[(12,17),(22,27)]),((21,23),[(11,16),(23,27)]),((24,25),[(10,15),(23,27)]),((26,27),[(9,14),(24,27)]),((28,30),[(8,13)]),((31,33),[(7,12)]),((34,35),[(6,12)]),((36,37),[(5,13)]),((38,41),[(4,13)]),((42,43),[(6,16)]),((44,46),[(8,18)]),((47,49),[(10,17)]),((50,51),[(11,16)]),((52,53),[(11,15)]),
 ((24,25),[(44,46)]),((26,26),[(43,47)]),((27,28),[(45,47)]),((46,48),[(45,50)]),((49,51),[(43,50)]),((52,53),[(41,49)])])
PLAYA&=~F([((42,43),[(8,9)]),((43,44),[(9,11)])]); TIERRA=G1|IS; SAND=(PLAYA|(TIERRA&nd.binary_dilation(PLAYA,np.ones((3,3)),2)))&~RIO; WA=~(TIERRA|PLAYA)
N2=F([((0,2),[(0,35)]),((3,4),[(0,30)]),((5,6),[(0,26)]),((7,8),[(0,6)]),((9,10),[(0,4)])])&~RIO
N3=F([((0,1),[(0,8)]),((2,3),[(0,5)])])
E2=F([((0,3),[(43,55)]),((4,5),[(46,55)]),((6,8),[(49,55)]),((9,11),[(51,55)]),((12,13),[(53,55)])]); E3=F([((0,2),[(49,55)]),((3,4),[(52,55)])])
H2=F([((20,21),[(33,38)]),((22,30),[(31,39)]),((31,32),[(32,38)])])
S2=F([((36,38),[(54,55)]),((39,40),[(52,55)]),((41,42),[(53,55)])])
NIV=[(TIERRA,True),((N2|E2|H2|S2)&G1,0),((N3|E3)&G1,0)]
P=F([((11,14),[(12,15)]),((9,11),[(10,13)]),((10,12),[(24,27)]),((17,19),[(41,44)]),((18,20),[(45,48)]),((18,20),[(51,55)]),((0,3),[(37,39)]),((4,6),[(35,38)]),((23,26),[(50,52)]),((26,28),[(51,53)]),((38,41),[(50,51)]),((47,50),[(53,55)]),((34,35),[(33,36)]),((1,3),[(24,26)])])
TG=F([((9,14),[(6,9)]),((12,15),[(8,11)]),((1,3),[(12,16)]),((6,8),[(35,39)]),((19,24),[(29,31)]),((21,24),[(41,44)]),((23,28),[(50,53)]),((20,22),[(42,47)]),((21,22),[(47,50)]),((30,34),[(52,55)]),((42,45),[(49,53)]),((25,28),[(29,30)]),((14,16),[(50,54)])])
SALTO=[(33,50,51)]
FO=F([((-1,5),[(0,8)]),((-1,3),[(9,16)]),((6,10),[(0,5)]),((9,14),[(0,5)]),((-1,1),[(17,17)]),((13,19),[(0,8)]),((15,18),[(8,11)]),((17,20),[(6,9)]),((20,28),[(0,7)]),((27,34),[(0,5)]),((34,37),[(0,3)]),((38,53),[(0,2)]),((43,53),[(0,6)]),((46,53),[(0,8)]),
 ((-1,1),[(22,33)]),((1,3),[(27,32)]),((4,7),[(31,34)]),((29,31),[(52,55)]),((1,4),[(40,42)]),((-1,2),[(43,55)]),((3,5),[(47,55)]),((5,8),[(50,55)]),((8,11),[(52,55)]),((2,6),[(40,42)]),((5,7),[(42,46)]),((6,9),[(45,48)]),((11,13),[(50,52)]),((22,30),[(54,55)]),((14,16),[(51,52)]),((22,28),[(52,55)]),((36,41),[(53,55)]),((44,46),[(54,55)]),((51,53),[(52,55)]),((38,41),[(52,53)]),((8,10),[(29,31)]),((11,14),[(22,23)]),((40,42),[(22,24)]),((14,15),[(27,28)])])
m=Mapa(W,H); Y2_,X2_=np.mgrid[0:P_.shape[0],0:P_.shape[1]]
for y in range(H):
    for x in range(W): m.p(T(89,51),x,y)
# the sea floor: two drowned shelves that follow the coast, then the sand, then the cliffs
dl=nd.distance_transform_edt(WA&~RIO); lejos=nd.gaussian_filter(dl,1.1)
SUB=rizo(nd.binary_opening((lejos<2.4)&(Y_>13),np.ones((3,3))),4,.3)|TIERRA|PLAYA; SUB2=nd.binary_opening(rizo((lejos<4.9)&(Y_>13),6,.3)|SUB,np.ones((3,3)))
SUB=nd.binary_opening(SUB,np.ones((3,3))); m.nivel(SUB2,False,0,119,lambda x,y:92); m.nivel(SUB,False,0,119,lambda x,y:88)
for y in range(H):
    for x in range(W):
        if RIO[y,x]: m.p(T(89,51),x,y)
def arena(M):
    I=lambda x,y:m.dentro(M,x,y); fuera=lambda x,y:WA[min(max(y,0),H-1),min(max(x,0),W-1)]
    m.anillo(M|(TIERRA&~PLAYA),lambda x,y:T(73,57),72,56,75,56,False)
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
PV2=np.zeros((H,W),bool); HI=dos((rizo(rizo(TG,3),5,.3)|F([((32,34),[(52,55)])]))&libre&~ARENA); P2=dos(rizo(P,8)&libre&~HI&~ARENA)
m.anillo(P2,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True)
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(18,21,3); salto(18,21,13)
for y in (7,8,9,10):
    for x in range(17,23): m.p(T(78,88+((x*3+y)%2)),x,y)
m.cosa(T(98,168,7,2),16.5,5.4,pie=7); m.cosa(T(98,171,7,3),16.5,10,pie=11)
m.bloque(HI,32,50); REP=set()
for y,a,b in SALTO:
    for x in range(a,b+1): m.p(T(59 if x==a else 61 if x==b else 60,124),x,y); REP.add((x,y))
for x,y in ((13,16),(24,14),(47,43),(34,30),(10,4),(23,4)): m.p(T(60,71,3,3),x,y); ESC[x,y]=1
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}
for y in range(26,37): m.p(T(114,126 if y==26 else 128 if y==36 else 127,3,1),24,y)          # the jetty
PU={(x,y) for x in (24,25,26) for y in range(26,37)}|{(x,y) for x in range(16,24) for y in (7,8,9)}; RAIL={(x,y) for x in range(17,23) for y in (6,10)}
agua_ok=False; MAL=[]
def c(b,x,y,w=1,h=1,camino=False):
    if not all(0<=x+a<W and (libre[y,x+a] or TI[y,x+a]=='esq') and (camino or not P2[y,x+a]) and not HI[y,x+a] and (x+a,y) not in REP and (x+a,y) not in OCU and (x+a,y) not in esc and (x+a,y) not in PU|RAIL for a in range(w)) and not agua_ok: MAL.append((x,y,b.size)); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})


def muelle(b,x,y): m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.add((x,y))
c(T(73,194,5,10),33,28,5,3)                                            # the lighthouse
c(T(57,186,6,9),40,15,5,6)                                             # cottage under red tiles
# the sunflower plot: three rows, a gap where someone cut a few, and its fence
for x,y in ((30,12),(34,12),(30,15)): c(T(103,77,4,3),x,y,4,1)
c(T(107,77,4,3),34,15,4,1)
for x in range(29,38): c(T(97 if x==29 else 98 if x%4==1 else 95,93),x,17)
# the yard: rug airing on the line, water, firewood
c(T(112,97,5,3),46,13,5); c(T(110,91,2,2),39,15); c(T(110,93,2,2),46,16); c(T(106,94,2,3),38,11,2) if 0 else None; c(T(99,71,3,2),36,18+1,3)
# the jetty: cargo waiting for the boat
c(T(112,95,2,2),23,20,2) if 0 else None; c(T(110,91,2,2),25,23); c(T(112,95,2,2),26,22); c(T(112,90,3,2),25,20,3) if 0 else None; c(T(112,95,2,2),27,20) if 0 else None; c(T(110,95,2,2),24,19)
# the beach: two loungers and a table laid by the sea
c(T(111,71,1,3),9,33); c(T(111,71,1,3),11,33); c(T(116,70,2,3),10,30,2); c(T(115,66,3,4),46,51,3); c(T(111,69,1,2),45,51); c(T(111,69,1,2),49,51)
# the lookout: a bench and a broken white fence over the cliff
c(T(110,67,2,2),36,34,2)
for x in (32,33,38): c(T(87,93),x,35)
Rk=lambda k:{'v':T(82,75,2,2),'v2':T(84,75,2,2),'v3':T(88,74,2,3),'g':T(81,67,2,2),'g2':T(85,67,2,2),'l':T(88,67,1,2),'l2':T(89,67,1,2),'m':T(87,67),'c':T(81,71),'a':T(81,69,2,2),'a2':T(85,69,2,2),'la':T(88,69,1,2),'ma':T(87,69),'mv':T(81,74)}[k]
agua_ok=True
for k,x,y,w in (('a',30,40,2),('ma',32,41,1),('la',28,45,1),('a2',44,36,2),('la',46,35,1),('a',16,27,2),('ma',18,26,1),('a2',39,42,2),('la',29,38,1),('ma',22,49,1),('a',25,50,2),('la',38,40,1),('ma',45,33,1),('a2',16,39,2),('ma',31,48,1)): c(Rk(k),x,y,w)
agua_ok=False
for k,x,y,w in (('g',12,23,2),('m',14,24,1),('g2',6,39,2),('l2',13,45,1),('m',14,45,1),('l',46,47,1),('l2',45,25,1),('m',10,49,1),('v',24,8,2)): c(Rk(k),x,y,w)
niv=np.zeros((H,W),int)
for k_,(M,_) in enumerate(NIV): niv[M]=k_+1
S={'O':T(32,0,4,4),'o':T(32,8,4,4),'q':T(36,8,4,4),'D':T(36,0,4,4),'X':T(32,12,4,5),'Y':T(36,12,4,5),'Z':T(0,0,4,4),'z':T(0,8,4,4),'y':T(4,8,4,4),'b':T(32,37,1,3),'d':T(35,37,1,3),'zz':T(0,37,1,3),'V':T(105,38,3,6)}
for a_,b_ in (((118,103,47),(96,140,86)),((153,137,80),(118,162,98))): P_[(RGBA[...,:3]==a_).all(-1)&(Y2_<17*16)&(X2_<8*16),:3]=b_
S.update(Z=T(0,0,4,4),z=T(0,8,4,4),y=T(4,8,4,4))
# a second, warmer green and trees half of each, so the wood is not one flat colour
G1_={(120,0,0):(0,0,0)}
def calido(a):
    o=np.array(a).astype(float); m_=(o[...,3]>0)&(o[...,1]>o[...,0]+12)&(o[...,1]>o[...,2]); o[m_,0]=o[m_,0]*1.0+22; o[m_,1]*=.985; o[m_,2]*=.82; return Image.fromarray(o.clip(0,255).astype(np.uint8))
def frio(a):
    o=np.array(a).astype(float); m_=(o[...,3]>0)&(o[...,1]>o[...,0]+12)&(o[...,1]>o[...,2]); o[m_,0]*=.80; o[m_,1]*=.90; o[m_,2]=o[m_,2]*.98+8; return Image.fromarray(o.clip(0,255).astype(np.uint8))
for k_ in 'OoqDX': S[k_+'c']=calido(S[k_]); S[k_+'f']=frio(S[k_])
ARB=[]; AR=set()
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU and (x,y) not in esc and (x,y-1) not in esc and (x,y) not in REP and (x,y-1) not in REP and (x,y) not in PU|RAIL and not ARENA[y,x]
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))


for y in range(0,H+2):
    for x in range(0,W+1):
        if (x+y)%2: continue
        cs=[(min(max(a,0),W-1),min(y,H-1)) for a in(x-1,x)]
        if not all(FO[b,a] and sirve(a,b) for a,b in cs): continue
        j=((x//2)+2*((y//2)%2))%4; k=(x//2+y//2)%2; h_=niv[cs[0][1],cs[0][0]]
        t=('OD'[k] if x%2==0 else 'oqoO'[j]) if h_<3 else ('Zz'[k] if x%2==0 else 'yzyz'[j])
        if t in 'ODoq':
            g_=(x*3+y*5)%11; t=t+('c' if g_ in(0,3,7) else 'f' if g_ in(1,5,8,10) else '')
        arbol(t,x,y)
for t,x,y in (('Y',28,4),('o',40,33),('Y',52,17),('q',49,33),('O',24,42),('z',35,46),('Y',15,13),('o',50,42),('q',8,19)):
    if all(sirve(a,y) for a in(x-1,x)) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('V',25,3),('V',33,6),('V',47,20),('V',48,30),('b',11,20) ,('d',30,31),('b',41,18),('d',49,37),('V',5,35),('b',28,13),('d',40,31),('b',19,34)):
    w=3 if t=='V' else 1
    if all(sirve(x+a,y) and (x+a,y) not in AR for a in range(w)): c(S[t],x,y)
FL=[T(103,83),T(104,83),T(103,84),T(104,84),T(105,84),T(106,83),T(106,84),T(105,83)]; r=np.random.default_rng(14); puesto=set()
def flor(x,y,b):
    if sirve(x,y) and (x,y) not in AR and (x,y) not in puesto: m.p(b,x,y); puesto.add((x,y))
for _ in range(240):
    x,y=int(r.integers(1,W-1)),int(r.integers(2,H-1))
    if any(abs(x-a)+abs(y-b)<4 for a,b in puesto): continue
    fam=FL[int(r.choice([0,1,3,4]))]; s_=1 if r.random()<.5 else -1
    for i in range(int(r.integers(2,5))): flor(x+i*s_,y+i+(i>2),fam)
    flor(x+2*s_,y,FL[7 if r.random()<.5 else 5])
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
    v=llega((38,0)); print({k:q in v for k,q in dict(este=(55,19),casa=(42,17),faro=(35,29),muelle=(25,35),playa=(12,30),sur=(14,53),bahia=(45,49),sureste=(54,48),colina=(13,3),colina2=(24,3)).items()})
    for y,a,b in SALTO:
        k=[x for x in range(a,b+1) if pas((x,y)) and pas((x,y+1))]
        print('salto',y,('baja',(k[0],y+1) in llega((k[0],y),False)),('sube sin hierba',(k[0],y) in llega((k[0],y+1),False)),('sube',(k[0],y) in llega((k[0],y+1))) if k else 'tapado')
    im=m.im.convert('RGB'); im.resize((W*32,H*32),0).save('/tmp/m/c.png')
    from map_rules_check import revisar; revisar(globals(),costa=True)
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); G_=im.resize((im.width*2,im.height*2),0)
    V=[('El faro y su mirador',35,27),('El huerto de girasoles',36,13),('El muelle espera al barco',24,24),('Dos tumbonas frente al mar',10,32)]; o=Image.new('RGB',(G_.width+24,G_.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'La caleta del faro, boceto 1 (verano)',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64)); cw=G_.width//2
    for k,(t,x,y) in enumerate(V):
        X=12+k%2*cw+(cw-720)//2; Y=G_.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/caleta_faro_boceto_1.png')
