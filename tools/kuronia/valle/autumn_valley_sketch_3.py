from magiscarf_painter import *
import sys; from PIL import ImageDraw
W,H=56,52; F=lambda d:filas(d,W,H)
WA=F({(0,2):[(30,43)],(3,5):[(29,44)],(6,9):[(28,45)],(10,11):[(29,45)],(12,15):[(29,34),(39,44)],(16,19):[(27,44)],(20,31):[(23,40)],(32,34):[(21,38)],(35,37):[(18,36)],(38,40):[(15,33)],(41,44):[(13,18),(22,27)],(45,47):[(12,25)],(48,51):[(10,21)]})
ISL=F({(10,18):[(35,38)],(3,6):[(34,36)],(39,46):[(19,21)],(34,37):[(27,30)]})
WA&=~ISL; L1=~WA
A=F({(0,9):[(0,20)],(10,12):[(0,18)],(13,15):[(0,14)]})
B=F({(0,5):[(3,18)],(6,8):[(5,15)]})
C=F({(0,8):[(48,55)],(9,13):[(47,55)],(14,17):[(46,55)],(18,20):[(47,55)]})
D=F({(0,6):[(52,55)],(7,12):[(53,55)]})
E=F({(30,33):[(46,55)],(34,37):[(45,55)],(38,41):[(44,55)]})
G=F({(30,33):[(50,55)],(34,36):[(53,55)]})
NIV=[(L1,True),(A|C|E,False),(B|D|G,False)]
P=F({(24,25):[(8,20),(43,49)],(16,23):[(9,11)],(9,13):[(9,11)],(10,12):[(8,12)],(26,31):[(12,14)],(32,36):[(10,13)],(37,39):[(0,11)],(20,25):[(48,50)],(0,17):[(49,50)],(26,31):[(12,14)],(26,33):[(43,45)],(32,38):[(40,44)],(37,42):[(38,41)],(42,44):[(35,48)],(42,51):[(33,36)]})
PV=F({(42,44):[(49,51)],(9,9):[(48,49)],(34,37):[(47,51)],22:[(18,21),(42,44)],(23,26):[(16,47)],27:[(17,20)],(1,5):[(6,14)],(6,7):[(9,11)]})
TG=F({(17,20):[(1,5)],(21,22):[(3,6)],(10,12):[(13,15)],(28,31):[(16,19)],(30,33):[(15,17)],(20,22):[(45,46)],(2,7):[(48,48)],(9,12):[(51,52)],(14,16):[(46,47)],(15,17):[(51,54)],(45,49):[(7,8)],(43,47):[(28,31)],(45,49):[(29,32)],(44,46):[(47,52)],(46,49):[(38,43)],(47,48):[(44,46)],(38,38):[(46,47)]})
FO=F({(-1,8):[(21,29)],(9,15):[(21,28)],(13,18):[(16,26)],(0,2):[(0,2),(16,20)],(3,9):[(0,2)],(9,14):[(0,6)],(17,17):[(0,1)],(23,32):[(0,7)],(33,35):[(0,6)],(43,51):[(0,6)],(42,51):[(6,10)],(26,31):[(5,9)],(28,40):[(16,18)],(33,38):[(14,16)],(0,20):[(45,47)],(12,20):[(53,55)],(21,28):[(51,55)],(37,41):[(54,55)],(42,51):[(53,55)],(48,51):[(46,55)],(50,51):[(37,55)],(48,51):[(24,31),(46,55)],(0,10):[(53,55)],(0,5):[(15,18)],(12,18):[(23,26)]})
def ver(nom,z=1): m.im.convert('RGB').resize((W*16*z,H*16*z),0).save(nom)
m=Mapa(W,H)
# water
for y in range(H):
    for x in range(W): m.p(T(89,51),x,y)
tip={}
OCU=set(); ESC={}
def puesto(M): 
    return M
for M,ag in NIV:
    t=m.nivel(M,ag); tip.update(t)
suelo=np.zeros((H,W),bool)
for (x,y),t in tip.items(): suelo[y,x]=t=='suelo'
niv=np.zeros((H,W),int)
for M,_ in NIV: niv+=0; 
for k,(M,_) in enumerate(NIV): niv[M]=k+1
libre=np.isin(np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)]),('suelo',))
tapa=np.isin(np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)]),('pie','alto','agua','lado','canto'))
cam=P&~tapa; cam&=~PV
# a path cell must belong to a 2x2 block
def dos(M):
    o=np.zeros_like(M)
    for y in range(H-1):
        for x in range(W-1):
            if M[y:y+2,x:x+2].all(): o[y:y+2,x:x+2]=1
    return o
P2=dos(P&~tapa); m.camino(P2); PV2=dos(PV&(~tapa)); 
# waterfalls
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(29,34,12); salto(39,44,12); salto(13,18,41); salto(22,27,41)
TAB=F({(23,26):[(20,43)]}); m.empedrado(PV2|TAB)
for y in range(22,27):
    for x in range(20,44): m.p(T(78,88+((x*3+y)%2)),x,y)
HI=dos(TG&libre&~P2&~PV2); m.bloque(HI,40,50)
for x,y in ((9,13),(9,6),(48,18),(45,39)): m.p(T(60,75,3,3),x,y); ESC[x,y]=1
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}
# bridge, 18 water columns 23..40
y0=20
def poste(x,y): m.cosa(T(96,144,2,2),x,y,pie=y+1.9)
for x in range(21,43): m.cosa(T(98,145),x,22,pie=22.8)
for x in (20,26,31,36,41): m.cosa(T(96,144,2,2),x,21,pie=23)
for x in range(23,41): m.cosa(T([102,103,99,100,101][(x-23)%5],151,1,5),x,26,pie=27)
for x in (21,22,41,42): m.cosa(T(98,147,1,1),x,26,pie=27)
for x in (20,41): m.cosa(T(96,147,2,2),x,26,pie=28)
PU={(x,y) for x in range(17,47) for y in range(23,26)}
RAIL={(x,y) for x in range(21,43) for y in (22,26,27)}
agua_ok=False
# props -------------------------------------------------------------
def c(b,x,y,w=1,h=1):
    if not all(0<=x+a<W and libre[y,x+a] and not P2[y,x+a] for a in range(w)) and b.width<48 and not agua_ok: print('mal puesto',x,y,b.size); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})
c(T(73,172,5,4),8,5,5,3)                                              # fountain of the shrine
def muro(x,y,t): 
    for i,(cx,cy) in enumerate(t): c(T(cx,cy),x+i,y)
muro(5,1,[(74,134),(75,134),(75,134)]); muro(13,1,[(75,134),(75,134),(76,134)])
for y in (2,3): c(T(74,135),5,y); c(T(76,135),15,y)
c(T(78,136,1,3),5,6) if False else None
tor=T(8,140,8,8); m.cosa(tor,6,16,pie=21.6); OCU.update({(8,21),(11,21),(7,21),(12,21)})
# gate through the south-eastern rock, with a ruined yard above it
for i in range(5): m.p(T((74,75,75,75,76)[i],136),48+i,39)
m.p(T(74,137,1,2),48,40); m.p(T(76,137,1,2),52,40); m.p(T(89,137,3,2),49,40); GATE={(x,y) for x in range(48,53) for y in (39,40,41)}; OCU|=GATE
muro(47,33,[(74,134),(75,134),(75,134)]); c(T(74,135),47,34); c(T(74,135),47,35); c(T(79,135),51,38); c(T(82,137,1,2),52,38,1,2)
FAR=T(114,79,1,2)
for x,y in ((7,10),(13,10),(6,23),(13,23),(17,21),(47,22),(51,22),(11,29),(37,47),(43,46),(52,43)): c(FAR,x,y)
R=lambda k:{'g':T(81,67,2,2),'g2':T(83,67,2,2),'g3':T(85,67,2,2),'a':T(81,69,2,2),'a2':T(85,69,2,2),'l':T(88,67,1,2),'l2':T(89,67,1,2),'la':T(88,69,1,2),'m':T(87,67,1,1),'ma':T(87,69,1,1),'c':T(81,71),'c2':T(84,71),'pila':T(88,71,2,3)}[k]
agua_ok=True
for k,x,y,w in (('a',30,9,2),('a2',38,19,2),('la',34,33,1),('ma',35,33,1),('a',24,33,2),('la',20,37,1),('a2',15,46,2),('ma',17,46,1),('la',41,7,1),('g',36,13,2),('l',37,16,1),('l2',20,42,1),('l2',46,28,1),('c',46,29,1),('g3',41,30,2),('l',16,17,1),('c',15,18,1),('m',17,30,1),('c2',14,29,1),('l',51,19,1),('g2',32,47,2),('c',10,41,1),('g',53,28,2)): c(R(k),x,y,w)
agua_ok=False
SETA=[T(107,83),T(107,84),T(107,85)]
for k,x,y in ((1,7,33),(2,52,12),(2,4,16)): c(SETA[k],x,y)
c(T(111,80,2,2),37,45,2); c(T(111,82,2,2),15,23,2); c(T(113,81),39,45); c(T(113,82),15,21); c(T(113,81),7,36)
# trees
S={'O':T(52,0,4,4),'o':T(52,8,4,4),'q':T(56,8,4,4),'Q':T(52,12,4,5),'R':T(72,0,4,4),'r':T(72,8,4,4),'s':T(76,8,4,4),'X':T(72,12,4,5),'M':T(68,8,4,4),'P':T(0,0,4,4),'p':T(0,8,4,4),'e':T(4,8,4,4),'Z':T(0,12,4,5),'b':T(52,37,1,3),'d':T(55,37,1,3),'B':T(72,37,1,3),'D':T(75,37,1,3)}
def base(M): return M
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU and (x,y) not in esc and (x,y) not in RAIL and (x,y) not in PU and (x,y-1) not in esc
AR=set(); ARB=[]
def cab(x,y): # trunk cells (x-1,x) at row y; rows y and y-1
    cs=[(x-1,y),(x,y)]; ok=True
    for a,b in cs:
        if 0<=a<W and 0<=b<H: ok&=sirve(a,b)
    return ok
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))
pino=lambda x,y:(x>=44 and y<=30)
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
for t,x,y in (('X',29,35),('Q',37,17),('M',20,43),('Q',42,33),('X',17,27),('r',6,20),('Z',52,3),('p',51,7),('X',47,48),('O',28,42),('r',30,42),('Z',54,34),('p',52,33),('P',48,28),('Q',52,28),('X',18,11),('M',2,12),('Q',14,41),('r',44,36),('M',30,46),('r',44,47),('M',37,43),('p',42,18),('Q',36,17)):
    if cab(x,y) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('B',22,29),('D',16,19),('d',41,29),('B',8,30),('B',47,17),('d',20,28),('B',34,49),('D',42,41),('d',4,14),('B',46,31),('D',50,28),('d',12,18),('b',14,34)):
    if sirve(x,y) and (x,y) not in AR: c(S[t],x,y)
# small ground detail
for _ in range(900):
    x,y=int(m.r.integers(0,W)),int(m.r.integers(0,H))
    if len([1 for q in OCU if q[0]==-9])>0: break
    if sirve(x,y) and (x,y) not in AR and all((x+a,y+b) not in OCU for a in(-1,0,1) for b in(-1,0,1)):
        k=m.r.random(); 
        if k<.07: m.p(T(113,83),x,y); OCU.add((x,y))
        elif k<.11: m.p(T(73,91),x,y); OCU.add((x,y))
suelo_=m.im.copy(); m.cosa(T(117,169,3,2),23.5,18.05,pie=18.5)
m.pinta()
if __name__=='__main__':
    TR={q for x,y,_ in ARB for q in ((x-1,y),(x,y))}
    ST={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}
    pas=lambda q: q in ST or (20<=q[0]<=43 and 23<=q[1]<=25) or (libre[q[1],q[0]] and q not in OCU and q not in TR and q not in RAIL)
    v={(34,51)}; pl=[(34,51)]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0<=q[0]<W and 0<=q[1]<H and q not in v and pas(q): v.add(q); pl.append(q)
    print({k:q in v for k,q in dict(norte=(49,0),oeste=(0,38),fuente=(10,6),puerta=(50,42),patio=(49,36),torii=(10,21),bajo=(9,42)).items()},len(v))
    ver('/tmp/m/v.png',2); A_=np.array(m.im.convert('RGB'))
    print('8x8',len({min(z.tobytes() for z in (q,q[::-1],q[:,::-1],q[::-1,::-1])) for y in range(0,H*16,8) for x in range(0,W*16,8) for q in [A_[y:y+8,x:x+8]]}),'arboles',len(ARB))

    def U(A): return {min(z.tobytes() for z in (q,q[::-1],q[:,::-1],q[::-1,::-1])) for y in range(0,H*16,8) for x in range(0,W*16,8) for q in [A[y:y+8,x:x+8]]}
    a=np.array(suelo_.convert('RGB')); b=np.array(m.im.convert('RGB')); d=(a!=b).any(-1); o=np.dstack([b,np.where(d,255,0)]).astype(np.uint8); o[~d]=0
    print('suelo',len(U(a)),'objetos',len(U(o)),'colores',len(np.unique(b.reshape(-1,3),axis=0)))
    from PIL import ImageFont
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); im=m.im.convert('RGB'); G=im.resize((im.width*2,im.height*2),0)
    V=[('El santuario',10,5),('El torii',10,20),('Las cascadas',36,14),('La puerta y las ruinas',49,38)]; o=Image.new('RGB',(G.width+24,G.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Valle de otoño, boceto 3: con los tiles de Magiscarf',font=f(34),fill='#ffd24a'); o.paste(G,(12,64)); cw=G.width//2
    for k,(t,x,y) in enumerate(V):
        X=12+k%2*cw+(cw-720)//2; Y=G.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/valle_otono_boceto_3.png')
    r_=Image.open('/tmp/ref/full.png').resize((864,848),Image.LANCZOS); o=Image.new('RGB',(864+W*16+36,900),'#14161c'); d=ImageDraw.Draw(o); d.text((14,8),'La referencia',font=f(28),fill='#ffd24a'); d.text((890,8),'El nuestro, boceto 3',font=f(28),fill='#7fe3b0'); o.paste(r_,(12,52)); o.paste(im,(888,52)); o.save('/tmp/out/valle_vs_referencia.png')
