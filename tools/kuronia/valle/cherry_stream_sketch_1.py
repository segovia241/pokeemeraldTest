import os; os.environ['ESTACION']='primavera'
from magiscarf_painter import *
import sys; from PIL import ImageDraw,ImageFont
from scipy import ndimage as nd
W,H=56,54; F=lambda d:filas(d,W,H); Y_,X_=np.mgrid[0:H,0:W]
WA=F([((0,6),[(17,20)]),((7,8),[(16,22)]),((9,11),[(14,23)]),((12,13),[(16,22)]),((14,18),[(19,22)]),((19,20),[(17,25)]),((21,23),[(14,27)]),((24,25),[(15,28)]),((26,27),[(18,28)]),((28,37),[(24,27)]),((38,39),[(24,29)]),((40,42),[(25,32)]),((43,45),[(27,35)]),((46,47),[(29,35)]),((48,53),[(31,34)])])
ISL=F([((21,24),[(20,22)])]); WA&=~ISL; L1=~WA
M1=F([((0,6),[(0,33)]),((7,8),[(0,32)]),((9,10),[(0,31)]),((11,12),[(0,30)]),((13,14),[(0,29)]),((15,16),[(0,27)]),((17,18),[(3,25)])])&L1
M2=F([((0,1),[(0,29)]),((2,3),[(0,27)]),((4,4),[(0,26)]),((5,6),[(3,24)])])&L1
M3=F([((0,0),[(2,14)]),((1,2),[(4,12)])])
N1=F([((0,8),[(44,55)]),((9,10),[(45,55)]),((11,12),[(46,55)]),((13,14),[(47,55)]),((15,17),[(48,55)]),((18,20),[(49,55)])])
N2=F([((0,4),[(47,55)]),((5,6),[(48,55)]),((7,8),[(49,55)]),((9,12),[(51,55)])]); N3=F([((0,1),[(50,55)]),((2,3),[(52,55)])])
Q1=F([((40,41),[(48,55)]),((42,45),[(46,55)]),((46,48),[(48,55)])]); Q2=F([((42,44),[(52,55)])])
CX,CY=41,30; R_=np.hypot(X_-CX,(Y_-CY)*1.05)
P=F([((0,2),[(37,41)]),((10,12),[(37,41)]),((12,14),[(35,39)]),((17,20),[(36,39)]),((21,23),[(37,40)]),((27,29),[(51,55)]),((29,31),[(48,52)]),((31,33),[(16,18)]),((33,35),[(14,18)]),
 ((38,39),[(8,13)]),((39,41),[(11,15)]),((45,49),[(13,15)]),((52,53),[(14,18)]),((51,52),[(16,20)]),((19,21),[(7,11)]),((21,23),[(5,9)]),((26,28),[(12,15)]),((9,11),[(6,10)]),((11,13),[(8,12)]),((13,16),[(52,54)]),((38,41),[(39,42)]),((41,43),[(37,40)])])|((R_<5.6)&(R_>2.6))
PV=F([((31,33),[(19,21)]),((32,34),[(30,32)])])
TG=F([((3,8),[(35,43)]),((9,9),[(35,38)]),((18,21),[(29,35)]),((22,23),[(30,36)]),((18,20),[(40,48)]),((21,22),[(41,48)]),((44,48),[(16,22)]),((49,49),[(17,21)]),((9,11),[(26,30)]),((7,8),[(28,30)]),((21,24),[(1,4)]),((13,15),[(4,6)]),((36,38),[(47,52)]),((39,41),[(31,36)]),((5,8),[(45,47)])])
SALTO=[(20,36,39),(47,13,15)]
FO=F([((-1,3),[(0,3)]),((-1,2),[(21,28)]),((3,5),[(22,25)]),((7,12),[(0,4)]),((13,16),[(0,2)]),((4,8),[(12,14)]),((13,16),[(12,17)]),((12,15),[(24,28)]),((3,8),[(30,32)]),((-1,2),[(30,33)]),((17,20),[(0,1)]),((25,37),[(0,3)]),((36,49),[(0,2)]),((51,53),[(0,12)]),((49,53),[(0,2)]),((36,39),[(0,3)]),((51,53),[(21,30)]),((49,50),[(24,30)]),
 ((-1,3),[(44,47)]),((-1,9),[(53,55)]),((9,14),[(48,50)]),((14,19),[(54,55)]),((21,27),[(54,55)]),((23,27),[(50,55)]),((24,25),[(47,55)]),((33,40),[(53,55)]),((44,53),[(43,45)]),((47,53),[(36,45)]),((51,53),[(36,55)]),((50,53),[(38,47)]),((42,48),[(54,55)]),((38,40),[(44,47)]),((35,37),[(30,34)]),((24,27),[(29,32)]),((24,26),[(33,35)]),((19,24),[(11,13)]),((14,18),[(31,33)]),((40,43),[(17,22)]),((27,30),[(19,22)]),((9,12),[(32,34)]),((34,38),[(51,55)]),((5,8),[(25,27)]),((0,3),[(24,29)]),((27,28),[(46,48)]),((47,50),[(23,27)]),((13,14),[(33,35)])])
NIV=[(L1,True),(M1|N1|Q1,0),(M2|N2|Q2,0),(M3|N3,0)]
m=Mapa(W,H)
for y in range(H):
    for x in range(W): m.p(T(89,51),x,y)
tip={}; OCU=set(); ESC={}
for M,ag in NIV: tip.update(m.nivel(M,bool(ag),7,72))
TI=np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)]); libre=TI=='suelo'
def dos(M):
    o=np.zeros_like(M)
    for y in range(H-1):
        for x in range(W-1):
            if M[y:y+2,x:x+2].all(): o[y:y+2,x:x+2]=1
    return o
PV2=dos(PV&libre); HI=dos(TG&libre&~PV2); P2=dos(P&libre&~PV2&~HI)
m.anillo(P2,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True)
def salto(x0,x1,y):
    n=x1-x0+1
    for i in range(n):
        c=19+(i%3); c4=19 if i==0 else 21 if i==n-1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
salto(17,20,3); salto(19,22,15)
PIN=PV2.copy(); PIN[31:35,22:30]=1; m.empedrado(PIN)
m.bloque(HI,32,50); REP=set()
for y,a,b in SALTO:
    for x in range(a,b+1): m.p(T(54 if x==a else 56 if x==b else 55,124),x,y); REP.add((x,y))
for x,y in ((7,16),(8,4),(51,18),(52,10)): m.p(T(28,71,3,3),x,y); ESC[x,y]=1
esc={(x+a,y+b) for x,y in ESC for a in range(3) for b in range(3)}
m.cosa(T(98,168,7,2),22,30.4,pie=32); m.cosa(T(98,171,7,3),22,34,pie=35)
PU={(x,y) for x in range(22,30) for y in (32,33)}; RAIL={(x,y) for x in range(22,30) for y in (31,34)}
agua_ok=False; MAL=[]
def c(b,x,y,w=1,h=1,camino=False):
    if not all(0<=x+a<W and (libre[y,x+a] or TI[y,x+a]=='esq') and (camino or not P2[y,x+a]) and not HI[y,x+a] and (x+a,y) not in REP and (x+a,y) not in OCU and (x+a,y) not in esc and (x+a,y) not in PU|RAIL for a in range(w)) and not agua_ok: MAL.append((x,y,b.size)); return
    m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+a,y-d) for a in range(w) for d in range(h)})
# the cottage: house, seed beds, water barrel, firewood and the washing line --------------------------------
m.cosa(T(0,127,10,13),4,24.6,pie=35.7); OCU.update({(x,y) for x in range(4,13) for y in range(28,36)})
for x,y,k in ((4,42,81),(7,42,83),(4,45,83),(7,45,81)): c(T(99,k,3,2),x,y,3,2)
for x in range(3,13): c(T(97 if x==3 else 98 if x%5==3 else 95,93),x,47)            # the garden fence also closes the way beside the ledge
c(T(110,93,2,2),11,45); c(T(103,79) if 0 else T(115,78),11,42)
c(T(110,93,2,2),14,36); c(T(108,92,2,2),2,35,2) if 0 else None; c(T(106,94,2,3),14,30,2); 
c(T(99,67,3,2),5,37,3); c(T(99,69,3,2),10,37,3) if 0 else None
# the old cherry in the round clearing: the one tidy place
c(T(104,73,2,2),41,43,2); c(T(106,73,3,2),36,45,3) if 0 else None
S={'O':T(32,0,4,4),'o':T(32,8,4,4),'q':T(36,8,4,4),'D':T(36,0,4,4),'X':T(32,12,4,5),'P':T(88,0,4,4),'p':T(88,8,4,4),'s':T(92,8,4,4),'Q':T(88,12,4,5),'E':T(92,12,4,5),'L':T(88,17,4,7),'t':T(16,8,4,4),'b':T(32,37,1,3),'d':T(35,37,1,3),'B':T(88,37,1,3),'d2':T(91,37,1,3),'A':T(105,38,3,6)}
m.cosa(S['L'],CX-1.5,CY+1.4-7,pie=CY+1.4); OCU.update({(CX+a,CY+b) for a in(0,1) for b in(0,1)}); OCU|={(CX,CY),(CX+1,CY)}
for k,x,y in ((67,CX-7,CY),(69,CX+6,CY)): c(T(103,k,3,2),x,y,3) if 0 else None
c(T(104,69,2,2),CX,CY-6,2); c(T(104,69,2,2),CX,CY+7,2)
for x,y,k in ((CX-6,CY-4,69),(CX+5,CY-4,73),(CX-6,CY+5,73),(CX+5,CY+5,69)): c(T(106,k,3,2),x,y,3)
m.cosa(T(90,87,5,5),38.5,36.2,pie=41); OCU.update({(38,40),(43,40)})
Rk=lambda k:{'v':T(91,75,2,2),'v2':T(93,75,2,2),'v3':T(97,74,2,3),'v4':T(95,75,2,2),'c':T(90,74),'c2':T(92,74),'g':T(81,67,2,2),'l':T(79,67,1,2),'a':T(72,69,2,2),'a2':T(76,69,2,2),'la':T(79,69,1,2),'ma':T(78,69),'b':T(75,74,2,2),'m':T(78,67)}[k]
agua_ok=True
for k,x,y,w in (('a',15,11,2),('ma',22,10,1),('la',18,18+2,1),('a2',26,24,2),('ma',25,20,1),('la',24,37,1),('a2',30,45,2),('ma',29,44,1),('a',33,46,2),('la',17,8,1)): c(Rk(k),x,y,w)
LIL=T(108,83)
for x,y in ((16,23),(17,24),(24,26),(27,41),(31,43),(20,10)): m.p(LIL,x,y)
agua_ok=False
for k,x,y,w in (('l',5,19,1),('m',6,19,1),('v',28,17,2),('v3',49,22,2),('c',51,22,1),('v2',44,43,2),('b',12,20,2),('c2',34,14,1),('v4',10,14,2),('c',47,39,1),('v',34,38,2),('b',33,8,1)): c(Rk(k),x,y,w)
# trees: cherries keep to the water and to the round clearing, green everywhere else
dag=nd.distance_transform_edt(~WA); niv=np.zeros((H,W),int)
for k_,(M,_) in enumerate(NIV): niv[M]=k_+1
ARB=[]; AR=set()
def sirve(x,y): return 0<=x<W and 0<=y<H and libre[y,x] and not P2[y,x] and not PV2[y,x] and not HI[y,x] and (x,y) not in OCU and (x,y) not in esc and (x,y-1) not in esc and (x,y) not in REP and (x,y-1) not in REP and (x,y) not in PU|RAIL
def arbol(t,x,y): b=S[t]; m.cosa(b,x-2,y+1-b.height/16,pie=y+1); AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y,t))
def rosa(x,y): y_,x_=min(y,H-1),min(x,W-1); return dag[y_,x_]<4.6 or R_[y_,x_]<10.5
for y in range(0,H+2):
    for x in range(0,W+1):
        if (x+y)%2: continue
        cs=[(min(max(a,0),W-1),min(y,H-1)) for a in(x-1,x)]
        if not all(FO[b,a] and sirve(a,b) for a,b in cs): continue
        j=((x//2)+2*((y//2)%2))%4; k=(x//2+y//2)%2
        t=('PP'[k] if x%2==0 else 'pspP'[j]) if rosa(x,y) else ('OD'[k] if x%2==0 else 'oqoO'[j])
        arbol(t,x,y)
for t,x,y in (('Q',13,27),('E',30,29),('Q',34,24),('P',49,33),('Q',48,27),('E',34,36),('p',46,37),('P',23,42),('Q',12,18),('p',29,15),('X',43,13),('O',36,23),('X',4,27),('q',35,43),('X',52,38),('o',42,12),('P',21,22),('Q',16,41),('p',22,29)):
    if all(sirve(a,y) for a in(x-1,x)) and not any(q in AR for q in((x-1,y),(x,y))): arbol(t,x,y)
for t,x,y in (('b',10,20),('d',43,17),('B',29,31),('d2',13,30),('b',34,12),('B',36,37),('d',45,33),('b',5,17),('B',23,28),('d',49,34),('B',28,40),('b',12,50),('A',43,22),('d2',30,34),('b',3,39),('A',33,17)):
    w=3 if t=='A' else 1
    if sirve(x,y) and (x,y) not in AR: c(S[t],x,y)
# flowers in small diagonal families; petals under the cherries
FL=[T(103,83),T(104,83),T(103,84),T(104,84),T(105,84),T(106,83),T(106,84),T(105,83)]; PET=[T(103,84),T(103,85)]
r=np.random.default_rng(14); puesto=set()
def flor(x,y,b):
    if sirve(x,y) and (x,y) not in AR and (x,y) not in puesto and all((x+a,y+d) not in OCU for a in(0,) for d in(0,)): m.p(b,x,y); puesto.add((x,y))
for _ in range(80):
    x,y=int(r.integers(1,W-1)),int(r.integers(2,H-1))
    if any(abs(x-a)+abs(y-b)<5 for a,b in puesto): continue
    k=int(r.integers(0,5)); fam=FL[k]
    if rosa(x,y): fam=FL[2] if r.random()<.6 else FL[0]
    s_=1 if r.random()<.5 else -1
    for i in range(int(r.integers(2,5))): flor(x+i*s_,y+i+(i>2),fam)
    flor(x+2*s_,y,FL[7 if r.random()<.5 else 5])
for x,y,t in ARB:
    if t in 'PpsQEL':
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
if __name__=='__main__':
    print('mal puesto',MAL)
    v=llega((16,53)); print({k:q in v for k,q in dict(norte=(39,0),este=(55,29),casa=(8,37),huerto=(6,46),colina=(8,10),colina2=(15,3),claro=(CX-4,CY),este_alto=(53,15),este_alto2=(52,8)).items()})
    for y,a,b in SALTO:
        k=[x for x in range(a,b+1) if pas((x,y)) and pas((x,y+1))]
        print('salto',y,('baja',(k[0],y+1) in llega((k[0],y),False)),('sube sin hierba',(k[0],y) in llega((k[0],y+1),False)),('sube',(k[0],y) in llega((k[0],y+1))) if k else 'tapado')
    im=m.im.convert('RGB'); im.resize((W*32,H*32),0).save('/tmp/m/s.png')
    lb,n=nd.label(P2); z=sorted([int((lb==k).sum()) for k in range(1,n+1)],reverse=True); tr=np.zeros((H*16,W*16),bool)
    for x,y,t in ARB:
        a=np.array(S[t])[...,3]>200; X,Y=(x-2)*16,(y+1)*16-a.shape[0]; y0,x0=max(Y,0),max(X,0); sub=a[y0-Y:H*16-Y,x0-X:W*16-X]; tr[y0:y0+sub.shape[0],x0:x0+sub.shape[1]]|=sub
    print('arboles %.1f%% agua %.1f%% hierba %.1f%% tierra %.1f%% manchas %s'%(tr.mean()*100,WA.mean()*100,HI.mean()*100,P2.mean()*100,z))
    from map_rules_check import revisar; revisar(globals(),(R_<6.6))
    f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); G_=im.resize((im.width*2,im.height*2),0)
    V=[('El arroyo baja con la pared',20,14),('La casita',8,33),('El cerezo viejo',42,29),('El huerto y su cerca',10,45)]; o=Image.new('RGB',(G_.width+24,G_.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Arroyo de los cerezos, boceto 1 (primavera)',font=f(34),fill='#ffd24a'); o.paste(G_,(12,64)); cw=G_.width//2
    for k,(t,x,y) in enumerate(V):
        X=12+k%2*cw+(cw-720)//2; Y=G_.height+76+k//2*536; a=min(max(x*16-112,0),im.width-240); b=min(max(y*16-72,0),im.height-160); d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(im.crop((a,b,a+240,b+160)).resize((720,480),0),(X,Y+44))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/arroyo_cerezos_boceto_1.png')
