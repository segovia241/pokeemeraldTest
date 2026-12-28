# compila2.py : the five maps of the standard as tilesets that share all the palettes of nature: R Route 101, L Littleroot, A Route 102, B Route 103, and Oldale in four parts M N S Z.
import numpy as np,pickle,itertools,re
import sys; sys.path[:0]=['/tmp/rz']
from pals import *; from capas import capas; from viejos import NEW,OLD
from PIL import Image
P_=lambda n:pickle.load(open(f'/tmp/rz/{n}.pk','rb'))
R1=P_('ruta2'); L1=P_('raiz9'); SD={k:P_('std_'+k) for k in 'OABCP'}; NAT=P_('nat')['PAL']['R']; VO={k:P_('v_'+k) for k in 'OAB'}
import os; EXT=tuple(int(v) for v in os.environ.get('EXT','10').split(',') if v); EC=float(os.environ.get('EC','.5')); PM=float(os.environ.get('PM','.5')); UM1=float(os.environ.get('UM1','.7')); UM2=float(os.environ.get('UM2','3')); SAL=os.environ.get('SAL','/tmp/rz/compilado.pk')
UD=float(os.environ.get('UD','7')); MB=dict(HI=2,JUMP=59,AGUA=21,PUERTA=105); LIM=1008; SO=6; LAT=8
t5=lambda c:tuple(int(v) for v in c)
# ---------------------------------------------------------------- the trees: one palette, two tones
com=[]; par={}
for n in OLD:
    a,m=OLD[n]; c,p=NEW[n,'c'],NEW[n,'p']
    for y,x in zip(*np.where(m)):
        k=(t5(c[y,x]),t5(p[y,x])); com.append(k[0]) if k[0]==k[1] else par.__setitem__(k,par.get(k,0)+1)
cu={}; [cu.__setitem__(k,cu.get(k,0)+1) for k in com]; ck=list(cu); CC=km(lab(v8(np.array(ck))),np.array([cu[k] for k in ck],float),3)
near5=lambda C,X5: [t5(X5[((lab(v8(X5))-c)**2).sum(-1).argmin()]) for c in C]
CM=near5(CC,np.array(ck)); pk=list(par); X=np.concatenate([lab(v8(np.array([k[0] for k in pk]))),lab(v8(np.array([k[1] for k in pk])))],1); w=np.array([par[k] for k in pk],float)
K6=km(X,w,6); as_=((X[:,None]-K6[None])**2).sum(-1).argmin(1); c6=near5(K6[:,:3],np.array([k[0] for k in pk])); p6=near5(K6[:,3:],np.array([k[1] for k in pk]))
AB=CM+c6+p6; BA=CM+p6+c6; SW=np.array([0,1,2,3]+[10+i for i in range(6)]+[4+i for i in range(6)]); FIJO={}
for k,i in zip(pk,as_): FIJO[k[0]]=4+i; FIJO.setdefault(k[1],10+i); FIJO[k[1]]=10+i
for k in ck: FIJO[k]=1+int(((lab(v8(np.array(k)))-lab(v8(np.array(CM))))**2).sum(-1).argmin())
ARBOL=set(FIJO)
# ---------------------------------------------------------------- cells
Q=[np.s_[:8,:8],np.s_[:8,8:],np.s_[8:,:8],np.s_[8:,8:]]
def celda(c,at):
    b,t,tipo,walk=c; bq=[];tq=[]
    for q in Q:
        T=t[q]; full=(T[...,0]>=0).all(); tq.append(T if (T[...,0]>=0).any() else None); bq.append(None if full and tipo==1 else b[q])
    return dict(q=bq+tq,at=at|(tipo<<12))
CEL={}; COL={}
for d_ in(R1,L1): d_['pas']-={(a,b) for x,y,_ in d_['ARB'] for a in(x-1,x) for b in(y-1,y)}
def alcance(pas,s):
    v={s}; pl=[s]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in pas and q not in v: v.add(q); pl.append(q)
    return v
R1['pas']=R1['pas']|{(10,10)}                                      # plain grass that was solid
RP=alcance(R1['pas'],(15,27)); REP=set(R1['REP'])-set(R1['OCU'])
for (x,y),c in capas(R1).items():
    c[3]=(x,y) in RP; at=MB['HI'] if R1['HI'][y,x] and (x,y) in RP else MB['AGUA'] if R1['WA'][y,x] else MB['JUMP'] if (x,y) in REP else 0
    CEL['R',x,y]=celda(c,at); COL['R',x,y]=(3<<12|1<<10) if (x,y) in REP else 3<<12 if (x,y) in RP else 1<<12 if R1['WA'][y,x] and (x,y) not in R1['OCU'] else 1<<10
LP=alcance({(x-4,y) for x,y in L1['pas'] if 4<=x<36 and y<29},(13,0)); LD=[(dx-4,dy) for *_,dx,dy in L1['CASAS']]
for (x,y),c in capas(L1,4,0,32,29).items():
    ok=(x,y) in LP; wa=L1['WA'][y,x+4]; CEL['L',x,y]=celda(c,MB['PUERTA'] if (x,y) in LD else MB['AGUA'] if wa else 0); COL['L',x,y]=1<<10 if (x,y) in LD else 3<<12 if ok else 1<<12 if wa and (x+4,y) not in L1['OCU'] else 1<<10
OD=sorted(SD['O']['PUERTA'])
def std(k,d):
    vb=np.zeros((d['H'],d['W']),int) if k=='P' else VO['B' if k=='C' else k]['at'].astype(int)&255; vb=vb.copy(); out={}
    if k=='A': vb[:,7][np.isin(vb[:,7],(98,99,160))]=0       # Petalburg is joined to it: no way out through a warp
    for (x,y),v in d.get('SP',{}).items(): vb[y,x]=v
    for (x,y),c in capas(d).items():
        ok=(x,y) in d['pas']; wa=d['WA'][y,x]; sp=int(vb[y,x]) if vb[y,x] in(98,99,160) else 0; rep=(x,y) in d['REP']; puerta=(x,y) in d['PUERTA']
        at=MB['PUERTA'] if puerta else sp or (MB['HI'] if d['HI'][y,x] and ok else MB['AGUA'] if wa else MB['JUMP'] if rep else 0)
        out[x,y]=(celda(c,at),1<<10 if puerta else (3<<12|1<<10) if rep else 3<<12 if ok else 1<<12 if wa and (x,y) not in d['OCU'] else 1<<10)
    return out
for k in 'OABP':
    for (x,y),(c,q) in std(k,SD[k]).items(): CEL[k,x,y]=c; COL[k,x,y]=q
CUEVA=[std('C',SD['C'])[42,y][0] for y in(10,11)]
labs=open('/tmp/base/include/constants/metatile_labels.h').read()
for c,n in zip(CUEVA,('Top','Bottom')): c['at']=c['at']&~255|int(VO['B']['raw'][2][int(re.search(rf'METATILE_KuroniaRoute103_Cave_{n}\s+(0x\w+)',labs)[1],16)])&255
print('cueva hace',[c['at']&255 for c in CUEVA]); CEL['B',-1,10],CEL['B',-1,11]=CUEVA            # the cave, once it is open: only scripts put it on the map
dim=dict(P=(38,30),R=(35,28),L=(32,29),O=(38,34),A=(61,27),B=(82,28))
def T_(k,x,y):
    if x<0: return {'B'}
    if k=='R': return {'R'}|({'Z'} if y<SO and 5<=x<=31 else set())|({'L'} if y>=28-SO and 2<=x<=33 else set())
    if k=='L': return {'L'}|({'R'} if y<SO else set())
    if k=='P': return {'P'}|({'A'} if x>=38-LAT and 8<=y<=27 else set())
    if k=='A': return {'A'}|({'P'} if x<LAT else set())|({'N'} if x>=dim['A'][0]-LAT and 8<=y<=23 else set())
    if k=='B': return {'B'}|({'M'} if y>=dim['B'][1]-5 and 2<=x<=29 else set())
    return ({'M'} if y<=20 and 5<=x<=35 else set())|({'N'} if 10<=y<=25 and x<=35 else set())|({'S'} if y>=15 and 4<=x<=35 else set())|({'Z'} if y>=22 and 5<=x<=33 else set())|({'R'} if y>=28 and 5<=x<=31 else set())|({'B'} if y<5 and 8<=x<=35 else set())|({'A'} if x<LAT and 11<=y<=26 else set())
for (k,x,y),c in CEL.items(): c['T']=frozenset(T_(k,x,y))
FUERA=[key for key,c in CEL.items() if not c['T']]; CEL={key:c for key,c in CEL.items() if c['T']}; print('casillas que nunca se ven',len(FUERA))
# ---------------------------------------------------------------- palettes
def cols(a): m=a[...,0]>=0; return a[m]
IM=lambda n:np.array(Image.open(f'/tmp/kt/mg/casas/{n}.png').convert('RGBA'))
EDIF={'L':[(178-64,192,IM('a')),(370-64,224,IM('b')),(158-64,336,IM('lab'))],'O':[(225,224,IM('escaso_tienda')),(390,224,IM('escaso_rojo')),(369,369,IM('escaso_centro')),(182,400,IM('escaso_azul')),(272,432,IM('escaso_arco'))]}
EDIF['P']=SD['P']['CASAS']
def mascara(k,j=None):
    W,H=dim[k]; m=np.zeros((H*16+64,W*16+64),bool)
    for i,(px,py,b) in enumerate(EDIF.get(k,())):
        if j is None or i in j: m[py-b.shape[0]:py,px:px+b.shape[1]]|=b[...,3]>0
    return m[:H*16,:W*16]
MK={k:mascara(k) for k in 'LOP'}
def tiles_de(k,M):
    U={}
    for key,c in CEL.items():
        if key[0]!=k or key[1]<0: continue
        x,y=key[1:]
        for j,a in zip(Q*2,c['q']):
            if a is None: continue
            m=M[y*16:y*16+16,x*16:x*16+16][j]&(a[...,0]>=0)
            if m.sum()>6: U[a[m].tobytes()]=a[m]
    return list(U.values())
TOPE=30; EXP=.45
de_arbol=lambda t: np.mean([tuple(c) in ARBOL for c in t.tolist()])>.97
def lista(f):
    U={}
    for key,c in CEL.items():
        if not f(key): continue
        k,x,y=key; ed=MK[k][y*16:y*16+16,x*16:x*16+16] if k in MK and x>=0 else None
        for j,a in zip(Q*2,c['q']):
            if a is None or ed is not None and ed[j].any(): continue
            t=cols(a)
            if de_arbol(t): continue
            z=np.sort(t[:,0]*1024+t[:,1]*32+t[:,2]).tobytes(); U.setdefault(z,[t,0])[1]+=1
    return [u for u,_ in U.values()],[min(n,TOPE)**EXP for _,n in U.values()]
NC=7
t,w=lista(lambda q:True); print('suelos distintos',len(t)); SL=(1,10,11,3,4,5,0); NS=[list(NAT[i]) for i in SL]       # the palettes of nature are the ones the game already has
def mete(ps,cs):
    p=min(ps,key=lambda p:min(((lab(v8(np.array(p)))-lab(v8(np.array(cs[0]))))**2).sum(-1)))
    for c_ in cs:
        if c_ in p: continue
        L_=lab(v8(np.array(p))); D_=((L_[:,None]-L_[None])**2).sum(-1); D_[np.arange(len(p)),np.arange(len(p))]=1e9
        for q in cs:
            if q in p: D_[p.index(q)]=1e9; D_[:,p.index(q)]=1e9
        i,j=np.unravel_index(D_.argmin(),D_.shape) if len(p)>=15 else (len(p),0)
        if i<len(p): p[i]=c_
        else: p.append(c_)
cam={}
for y,x in zip(*np.where(R1['P2'])):
    for c_,n_ in zip(*np.unique(v5(np.array(R1['base'].convert('RGB'))[y*16:y*16+16,x*16:x*16+16]).reshape(-1,3),axis=0,return_counts=True)): cam[t5(c_)]=cam.get(t5(c_),0)+int(n_)
cam=[c_ for c_ in sorted(cam,key=cam.get)[::-1] if c_[0]>c_[1]][:3]; None
pasto=[t5(v5(np.array(c_))) for c_ in((142,204,120),(160,218,134),(128,188,108))]
print('cesped junto',[all(c_ in p for c_ in pasto) for p in NS],'camino junto',[all(c_ in p for c_ in cam[:2]) for p in NS])
LIBRES=(6,7,8,9,12); COMUN={2:AB,**dict(zip(SL,NS))}; PAL={}
for k in 'LOP':
    t,_=lista(lambda q:q[0]==k); L_=[lab(v8(np.array(p))) for p in [AB]+NS]; mal=[u for u in t if min(np.sqrt(((lab(v8(u))[:,None]-p[None])**2).sum(-1).min(1)).mean() for p in L_)>4]; print('de campo sin buena paleta',k,len(mal),'de',len(t))
    th=tiles_de(k,MK[k]); peso=[1]*len(th); LB=LIBRES+(EXT if k=='P' else ()); fj=[p for i,p in COMUN.items() if i not in LB and i!=2] if k=='P' else NS       # Petalburg does without two of the shared palettes: its buildings need them more
    if k=='P' and os.environ.get('CADA','1')=='1':          # one palette for each building, and one for the things of the field nature's palettes draw badly
        HS=[]
        for _,_,b in EDIF['P']:
            c=v5(b[b[...,3]>0][:,:3]); u,n=np.unique(c,axis=0,return_counts=True); K=km(lab(v8(u)),n**EC,15,it=40); HS.append(sorted({t5(u[((lab(v8(u))-q)**2).sum(-1).argmin()]) for q in K}))
        if EXT: HS+=agrupa(mal,[1]*len(mal),len(EXT),seeds=16,it=25,fijas=fj+HS)[0]
        PAL[k]={**COMUN,**dict(zip(LB,HS))}; print('una paleta por edificio'); continue
    th+=mal; peso+=[PM if k=='P' else 1]*len(mal); HS,_,e=agrupa(th,peso,len(LB),seeds=10 if k!='P' else 24,it=25,fijas=fj); print('edificios',k,'error',round(e,2)); PAL[k]={**COMUN,**dict(zip(LB,HS))}
for z in 'MNSZ': PAL[z]=PAL['O']
del PAL['O']
# the house of Petalburg that is seen from Route 102: the palettes that draw it are also the route's
usa={}; LP_={i:lab(v8(np.array(p))) for i,p in PAL['P'].items()}
for key,c in CEL.items():
    if key[0]!='P' or 'A' not in c['T']: continue
    x,y=key[1:]; ed=MK['P'][y*16:y*16+16,x*16:x*16+16]
    for j,a in zip(Q*2,c['q']):
        if a is None or not ed[j].any(): continue
        L_=lab(v8(cols(a))); i=min(LP_,key=lambda i:np.sqrt(((L_[:,None]-LP_[i][None])**2).sum(-1).min(1)).mean()); usa[i]=usa.get(i,0)+1
DE_P=[i for i in LIBRES if usa.get(i,0)>1]; [DE_P.append(i) for i in(5,10) if usa.get(i,0)>1 and 0]; print('casa vista desde la ruta',usa,DE_P)
for k in 'RAB':
    f_=DE_P if k=='A' else []; t,w=lista(lambda q:q[0]==k); X_,_,e=agrupa(t,w,5-len(f_),fijas=[AB]+NS+[PAL['P'][i] for i in f_],seeds=4); print('propias',k,'error',round(e,2)); PAL[k]={**COMUN,**{i:PAL['P'][i] for i in f_},**dict(zip([i for i in LIBRES if i not in f_],X_))}
# ---------------------------------------------------------------- tiles
class Juego:
    def __init__(s,n): s.n=n; s.tiles={0:np.zeros((8,8),np.uint8)}; s.busca={}; s.meta={}; s.mb={}; s.res=set(range(LIM,1024))
    def pon(s,i,a):
        assert i not in s.tiles or (s.tiles[i]==a).all(),(s.n,i); s.tiles[i]=a
        for fl,v in((0,a),(1,a[:,::-1]),(2,a[::-1]),(3,a[::-1,::-1])): s.busca.setdefault(v.tobytes(),(i,fl))
J={k:Juego(k) for k in 'MNSZABRLP'}
LABP={k:{i:lab(v8(np.array(p))) for i,p in PAL[k].items()} for k in PAL}
MEM={}; ERR=[]
def codifica(a,permit):
    """picture -> palette, indices, error"""
    ky=(a.tobytes(),permit); 
    if ky in MEM: return MEM[ky]
    k,ps=permit; m=a[...,0]>=0; c=a[m]; L=lab(v8(c)); best=None
    for i in ps:
        if PAL[k][i] is BA: continue
        d=((L[:,None]-LABP[k][i][None])**2).sum(-1); ix=d.argmin(1)+1
        if PAL[k][i] is AB: ix=np.array([FIJO.get(tuple(q),z) for q,z in zip(c.tolist(),ix)]); er=np.sqrt(d[np.arange(len(ix)),ix-1])
        else: er=np.sqrt(d.min(1))
        s=(er**1.5).mean()
        if best is None or s<best[0]: best=(s,i,ix,er)
    s,i,ix,er=best; o=np.zeros((8,8),np.uint8); o[m]=ix; MEM[ky]=(i,o,er); return MEM[ky]
def coloca(o,pal,T):
    """an entry of the tilemap whose tile has the same number in every tileset of T"""
    if not o.any(): return 0
    ba=pal==2 and all(PAL[k].get(0) is BA for k in T)
    alt=[(o,pal)]+([(SW[o].astype(np.uint8)*(o>0),0)] if ba else [])
    for v,p in alt:
        b=v.astype(np.uint8).tobytes(); f=[J[k].busca.get(b) for k in T]
        if f[0] is not None and all(x==f[0] for x in f): return f[0][0]|f[0][1]<<10|p<<12
    for v,p in alt:                                        # already in some of them: the same number if it is free in the rest
        b=v.astype(np.uint8).tobytes()
        for k in T:
            q=J[k].busca.get(b)
            if q and all(q[0] not in J[z].tiles and q[0] not in J[z].res or J[z].busca.get(b)==q for z in T):
                for z in T:
                    if q[0] not in J[z].tiles: J[z].pon(q[0],J[k].tiles[q[0]])
                return q[0]|q[1]<<10|p<<12
    if list(T)==['P']:                                     # Petalburg is full to the brim: two tiles nobody can tell apart are one
        C=np.concatenate([[[0,0,0]],lab(v8(np.array(PAL['P'][pal])))]); X=C[o]; m=o>0; n0,V=VARI['P']
        for n,t in list(J['P'].tiles.items())[n0:]: V+=[(n,fl,v) for fl,v in((0,t),(1,t[:,::-1]),(2,t[::-1]),(3,t[::-1,::-1]))]
        VARI['P']=(len(J['P'].tiles),V); mejor=None
        for n,fl,v in V:
            if ((v>0)!=m).any() or v.max()>=len(C): continue
            e=np.sqrt(((X-C[v])**2).sum(-1))[m]; e=max(e.mean(),e.max()/8)
            if e<(UM1 if pal in EDP else UM2) and (mejor is None or e<mejor[0]): mejor=(e,n,fl)
        if mejor: JUNTOS.append(mejor[0]); return mejor[1]|mejor[2]<<10|pal<<12
    for i in (ORDEN if len(T)>1 else ORDEN[::-1]):
        if all(i not in J[k].tiles and i not in J[k].res for k in T): break
    else:
        FALTA.append((tuple(T),o,pal))
        k=T[0]; best=None; C=np.concatenate([[[0,0,0]],lab(v8(np.array(PAL[k][pal])))])[o]; m=o>0
        for n,t in J[k].tiles.items():                     # full: the likest piece there is
            if any(n not in J[z].tiles or (J[z].tiles[n]!=t).any() for z in T): continue
            for fl,v in((0,t),(1,t[:,::-1]),(2,t[::-1]),(3,t[::-1,::-1])):
                z=v>0
                if v.max()>len(PAL[k][pal]): continue
                D=np.concatenate([[[0,0,0]],lab(v8(np.array(PAL[k][pal])))])[v]; e=np.sqrt(((C-D)**2).sum(-1))[m&z].sum()/m.sum()+(z!=m).sum()
                if best is None or e<best[0]: best=(e,n,fl)
        PARECIDO.append((round(float(best[0]),1),''.join(T))); return best[1]|best[2]<<10|pal<<12
    for k in T: J[k].pon(i,o.astype(np.uint8))
    return i|pal<<12
VARI={'P':(0,[])}; EDP=LIBRES+EXT; JUNTOS=[]; ORDEN=list(range(1,LIM)); FALTA=[]; PARECIDO=[]

# plain water: four tiles at the same place in every tileset that has water, because they move
from collections import Counter
cw=Counter()
for key,c in CEL.items():
    if c['at']&255==21 and all(q is not None for q in c['q'][:4]): cw[b''.join(q.astype(np.int16).tobytes() for q in c['q'][:4])]+=1
liso=[np.frombuffer(b,np.int16).reshape(4,8,8,3) for b,n in cw.most_common(1)]; print('agua lisa',[n for _,n in cw.most_common(5)])
def permitidas(T):
    ks=sorted(T); ref=ks[0]; return (ref,tuple(i for i in PAL[ref] if all(PAL[k].get(i)==PAL[ref][i] for k in ks)))
def entrada(a,T,cab=None):
    pm=permitidas(T); p,o,er=codifica(a,pm); ERR.append((er.mean(),sorted(T),cab)); return coloca(o,p,sorted(T))
def dos(a,T,cab):
    """a picture two palettes draw better than one: the second tile goes over the first"""
    pm=permitidas(T); p,o,er=codifica(a,pm)
    if er.mean()<4.5: return entrada(a,T,cab),0
    k,ps=pm; m=a[...,0]>=0; L=lab(v8(a[m])); D={i:np.sqrt(((L[:,None]-LABP[k][i][None])**2).sum(-1)) for i in ps if PAL[k][i] is not BA}
    s,i,j=min((np.minimum(D[i].min(1),D[j].min(1)).mean(),i,j) for i in D for j in D if i!=j)
    if s>er.mean()*(.92 if 'P' in T else .7): return entrada(a,T,cab),0
    di,dj=D[i].min(1),D[j].min(1); o1=np.zeros((8,8),np.uint8); o2=o1.copy(); o1[m]=D[i].argmin(1)+1; z=np.where(dj<di,D[j].argmin(1)+1,0); o2[m]=z
    ERR.append((s,sorted(T),cab)); return coloca(o1,i,sorted(T)),coloca(o2,j,sorted(T))
ID={}
MEDIOS='RLABP'; AG=300; ADO=[codifica(a.astype(np.int16),permitidas(set(MEDIOS))) for a in liso[0]]
for z in MEDIOS:
    for j,(p,o,er) in enumerate(ADO): J[z].tiles[AG+j]=o; J[z].busca[o.tobytes()]=(AG+j,0)
for k,f in (('O',498),('A',498),('B',498)):                 # the numbers that used to be flowers stay out of use only in Oldale, whose animation remains
    if k=='O':
        for z in 'MNSZ': J[z].res|=set(range(498,512))
METALIB=lambda T,ini=0:next(i for i in itertools.chain(range(ini,1024)) if all(i not in J[k].meta for k in T))
orden=sorted(CEL,key=lambda k:(-len(CEL[k]['T']),k))
def resuelve(key,ini=0):
    c=CEL[key]; T=c['T']; at=c['at']; q=c['q']
    if at&255==21 and all(a is not None for a in q[:4]) and b''.join(a.astype(np.int16).tobytes() for a in q[:4])==liso[0].tobytes() and T<=set(MEDIOS): e=[AG+j|ADO[j][0]<<12 for j in range(4)]+[entrada(a,T,key) if a is not None else 0 for a in q[4:]]
    else:
        lo=[];hi=[]
        for a,b in zip(q[:4],q[4:]):
            if a is not None and b is None and at>>12==1: x,y=dos(a,T,key); lo.append(x); hi.append(y)
            elif key[0]=='P' and b is not None and at>>12==1 and codifica(b,permitidas(T))[2].mean()>UD: x,y=dos(np.where(b>=0,b,a) if a is not None else b,T,key); lo.append(x); hi.append(y)      # nobody walks there: both layers are one picture
            else: lo.append(entrada(a,T,key) if a is not None else 0); hi.append(entrada(b,T,key) if b is not None else 0)
        e=lo+hi
    de=(tuple(e),at); f=[J[z].mb.get(de) for z in T]; TT=set(T)|(set('MNSZ') if key[0]=='O' else set())
    if key[1]>=0 and f[0] is not None and all(x==f[0] for x in f) and all(f[0] in J[z].meta for z in TT): i=f[0]
    else:
        i=METALIB(TT,ini)
        for z in T: J[z].meta[i]=de; J[z].mb.setdefault(de,i)
        for z in TT-set(T): J[z].meta[i]=((0,)*8,at)     # the other parts know its behaviour, never its picture
    ID[key]=i
doors=[('L',)+d for d in LD]+[('O',)+d for d in OD]+[('P',)+d for d in sorted(SD['P']['PUERTA'])]
for key in doors: resuelve(key)
for key in (('B',-1,10),('B',-1,11)): resuelve(key,512)
for key in orden:
    if key not in ID: resuelve(key)
for k,x,y in FUERA:
    x2=x+(2 if x<10 else -2)
    while (k,x2,y) in FUERA: x2+=2 if x<10 else -2
    ID[k,x,y]=ID[k,x2,y]
CU=(ID['B',-1,10],ID['B',-1,11])
print('tiles',{k:len(j.tiles) for k,j in J.items()},'metatiles',{k:len(j.meta) for k,j in J.items()},'cueva',CU)
print('cumbre',[(round(float(e),1),c) for e,t,c in ERR if c==('P',15,0)]); print('juntados',len(JUNTOS)); print('no caben',Counter(t for t,_,_ in FALTA),'parecidos',sorted(PARECIDO)[-8:])
E_=np.array([e[0] for e in ERR]); print('error por tile: medio %.2f, 99%% bajo %.1f'%(E_.mean(),np.percentile(E_,99)),[(round(float(a),1),b,c) for a,b,c in sorted(ERR,key=lambda t:-t[0])[:8]])
pickle.dump(dict(PAL=PAL,J={k:(j.tiles,j.meta) for k,j in J.items()},ID=ID,COL=COL,dim=dim,AG=(AG,{z:[(p,o) for p,o,_ in ADO] for z in MEDIOS},liso[0]),LD=LD,CU=CU),open(SAL,'wb'))
