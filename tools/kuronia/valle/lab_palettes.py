# pals.py : palettes of 15 colours for sets of 8x8 tiles, some of them fixed
import numpy as np
def lab(c):
    c=np.asarray(c,float)/255; c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92); M=np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]); x=c@M.T/np.array([.9505,1,1.089]); f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116); return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
v5=lambda a:((np.asarray(a).astype(int)*31+127)//255)            # to 5 bits
v8=lambda a:(np.asarray(a)*255+15)//31
def km(X,w,k,seed=0,it=12):
    """weighted k-means of colours X (Lab)"""
    if len(X)<=k: return X.copy()
    r=np.random.default_rng(seed); C=[X[w.argmax()]]; d=((X-C[0])**2).sum(1)
    for _ in range(k-1): i=(d*np.sqrt(w)).argmax(); C.append(X[i]); d=np.minimum(d,((X-X[i])**2).sum(1))
    C=np.array(C)
    for _ in range(it):
        a=((X[:,None]-C[None])**2).sum(-1).argmin(1)
        for j in range(k):
            m=a==j
            if m.any(): C[j]=(X[m]*w[m,None]).sum(0)/w[m].sum()
    return C
def agrupa(tiles,w,k,fijas=(),it=14,seeds=4,n=15):
    """tiles: list of (n,3) 5-bit colours. Returns list of k palettes (15,3 5-bit), assignment, mean error"""
    U={}; 
    for t in tiles:
        for c in t: U.setdefault(tuple(c),len(U))
    X5=np.array(list(U)); X=lab(v8(X5)); H=np.zeros((len(tiles),len(U)))
    for i,t in enumerate(tiles):
        for c in t: H[i,U[tuple(c)]]+=1
    w=np.asarray(w,float); Fx=[lab(v8(np.array(f))) for f in fijas]; best=None
    for s in range(seeds):
        r=np.random.default_rng(s); med=(H@X)/H.sum(1,keepdims=True); std=np.sqrt(np.maximum((H@(X**2))/H.sum(1,keepdims=True)-med**2,0)); feat=np.concatenate([med,std*.5],1)
        C=[feat[r.integers(len(feat))]]
        for _ in range(k-1): d=np.min([((feat-c)**2).sum(1) for c in C],0); C.append(feat[r.choice(len(feat),p=d*w/(d*w).sum())] if d.sum()>0 else feat[0])
        a=np.argmin([((feat-c)**2).sum(1) for c in C],0)+len(Fx); 
        for q in range(it):
            Pq=[]
            for j in range(k):
                m=a==j+len(Fx); h=(H[m]*w[m,None]).sum(0); u=h>0
                Pq.append(km(X[u],h[u],n) if u.any() else X[r.integers(len(X),size=n)])
            E=np.stack([H@(((X[:,None]-p[None])**2).sum(-1).min(1)) for p in Fx+Pq],1); a2=E.argmin(1)
            if (a2==a).all(): break
            a=a2
        e=(E.min(1)*w).sum()/(H.sum(1)*w).sum()
        if best is None or e<best[0]: best=(e,Pq,a)
    e,Pq,a=best; out=[]
    for p in Pq:                                            # nearest real colours, so that nothing shifts by rounding
        q=np.array([X5[((X-c)**2).sum(-1).argmin()] for c in p]); q=np.unique(q,axis=0); out.append([tuple(map(int,c)) for c in q])
    return out,a,np.sqrt(e)
