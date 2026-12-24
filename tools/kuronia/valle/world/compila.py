# compila.py : Littleroot, Route 101, Oldale (north and south halves), Route 102 and Route 103 as tilesets that agree along their seams.
import numpy as np,pickle,sys,os,itertools
sys.path[:0]=['/tmp/rz']
from pals import *; from capas import capas; from viejos import NEW,OLD,MUNDO
from PIL import Image
P_=lambda n:pickle.load(open(f'/tmp/rz/{n}.pk','rb'))
V={k:P_('v_'+k) for k in 'OAB'}; NK=P_('cuello'); R1=P_('ruta2'); L1=P_('raiz9')
MB=dict(HI=2,JUMP=59,AGUA=21,PUERTA=105)
LIM=1008; SO=6; LAT=8
t5=lambda c:tuple(int(v) for v in c)
# ---------------------------------------------------------------- palettes
com=[]; par={}
for n in OLD:
    a,m=OLD[n]; c,p=NEW[n,'c'],NEW[n,'p']
    for y,x in zip(*np.where(m)):
        k=(t5(c[y,x]),t5(p[y,x]))
        if k[0]==k[1]: com.append(k[0])
        else: par[k]=par.get(k,0)+1
cu={}; [cu.__setitem__(k,cu.get(k,0)+1) for k in com]; ck=list(cu); CC=km(lab(v8(np.array(ck))),np.array([cu[k] for k in ck],float),3)
near5=lambda C,X5: [t5(X5[((lab(v8(X5))-c)**2).sum(-1).argmin()]) for c in C]
CM=near5(CC,np.array(ck)); pk=list(par); X=np.concatenate([lab(v8(np.array([k[0] for k in pk]))),lab(v8(np.array([k[1] for k in pk])))],1); w=np.array([par[k] for k in pk],float)
K6=km(X,w,6); as_=((X[:,None]-K6[None])**2).sum(-1).argmin(1)
c6=near5(K6[:,:3],np.array([k[0] for k in pk])); p6=near5(K6[:,3:],np.array([k[1] for k in pk]))
AB=CM+c6+p6; BA=CM+p6+c6; SW=np.array([0,1,2,3]+[10+i for i in range(6)]+[4+i for i in range(6)]); assert len(AB)==15
FIJO={}                                                    # tree colour -> index in AB
for k,i in zip(pk,as_): FIJO[k[0]]=4+i; FIJO.setdefault(k[1],10+i); FIJO[k[1]]=10+i
for k in ck: FIJO[k]=1+int(((lab(v8(np.array(k)))-lab(v8(np.array(CM))))**2).sum(-1).argmin())
ARBOL=set(FIJO)
e=[np.sqrt(((lab(v8(np.array(k)))-lab(v8(np.array(AB[i-1]))))**2).sum()) for k,i in FIJO.items()]; print('arboles: error medio %.1f peor %.1f'%(np.mean(e),max(e)), 'colores',len(FIJO))
# ---------------------------------------------------------------- cells
Q=[np.s_[:8,:8],np.s_[:8,8:],np.s_[8:,:8],np.s_[8:,8:]]
def celda_nueva(c,at):
    b,t,tipo,walk=c; bq=[];tq=[]
    for q in Q:
        T=t[q]; full=(T[...,0]>=0).all(); tq.append(T if (T[...,0]>=0).any() else None); bq.append(None if full and tipo==1 else b[q])
    return dict(q=bq+tq,at=at|(tipo<<12),old=None)
CEL={}                                                    # (map, x, y) -> cell
puertas={}
rc=capas(R1); 
for d_ in(R1,L1): d_['pas']-={(a,b) for x,y,_ in d_['ARB'] for a in(x-1,x) for b in(y-1,y)}      # both rows of a tree are solid, as in the other maps
def alcance(pas,s,alto=()):
    v={s}; pl=[s]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in pas and q not in v: v.add(q); pl.append(q)
    return v
RP=alcance(R1['pas'],(15,27)); REP={(x,14) for x in range(18,23)}
COL={}
for (x,y),c in rc.items():
    c[3]=(x,y) in RP; at=MB['HI'] if R1['HI'][y,x] and (x,y) in RP else MB['AGUA'] if R1['WA'][y,x] else MB['JUMP'] if (x,y) in REP else 0
    CEL['R',x,y]=celda_nueva(c,at); COL['R',x,y]=(3<<12|1<<10) if (x,y) in REP else 3<<12 if (x,y) in RP else 1<<12 if R1['WA'][y,x] and (x,y) not in R1['OCU'] else 1<<10
LP=alcance({(x-4,y) for x,y in L1['pas'] if 4<=x<36 and y<29},(13,0)); LD=[(dx-4,dy) for *_,dx,dy in L1['CASAS']]
for (x,y),c in capas(L1,4,0,32,29).items():
    ok=(x,y) in LP; wa=L1['WA'][y,x+4]; CEL['L',x,y]=celda_nueva(c,MB['PUERTA'] if (x,y) in LD else MB['AGUA'] if wa else 0)
    COL['L',x,y]=1<<10 if (x,y) in LD else 3<<12 if ok else 1<<12 if wa and (x+4,y) not in L1['OCU'] else 1<<10
NP=NK['pas']
for (x,y),c in capas(NK,0,0,38,6).items(): CEL['O',x,y+28]=celda_nueva(c,0); COL['O',x,y+28]=3<<12 if (x,y) in NP else 1<<10
for k in 'OAB':
    d=V[k]; H,W=d['g'].shape; T,M,at,P=d['raw']
    for y in range(H if k!='O' else 28):
        for x in range(W):
            i=int(d['g'][y,x]&1023); s=np.s_[y*16:y*16+16,x*16:x*16+16]; q=[]; ig=[]
            for c in(0,1):
                for j in Q: a=d['N'][c][s][j]; ig.append((a==d['C'][c][s][j]).all()); q.append(a if (a[...,0]>=0).any() else None)
            CEL[k,x,y]=dict(q=q,at=int(at[i]),old=i,ig=ig,ent=[int(v) for v in M[i]]); COL[k,x,y]=int(d['g'][y,x])&0xFC00
dim=dict(R=(35,28),L=(32,29),O=(38,34),A=V['A']['g'].shape[::-1],B=V['B']['g'].shape[::-1])
def T_(k,x,y):
    """the tilesets that have to draw this cell"""
    # only what fits on the screen while somebody stands beside the seam: the gates are narrow
    if k=='R': return {'R'}|({'Z'} if y<SO and 5<=x<=31 else set())|({'L'} if y>=28-SO and 2<=x<=33 else set())
    if k=='L': return {'L'}|({'R'} if y<SO else set())
    if k=='A': return {'A'}|({'N'} if x>=dim['A'][0]-LAT and 8<=y<=23 else set())
    if k=='B': return {'B'}|({'M'} if y>=dim['B'][1]-5 and 2<=x<=29 else set())
    return ({'M'} if y<=20 and 5<=x<=35 else set())|({'N'} if 10<=y<=25 and x<=35 else set())|({'S'} if y>=15 and 4<=x<=35 else set())|({'Z'} if y>=22 and 5<=x<=33 else set())|({'R'} if y>=28 and 5<=x<=31 else set())|({'B'} if y<5 and 8<=x<=35 else set())|({'A'} if x<LAT and 11<=y<=26 else set())
CEL={(k,x,y):c for (k,x,y),c in CEL.items()}
for (k,x,y),c in CEL.items(): c['T']=frozenset(T_(k,x,y))
FUERA=[key for key,c in CEL.items() if not c['T']]; CEL={key:c for key,c in CEL.items() if c['T']}; print('casillas que nunca se ven',len(FUERA))
# --- palettes of the new ground
def cols(a): m=a[...,0]>=0; return a[m]
def lista(f,quita=lambda t:False):
    U={}
    for key,c in CEL.items():
        if not f(key,c): continue
        for a in c['q']:
            if a is None: continue
            t=cols(a)
            if quita(t): continue
            z=np.sort(t[:,0]*1024+t[:,1]*32+t[:,2]).tobytes(); U.setdefault(z,[t,0])[1]+=1
    return [u for u,_ in U.values()],[min(n,TOPE)**.7 for _,n in U.values()]
TOPE=120
de_arbol=lambda t: np.mean([tuple(c) in ARBOL for c in t.tolist()])>.97
nueva=lambda k,c:c['old'] is None
IMa,IMb=[np.array(Image.open(f'/tmp/kt/mg/casas/{n}.png').convert('RGBA')) for n in 'ab']
ya={t5(k):None for k in ()}
def casa_mask(px,py,b):
    m=np.zeros((34*16,39*16),bool); al=b[...,3]>0; m[py-b.shape[0]:py,px:px+b.shape[1]]=al; return m[:,64:64+512]
MA,MBb=casa_mask(178,192,IMa),casa_mask(370,224,IMb); lab_=np.array(Image.open('/tmp/kt/mg/casas/lab.png').convert('RGBA')); ML=casa_mask(158,336,lab_)
en=lambda M,x,y:M[y*16:y*16+16,x*16:x*16+16].mean()>.02
casa=lambda k,c:k[0]=='L' and any(en(M,k[1],k[2]) for M in(MA,MBb,ML))
franjaS=lambda k,c:nueva(k,c) and 'Z' in c['T']; resto=lambda k,c:nueva(k,c) and k[0] in 'RL' and not casa(k,c)
t,w=lista(lambda k,c:nueva(k,c) and k[0] in 'RLO' and not casa(k,c) and not c['at']&255==21 and (len(c['T'])>1 or k[0]=='L' and k[2]<8),de_arbol); (N1,N2,N3),_,e=agrupa(t,w,3,fijas=[AB],seeds=10,it=25); print('suelo comun',len(t),'error',round(e,2))
cam={}                                                    # the two commonest colours of the path go together in one palette
for y,x in zip(*np.where(R1['P2'])):
    for c_,n_ in zip(*np.unique(v5(np.array(R1['base'].convert('RGB'))[y*16:y*16+16,x*16:x*16+16]).reshape(-1,3),axis=0,return_counts=True)): cam[t5(c_)]=cam.get(t5(c_),0)+int(n_)
cam=[c_ for c_ in sorted(cam,key=cam.get)[::-1] if c_[0]>c_[1]][:3]; print('camino',cam)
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
mete([N1,N2,N3],cam[:2])
pasto=[t5(v5(np.array(c_))) for c_ in((142,204,120),(160,218,134),(128,188,108))]; mete([N1,N2,N3],pasto)      # and the three of the lawn
print('cesped junto',[all(c_ in p for c_ in pasto) for p in(N1,N2,N3)],'camino junto',[all(c_ in p for c_ in cam[:2]) for p in(N1,N2,N3)])
t,w=lista(lambda k,c:resto(k,c) and k[0]=='R',de_arbol); RX,_,e=agrupa(t,w,8,fijas=[AB,N1,N2,N3],seeds=6); print('ruta error',round(e,2))
def de_mask(M,b_):
    U={}
    for key,c in CEL.items():
        if key[0]!='L': continue
        x,y=key[1:]
        for j,a in zip(Q,c['q'][4:]):
            if a is None: continue
            m=M[y*16:y*16+16,x*16:x*16+16][j]&(a[...,0]>=0)
            if m.sum()>6: U[a[m].tobytes()]=a[m]
    return list(U.values())
th=de_mask(MA,IMa)+de_mask(MBb,IMb); HS,_,e=agrupa(th,[1]*len(th),3,seeds=10,it=25); print('casas error',round(e,2))
lt=de_mask(ML,lab_); LB,_,e=agrupa(lt,[1]*len(lt),2,seeds=8,fijas=HS); print('laboratorio error',round(e,2))
hechas=[AB,N1,N2,N3]+HS+LB
t,w=lista(lambda k,c:k[0]=='L' and nueva(k,c),de_arbol); w=[1]*len(w); LX,_,e=agrupa(t,w,13-len(hechas),fijas=hechas,seeds=8,it=25); print('pueblo resto error',round(e,2),len(LX))
# --- Oldale's own palettes, fewer than before
TO,MO,AO,PO=V['O']['raw']; P5=v5(PO)
def propias(f):
    U={}
    for key,c in CEL.items():
        if key[0]!='O' or c['old'] is None or not f(key[2]): continue
        for a,g_,v in zip(c['q'],c['ig'],c['ent']):
            if a is None or de_arbol(cols(a)): continue
            if g_ and v>>12 in(0,1,3): continue
            U[(v&1023,a.tobytes() if not g_ else b'')]=cols(a)
    return list(U.values())
OG={0:[t5(c) for c in P5[0][1:]],1:[t5(c) for c in P5[1][1:]],3:[t5(c) for c in P5[3][1:]]}
PAL={}; LIB=(1,10,11)                                   # the three palettes Oldale's south can do without, for the new ground
PAL['N']={i:[t5(c) for c in P5[i][1:]] for i in range(13)}; PAL['N'][2]=AB; PAL['M']=PAL['N']
PAL['S']={**PAL['N'],1:N1,10:N2,11:N3}; PAL['Z']=PAL['S']
libresR=[0,3,4,5,6,7,8,9,12]; PAL['R']={2:AB,1:N1,10:N2,11:N3,0:BA,**dict(zip(libresR[1:],RX))}
PAL['L']={2:AB,1:N1,10:N2,11:N3,**dict(zip(libresR,HS+LB+LX))}; assert len(HS+LB+LX)<=9,len(HS+LB+LX)
for k in 'AB':
    q=v5(V[k]['raw'][3]); PAL[k]={i:[t5(c) for c in q[i][1:]] for i in range(13)}; assert all(PAL[k][i]==OG[i] for i in(0,1,3)),k; PAL[k][2]=AB
# ---------------------------------------------------------------- tiles
class Juego:
    def __init__(s,n): s.n=n; s.tiles={0:np.zeros((8,8),np.uint8)}; s.busca={}; s.meta={}; s.mb={}; s.res=set(range(LIM,1024))
    def pon(s,i,a):
        assert i not in s.tiles or (s.tiles[i]==a).all(),(s.n,i); s.tiles[i]=a
        for fl,v in((0,a),(1,a[:,::-1]),(2,a[::-1]),(3,a[::-1,::-1])): s.busca.setdefault(v.tobytes(),(i,fl))
J={k:Juego(k) for k in 'MNSZABRL'}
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
ORDEN=list(range(1,LIM)); FALTA=[]; PARECIDO=[]
# what stays as it was in the three old tilesets: tiles keep their number
fija={}                                                    # (tileset, tile) -> palette now
def viejas(k,js):
    """keeps the unchanged pieces of map k in tileset k; Oldale's are drawn again with its fewer palettes"""
    T,M,at,P=V[k]['raw']; q5=v5(P); mapa=k; uso={}
    for key,c in CEL.items():
        if key[0]!=mapa or c['old'] is None: continue
        for g_,v,a in zip(c['ig'],c['ent'],c['q']):
            if g_ and a is not None: uso.setdefault((v&1023,v>>12),0)
    ids=[i for i,_ in uso]; assert len(ids)==len(set(ids)),(k,'tile con dos paletas',[i for i in ids if ids.count(i)>1][:5])
    for i,p in uso:
        t=T[i]
        if p==2 or k=='O' and p in LIB and comun(i):
            a=np.where(t[...,None]>0,q5[p][t],-1).astype(np.int16); perm=(k,((0,2,3) if comun(i) and k=='O' else (0,1,2,3)) if p==2 else (0,2,3,4,5,6,7,8,9,12)); np_,o,er=codifica(a,perm); ERR.append((er.mean(),k,i))
        else: np_,o=p,t.astype(np.uint8)
        J[k].pon(i,o); fija[k,i,p]=np_
Ocomun=set()
for key,c in CEL.items():
    if key[0]=='O' and c['old'] is not None and key[2]>=15: Ocomun|={v&1023 for v in c['ent']}
comun=lambda i:i in Ocomun
import re
ANIM={}
for k,n in(('N','oldale'),('A','route102'),('B','route103')):
    s=open(f'/home/claude/pokeemeraldTest/src/data/tilesets/kuronia_{n}_anims.h').read(); ANIM[k]=[(a.lower(),int(c),int(f)) for a,c,f in re.findall(r'\{s\w+?_(\w+), ARRAY_COUNT\(\w+\), (\d+), (\d+)\}',s)]; print(k,ANIM[k])
    J[k].res|={i for _,c,f in ANIM[k] for i in range(f,f+c)}
for z in 'MSZ': J[z].res|={i for _,c,f in ANIM['N'] for i in range(f,f+c)}
J['O']=Juego('O'); PAL['O']=PAL['N']; LABP['O']=LABP['N']
for k in 'OAB': r_=J[k].res; J[k].res=set(range(LIM,1024)); viejas(k,None); J[k].res=r_
for key,c in CEL.items():                                  # the unchanged pieces of a seam keep their number on both sides
    if c['old'] is None: continue
    k=key[0]
    for g_,v,a in zip(c['ig'],c['ent'],c['q']):
        if g_ and a is not None:
            n=v&1023
            for z in c['T']:
                if n not in J[z].tiles: J[z].pon(n,J[k].tiles[n])
                else: assert (J[z].tiles[n]==J[k].tiles[n]).all(),(key,z,n)
print('fijas',{k:len(j.tiles) for k,j in J.items()})
# plain water of the new maps: tiles of its own, that move
AGU=R1['base'].convert('RGB') if 0 else None
from collections import Counter
cw=Counter()
for key,c in CEL.items():
    if key[0] in 'RL' and c['at']&255==21 and c['q'][0] is not None and all(q is not None for q in c['q'][:4]): cw[b''.join(q.astype(np.int16).tobytes() for q in c['q'][:4])]+=1
liso=[np.frombuffer(b,np.int16).reshape(4,8,8,3) for b,n in cw.most_common(1)]; print('agua lisa',cw.most_common(3)[0][1],[n for _,n in cw.most_common(6)])
# ---------------------------------------------------------------- metatiles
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
    if s>er.mean()*.7: return entrada(a,T,cab),0
    di,dj=D[i].min(1),D[j].min(1); o1=np.zeros((8,8),np.uint8); o2=o1.copy(); o1[m]=D[i].argmin(1)+1; z=np.where(dj<di,D[j].argmin(1)+1,0); o2[m]=z
    ERR.append((s,sorted(T),cab)); return coloca(o1,i,sorted(T)),coloca(o2,j,sorted(T))
ID={}
def dueno(key): return key[0]
def agua():
    """water first: its four tiles together, the same place in both"""
    for k in 'RL':
        d=[codifica(a,permitidas({'R','L'})) for a in liso[0]]; at=next(i for i in ORDEN if all(i+j not in J[z].tiles and i+j not in J[z].res for j in range(4) for z in 'RL'))
        for j,(p,o,er) in enumerate(d):
            J[k].tiles[at+j]=o; J[k].busca.setdefault(o.tobytes(),(at+j,0)); J[k].ag=(at,p)
        if k=='R': fi=at
        else:
            pass
    return fi
def agua_():
    d={z:[codifica(a.astype(np.int16),permitidas({z})) for a in liso[0]] for z in 'RL'}; at=next(i for i in range(300,LIM) if all(i+j not in J[z].tiles and i+j not in J[z].res for j in range(4) for z in 'RL'))
    for z in 'RL':
        for j,(p,o,er) in enumerate(d[z]): J[z].tiles[at+j]=o; J[z].busca[o.tobytes()]=(at+j,0)
    return at,d
AG,AD=agua_(); print('agua en',AG,{z:[(p,round(float(e.mean()),1)) for p,_,e in d] for z,d in AD.items()})
METALIB=lambda T,ini=0:next(i for i in itertools.chain(range(ini,1024)) if all(i not in J[k].meta for k in T))
orden=sorted(CEL,key=lambda k:(-len(CEL[k]['T']),k))
# kept metatiles first, with their number
for key in orden:
    c=CEL[key]
    if c['old'] is None or not all(c['ig']): continue
    k=key[0]
    e=[(v&~0xF000)|fija[k,v&1023,v>>12]<<12 if a is not None else 0 for v,a in zip(c['ent'],c['q'])]; de=(tuple(e),c['at'])
    for z in c['T']:
        if c['old'] in J[z].meta: assert J[z].meta[c['old']]==de,(key,z,J[z].meta[c['old']],de)
        for v,a in zip(e,c['q']):
            if a is None: continue
            if (v&1023) not in J[z].tiles: J[z].pon(v&1023,J[k].tiles[v&1023])
            else: assert (J[z].tiles[v&1023]==J[k].tiles[v&1023]).all(),(key,z,v&1023)
        J[z].meta[c['old']]=de; J[z].mb.setdefault(de,c['old'])
    ID[key]=c['old']
for key,i in ID.items():
    if key[0]=='O':
        for z in 'MNSZ': J[z].meta.setdefault(i,((0,)*8,CEL[key]['at']))
print('metatiles que siguen igual',len(ID))
if 'B' in J:                                             # those the scripts of Route 103 put on the map
    T,M,at,P=V['B']['raw']; s=open('/home/claude/pokeemeraldTest/include/constants/metatile_labels.h').read(); extra=[int(x,16) for x in re.findall(r'METATILE_KuroniaRoute103_\w+\s+0x(\w+)',s)]+[int(x,16) for x in re.findall(r'METATILE_KuroniaRoute103_\w+\s+0x(\w+)',''.join(open(f'/home/claude/pokeemeraldTest/{f}').read() for f in('src/data/route103_metatiles.h',) if os.path.exists('/home/claude/pokeemeraldTest/'+f)))]; print('de guion en 103',extra)
    for i in extra:
        e=[]
        for v in map(int,M[i]):
            p=v>>12; n=v&1023
            if not T[n].any(): e.append(0); continue
            assert p!=2,'arbol en la cueva'
            if n not in J['B'].tiles: J['B'].pon(n,T[n].astype(np.uint8))
            e.append(v)
        J['B'].meta[i]=(tuple(e),int(at[i])) if False else (tuple(e),int(V['B']['raw'][2][i]))
def resuelve(key):
    c=CEL[key]; T=c['T']; k=dueno(key); e=[]; at=c['at']
    if c['old'] is None:
        q=c['q']
        if key[0] in 'RL' and at&255==21 and all(a is not None for a in q[:4]) and b''.join(a.astype(np.int16).tobytes() for a in q[:4])==liso[0].tobytes(): e=[AG+j|AD[key[0]][j][0]<<12 for j in range(4)]; e+=[entrada(a,T,key) if a is not None else 0 for a in q[4:]]
        else:
            lo=[];hi=[]
            for a,b in zip(q[:4],q[4:]):
                if a is not None and b is None and at>>12==1: x,y=dos(a,T,key); lo.append(x); hi.append(y)
                else: lo.append(entrada(a,T,key) if a is not None else 0); hi.append(entrada(b,T,key) if b is not None else 0)
            e=lo+hi
    else:
        for a,g_,v in zip(c['q'],c['ig'],c['ent']):
            if a is None: e.append(0)
            elif g_:
                n=v&1023; w_=(v&~0xF000)|fija[k,n,v>>12]<<12
                if all(n in J[z].tiles and (J[z].tiles[n]==J[k].tiles[n]).all() or n not in J[z].tiles and n not in J[z].res for z in T):
                    for z in T:
                        if n not in J[z].tiles: J[z].pon(n,J[k].tiles[n])
                    e.append(w_)
                else: e.append(entrada(a,T,key))
            else: e.append(entrada(a,T,key))
    de=(tuple(e),at); f=[J[z].mb.get(de) for z in T]; TT=set(T)|(set('MNSZ') if key[0]=='O' else set())
    if f[0] is not None and all(x==f[0] for x in f): i=f[0]
    else:
        i=METALIB(TT)
        for z in T: J[z].meta[i]=de; J[z].mb.setdefault(de,i)
        for z in TT-set(T): J[z].meta[i]=((0,)*8,at)     # the other halves know its behaviour, never its picture
    ID[key]=i
doors=[('L',)+d for d in LD]
for key in doors+[k for k in orden if k not in doors]:
    if key not in ID: resuelve(key)
for k,x,y in FUERA:
    x2=x+(2 if x<10 else -2)
    while (k,x2,y) in FUERA: x2+=2 if x<10 else -2
    ID[k,x,y]=ID[k,x2,y]
del J['O'],PAL['O']
print('tiles',{k:len(j.tiles) for k,j in J.items()},'metatiles',{k:len(j.meta) for k,j in J.items()})
from collections import Counter as C_; print('no caben',C_(t for t,_,_ in FALTA),'parecidos',sorted(PARECIDO)[-12:])
E_=np.array([e[0] for e in ERR]); print('error por tile: medio %.2f, 99%% bajo %.1f'%(E_.mean(),np.percentile(E_,99)),[ (round(float(a),1),b,c) for a,b,c in sorted(ERR,key=lambda t:-t[0])[:8]])
pickle.dump(dict(PAL=PAL,J={k:(j.tiles,j.meta) for k,j in J.items()},ID=ID,COL=COL,dim=dim,ANIM=ANIM,AG=(AG,{z:[(p,o) for p,o,_ in d] for z,d in AD.items()},liso[0]),LD=LD,fija=fija),open('/tmp/rz/compilado.pk','wb'))
