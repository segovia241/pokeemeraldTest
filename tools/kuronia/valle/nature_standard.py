"""The standard of nature: every map of Hoenn is painted with these pieces and these rules. ESTANDAR_NATURALEZA.md says it in words.

    m=Mundo(W,H, tierra=mask, alturas=[mask..], camino=mask, hierba=mask, saltos=[(y,x0,x1)], escaleras=[(x,y,w)], casas=[(png,px,py)], ...); m.pinta()
"""
import os
os.environ.setdefault('ESTACION','verano'); os.environ.setdefault('PIEDRA','C2')
from magiscarf_painter import *
from scipy import ndimage as nd
def tinte(a,m):
    o=a.copy()
    for k,v in m.items(): o[(a[...,:3]==k).all(-1)&(a[...,3]>0),:3]=v
    return o
piedra()
P_[:]=tinte(P_,{(131,200,126):(142,204,120),(149,216,145):(160,218,134),(124,186,119):(128,188,108),(73,184,85):(96,176,84),(137,136,82):(88,128,70),(182,199,131):(150,186,104),(161,176,106):(116,158,84),
 (59,159,198):(70,166,208),(86,175,209):(104,190,220)})
P_[88*16:90*16,119*16:120*16]=np.concatenate([P_[51*16:52*16,89*16:90*16]]*2)
z_=P_[88*16:92*16,74*16:75*16]; z_[...,:3]=(z_[...,:3]*.28+np.array((244,222,158))*.72).astype(np.uint8)
LIP=(88,128,70,255); CESPED=T(72,88)
abre=lambda k,t:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/trees_light/{k}_{t}.png').convert('RGBA')
ARBOL={t:abre('grande',t) for t in 'cp'}; DEBAJO={t:abre('debajo',t) for t in 'cp'}; PINO={t:abre('fino',t) for t in 'cp'}
CAJA=Image.open
PIEZAS=dict(roca=T(87,67),roca2=T(87,68),rocon=T(85,67,2,2),rocon2=T(81,67,2,2),rocon3=T(83,67,2,2),aguja=T(88,67,1,2),aguja2=T(89,67,1,2),tronco=T(82,98,3,1),tocon=T(4,29,2,2),cartel=T(103,75,1,2),
 rosa=T(109,69,1,2),violeta=T(109,67,1,2),rosas=T(106,69,3,2),violetas=T(106,67,3,2),mata=T(103,73,1,2),mata_r=T(103,69,1,2),mata_v=T(103,67,1,2),banco=T(110,67,2,2),
 mar1=T(81,69,2,2),mar2=T(83,69,2,2),mar3=T(85,69,2,2),mar_r=T(87,69),mar_r2=T(87,70),mar_a=T(88,69,1,2),mar_a2=T(89,69,1,2),nenufar=T(108,83))
FLOR=[T(103,83),T(104,83),T(103,84),T(104,84),T(105,84)]; MATA=[T(105,83),T(106,83),T(106,84)]; GUIJA=[T(81,71),T(82,71),T(84,71)]; SETA=[T(107,83),T(107,84)]
def banco(k):
    a,b=np.array(T(39+k,78)),np.array(T(39+k,79)); return Image.fromarray(np.concatenate([a[2:10],b[8:16]]))
def cabo(izq):
    a=np.array(banco(0) if izq else banco(2).transpose(0)); a[:,12:]=np.array(banco(1))[:,12:]
    for i,t in enumerate((9,6,5,4,3,3,2,2,2,2,3,3)):
        ro=np.where((a[:,i,3]>200)&(a[:,i,0]>a[:,i,1]))[0]; lleno=a[ro[0],i].copy()
        for j in range(16):
            if j<t: a[j,i]=0
            elif (a[j,i,3]<200 or a[j,i,1]>=a[j,i,0]) and j<ro[-1]: a[j,i]=lleno
        a[t:t+(2 if i>1 else 1),i]=LIP
    o_=Image.fromarray(a); return o_ if izq else o_.transpose(0)
def repisa(n):
    """a ledge of n cells: a whole bank with round ends, never less than three cells"""
    assert n>=3; o_=Image.new('RGBA',(n*16,16))
    for k in range(1,n-1): o_.paste(banco(1),(k*16,0))
    o_.paste(cabo(True),(0,0)); o_.paste(cabo(False),(n*16-16,0)); return o_
def dos(M):
    """only what is two cells wide in both directions"""
    o=np.zeros_like(M)
    q=M[:-1,:-1]&M[1:,:-1]&M[:-1,1:]&M[1:,1:]; o[:-1,:-1]|=q; o[1:,:-1]|=q; o[:-1,1:]|=q; o[1:,1:]|=q; return o
def senda(M,puede,minimo=6):
    """a path without cells hanging by a corner nor crumbs"""
    M=dos((M|nd.binary_closing(np.pad(M,3),np.ones((3,3)))[3:-3,3:-3])&puede)
    for _ in range(6):
        n=0
        for y in range(M.shape[0]-1):
            for x in range(M.shape[1]-1):
                q=M[y:y+2,x:x+2]
                if q.sum()==2 and q[0,0]==q[1,1]:
                    v=((0,1),(1,0)) if q[0,0] else ((0,0),(1,1))
                    if all(puede[y+a,x+b] for a,b in v): M[y:y+2,x:x+2]=1; n=1
                    else: a,b=((1,1) if q[1,1] else (1,0)); M[y+a,x+b]=0; n=1
        for y in range(1,M.shape[0]-1):                    # two patches that share one cell: a neck, opened on both sides
            for x in range(1,M.shape[1]-1):
                if M[y,x] and M[y-1,x] and M[y+1,x] and M[y,x-1] and M[y,x+1]:
                    for a,b in((1,1),(1,-1)):
                        if not M[y+a,x+b] and not M[y-a,x-b]:
                            for v in((y+a,x+b),(y-a,x-b)):
                                if puede[v]: M[v]=1; n=1
        M=dos(M)
        if not n: break
    l,k=nd.label(M)
    for i in range(1,k+1):
        z=l==i
        if z.sum()<minimo and not(z[0].any() or z[-1].any() or z[:,0].any() or z[:,-1].any()): M[z]=0
    return M
PLANAS=set(); COPAS={}                                               # pieces that lie flat on the ground; umbrellas, and which of their cells has the pole
def escalon(cx):
    """a column of the rock stairs (28 Dec 2026): the sheet's drawing with the four tones of the cliff beside it, so that every step comes out the same in the
    game; its lines are whole, and nothing of its cast shadow falls on the grass, where it turned blue"""
    a=np.array(T(cx,71,1,3)); g=RGBA[71*16:74*16,cx*16:cx*16+16].astype(int); v=g[...,:3].sum(-1); CLA,MED,_,OSC=PIEDRAS['C2'][:4]
    pel=np.zeros((48,16),bool); pel[9:47,{60:slice(11,16),61:slice(0,16),62:slice(0,5)}[cx]]=1; raya=np.zeros((48,16),bool); raya[[9,14,19,25,30,35,40,44,45,46]]=1; canto=np.zeros((48,16),bool); canto[[13,18,24,29,34,39,43]]=1
    ne=(v<=215)&(g[...,3]>200); a[ne,:3]=(104,76,72)                      # the darkest of the sides
    a[pel&(v>=430),:3]=CLA; a[pel&canto&(v>=330),:3]=MED; a[pel&raya,:3]=OSC; a[pel&raya,3]=255
    if cx!=61: a[9,:][pel[9]&(v[9]>300),:3]=MED
    a[44:46][pel[44:46],:3]=(146,106,86); a[8:][(~pel[8:])&(g[8:,:,3]<200)]=0; a[47]=0; return Image.fromarray(a)
class Mundo(Mapa):
    def __init__(s,W,H,sem=11,tierra=None,alturas=(),camino=None,hierba=None,saltos=(),escaleras=(),casas=(),arboles=(),pinos=(),cosas=(),mar=(),cuevas=(),huerto=(),tono=None,libre=(),flores=1.,sigue=True,firme=(),playa=None,fondo=None,puentes=(),llano=None):
        super().__init__(W,H,sem=sem); Z=np.zeros((H,W),bool); s.__dict__.update(tierra=~Z if tierra is None else tierra,alturas=alturas,camino=Z if camino is None else camino,hierba=Z if hierba is None else hierba,saltos=saltos,escaleras=escaleras,casas=casas,
            arboles=list(arboles),pinos=list(pinos),cosas=cosas,mar=mar,cuevas=cuevas,huerto=huerto,tono=tono or (lambda x,y:False),flojo=set(libre),sigue=sigue,firme=set(firme),flores=flores); s.mal=[]; s.playa=Z if playa is None else playa&~s.tierra; s.fondo=fondo; s.puentes=puentes; s.llano=Z if llano is None else llano
    def hazlo(s):
        W,H=s.W,s.H; Y_,X_=np.mgrid[0:H,0:W]; PL=s.playa; WA=s.WA=~s.tierra&~PL
        for y in range(H):
            for x in range(W): s.p(T(89,51),x,y)
        if s.fondo is not None and not s.MAR: s.nivel(s.fondo,False,0,119,lambda x,y:92)
        if WA.any() and (not s.MAR or s.llano.any()): s.nivel((s.llano|nd.binary_dilation(s.tierra&nd.binary_dilation(s.llano,np.ones((3,3)),2),np.ones((3,3)))) if s.MAR else nd.binary_dilation(s.tierra|PL,np.ones((3,3)),2 if PL.any() else 1)|s.llano,False,0,119,lambda x,y:88)
        if PL.any(): s.arena()
        if s.MAR=='claro': s.bajo()
        cerca=nd.binary_dilation(WA,np.ones((3,3)))&~nd.binary_dilation(PL,np.ones((3,3))); tip={}; s.orilla=set()
        for k,M in enumerate([s.tierra,*s.alturas]):
            tip.update(s.nivel(M,False,39,72,(lambda x,y:84 if cerca[y,x] else 76) if k==0 else None))
            if k==0: s.orilla={q for q,t in tip.items() if t in('lado','canto')}      # the thin rim of the water can be stepped on: one lands there
            else: s.orilla-={(x,y) for x,y in s.orilla if M[y,x]}
        if PL.any(): cp=nd.binary_dilation(PL,np.ones((3,3))); s.orilla={(x,y) for x,y in s.orilla if not cp[y,x]}      # a cliff over the sand is not a step
        s.orilla-=s.firme                                                # rims one cannot step on, where the grass must be crossed
        TI=s.TI=np.array([[tip.get((x,y),'agua') for x in range(W)] for y in range(H)],dtype='<U6'); seco=nd.binary_erosion(PL|s.tierra,np.ones((3,3)),border_value=1); TI[PL&(TI=='agua')&seco]='suelo'; TI[PL&(TI=='agua')]='orilla'; s.libre=TI=='suelo'; s.ARENA=PL&s.libre; esc=s.esc=set(); OCU=s.OCU=set(); PARED=s.PARED=set()
        for x,y,w in s.escaleras:                                        # steps: x,y the top left corner, w cells wide, three rows
            for i in range(w):
                s.p(escalon(60 if i==0 else 62 if i==w-1 else 61),x+i,y); esc.update((x+i,y+j) for j in range(3))
        s.PU=set()
        for x,y0,y1 in s.puentes:                                        # wooden bridge, three wide, rows y0 to y1
            for y in range(y0,y1+1): s.p(T(114,126 if y==y0 else 128 if y==y1 else 127,3,1),x,y); s.PU.update((x+i,y) for i in range(3))
        esc|=s.PU
        for x,y in s.cuevas: s.p(T(39,70,3,2),x-1,y-1)
        for b,px,py in s.casas:
            a=np.array(b)[...,3]>0; arco=b.size==(64,50)                      # one walks under an arch: only its feet are solid
            for y in range(H):
                if arco and y!=(py-1)//16: continue
                for x in range(W):
                    y0,x0=y*16-(py-b.height),x*16-px; z=a[max(y0,0):max(y0+16,0),max(x0,0):max(x0+16,0)]
                    if z.sum()>90: PARED.add((x,y))
        CS=np.array([[(x,y) in PARED for x in range(W)] for y in range(H)]); ES=np.array([[(x,y) in esc for x in range(W)] for y in range(H)])
        s.P2=senda(dos(s.camino&(s.libre|CS|ES))&(s.libre|CS),s.libre|CS); s.HI=dos(s.hierba&s.libre&~CS&~s.P2)       # the grass gives way to the path
        s.anillo(s.P2|(ES&s.camino),lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True) if 0 else s.anillo(s.P2,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True); s.bloque(s.HI,32,50)
        s.REP=set()
        for y,a,b in s.saltos:
            for x in range(a,b+1): s.p(CESPED,x,y); s.REP.add((x,y))
            s.p(repisa(b-a+1),a,y)
        for x,y in s.huerto: s.p(huerto_(),x,y); s.flojo.add((x,y))
        for b,px,py in s.casas:
            sh=np.array(b)[...,3]>0; q=np.zeros((b.height+8,b.width+14,4),np.uint8)
            for k in range(1,9): v=np.zeros_like(q[...,0],bool); v[k//2:k//2+b.height,k:k+b.width]=sh; q[v]=(40,60,40,80)
            s.im.alpha_composite(Image.fromarray(q),(px,py-b.height)); s.cosa(b,px/16,(py-b.height)/16,pie=py/16)
        # the wood: big trees on their grid of two by two; deep shade between four of them, lawn at the edge
        AR=s.AR=set(); PIES={(x,y) for x,y in s.arboles}
        for x,y in PIES: AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)})
        s.p2=PIES
        hay=lambda x,y:(x,y) in PIES or x<=0 and (x+2,y) in PIES or x>=W and (x-2,y) in PIES or y>=H-1 and s.sigue and ((x,y-2) in PIES or (x,y-1) in PIES)
        junto_=lambda x,y:any(hay(x,y+e) for e in(-1,0,1))
        for x,y in PIES:
            for l in(-1,1):
                if junto_(x+2*l,y) and junto_(x,y+2) and junto_(x+2*l,y+2) or hay(x+2*l,y) and (hay(x+l,y+2) or hay(x+l,y+1) and hay(x+3*l,y+1)): 
                    X=x*16-(16 if l<0 else 0); s.im.paste((38,98,62,255),(X,y*16+2,X+16,y*16+16))
            s.cosa((DEBAJO if hay(x-1,y+2) and hay(x+1,y+2) else ARBOL)['p' if s.tono(x,y) else 'c'],x-2,y-2,pie=y+1)
        for x,y in s.pinos:
            if (x,y) in OCU|AR|esc|PARED or not s.dentro(s.libre,x,y): s.mal.append(('pino',x,y)); continue
            s.cosa(PINO['p' if s.tono(x,y) else 'c'],x,y-2,pie=y+1); OCU.add((x,y))
        s.plano=set()
        for n,x,y in s.cosas:
            b=PIEZAS[n]; w=b.width//16; cs={(x+i,y) for i in range(w)}
            if any(not(0<=a<W and 0<=d<H) or not s.libre[d,a] or s.P2[d,a] or s.HI[d,a] or (a,d) in OCU|AR|esc|PARED|s.REP for a,d in cs): s.mal.append((n,x,y)); continue
            if n in PLANAS: s.im.alpha_composite(b.convert('RGBA'),(x*16,(y+1)*16-b.height)); s.plano|={(x+i,y-j) for i in range(w) for j in range(b.height//16)}; continue      # lies flat: one walks over it
            if n in COPAS:                                   # only the pole is in the way; the canopy, above, covers whoever goes under it
                s.cosa(b.crop((0,0,b.width,b.height-16)),x,y+1-b.height//16,pie=y+2); s.cosa(b.crop((0,b.height-16,b.width,b.height)),x,y,pie=y+1); OCU.add((x+COPAS[n],y)); s.plano|=cs; continue
            s.cosa(b,x,y+1-b.height/16,pie=y+1); OCU|=cs
        for n,x,y in s.mar:
            b=PIEZAS[n]
            if not all(WA[y,min(x+i,W-1)] for i in range(b.width//16)): s.mal.append((n,x,y)); continue
            s.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.update({(x+i,y) for i in range(b.width//16)})
        # flowers, tufts, pebbles and mushrooms: loose, in small families, never on a path, a door or somebody's place
        r=np.random.default_rng(s_:=11); s.puesto=puesto=set(s.REP)
        sirve=lambda x,y:0<=x<W and 0<=y<H-1 and s.libre[y,x] and not s.P2[y,x] and not s.HI[y,x] and not s.ARENA[y,x] and not {(x,y),(x,y+1)}&(AR|OCU|PARED) and not {(x,y),(x,y-1),(x,y-2)}&esc and (x,y) not in puesto|s.flojo
        def pon(x,y,b):
            if sirve(x,y): s.p(b,x,y); puesto.add((x,y)); return 1
            return 0
        k_=W*H/980*s.flores
        for _ in range(int(200*k_)):
            x,y=int(r.integers(1,W-1)),int(r.integers(1,H-1))
            if any(abs(x-a)+abs(y-b)<7 for a,b in puesto): continue
            f=FLOR[int(r.integers(5))]; l=1 if r.random()<.5 else -1
            for i in range(int(r.integers(2,5))): pon(x+i*l,y+(i>1),f)
            pon(x+l,y+1,MATA[int(r.integers(3))])
        junto=nd.binary_dilation(~s.libre|s.P2|CS,np.ones((3,3)))
        for n_,L,lej in ((16,MATA,2),(7,GUIJA,2),(3,SETA,2)):
            n=0
            for _ in range(int(900*k_)):
                x,y=int(r.integers(1,W-1)),int(r.integers(1,H-1))
                if not sirve(x,y) or not junto[y,x] or any(abs(x-a)+abs(y-b)<lej for a,b in puesto): continue
                n+=pon(x,y,L[int(r.integers(len(L)))])
                if n>=n_*k_: break
        s.base=s.im.copy(); s.hojas=[(pie,i,np.array(b),x,y) for pie,i,b,x,y in s.sp]; s.pinta(); return s
    MAR=None                                                             # None: the drowned step; 'liso': one blue; 'claro': lighter water by the shore
    def bajo(s):
        """clear shallow water along the beach, with a soft wavy edge"""
        g=np.array(s.im); H,W=g.shape[:2]; d=nd.distance_transform_edt(~np.kron(s.playa,np.ones((16,16),bool))); yy,xx=np.mgrid[0:H,0:W]
        q=d+2.2*np.sin(xx*np.pi/8)+2.2*np.sin(yy*np.pi/8+1); m=((q<27)|((q<32)&((xx+yy)%2==0)&(yy%2==0)))&np.isin(g[...,:3].astype(int)@(65536,256,1),np.unique(np.array(T(89,51))[...,:3].astype(int).reshape(-1,3)@(65536,256,1))); a=g[...,:3].astype(float)
        c=a*.62+np.array((132,218,214))*.38; g[m,:3]=c[m].astype(np.uint8); s.im=Image.fromarray(g)
    def arena(s):
        """the beach: sand under the foot of the cliffs too, and a darker wet band along the water"""
        S=s.playa|(s.tierra&nd.binary_dilation(s.playa,np.ones((3,3)),2)); s.anillo(S,lambda x,y:T(73,51),72,50,75,50,False)
        g=np.array(s.im); sc=np.unique(np.array(T(73,51))[...,:3].reshape(-1,3),axis=0); es=np.zeros(g.shape[:2],bool)
        for q in sc: es|=(g[...,:3]==q).all(-1)
        es&=np.kron(s.playa,np.ones((16,16),bool)); d=nd.distance_transform_edt(~np.kron(s.WA,np.ones((16,16),bool)))
        b=es&(d<19); g[b,:3]=(g[b,:3]*np.array((.91,.89,.83))).astype(np.uint8); l=es&(d>=19)&(d<22); g[l,:3]=(g[l,:3]*np.array((.96,.95,.92))).astype(np.uint8); s.im=Image.fromarray(g)
    def pasa(s,x,y): return 0<=x<s.W and 0<=y<s.H and ((x,y) in s.esc or s.TI[y,x] in('suelo','esq','orilla') or (x,y) in s.orilla) and (x,y) not in s.OCU|s.AR|s.PARED
def huerto_():
    a=np.zeros((16,16,4),np.uint8); yy,xx=np.mgrid[0:16,0:16]; d=((xx-7.5)/7.6)**2+((yy-8)/6.4)**2; a[d<1]=LIP; a[d<.78]=(204,160,112,255); a[(d<.6)&((xx+yy*2)%5==0)]=(170,124,84,255); return Image.fromarray(a)

def medidas(m,**k):
    from map_rules_check import revisar
    return revisar(dict(W=m.W,H=m.H,P2=m.P2,HI=m.HI,WA=m.WA,libre=m.libre,OCU=m.OCU,PV2=np.zeros((m.H,m.W),bool),puesto=m.puesto,NIV=[(m.tierra,True),*[(a,0) for a in m.alturas]],TI=m.TI,PC=np.array([[(x,y) in m.PARED for x in range(m.W)] for y in range(m.H)]),ARB=[(x,y,'g') for x,y in m.arboles],S=dict(g=ARBOL['c'])),**k)
