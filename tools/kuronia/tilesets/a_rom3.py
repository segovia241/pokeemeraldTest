"""a_rom3.py : a_rom2's quantiser with a part already decided: palettes, tiles and metatiles that several maps share."""
import a_rom2 as A, numpy as np, collections
from a_rom2 import *
UMB=5
def cocina(cel,nfree,fijas=(),tiles0=None,meta0=(),fijos=0,tries=60,seed=4):
    """cel: (under, over, behaviour) -> palettes (fijas + nfree), tiles, metatiles, id of each cell"""
    b=A.b; ts=lambda q:[q[y:y+8,x:x+8] for y in(0,8) for x in(0,8)]; cnt=collections.Counter()
    for U,O,_ in cel: cnt.update(U.ravel().tolist()); cnt.update(O[O!=T].tolist())
    for p in fijas: cnt.update({c:0 for c in p})
    cols=sorted(cnt); ix={c:i for i,c in enumerate(cols)}; L=b.lab_(rgb(np.array(cols))); D=((L[:,None]-L[None])**2).sum(-1); N=len(cols); FP=[[ix[c] for c in p] for p in fijas]; NP=len(FP)+nfree
    uq={}
    for U,O,_ in cel:
        for q in ts(U)+ts(O):
            v=np.bincount([ix[c] for c in q[q!=T].tolist()],minlength=N) if (q!=T).any() else None
            if v is not None: uq.setdefault(v.tobytes(),[v,0])[1]+=1
    W=np.array([v for v,_ in uq.values()],float); n=np.array([min(k,12)**.6 for _,k in uq.values()]); W2=W*n[:,None]; rng=np.random.default_rng(seed); mejor=None
    def paleta(w,k=15):
        sel=[]; d=np.full(N,1e4); usa=np.where(w>0)[0]
        for _ in range(min(k,len(usa))):
            g=(w[usa,None]*np.minimum(d[usa,None],D[usa][:,usa])).sum(0); c=usa[int(g.argmin())]
            if c in sel: break
            sel.append(c); d=np.minimum(d,D[:,c])
        return sel
    coste=lambda pals:np.array([(W*D[:,p].min(1)).sum(1) if len(p) else np.full(len(W),1e12) for p in pals])
    for intento in range(tries if nfree else 1):
        pals=[list(p) for p in FP]
        while len(pals)<NP:
            if not pals: c=W[int(rng.integers(len(W)))]
            else: k_=coste(pals).min(0)*n; c=W[int(rng.choice(len(W),p=k_/k_.sum()))]
            pals.append(list(np.where(c>0)[0])[:15])
        for _ in range(25 if nfree else 0):
            A_=coste(pals); a=A_.argmin(0); nu=pals[:len(FP)]+[paleta(W2[a==k].sum(0)) for k in range(len(FP),NP)]
            for k in range(len(FP),NP):
                if not nu[k]: nu[k]=list(np.where(W[int((A_.min(0)*n).argmax())]>0)[0])[:15]
            if nu==pals: break
            pals=nu
        tot=(coste(pals).min(0)*n).sum()
        if mejor is None or tot<mejor[0]: mejor=(tot,pals)
    pals=mejor[1]; P=[[cols[c] for c in p] for p in pals]; Dp=np.array([D[:,p].min(1) for p in pals]); err=[]
    tiles=[t.copy() for t in tiles0] if tiles0 else [np.zeros((8,8),np.uint8)]; idx={}
    for i,t in enumerate(tiles): idx.setdefault(t.astype(np.uint8).tobytes(),i)
    def pone(m,pi):
        if not m.any(): return 0
        for fl,v in((0,m),(1,m[:,::-1]),(2,m[::-1]),(3,m[::-1,::-1])):
            if v.tobytes() in idx: return idx[v.tobytes()]|fl<<10|pi<<12
        idx[m.tobytes()]=len(tiles); tiles.append(m); return len(tiles)-1|pi<<12
    def tile(q,dos=False):
        if not (q!=T).any(): return (0,0) if dos else 0
        w=np.bincount([ix[c] for c in q[q!=T].tolist()],minlength=N); co=(w*Dp).sum(1); pi=int(co.argmin()); pj=None
        if dos and co[pi]>w.sum()*UMB:
            m=min(((w*np.minimum(Dp[x],Dp[y])).sum(),x,y) for x in range(NP) for y in range(NP) if x!=y)
            if m[0]<co[pi]*.7: pi,pj=m[1],m[2]
        X=np.zeros((8,8),np.uint8); Y=np.zeros((8,8),np.uint8)
        for yy in range(8):
            for xx in range(8):
                if q[yy,xx]==T: continue
                c=ix[q[yy,xx]]; X[yy,xx]=D[c,pals[pi]].argmin()+1; e=Dp[pi,c]
                if pj is not None and Dp[pj,c]<Dp[pi,c]: Y[yy,xx]=D[c,pals[pj]].argmin()+1; e=Dp[pj,c]
                err.append(e**.5)
        return (pone(X,pi),pone(Y,pj) if pj is not None else 0) if dos else pone(X,pi)
    meta=list(meta0); memo={}
    for i,m in enumerate(meta): memo.setdefault(m,i)
    ids=[]
    for i,(U,O,k) in enumerate(cel):
        at=MB[k] if isinstance(k,str) else k
        if isinstance(k,int) and k>>12==1 and (O!=T).any():
            p=[tile(u,True) if not (o!=T).any() else (tile(u),tile(o)) for u,o in zip(ts(U),ts(O))]; m=tuple(x[0] for x in p)+tuple(x[1] for x in p)
        elif (O!=T).any(): m=tuple(tile(q) for q in ts(U)+ts(O))
        else: p=[tile(q,True) for q in ts(U)]; m=tuple(x[0] for x in p)+tuple(x[1] for x in p); at|=1<<12
        if (m,at) not in memo or i<fijos: memo.setdefault((m,at),len(meta)); ids.append(len(meta)); meta.append((m,at))
        else: ids.append(memo[m,at])
    print('  colores %d, error medio %.2f, 99%% bajo %.1f, peor %.1f | tiles %d, metatiles %d'%(N,np.mean(err),np.percentile(err,99),max(err),len(tiles),len(meta))); return P,tiles,meta,ids
