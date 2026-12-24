import os; os.environ['ESTACION']='verano'
"""Route 101 in the style of the new Littleroot: a hillside in two heights, grass on the way up and a jump on the way down."""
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
W,H=35,28; F=lambda d:filas(d,W,H); Y_,X_=np.mgrid[0:H,0:W]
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

VS=int(os.environ.get('SALTO','1'))           # how the jump is drawn: 0 the first one, refused; 1 low rock bank; 2 two short ledges; 3 the bank in steps
RIO=np.zeros((H,W),bool)
MAR=F([((13,14),[(25,29)]),((15,16),[(23,30)]),((17,18),[(24,30)]),((19,20),[(26,30)])])
IS=np.zeros((H,W),bool)
TIERRA=~MAR&~RIO|IS; PLAYA=np.zeros((H,W),bool); WA=~TIERRA
NA=F([((0,6),[(0,34)]),((7,8),[(0,27),(33,34)]),((9,10),[(0,23),(32,34)]),((11,12),[(0,11),(31,34)]),((13,14),[(0,6),(31,34)]),((15,18),[(0,5),(31,34)]),((19,20),[(0,6),(31,34)]),((21,24),[(0,8),(27,34)]),((25,27),[(0,9),(25,34)])])
NB=F([((0,2),[(0,12),(24,34)]),((3,4),[(0,9),(27,34)]),((5,6),[(0,6),(30,34)]),((7,10),[(0,4),(33,34)]),((11,14),[(0,3)]),((21,27),[(0,6),(30,34)])])
for M_ in (NA,NB): M_[7:,25:]=False          # no high ground hidden in the eastern wood: its edge broke the rim of the pond
SA=np.zeros((H,W),bool)
NIV=[(TIERRA,True),((NA|SA)&TIERRA,0),(NB&TIERRA,0)]
FO=F([((-1,3),[(0,11),(26,34)]),((3,6),[(0,8),(29,34)]),((6,10),[(0,6),(31,34)]),((10,16),[(0,5)]),((14,20),[(0,4),(32,34)]),((19,24),[(0,6),(31,34)]),((22,30),[(0,8),(28,34)]),((24,30),[(0,12),(24,34)]),((-1,1),[(13,14),(21,25)])])
P=F([((0,3),[(17,18)]),((3,4),[(16,19)]),((6,8),[(18,20)]),((5,7),[(19,21)]),*([] if VS==16 else [((11,12),[(18,21)])]),*([((12,14),[(19,22)]),((15,15),[(18,22)]),((15,17),[(18,20)])] if VS==0 else [*([] if VS in(9,13,14,15,16) else [((12,13),[(18,19)])] if VS in(11,12) else [((12,13),[(20,21)])]),*([((17,18),[(18,21)])] if VS in(8,10) else [((16,17),[(17,20)]),((17,18),[(16,18)])] if VS in(11,16) else [((17,18),[(17,20)])] if VS==12 else [((16,17),[(18,21)])] if VS in(9,13) else [((17,18),[(18,21)])] if VS in(14,15) else [((15,16),[(19,21)]),((16,17),[(17,20)])] if VS==1 else [((16,17),[(17,21)])])]),((18,19),[(10,16)]),((17,18),[(12,15)]),((19,20),[(9,14)]),((23,25),[(14,16)]),((22,23),[(14,16)]),((24,27),[(15,16)]),((4,5),[(18,20)])])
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
CASAS=[]; IMG={}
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
PV2=np.zeros((H,W),bool)
# uneven terraces: the high ground itself, row by row, and the grass that leads up to it
ALTO={8:[(13,15,22),(14,15,22),(15,19,22)],9:[(13,15,22),(14,15,18)],10:[(13,18,22),(14,18,22),(15,20,22)],11:[(13,14,22),(14,14,20),(15,14,16)],12:[(13,15,22),(14,15,20),(15,17,20)]}.get(VS)
HIERBA={**{k:[((11,12),[(12,16)]),((12,13),[(10,15)]),((13,14),[(8,14)]),((14,15),[(7,13)])] for k in(13,14,15)},16:[((11,12),[(12,15)]),((12,13),[(9,14)]),((13,14),[(8,12)]),((14,15),[(7,12)]),((15,16),[(9,10)])],8:[((11,12),[(12,15)]),((13,14),[(8,14)]),((14,15),[(7,13)])],9:[((11,12),[(12,16)]),((13,14),[(8,14)]),((14,15),[(7,13)])],10:[((11,12),[(12,16)]),((13,13),[(8,15)]),((14,15),[(7,14)])],
 11:[((11,12),[(12,15)]),((12,13),[(10,14)]),((13,14),[(8,13)]),((14,15),[(7,13)]),((15,16),[(9,11)])],12:[((11,12),[(12,16)]),((12,13),[(10,14)]),((13,14),[(8,14)]),((14,15),[(7,12)]),((15,16),[(9,12)])]}.get(VS)
TERR=VS in(3,5,7)                               # a terrace: bank below, and a side the grass stops at
HI=dos(F([*(HIERBA or [((11,12),[(12,14 if TERR else 16)]),((13,13+(VS==0)),[(8,14 if TERR else 16 if VS==17 and os.environ.get('PUNTA','G') in('G','H') else 17)]),((14,15),[(7,13 if VS==17 and os.environ.get('PUNTA','G') in('G','H') else 14)])]),((21,22),[(18,22)]),((20,21),[(20,25)]),((4,6),[(23,25)]),((3,5),[(24,26)]),((6,8),[(9,12)]),((7,8),[(8,11)])])&libre)
BAJO=F([((8,10),[(18,20)])])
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
m.p(T(60,71,3,3),18,8); ESC.update({(18+a,8+b):1 for a in range(3) for b in range(3)})
def banco(k):
    """a bank one cell high, cut from the rock wall: the lip of the lawn and the foot of the wall"""
    a,b=np.array(T(39+k,78)),np.array(T(39+k,79)); return Image.fromarray(np.concatenate([a[2:10],b[8:16]]))
def codo(b):
    """the side of the bank where another bank runs into it from the left: it starts at that bank's lip, rounded"""
    a=np.array(b); T0=[4,4,3,3,4,4,5,6,7,8,9,10,10,10,10,10]
    for i in range(16):
        ro=np.where((a[:,i,3]>200)&(a[:,i,0]>a[:,i,1]))[0]; a[:T0[i],i]=0
        if len(ro) and i<12: a[T0[i]:T0[i]+2,i]=(88,128,70,255)
    os_=min((tuple(int(v) for v in p[:3]) for p in a.reshape(-1,4) if p[3]>200 and p[0]>p[1]),key=sum)
    for i in range(3):
        for j in range(T0[i]+2,14):
            if a[j,i,3]<200 or a[j,i,1]>=a[j,i,0]: a[j,i]=(*os_,255)      # no slit of lawn between the two banks
    return Image.fromarray(a)
BR=Image.open('/home/claude/pokeemeraldTest/tools/kuronia/valle/trees/repisa.png').convert('RGBA')                 # the ledge of Route 102, in this stone
if VS==0:
    P_[124*16:125*16,59*16:62*16,:3]=(P_[124*16:125*16,59*16:62*16,:3]*np.array((.74,.66,.60))).astype(np.uint8); SALTO=[(14,18,22)]
    pieza=lambda k:T(59+k,124)
elif VS==2: SALTO=[(14,15,18),(15,20,22)]; pieza=lambda k:BR.crop((k*16,0,k*16+16,16))
elif VS==1: SALTO=[(14,15,22)]; pieza=banco
elif VS==3:                                             # the sheet's own low ledge, with a lip of lawn
    SALTO=[(14,15,22)]; pieza=lambda k:T(54+k,123); lado=T(54,122)
elif VS in(4,5):                                        # the bank of Ikarus in this stone
    IK=Image.open('/home/claude/pokeemeraldTest/tools/kuronia/valle/trees/repisa_ikarus.png').convert('RGBA')
    if os.environ.get('PIEDRA','')[:1]=='C': IK=Image.fromarray(tinte(np.array(IK),dict(zip([(164,142,116),(140,118,96),(126,104,84),(100,80,66)],[PIEDRAS[os.environ['PIEDRA']][k] for k in(0,1,2,3)]))))
    q_=lambda i:IK.crop((i*16,0,i*16+16,16)); me=Image.new('RGBA',(16,16)); me.paste(q_(3).crop((8,0,16,16)),(0,0)); me.paste(q_(4).crop((0,0,8,16)),(8,0))
    SALTO=[(14,15,22)] if VS==5 else [(14,15,18),(15,20,22)]; pieza=lambda k:me if k==1 else q_(4) if k==2 else q_(1 if VS==5 else 3); lado=q_(0)
elif VS==6: SALTO=[(14,15,20)]; pieza=lambda k:Image.new('RGBA',(16,16))      # fallen trunks, end to end
elif ALTO: SALTO=[]; pieza=banco
elif VS in(13,14,15,16): SALTO={16:[(14,13,17),(13,18,22)],13:[(14,15,18),(13,19,22)],14:[(14,15,22)],15:[(13,15,17),(14,18,22)]}[VS]; pieza=banco      # two thin trees in the middle, where the bank breaks
elif VS==17:                                            # the place of number 4, with the rock of the wall and its ends rounded
    def nace(b):                                       # it swells out of the ground at the edge of the tall grass
        a=np.array(b); o_=np.zeros_like(a)
        for i,h_ in enumerate((4,5,7,8,9,10,11,12,13,14,15,16,16,16,16,16)):
            cu=np.where(a[:,i,3]>0)[0]; n_=len(cu); h_=min(h_,n_)
            for j_ in range(h_): o_[int(cu[-1])-j_,i]=a[cu[-1]-int(j_*(n_-1)/max(h_-1,1)),i]
            if h_<n_: t_=int(cu[-1])-h_+1; o_[t_:t_+(2 if h_>6 else 1),i]=(88,128,70,255)
        return Image.fromarray(o_)
    PT=os.environ.get('PUNTA','G')
    def cabo(izq):                                     # the wall's own round corner, closed on top
        a=np.array(banco(0) if izq else banco(2).transpose(0)); Ls=(88,128,70,255)
        me=np.array(banco(1)); a[:,12:]=me[:,12:]
        top={'A':(9,6,5,4,3,3,2,2,2,2,3,3),'C':(2,1,1,2,4,5,6,6,5,5,4,4)}['C' if PT in('C','E','H') else 'A']
        for i,t in enumerate(top):
            col=a[:,i].copy(); ro=np.where((col[:,3]>200)&(col[:,0]>col[:,1]))[0]; lleno=col[ro[0]] if len(ro) else a[8,i]
            for j in range(16):
                if j<t: a[j,i]=0
                elif (a[j,i,3]<200 or a[j,i,1]>=a[j,i,0]) and j<(ro[-1] if len(ro) else 12): a[j,i]=lleno
            if PT not in('C','E','H') or i>3: a[t:t+(2 if i>1 else 1),i]=Ls
        o_=Image.fromarray(a); return o_ if izq else o_.transpose(0)
    def tras(b,izq):                                   # and goes on behind the trees
        a=np.array(b); a[:,(slice(9,16) if izq else slice(0,7))]=0; return Image.fromarray(a)
    SALTO=[(14,14,17),(15,19,21)] if PT in('G','H') else [(14,15,18),(15,20,21)] if PT in('D','E') else [(14,15,19),(15,19,22 if PT=='V' else 21)]; pieza=lambda k:banco(1)
elif VS==7: SALTO=[(14,15,22)]; pieza=banco; lado=T(39,77)
else: SALTO=[(15,15,17),(14,18,20),(13,21,22)]; pieza=banco
if ALTO:
    AL={(x,y) for y,a,b in ALTO for x in range(a,b+1)}; dentro=lambda x,y:(x,y) in AL or x>22 or y<ALTO[0][0] or VS in(9,12) and x<15 or VS==11 and x<14
    for x,y in sorted(AL):
        iz,de,ab=dentro(x-1,y),dentro(x+1,y),dentro(x,y+1); antes=np.array(m.im.crop((x*16,y*16,x*16+16,y*16+16))); q=None
        if x==22 and TI[y,x]!='suelo' and y>ALTO[0][0] and dentro(21,y+1) and not ab: ab=True
        if not ab: q=banco(0 if not iz else 2 if not de else 1); (REP.add((x,y)) if iz and de or x==18 else OCU.add((x,y)))
        elif not iz: q=T(39,77)
        elif not dentro(x-1,y+1): q=codo(T(39,77))
        elif not de: q=T(41,77)
        elif not dentro(x+1,y+1) and x<22: q=codo(T(41,77).transpose(0)).transpose(0)
        if q is not None and y==ALTO[0][0] and not iz: q=np.array(T(39,76)); q[:,9:]=0; q=Image.fromarray(q)
        if q is None: continue
        if ab: OCU.add((x,y))
        m.p(T(72,88),x,y); m.p(q,x,y)
        if x==22:
            q=antes.astype(int); k=(q[...,0]>q[...,1])|(q[...,2]>q[...,1])
            if k.any(): k&=np.arange(16)[None]>=int(np.argmax(k.any(0))); antes[~k]=0; m.p(Image.fromarray(antes),x,y)
for y,a,b in SALTO:
    for x in range(a,b+1):
        antes=np.array(m.im.crop((x*16,y*16,x*16+16,y*16+16))); m.p(T(72,88),x,y) if VS else None
        m.p(pieza(0 if x==a and VS not in(1,13,14,15,16) else 1 if x<b or VS in(1,13,14,15,16) or VS in(3,4,5,7,17) and b==22 else 2),x,y); REP.add((x,y))
        if VS==17:
            q=nace(banco(1)) if x==15 and PT=='V' else cabo(True) if x==15 else cabo(False) if x==21 and PT!='V' else tras(banco(1),True) if (x,y)==(19,14) else tras(banco(1),False) if (x,y)==(19,15) else None
            if PT in('D','E') and x in(18,20): q=cabo(x==20)
            if PT=='F' and x==19: q=codo(T(39,77)) if y==14 else banco(0)      # the bank turns down behind the trees, in one piece
            if q is not None: m.p(T(72,88),x,y); m.p(q,x,y)
        if VS==16 and x==13:                                # it rises out of the ground, little by little
            q=np.array(banco(1)); o_=np.zeros_like(q); al=[2,3,3,4,5,5,6,7,8,9,10,11,12,13,13,14]
            for i in range(16):
                cu=np.where(q[:,i,3]>0)[0]; n_=len(cu)
                for j in range(al[i]): o_[int(cu[-1])-j,i]=q[cu[-1]-int(j*(n_-1)/max(al[i]-1,1)),i]
            m.p(T(72,88),x,y); m.p(Image.fromarray(o_),x,y)
        if VS in(13,15,16) and (x==b<22 or x==a>15):          # the end of each bank stays behind its tree
            q=np.array(T(72,88)); q[:,(slice(0,9) if x==b else slice(7,16))]=0; m.p(Image.fromarray(q),x,y)
        if VS and VS!=6 and x==22 and (VS!=17 or PT=='V'):                                   # it dies against the rim of the pond
            q=antes.astype(int); k=(q[...,0]>q[...,1])|(q[...,2]>q[...,1]); k&=np.arange(16)[None]>=int(np.argmax(k.any(0))); antes[~k]=0; m.p(Image.fromarray(antes),x,y)
if VS==17 and PT in('G','H'):                            # each bank drawn whole; the right one runs up to the rim of the pond
    def tira(n):
        o_=Image.new('RGBA',(n,16)); k=16
        while k<n-16: o_.paste(banco(1),(k,0)); k+=16
        o_.paste(Image.new('RGBA',(16,16)),(n-16,0)); o_.paste(cabo(True),(0,0)); o_.paste(cabo(False),(n-16,0)); return o_
    for x,y in REP: m.p(T(72,88),x,y)
    m.p(tira(64),14,14); m.p(tira(52),19,15)
esc=set(ESC); PINO=[(18,14),(18,15)] if VS==17 and PT in('G','H') else [(19,14),(19,15)] if VS in(2,4,17) else [(16,13)] if VS==11 else {13:[(18,14),(19,14)],14:[(18,14),(19,15)],15:[(17,13),(18,14)]}.get(VS,[]); LADO=[(15,12),(15,13)] if TERR else []
if VS==5: cu=np.array(q_(1)); cu[8:]=cu[:8]; cu[:,8:]=0; lado2=Image.fromarray(cu)
elif VS==7: lado2=lado; pu=np.array(T(39,76)); pu[:,9:]=0; lado=Image.fromarray(pu)
elif TERR: lado2=lado
for k_,(x,y) in enumerate(LADO): m.p(T(72,88),x,y); m.p(lado2 if k_ else lado,x,y); OCU.add((x,y))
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
# ---- who has been here -------------------------------------------------------------------------------------------------------
c(T(103,75,1,2),16,6); c(T(103,75,1,2),12,16)
c(T(85,67,2,2),16,14,2) if VS==10 else None
LOG=T(82,98,3,1); c(LOG,7,18,3); c(LOG,20,19,3); c(LOG,12,4,3)
c(T(0,29,2,2),8,22,2); c(T(4,29,2,2),24,9,2); c(T(81,67,2,2),14,12,2) if 0 else None
c(T(87,67),23,12); c(T(85,67,2,2),7,16,2); c(T(88,67,1,2),18,24); c(T(88,67,1,2),13,23); c(T(109,69,1,2),14,7); c(T(109,67,1,2),22,8); c(T(106,67,3,2),13,2,3) if 0 else None
for k,x,y,w in ((T(81,69,2,2),28,15,2),(T(87,69),27,15,1),(T(88,69,1,2),24,17,1),(T(108,83),26,13,1),(T(108,83),23,16,1),(T(108,83),30,16,1),(T(108,83),29,20,1),(T(108,83),28,20,1),(T(108,83),25,18,1)): c(k,x,y,w,agua=True)
# the wood: the trees of the game's own Routes 102 and 103, on their grid of two by two, the same for both maps
import json
CL=os.environ.get('VERDE','')          # '' the game's greens; 1 the light ones; 2 light and cool, mixed
abre=lambda k,t:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/trees/{k}.png' if not CL else f'/home/claude/pokeemeraldTest/tools/kuronia/valle/trees_light/{k}_{t}.png').convert('RGBA')
ROMT={k:abre(k,'c') for k in('grande','debajo','fino')}; ROMF={k:abre(k,{'2':'f','3':'p','4':'z'}.get(CL,'c')) for k in ROMT}; DY_=0
def fresco(x,y):                                       # drifts of the cool green, the same on both sides of the seam
    X,Y=x//2,(y+DY_)//2; return CL in('2','3','4') and np.sin(X*1.1+Y*.7+1)+np.sin(Y*1.3-X*.6+2)+np.sin(X*2.3+Y*2.9)>.1
TAL=set(); S['r']=ROMT['grande']; S['zz']=ROMT['fino']
TRAS={(a,d) for a,ds in((30,range(3,8)),(5,(13,14))) for d in ds}      # where a wall ends its rock goes on behind the first tree
def arbol(t,x,y):
    q={(x-1,y),(x,y),(x-1,y-1),(x,y-1)}; AR.update(q); TAL.update(q); ARB.append((x,y,'r'))
    for a,d in q:                                      # a rock wall that enters the wood is lost in it
        if 0<=a<W and 0<=d<H and TI[d,a]!='suelo' and (a,d) not in TRAS: m.p(T(72,88),a,d)      # but it goes in behind the first tree
limpio=lambda a,d:(a,d) not in OCU|esc|PUERTA|TAL and not P2[d,a] and not HI[d,a] and not WA[d,a]
def cabe(x,y,todo=True):
    cs=[(min(max(a,0),W-1),min(max(d,0),H-1)) for a in(x-1,x) for d in(y-1,y)]
    if any((a,d) in TAL for a in(x-1,x) for d in(y-1,y)): return False
    if any((a,y-2) in OCU for a in(x-1,x)): return False
    if not todo: return all(sirve(a,d) for a,d in cs)
    return sum(bool(FO[d,a]) for a,d in cs)>=MIN and all(limpio(a,d) and (FO[d,a] or sirve(a,d)) for a,d in cs)
for k,x,y in json.load(open('/home/claude/pokeemeraldTest/tools/kuronia/valle/littleroot_seam_trees_2.json')):      # the first trees of the town rise into the route
    if k=='r': arbol('r',x,y)
    else: m.cosa((ROMF if fresco(x,y) else ROMT)['fino'],x,y+1-3,pie=y+1)
for MIN in (3,):
    for y in range(0,H):
        for x in range(0,W+2):
            if x%2==1 and y%2==0 and cabe(x,y): arbol('r',x,y)
FIN=[]
if VS==6:
    for x in(15,18): m.cosa(T(82,98,3,1),x,14,pie=15); REP.update({(x+a,14) for a in range(3)})
    m.cosa(T(85,67,2,2),21,13,pie=15); OCU.update({(21,14),(22,14)})
for x,y in PINO: c(S['zz'],x,y); AR.add((x,y))
if VS==17 and PT=='B':                                 # a stone set against each end
    for x,y,dx in ((15,14,-3),(21,15,5)): m.cosa(T(87,67),x+dx/16,y+1/16,pie=y+1); OCU.add((x,y))
if VS==16:                                             # two that are not twins: the tall light one behind, a deep one half hidden in front
    for t_,x,y,dx,dy in ((ROMT,18,13,1,0),(ROMF,17,14,-1,0)): b=t_['fino']; m.cosa(b,x+dx/16,y+1-3+dy/16,pie=y+1); OCU.add((x,y)); AR.add((x,y))
for y in range(H):                                     # what is left of the wood: a thin tree here and there, at its edge
    for x in range(W):
        if FO[y,x] and sirve(x,y) and (x,y) not in AR and (x,y-1) not in OCU and (x*7+y*3)%5<2 and not {(x-1,y),(x+1,y)}&set(FIN): c(S['zz'],x,y); AR.add((x,y)); FIN.append((x,y))
# scraps of wall between the trees
muro=np.array([[TI[d,a] not in('suelo','agua') and (a,d) not in TAL for a in range(W)] for d in range(H)]); lb,nl=nd.label(muro,np.ones((3,3)))
for q in range(1,nl+1):
    if (lb==q).sum()<9 and not (mar&(lb==q)).any() and not any(lb[d,a]==q for a,d in esc):
        for d,a in zip(*np.where(lb==q)): m.p(T(72,88),a,d); TI[d,a]='suelo'; libre[d,a]=True
for d in range(17,H):
    for a in range(W):
        if (a<=9 or a>=26 and d>=21) and muro[d,a] and not mar[d,a]: m.p(T(72,88),a,d); TI[d,a]='suelo'; libre[d,a]=True
for t,x,y in (('hs',15,2),('g',22,2),('gs',11,3),('hs',28,7),('X',29,10),('gs',23,25),('hs',20,24),('h2',8,10),('hs',7,21)):
    if cabe(x,y,False): arbol(t,x,y)
for t,x,y in (('zz',21,2),('zz',22,3),('zz',6,17),('zz',17,22),('zz',10,22),('zz',26,10),('zz',27,10),('zz',15,8),('zz',11,10)):
    if sirve(x,y) and (x,y) not in AR: c(S[t],x,y)
# between four trees the ground is in deep shade, the same whatever their tones; at the edge of the wood it is lawn
PIES={(x,y) for x,y,_ in ARB}; BAJO_=lambda x,y:(x,y) in PIES or y>=H-1 and any((x,y-2*k) in PIES for k in(1,2)) or x<0 or x>W
for x,y in PIES:
    for lado in(-1,1):
        if BAJO_(x+2*lado,y) and BAJO_(x,y+2) and BAJO_(x+2*lado,y+2):
            m.im.paste((38,98,62,255),(int(x*16-(16 if lado<0 else 0)),int(y*16+2),int(x*16+(0 if lado<0 else 16)),int(y*16+16)))
for x,y,_ in ARB: m.cosa((ROMF if fresco(x,y) else ROMT)['grande'],x-2,y+1-3,pie=y+1)
FL=[T(103,83),T(104,83),T(103,84),T(104,84),T(105,84),T(106,83),T(106,84),T(105,83)]; r=np.random.default_rng(11); puesto=set(REP) if VS else set()
def suelto(x,y,b):
    if sirve(x,y) and (x,y) not in AR and (x,y+1) not in AR|OCU and (x,y) not in puesto: m.p(b,x,y); puesto.add((x,y))
if VS in(13,14,15,16):
    for x,y,b in {16:[(18,14,FL[0]),(21,14,FL[5]),(19,11,FL[7]),(17,15,FL[6]),(15,13,FL[7]),(14,15,FL[2]),(21,15,T(81,71))],13:[(21,14,FL[0]),(16,15,FL[5]),(20,15,T(81,71))],14:[(21,15,FL[0]),(16,15,FL[5]),(17,16,T(82,71))],15:[(20,15,FL[0]),(16,14,FL[5]),(17,15,T(82,71))]}[VS]: suelto(x,y,b)
if VS==11:                                              # what gathers at a bank: flowers in the shelter of the bends, stones fallen at the foot, tufts on the edge
    for x,y,b in ((17,15,FL[0]),(18,15,FL[5]),(21,14,FL[0]),(21,15,T(81,71)),(14,16,FL[6]),(15,16,T(82,71)),(17,13,FL[7]),(20,12,T(81,71))): suelto(x,y,b)
base_=nd.binary_dilation(~libre|P2|PC,np.ones((3,3)))
for _ in range(200):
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

def corre(a,hierba=True):
    v={a}; pl=[a]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if not(0<=q[0]<W and 0<=q[1]<H) or q in v or not pas(q) or (not hierba and HI[q[1],q[0]]): continue
            if q in REP and not(q[0]==x and q[1]==y+1): continue            # a jump is only taken downwards
            if (x,y) in REP and q!=(x,y+1): continue
            v.add(q); pl.append(q)
    return v
if __name__=='__main__':
    print('mal puesto',MAL)
    S0,N0=(15,27),(17,0); v=corre(S0)
    print('sube con hierba',N0 in v,'| sube sin hierba',N0 in corre(S0,False),'| baja sin hierba',S0 in corre(N0,False),'| rincón',(24,20) in v)
    print('claro de Abedul libre:',all(pas((x,y)) and not HI[y,x] for x in range(10,15) for y in range(17,21)),[(x,y) for x in range(10,15) for y in range(17,21) if not pas((x,y)) or HI[y,x]],'jugador',[pas((x,y)) for x in(15,16) for y in range(20,28)].count(False))
    print('salida norte',[x for x in range(W) if (x,0) in v],'sur',[x for x in range(W) if (x,27) in v])
    im=m.im.convert('RGB'); im.resize((W*48,H*48),0).save('/tmp/m/n2.png')
    im.save('/tmp/m/n2x1.png')
    from map_rules_check import revisar; TV=TI.copy()
    for x_,y_ in REP|set(LADO): TV[y_,x_]='pie'                # the bank of the jump is rock too
    revisar(dict(globals(),TI=TV),ruta=True)
