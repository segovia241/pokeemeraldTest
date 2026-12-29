"""The first town in winter, sketch 10 (Noom, 28 Dec 2026: "re estudialos y haz una villa"): made the way the maps he praised were made
(the frozen lake's own script, frozen_lake_sketch_2.py: Magiscarf's sheet in its winter, one author from end to end), not on top of the
summer standard. What those maps taught, kept here: rock and water first; one landmark, up a stair, the only ordered thing (the ring of
old stones on the terrace); the wood closes whatever is not used, snowier the higher; earth is trodden patches, not a ribbon; lanterns
where the way turns; every house tells who lives there. The plan is our own: six houses of his (timbered and domed) whose doors share no
row and no column, a small frozen pond, one way out to the north."""
import os; os.environ['ESTACION']='invierno'
from magiscarf_painter import *
import sys; from PIL import ImageDraw,ImageFont
from scipy import ndimage as nd
from buildings import E as ED
W,H=40,32; F=lambda d:filas(d,W,H)
# what stands where: kind of house, its door (the lowest row of the picture), the door's column inside the picture in pixels
CASAS=[('m_mad5',(4,17),40),('m_roj5',(17,13),40),('m_domo_v2',(23,8),72),('m_mad5',(34,10),40),('m_mad7',(10,26),56),('m_domo_a2',(35,27),72)]
FRENTE=[(x,y+1) for _,(x,y),_ in CASAS]
LAGO=F([((16,17),[(28,31)]),((18,19),[(25,31)]),((20,21),[(24,30)]),((22,23),[(26,29)])]); RIO=np.zeros((H,W),bool); ISLA=RIO.copy()
WA=LAGO; L1=~WA
AB_=F([((19,20),[(27,29)])])                                  # the little open water left in the middle of the ice
ICE1=LAGO&~AB_; ICE2=ICE1&(nd.distance_transform_edt(~(AB_&LAGO))>1.5)
cerca=nd.binary_dilation(AB_&WA,np.ones((3,3)))
ICE2|=ICE1&nd.binary_dilation(L1&~cerca,np.ones((3,3)))
M1=F([((0,1),[(0,19)]),((2,3),[(0,17)]),((4,5),[(0,15)]),((6,9),[(0,12)])])      # the terrace of the stones: one wall from the west edge to the north one
SENDAS=[[(28,0),(28,4),(27,8),(25,11)],[FRENTE[2],(24,11),(25,11)],[FRENTE[3],(31,13),(28,11),(25,11)],[(25,11),(21,13),(18,15)],[FRENTE[1],(17,15),(18,15)],
        [(9,11),(9,14),(10,17)],[FRENTE[0],(7,19),(10,17),(14,16),(18,15)],[(18,15),(17,18),(18,21)],[(18,21),(15,23),(12,26),FRENTE[4]],[(18,21),(21,24),(24,27),(29,28),FRENTE[5]],[(9,5),(7,4)]]
def camino():
    """trodden ground from door to door (GUIA_MAPEO.md): two cells wide, three now and then, a cell aside now and then; a pad before each door"""
    r=np.random.default_rng(7); c=np.zeros((H,W),bool)
    for senda in SENDAS:
        for (x0,y0),(x1,y1) in zip(senda,senda[1:]):
            n=max(1,abs(x1-x0),abs(y1-y0)); ancho=2; lado=0
            for i in range(n+1):
                if i%3==0: ancho=3; lado=int(r.integers(-1,1)) if 1<i<n-1 and r.random()<.6 else 0
                x=x0+round((x1-x0)*i/n); y=y0+round((y1-y0)*i/n); c[max(0,y+lado):y+lado+ancho,max(0,x+lado):x+lado+ancho]=True
    for x,y in FRENTE: c[y:y+3,x-1:x+2]=True
    return nd.binary_opening(c,np.ones((2,2)))
SOLAR=np.zeros((H,W),bool); HUELLA=[]
for k,(x,y),xp in CASAS:
    w=ED[k].width//16; h=-(-ED[k].height//16); x0=x-xp//16; HUELLA.append((k,x0,y,w,h)); SOLAR[max(0,y-h):y+1,max(0,x0-1):x0+w+1]=True
ESC={(8,7):1}                                                  # the stair, in the wall: rock on both sides of it
borde=M1&~nd.binary_erosion(M1,np.ones((3,3)),border_value=1)
P=camino()&~nd.binary_dilation(WA,np.ones((3,3)),2)&~SOLAR&~nd.binary_dilation(borde,np.ones((3,3)),1); P[7:10,8:11]=False
PV=np.zeros((H,W),bool); TG=PV.copy(); SALTO=[]
CLARO=F([((0,5),[(3,11)])])                                    # the clearing of the stones, on the terrace
usado=nd.binary_dilation(P,np.ones((3,3)),1)|nd.binary_dilation(WA,np.ones((3,3)),1)|SOLAR|CLARO|F([((10,12),[(7,11)])])
cara=M1&~np.roll(M1,-1,0); zona=np.zeros((H,W),bool)           # nothing grows over the wall's face (GUIA_MAPEO.md, 'lo que marco Noom')
for y,x in zip(*np.nonzero(cara)): zona[max(0,y-3):y+6,max(0,x-1):x+2]=True
FO=~usado&~zona; FO[:,:2]|=~zona[:,:2]; FO[:,W-2:]=True; FO[H-3:]=True
NIV=[(L1,'agua'),(M1,0)]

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
m.empedrado(PV2); m.bloque(HI,16,56); REP=set()
REP=set()
ESC[(8,7)]=1                                                   # the stair, in the wall: rock on both sides of it
for x,y in ESC: m.p(T(60,79,3,3),x,y)
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}; HIELO={(x,y) for y in range(H) for x in range(W) if ICE1[y,x] and WA[y,x]}
PU=set(); RAIL=set(); agua_ok=False
def c(b,x,y,w=1,h=1):
    if not all(0<=x+a<W and (libre[y,x+a] or TI[y,x+a]=='esq') and not P2[y,x+a] and (x+a,y) not in REP and (x+a,y) not in OCU and (x+a,y) not in esc for a in range(w)) and b.width<48 and not agua_ok: print('mal puesto',x,y,b.size); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})
def muro(x,y,t):
    for i,(cx,cy) in enumerate(t): c(T(cx,cy),x+i,y)
SIN=[]
libre_=lambda x,y:0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and (x,y) not in OCU and (x,y) not in esc and not zona[y,x]
def cerca_de(b,x,y,w=1,h=1,r=3):
    """a piece goes to the free spot nearest to the wished one, whole and off the path, or it is said (GUIA_MAPEO.md: not placed blind)"""
    for d in range(r+1):
        for dy in range(-d,d+1):
            for dx in range(-d,d+1):
                if max(abs(dx),abs(dy))==d and all(libre_(x+dx+a,y+dy-e) for a in range(w) for e in range(h)): c(b,x+dx,y+dy,w,h); return True
    SIN.append((x,y)); return False
for k,x0,y,w,h in HUELLA: m.cosa(ED[k].convert('RGBA'),x0,y+1-ED[k].height/16,pie=y+1); OCU.update({(x0+a,y-d) for a in range(w) for d in range(h)})
FAR=T(114,77,1,2); BANCO=T(112,67,2,2); CARTEL=T(103,75,1,2); LENA=T(106,95,2,2)
for x,y in ((30,5),(26,9),(22,12),(16,16),(12,18),(19,22),(14,25),(23,26),(30,29),(32,12),(8,13)): cerca_de(FAR,x,y,1,1,2)      # lanterns where the way turns
for x,y in ((30,3),(1,18),(19,14),(25,9),(36,11),(13,27),(33,28)): cerca_de(CARTEL,x,y,1,1,2)                              # the way out's sign, and one by each door
for x,y in ((22,22),(21,15)): cerca_de(BANCO,x,y,2,1)                                                                    # a bench that looks at the pond, one where the street opens
for x,y in ((1,15),(20,12),(37,9),(6,24)): cerca_de(LENA,x,y,2,1)                                                         # firewood by four of the houses
agua_ok=False; Rk=lambda k:{'g':T(90,77,2,2),'g2':T(92,77,2,2),'a':T(81,79,2,2),'a2':T(85,79,2,2),'l':T(88,77,1,2),'la':T(88,79,1,2),'ma':T(87,79),'h':T(81,77,2,2),'h2':T(83,77,2,2),'h3':T(85,77,2,2),'i':T(88,77,1,2),'i2':T(89,77,1,2),'m':T(87,77),'c':T(81,81),'c2':T(84,81)}[k]
for k,x,y,w in (('i',3,2,1),('i2',10,2,1),('i',2,4,1),('i2',11,4,1),('h',6,3,2)): cerca_de(Rk(k),x,y,w,1,1)      # the ring of old stones: four standing ones in pairs, a flat one in the middle
for k,x,y,w in (('c',12,10,1),('m',22,17,1),('c2',26,14,1),('h2',33,16,2),('m',16,19,1),('i',36,21,1),('c',3,21,1),('h3',20,27,2)): cerca_de(Rk(k),x,y,w,1,2)      # rocks at the joints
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
for t,x,y in (('Q',22,16),('X',15,20),('o',31,15),('Q',36,23),('r',13,22),('V',4,22),('o',26,6),('O',21,4)):      # lone trees and pairs inside the town
    if all(sirve(a,y) for a in(x-1,x)) and not any(q in AR for q in((x-1,y),(x,y))) and not zona[y,x]: arbol(t,x,y)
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
    v=llega((28,1)); cam=P2; r=[]
    if os.environ.get('VER'):
        for y in range(H): print('%2d '%y+''.join('D' if any((x,y)==d for _,d,_ in CASAS) else '+' if (x,y) in v else 'c' if pas((x,y)) else '#' for x in range(W)))
    print({'casa%d'%i:f in v for i,f in enumerate(FRENTE)}|dict(piedras=(7,5) in v),'| sin sitio',SIN)
    def recta(M):
        b=0
        for A in (M,M.T):
            for y in range(1,A.shape[0]):
                e=A[y]!=A[y-1]; n=0
                for x in range(A.shape[1]): n=n+1 if e[x] else 0; b=max(b,n)
        return b
    cv={p:100*cam[max(0,p[1]-5):p[1]+5,max(0,p[0]-7):p[0]+8].sum()//150 for p in v}; peor=max(cv,key=cv.get)
    ys=sorted(y for _,(x,y),_ in CASAS); xs=sorted(x for _,(x,y),_ in CASAS); lab,n=nd.label(cam)
    r=[('camino en la vista que mas tiene, %',cv[peor],45),('puertas en la misma fila',sum(a==b for a,b in zip(ys,ys[1:])),0),('puertas en la misma columna',sum(a==b for a,b in zip(xs,xs[1:])),0),
       ('trozos de camino (el de la terraza va aparte)',n,2),('puertas sin camino delante',sum(1 for x,y in FRENTE if not cam[y,x]),0),('borde recto mas largo del camino',recta(cam),7),
       ('orilla recta mas larga',recta(WA),8),('pared recta mas larga',recta(M1),14),('piezas sin sitio',len(SIN),0),('arboles sobre la cara de la pared',sum(1 for x,y,_ in ARB if zona[min(H-1,y),min(W-1,x)]),0)]
    for t,nn,tope in r: print('bien' if nn<=tope else 'MAL ',t+':',nn,'(hasta',str(tope)+')')
    im=m.im.convert('RGB'); im.save('/tmp/m/pueblo10.png'); f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); k=2
    o=Image.new('RGB',(12+W*16*k+12,60+H*16*k+2*(274+40)+16),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Primer pueblo en invierno, boceto 10',font=f(34),fill='#ffd24a'); o.paste(im.resize((W*16*k,H*16*k),0),(12,60))
    vis=[('Al entrar por el norte',(28,5)),('Puerta del jugador',FRENTE[0]),('Donde se abre la calle',(19,15)),('La escalera y las piedras',(9,9)),('El banco del estanque',(22,22)),('La casa del sureste',FRENTE[5])]
    for i,(t,(x,y)) in enumerate(vis):
        X=12+i%3*(412+10); Y=60+H*16*k+12+i//3*314; c_=Image.new('RGB',(240,160),(0,0,0)); c_.paste(im.crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); dd=ImageDraw.Draw(c_); dd.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill='white',outline='black')
        d.text((X,Y),t,font=f(20),fill='#7fe3b0'); o.paste(c_.resize((412,274),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_boceto_10.png')
    try:
        PC=(TI!='suelo')&(TI!='agua'); puesto=getattr(m,'puesto',[]); globals().update(PC=PC,puesto=puesto)
        from map_rules_check import revisar; revisar(globals(),pueblo=True)
    except Exception as e: print('revisar:',repr(e)[:200])
