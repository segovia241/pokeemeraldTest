from magiscarf_painter import *
import sys; from PIL import ImageDraw,ImageFont
from measure_plan import plano,informe
W,H=54,54; F=lambda d:filas(d,W,H)
WA=F({(0,2):[(25,33)],(3,4):[(24,33)],(5,6):[(23,34)],(7,9):[(22,34)],(10,11):[(22,33)],(12,15):[(22,33)],(16,18):[(21,33)],(19,30):[(19,31)],(31,32):[(17,30)],(33,34):[(16,28)],(35,36):[(14,27)],(37,38):[(13,25)],(39,43):[(10,23)],(44,46):[(9,21)],(47,53):[(12,15)]})
ISL=F({(8,10):[(27,29)],(11,17):[(26,28)],(38,45):[(15,17)],(31,34):[(22,25)],(3,6):[(29,31)]})
WA&=~ISL; L1=~WA
A=F({(0,7):[(0,18)],(8,10):[(0,16)],(11,12):[(0,14)],(13,15):[(3,12)]})
B=F({(0,3):[(3,15)],(4,5):[(4,14)],(6,7):[(6,12)]})
N1=F({(0,3):[(36,40)],(4,5):[(37,40)]})
C=F({(0,3):[(45,53)],(4,6):[(46,53)],(7,9):[(48,53)],(10,12):[(50,53)]})
E=F({(15,17):[(49,53)],(18,20):[(47,53)],(21,24):[(45,53)],(25,27):[(44,53)],(28,30):[(43,45),(51,53)],(31,32):[(51,53)]})
G=F({(33,34):[(48,53)],(35,38):[(45,53)],(39,41):[(43,53)]})
D=F({(16,19):[(51,53)],(20,23):[(50,53)]})|F({(34,36):[(50,53)],(37,39):[(51,53)]})
NIV=[(L1,True),(A|N1|C|E|G,False),(B|D,False)]
# sand comes in separate, stepped puddles: never a ribbon
P=F([((0,2),[(41,44)]),((9,10),[(39,43)]),((11,13),[(40,44)]),((13,18),[(35,37)]),((19,21),[(34,37)]),((22,24),[(37,41)]),((25,25),[(38,42)]),((28,30),[(34,38)]),((31,34),[(34,37)]),((35,36),[(33,37)]),
 ((39,41),[(32,36)]),((41,42),[(33,39)]),((43,45),[(37,43)]),((43,45),[(38,43)]),((44,45),[(31,35)]),((45,49),[(30,33)]),((51,53),[(29,32)]),
 ((17,20),[(8,11)]),((22,24),[(8,12)]),((25,26),[(9,14)]),((28,33),[(13,15)]),((27,28),[(13,16)]),((35,36),[(8,11)]),((36,38),[(0,3),(6,10)]),((46,49),[(6,9)]),((48,50),[(18,22)]),((49,51),[(20,24)]),((9,11),[(8,11)]),((18,20),[(48,50)]),((20,22),[(46,49)])])
PV=F([((48,50),[(10,17)]),(21,[(14,18),(32,33)]),((22,23),[(12,35)]),(24,[(13,36)]),(25,[(14,19),(32,35)]),((0,4),[(6,12)]),((42,43),[(46,50)]),(44,[(47,49)]),((27,28),[(33,34)])])
TG=F([((3,7),[(41,44)]),((8,8),[(42,47)]),((5,7),[(45,45)]),((14,17),[(38,42)]),((15,16),[(43,46)]),((18,18),[(37,41)]),((19,19),[(37,39)]),((28,31),[(46,50)]),((29,32),[(38,41)]),((31,32),[(42,44)]),((33,34),[(37,47)]),((32,32),[(46,49)]),((35,36),[(37,40)]),((43,44),[(27,30)]),((45,48),[(25,29)]),((49,49),[(26,29)]),
 ((17,19),[(1,5)]),((20,20),[(2,5)]),((17,19),[(14,17)]),((20,20),[(14,16)]),((28,29),[(7,12)]),((30,31),[(8,12)]),((32,32),[(8,11)]),((39,42),[(5,8)]),((43,44),[(5,7)]),((23,24),[(49,51)]),((9,12),[(12,13)]),((40,41),[(41,42)])])
SALTO=[(15,35,37),(33,31,36),(47,30,34),(30,13,15)]     # row, first and last column: one-way ledges beside the grass
FO=F([((-1,8),[(19,22)]),((-1,7),[(15,18)]),((9,14),[(15,21)]),((15,17),[(18,20)]),((0,2),[(0,2)]),((3,10),[(0,3)]),((9,12),[(0,6)]),((21,34),[(0,7)]),((17,20),[(0,1)]),((26,27),[(0,8)]),((33,33),[(0,7)]),((39,53),[(0,5)]),((41,46),[(0,5)]),((51,53),[(0,8)]),
 ((-1,1),[(36,39)]),((-1,7),[(47,53)]),((3,10),[(49,53)]),((5,13),[(34,37)]),((6,8),[(37,39)]),((14,16),[(33,34)]),((9,13),[(46,49)]),((12,13),[(48,53)]),((15,27),[(52,53)]),((20,24),[(50,53)]),((19,21),[(42,43)]),((28,31),[(51,53)]),((33,40),[(52,53)]),((47,53),[(50,53)]),((47,53),[(41,53)]),((48,53),[(35,53)]),((50,53),[(33,38)]),((51,53),[(17,27)]),((38,41),[(26,30)]),((41,43),[(24,28)]),((26,28),[(38,41)]),((35,38),[(28,31)]),((33,35),[(29,31)]),((43,49),[(22,24)]),((37,38),[(39,42)])])
m=Mapa(W,H)
for y in range(H):
    for x in range(W): m.p(T(89,51),x,y)
tip={}; OCU=set(); ESC={}
for M,ag in NIV: tip.update(m.nivel(M,ag))
TI=np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)]); libre=TI=='suelo'; tapa=~libre
def dos(M):
    o=np.zeros_like(M)
    for y in range(H-1):
        for x in range(W-1):
            if M[y:y+2,x:x+2].all(): o[y:y+2,x:x+2]=1
    return o
PV2=dos(PV&libre); HI=dos(TG&libre&~PV2); P2=dos(P&libre&~PV2&~HI); m.camino(P2)
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(22,25,12); salto(29,33,12); salto(10,14,40); salto(18,23,40)
PIN=PV2.copy(); PIN[21:26,16:35]=1; PIN[47:51,10:18]=1; m.empedrado(PIN)
for y in range(21,26):
    for x in range(0): m.p(T(78,88+((x*3+y)%2)),x,y)
m.bloque(HI,40,50); REP=set()
for y,a,b in SALTO:
    for x in range(a,b+1): m.p(T(59 if x==a else 61 if x==b else 60,124),x,y); REP.add((x,y))
for x,y in ((8,13),(8,5),(47,25),(44,39)): m.p(T(60,75,3,3),x,y); ESC[x,y]=1
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}
# stone bridge over 13 columns, 19..31
for x in range(17,34): m.cosa(T(98,145),x,21,pie=21.8)
for x in (16,22,27,32): m.cosa(T(96,144,2,2),x,20,pie=22)
for x in range(19,32): m.cosa(T([102,103,99,100,101][(x-19)%5],151,1,5),x,25,pie=26)
for x in (17,18,32,33): m.cosa(T(98,147,1,1),x,25,pie=26)
for x in (16,32): m.cosa(T(96,147,2,2),x,25,pie=27)
PU={(x,y) for x in range(16,35) for y in range(22,25)}; RAIL={(x,y) for x in range(17,34) for y in (21,25,26)}
# small bridge, water 12..15
for y in (48,49,50):
    for x in range(0): m.p(T(78,88+((x*3+y)%2)),x,y)
m.cosa(T(98,168,7,2),10,46.4,pie=48); m.cosa(T(98,171,7,3),10,50,pie=51); PU|={(x,y) for x in range(10,18) for y in (48,49)}; RAIL|={(x,y) for x in range(11,17) for y in (47,50,51)}
agua_ok=False
def c(b,x,y,w=1,h=1):
    if not all(0<=x+a<W and (libre[y,x+a] or TI[y,x+a]=='esq') and not P2[y,x+a] and (x+a,y) not in REP and (x+a,y) not in OCU for a in range(w)) and b.width<48 and not agua_ok: print('mal puesto',x,y,b.size); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})
def muro(x,y,t):
    for i,(cx,cy) in enumerate(t): c(T(cx,cy),x+i,y)
c(T(73,172,5,4),7,4,5,3); muro(4,1,[(74,134),(75,134)]); muro(13,1,[(75,134),(76,134)]); c(T(74,135),4,2); c(T(76,135),14,2)
m.cosa(T(8,140,8,8),6,16,pie=21.6); OCU.update({(8,21),(11,21),(7,21),(12,21)})
# gate in the rock and the ruined yard over it
for i in range(4): m.p(T((74,75,75,76)[i],136),47+i,39)
m.p(T(74,137,1,2),47,40); m.p(T(76,137,1,2),50,40); m.p(T(89,137,3,2),47.5,40); GATE={(x,y) for x in range(47,51) for y in (39,40,41)}; OCU|=GATE
muro(46,36,[(74,134),(75,134)]); c(T(74,135),46,37)
FAR=T(114,79,1,2); R=lambda k:{'g':T(81,67,2,2),'g2':T(83,67,2,2),'g3':T(85,67,2,2),'a':T(81,69,2,2),'a2':T(85,69,2,2),'l':T(88,67,1,2),'l2':T(89,67,1,2),'la':T(88,69,1,2),'m':T(87,67,1,1),'ma':T(87,69,1,1),'c':T(81,71),'c2':T(84,71),'pila':T(88,71,2,3)}[k]
for x,y in ((7,9),(12,8),(12,23),(6,24),(45,9),(45,43),(51,43),(33,29),(26,51),(35,43)): c(FAR,x,y)
agua_ok=True
for k,x,y,w in (('a',24,7,2),('la',22,16,1),('ma',23,16,1),('a2',28,18,2),('la',27,33,1),('ma',26,35,1),('a',17,34,2),('a2',19,46,2),('la',11,45,1),('ma',12,45,1),('a',30,17,2)): c(R(k),x,y,w)
agua_ok=False
for k,x,y,w in (('l2',27,14,1),('l',45,14,1),('c',46,14,1),('g2',37,38,2),('l2',13,17,1),('m',16,42,1),('l2',42,30,1),('c',47,14,1),('m',7,20,1)): c(R(k),x,y,w)
SETA=[T(107,83),T(107,84),T(107,85)]
for k,x,y in ((1,7,34),(1,31,42),(1,45,13),(2,4,16)): c(SETA[k],x,y)
c(T(111,80,2,2),40,20,2); c(T(111,82,2,2),6,22,2); c(T(113,81),38,12); c(T(113,82),43,37) if 0 else None
# trees
S={'O':T(52,0,4,4),'o':T(52,8,4,4),'q':T(56,8,4,4),'Q':T(52,12,4,5),'R':T(72,0,4,4),'r':T(72,8,4,4),'s':T(76,8,4,4),'X':T(72,12,4,5),'M':T(68,8,4,4),'P':T(0,0,4,4),'p':T(0,8,4,4),'e':T(4,8,4,4),'Z':T(0,12,4,5),'b':T(52,37,1,3),'d':T(55,37,1,3),'B':T(72,37,1,3),'D':T(75,37,1,3)}
def base(M): return M
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU and (x,y) not in esc and (x,y) not in RAIL and (x,y) not in PU and (x,y-1) not in esc and (x,y) not in REP and (x,y-1) not in REP
AR=set(); ARB=[]
def cab(x,y): # trunk cells (x-1,x) at row y; rows y and y-1
    cs=[(x-1,y),(x,y)]; ok=True
    for a,b in cs:
        if 0<=a<W and 0<=b<H: ok&=sirve(a,b)
    return ok
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))
pino=lambda x,y:(x>=44 and y<=41)
for y in range(0,H+2):
    for x in range(0,W+1):
        if (x+y)%2: continue
        cs=[(a,b) for a in(x-1,x) for b in (y,) ]
        inn=[(min(max(a,0),W-1),min(b,H-1)) for a,b in cs]
        if not all(FO[b,a] for a,b in inn): continue
        if y<H and not cab(x,y): continue
        if y>=H and not all(sirve(a,H-1) for a,_ in inn): continue
        if x%2==0: t='OM'[(x//2+y//2)%2]
        else: t='rsrq'[((x//2)+2*((y//2)%2))%4]
        if pino(x,y): t={'O':'P','M':'r','r':'p','s':'e','q':'q'}[t]
        arbol(t,x,y)
for t,x,y in (('X',24,32),('r',47,16),('Q',32,32),('r',28,11),('Q',33,20),('r',16,40),('Z',52,35),('Q',42,37),('o',44,44),('r',17,28),('M',12,33),('P',50,13),('e',46,19),('Q',26,51),('r',24,46),('X',17,16),('q',14,15),('Q',41,28)):
    if cab(x,y) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('B',16,27),('D',33,35),('d',35,28),('B',7,27),('B',46,20),('d',17,30),('B',33,43),('D',42,38),('d',3,14),('B',45,35),('D',36,45),('d',14,10),('b',11,34),('D',35,17),('B',25,49)):
    if sirve(x,y) and (x,y) not in AR: c(S[t],x,y)
for _ in range(1200):
    x,y=int(m.r.integers(0,W)),int(m.r.integers(0,H))
    if sirve(x,y) and (x,y) not in AR and all((x+a,y+b) not in OCU for a in(-1,0,1) for b in(-1,0,1)):
        k=m.r.random(); m.p(T(113,83),x,y) if k<.4 else m.p(T(73,91),x,y); OCU.add((x,y)) if 0 else None; AD=globals().setdefault('AD',set()); AD.add((x,y))
        for a in range(-2,3):
            for b in range(-2,3): OCU2=globals().setdefault('OCU2',set()); OCU2.add((x+a,y+b))
    if len(globals().get('AD',()))>=26: break
suelo_=m.im.copy(); m.cosa(T(117,169,3,2),18.6,17,pie=18.4); m.pinta()
# rules -------------------------------------------------------------
TR={q for x,y,_ in ARB for q in ((x-1,y),(x,y))}
pas=lambda q: q in esc or q in PU or ((libre[q[1],q[0]] or TI[q[1],q[0]]=='esq') and q not in OCU and q not in TR and q not in RAIL)
def llega(a,hierba=True):
    v={a}; pl=[a]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if not(0<=q[0]<W and 0<=q[1]<H) or q in v or not pas(q) or (not hierba and HI[q[1],q[0]]): continue
            if q in REP and q[1]>y and False: continue
            if q in REP and y>q[1]: continue           # a ledge is never climbed
            v.add(q); pl.append(q)
    return v
if __name__=='__main__':
    SUR,NOR,OES=(31,53),(43,0),(0,37); v=llega(SUR); n=llega(NOR)
    print({k:q in v for k,q in dict(norte=NOR,oeste=OES,fuente=(9,5),torii=(10,21),puerta=(48,42),patio=(48,38),terraza=(48,21),sudoeste=(7,48)).items()})
    for y,a,b in SALTO:
        X=(a+b)//2; k=[x for x in range(a,b+1) if pas((x,y)) and pas((x,y+1))]
        if not k: print('salto tapado',y); continue
        print('salto fila',y,': bajar sin hierba',(k[0],y+1) in llega((k[0],y),False),'| subir sin hierba',(k[0],y) in llega((k[0],y+1),False),'| subir con hierba',(k[0],y) in llega((k[0],y+1)))
    im=m.im.convert('RGB'); im.resize((W*32,H*32),0).save('/tmp/m/v.png'); informe('boceto 4',plano(im,16))

    suelo_.convert('RGB').save('/tmp/m/suelo.png')
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); G_=im.resize((im.width*2,im.height*2),0)
    V=[('El santuario',9,5),('El salto y su hierba',36,16),('La isla del árbol rojo',24,31),('La puerta de roca',47,40)]; o=Image.new('RGB',(G_.width+24,G_.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Valle de otoño, boceto 4: con las reglas de la referencia',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64)); cw=G_.width//2
    for k,(t,x,y) in enumerate(V):
        X=12+k%2*cw+(cw-720)//2; Y=G_.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    import os; o.save(('/home/claude/pokeemeraldTest')+'/previews/mapa/valle_otono_boceto_4.png')
    r_=Image.open('/tmp/ref/full.png').resize((880,864),Image.LANCZOS); o=Image.new('RGB',(880+864+36,928),'#14161c'); d=ImageDraw.Draw(o); d.text((14,8),'La referencia',font=f(28),fill='#ffd24a'); d.text((906,8),'El nuestro, boceto 4',font=f(28),fill='#7fe3b0'); o.paste(r_,(12,52)); o.paste(im,(904,52)); o.save('/tmp/out/valle_vs_referencia.png')

    from map_rules_check import revisar; revisar(globals())
