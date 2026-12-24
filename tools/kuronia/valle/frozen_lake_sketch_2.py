import os; os.environ['ESTACION']='invierno'
from magiscarf_painter import *
import sys; from PIL import ImageDraw,ImageFont
from scipy import ndimage as nd
W,H=56,54; F=lambda d:filas(d,W,H)
LAGO=F([((14,15),[(17,27)]),((16,18),[(13,30)]),((19,21),[(11,32)]),((22,27),[(10,33)]),((28,30),[(11,34)]),((31,33),[(13,33)]),((34,35),[(15,31)]),((36,37),[(18,28)])])
RIO=F([((0,2),[(20,25)]),((3,6),[(19,25)]),((7,13),[(19,24)])])
ISLA=F([((20,21),[(20,25)]),((22,28),[(19,26)]),((29,31),[(20,25)])])|F([((30,33),[(28,30)])])
WA=(LAGO|RIO)&~ISLA; L1=~WA
AB_=RIO|F([((12,15),[(17,24)]),((15,16),[(17,25)]),((17,17),[(18,25)]),((18,18),[(20,23)]),((24,27),[(30,31)]),((25,26),[(29,32)]),((30,32),[(15,16)]),((31,32),[(14,17)])])
ICE1=LAGO&~AB_; ICE2=ICE1&(nd.distance_transform_edt(~(AB_&LAGO))>2.5)
cerca=nd.binary_dilation(AB_&WA,np.ones((3,3)))
ICE2|=ICE1&nd.binary_dilation(L1&~cerca,np.ones((3,3)))        # the bank only has striped ice: keep it all along the shore
M1=F([((0,8),[(35,55)]),((9,10),[(36,55)]),((11,12),[(37,55)]),((13,20),[(38,55)]),((21,22),[(39,55)]),((23,24),[(40,55)]),((25,26),[(41,55)]),((27,28),[(42,55)]),((29,31),[(43,55)])])
M2=F([((0,9),[(39,55)]),((10,11),[(40,55)]),((12,13),[(41,55)]),((14,15),[(42,55)]),((16,17),[(43,55)]),((18,19),[(45,55)]),((20,23),[(47,55)])])
M3=F([((0,5),[(42,55)]),((6,7),[(43,55)]),((8,9),[(44,55)]),((10,11),[(46,55)]),((12,13),[(48,55)]),((14,16),[(51,55)])])
M4=F([((0,2),[(46,55)]),((3,5),[(48,55)])]); M5=F([((0,1),[(47,49)])])
Q1=F([((0,1),[(0,9)]),((2,3),[(0,8)]),((4,5),[(0,7)]),((6,7),[(0,5)]),((8,10),[(0,4)])]); Q2=F([((0,1),[(0,6)]),((2,3),[(0,5)]),((4,5),[(0,3)])])
S1=F([((39,41),[(0,9)]),((42,44),[(0,7)]),((45,47),[(0,4)])])
T1=F([((38,40),[(46,55)]),((41,44),[(43,55)]),((45,47),[(45,55)])]); T2=F([((39,42),[(53,55)]),((43,44),[(54,55)])])
P=F([((49,53),[(30,33)]),((46,47),[(28,32)]),((42,44),[(27,31)]),((41,42),[(26,28)]),((39,40),[(21,25)]),((40,42),[(15,18)]),((38,40),[(13,16)]),
 ((34,36),[(8,11)]),((36,37),[(7,10)]),((29,31),[(0,3)]),((29,30),[(5,8)]),((30,32),[(6,9)]),((20,21),[(5,8)]),((21,23),[(6,8)]),((13,14),[(9,13)]),((15,17),[(7,11)]),((0,2),[(11,14)]),
 ((32,34),[(36,39)]),((34,36),[(37,40)]),((26,28),[(35,38)]),((22,24),[(35,36)]),((40,42),[(36,39)]),((42,43),[(35,38)]),((11,13),[(29,33)]),((12,14),[(31,34)]),((26,28),[(46,49)]),((25,26),[(48,53)]),((18,19),[(50,53)]),((17,18),[(48,51)]),((8,10),[(48,51)]),((9,10),[(50,53)]),((33,35),[(50,53)])])
PV=F([((26,28),[(21,24)]),((48,50),[(47,51)]),((41,43),[(47,52)])])
TG=F([((49,51),[(23,29)]),((48,48),[(25,28)]),((25,26),[(2,8)]),((27,27),[(2,9)]),((28,28),[(5,9)]),((5,8),[(9,14)]),((9,9),[(10,14)]),((17,20),[(35,37)]),((25,26),[(37,40)]),((32,33),[(44,49)]),((34,36),[(42,48)]),((37,38),[(41,45)]),((24,24),[(50,54)]),((36,38),[(6,6)]),((20,22),[(41,43)]),((17,19),[(40,42)]),((20,21),[(48,53)]),((13,14),[(49,50)]),((38,39),[(17,20)]),((8,10),[(29,30)]),((45,46),[(9,12)])])
SALTO=[(50,30,33),(25,35,36),(37,35,40)]
FO=F([((-1,3),[(0,8)]),((4,6),[(0,5)]),((7,9),[(0,3)]),((11,24),[(0,5)]),((14,20),[(0,5)]),((25,28),[(0,3)]),((33,38),[(0,5)]),((33,36),[(0,7)]),((39,42),[(0,8)]),((43,46),[(0,6)]),((48,53),[(0,22)]),((46,53),[(8,20)]),((43,47),[(9,14)]),((43,53),[(15,22)]),((41,42),[(19,22)]),
 ((-1,9),[(15,18)]),((10,12),[(14,17)]),((0,6),[(26,33)]),((-1,1),[(26,34)]),((7,8),[(27,34)]),((9,9),[(31,34)]),((50,53),[(34,55)]),((43,47),[(34,40)]),((44,47),[(37,42)]),((37,41),[(30,34)]),((35,36),[(32,34)]),((41,42),[(39,42)]),
 ((-1,6),[(36,38)]),((7,9),[(37,38)]),((-1,3),[(40,41)]),((4,8),[(41,41)]),((10,12),[(38,39)]),((14,18),[(40,41)]),((18,20),[(41,43)]),((8,12),[(53,55)]),((17,21),[(54,55)]),((25,28),[(54,55)]),((21,24),[(43,45)]),((25,27),[(43,44)]),((38,43),[(53,55)]),((29,32),[(39,41)]),((32,37),[(54,55)]),((-1,3),[(43,44)]),((13,17),[(45,47)]),((21,23),[(41,42)]),((5,8),[(45,46)]),((36,38),[(50,52)]),((8,11),[(26,28)])])
CLARO=F([((47,50),[(33,53)])]); FO&=~CLARO
NIV=[(L1,'agua'),(M1|Q1|S1|T1,0),(M2|Q2|T2,0),(M3,0),(M4,0)]
m=Mapa(W,H)
for y in range(H):
    for x in range(W): m.p(T(89,51),x,y)
fuera=~LAGO&~RIO
m.anillo(ICE1|fuera,lambda x,y:T(84,57) if 0 else T(83,57),80,56,83,56,False)
m.anillo(ICE2|fuera,lambda x,y:T(83,63),80,62,83,62,False)
for y in range(H):
    for x in range(W):
        if fuera[y,x] and cerca[y,x]: m.p(T(89,51),x,y)
tip={}; OCU=set(); ESC={}
for M,ag in NIV: tip.update(m.nivel(M,bool(ag),53,76,(lambda x,y:84 if cerca[y,x] else 88) if ag else None))
TI=np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)]); libre=TI=='suelo'
def dos(M):
    o=np.zeros_like(M)
    for y in range(H-1):
        for x in range(W-1):
            if M[y:y+2,x:x+2].all(): o[y:y+2,x:x+2]=1
    return o
PV2=dos(PV&libre); HI=dos(TG&libre&~PV2); P2=nd.binary_erosion(P&libre&~PV2&~HI,np.ones((2,2)),origin=(-1,-1)); P2|=libre&~HI&~PV2&((np.roll(P2,1,1)&np.roll(P2,-1,1))|(np.roll(P2,1,0)&np.roll(P2,-1,0)))
# Frozen earth. Its outline is a blur of the cells cut at a level, so every tile depends only on its eight neighbours: rounded corners,
# a ragged edge that repeats every 16 px, and it still works as an autotile.
def tierra(M):
    f=nd.gaussian_filter(np.kron(M,np.ones((16,16))).astype(float),6.5,truncate=2.4); Y,X=np.mgrid[0:H*16,0:W*16]
    jit=np.random.default_rng(21).random((16,16)); jit=nd.gaussian_filter(jit,1.0,mode='wrap'); jit=(jit-jit.mean())/jit.std()
    z=f+.045*jit[Y%16,X%16]; ok=np.kron(libre,np.ones((16,16)))>0
    a=np.array(m.im); s1,s2=np.array(T(75,88)),np.array(T(75,89)); alt=((X//16*3+Y//16)%2)[...,None]; tex=np.where(alt,s2[Y%16,X%16],s1[Y%16,X%16])
    den=(z>.40)&ok; a[den]=tex[den]
    arr=den&~np.roll(den,1,0); a[arr]=(132,126,116,255); a[np.roll(arr,1,0)&den]=(156,150,138,255)       # the snow is higher: it shades the earth under its north lip
    luz=~den&ok&(np.roll(den,1,0)|np.roll(den,1,1)|np.roll(den,-1,1)); a[luz]=(214,222,230,255)
    m.im=Image.fromarray(a)
tierra(P2)
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(19,24,8)
m.empedrado(PV2); m.bloque(HI,16,56); REP=set()
for y,a,b in SALTO:
    for x in range(a,b+1): m.p(T(59 if x==a else 61 if x==b else 60,124),x,y); REP.add((x,y))
for x,y in ((46,29),(51,21),(52,14),(48,45)): m.p(T(60,79,3,3),x,y); ESC[x,y]=1
for x,y in ((13,13),(28,13),(21,29)): m.p(T(56,93,3,3),x,y); ESC[x,y]=1
m.p(T(53,69,3,3),50,3)                       # the cave at the top
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}; HIELO={(x,y) for y in range(H) for x in range(W) if ICE1[y,x] and WA[y,x]}
r=np.random.default_rng(3)
for _ in range(400):
    x,y=int(r.integers(1,W-1)),int(r.integers(1,H-1))
    if ICE2[y-1:y+2,x-1:x+2].all() and WA[y-1:y+2,x-1:x+2].all() and r.random()<.6 and x%3==0 and y%3==0: m.p(T(int(r.integers(89,93)),65),x,y)
PU=set(); RAIL=set(); agua_ok=False
def c(b,x,y,w=1,h=1):
    if not all(0<=x+a<W and (libre[y,x+a] or TI[y,x+a]=='esq') and not P2[y,x+a] and (x+a,y) not in REP and (x+a,y) not in OCU and (x+a,y) not in esc for a in range(w)) and b.width<48 and not agua_ok: print('mal puesto',x,y,b.size); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})
def muro(x,y,t):
    for i,(cx,cy) in enumerate(t): c(T(cx,cy),x+i,y)
c(T(73,194,5,10),20,25,5,3)                  # the white tower
c(T(93,205,5,4),47,42,5,3)                   # dry fountain
m.cosa(T(8,140,8,8),7,6.6,pie=12.4); m.cosa(T(8,156,7,2),7.95,6.45,pie=12.41) if 0 else None; OCU.update({(9,12),(12,12)})
for x,y in ((19,28),(26,27)): pass
BL=[T(74,178),T(75,178),T(76,178),T(74,179),T(76,179)]
for i,x in enumerate((46,47,48)): c(BL[0] if i==0 else BL[1],x,40) if 0 else None
FAR=T(114,77,1,2)
for x,y in ((21,27),(24,27),(8,13),(13,12),(35,14),(50,29),(45,28),(26,44),(33,45),(4,32),(35,31),(49,6),(53,6),(45,43),(52,43)): c(FAR,x,y)
agua_ok=True; Rk=lambda k:{'g':T(90,77,2,2),'g2':T(92,77,2,2),'a':T(81,79,2,2),'a2':T(85,79,2,2),'l':T(88,77,1,2),'la':T(88,79,1,2),'ma':T(87,79),'h':T(81,77,2,2),'h2':T(83,77,2,2),'h3':T(85,77,2,2),'i':T(88,77,1,2),'i2':T(89,77,1,2),'m':T(87,77),'c':T(81,81),'c2':T(84,81)}[k]
for k,x,y,w in (('a',21,5,2),('la',23,2,1),('la',18,14,1),('ma',19,14,1),('a2',24,16,2),('ma',15,30,1)): c(Rk(k),x,y,w)
agua_ok=False
for k,x,y,w in (('i',42,31,1),('c',43,33,1),('h2',12,35,2),('i2',4,24,1),('c2',5,24,1),('h',33,41,2),('m',9,33,1),('i',50,37,1),('c',51,37,1),('i2',39,30,1)): c(Rk(k),x,y,w)
c(T(111,78,2,2),29,38,2) if 0 else None; c(T(111,78,2,2),13,37,2); c(T(111,77),35,48)
for a_,b_ in (((118,103,47),(150,164,176)),((153,137,80),(178,191,201))): P_[(RGBA[...,:3]==a_).all(-1)&(np.arange(RGBA.shape[0])[:,None]<62*16),:3]=b_      # olive disc under some trees: shade on snow
S={'O':T(24,0,4,4),'V':T(24,4,4,4),'o':T(24,8,4,4),'q':T(28,8,4,4),'T':T(16,0,4,4),'t':T(16,8,4,4),'s':T(20,8,4,4),'Q':T(24,12,4,5),'X':T(80,12,4,5),'R':T(80,0,4,4),'r':T(80,8,4,4),'G':T(40,0,4,4),'g':T(40,8,4,4),'W':T(104,8,4,4),'N':T(32,0,4,4),'n':T(32,8,4,4),'b':T(24,37,1,3),'d':T(27,37,1,3),'D':T(19,37,1,3),'B':T(83,37,1,3),'A':T(108,38,3,6)}
niv=np.zeros((H,W),int)
for k_,(M,_) in enumerate(NIV): niv[M]=k_+1
ARB=[]; AR=set()
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU and (x,y) not in esc and (x,y-1) not in esc and (x,y) not in REP and (x,y-1) not in REP
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))
for y in range(0,H+2):
    for x in range(0,W+1):
        if (x+y)%2: continue
        cs=[(min(max(a,0),W-1),min(y,H-1)) for a in(x-1,x)]
        if not all(FO[b,a] and sirve(a,b) for a,b in cs): continue
        k=(x//2+y//2)%2
        a_=niv[min(y,H-1),min(x,W-1)]+(1.6 if y<14 else .8 if y<28 else 0 if y<44 else -.7)-1; j=((x//2)+2*((y//2)%2))%4
        if a_>=2.4: t='VW'[k] if x%2==0 else 'WoWq'[j]
        elif a_>=.7: t='OV'[k] if x%2==0 else 'oqVo'[j]
        elif a_>=-.2: t='OG'[k] if x%2==0 else 'oTqg'[j]
        else: t=('N' if (x*5+y*3)%14==0 else 'O' if (x+y*2)%12==4 else 'G') if x%2==0 else ('n' if (x*3+y)%10==0 else 'gogo'[j])
        arbol(t,x,y)
for t,x,y in (('X',30,31),('Q',12,20) ,('o',35,29),('Q',40,40),('r',22,42),('V',10,34),('Q',29,18),('R',55,34),('o',40,38),('r',16,37),('Q',5,18),('O',52,29),('o',46,25),('X',14,44)):
    if all(sirve(a,y) for a in(x-1,x)) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('b',27,38),('B',10,30),('d',34,30),('D',50,14),('b',12,16),('B',33,36),('d',51,31),('b',22,38),('b',8,24),('B',46,8),('b',35,45)):
    if sirve(x,y) and (x,y) not in AR: c(S[t],x,y)
m.pinta()
TR={q for x,y,_ in ARB for q in ((x-1,y),(x,y))}
pas=lambda q: q in esc or q in HIELO or ((libre[q[1],q[0]] or TI[q[1],q[0]]=='esq') and q not in OCU and q not in TR)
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
if __name__=='__main__':
    from measure_plan import plano,informe
    v=llega((28,53)); print({k:q in v for k,q in dict(oeste=(0,30),norte=(12,0),cueva=(51,6),torre=(22,27),hielo=(27,30),fuente=(51,43),terraza1=(48,27),terraza2=(51,18)).items()})
    for y,a,b in SALTO:
        k=[x for x in range(a,b+1) if pas((x,y)) and pas((x,y+1))]
        print('salto',y,(('baja',(k[0],y+1) in llega((k[0],y),False)),('sube sin hierba',(k[0],y) in llega((k[0],y+1),False)),('sube',(k[0],y) in llega((k[0],y+1)))) if k else 'tapado',escape((k[0],y+1),(k[0],y)))
    im=m.im.convert('RGB'); im.resize((W*32,H*32),0).save('/tmp/m/w2.png')

    lb,n=nd.label(P2); z=sorted([int((lb==k).sum()) for k in range(1,n+1)],reverse=True); N_=W*H
    tr=np.zeros((H*16,W*16),bool)
    for x,y,t in ARB:
        a=np.array(S[t])[...,3]>200; X,Y=(x-2)*16,(y+1)*16-a.shape[0]; y0,x0=max(Y,0),max(X,0); sub=a[y0-Y:H*16-Y,x0-X:W*16-X]; tr[y0:y0+sub.shape[0],x0:x0+sub.shape[1]]|=sub
    print('arboles %.1f%% agua+hielo %.1f%% hierba %.1f%% tierra %.1f%% manchas %s'%(tr.mean()*100,WA.sum()/N_*100,HI.sum()/N_*100,P2.sum()/N_*100,z))
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); G_=im.resize((im.width*2,im.height*2),0)
    V=[('La torre en el lago helado',23,24),('Paredes en paralelo',46,18),('La cueva de la cima',50,6),('El torii nevado',11,11)]; o=Image.new('RGB',(G_.width+24,G_.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Lago helado, boceto 2 (invierno)',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64)); cw=G_.width//2
    for k,(t,x,y) in enumerate(V):
        X=12+k%2*cw+(cw-720)//2; Y=G_.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/lago_helado_boceto_2.png')

    from map_rules_check import revisar; revisar(globals())
