import sys,importlib; sys.path[:0]=['/tmp/kt']
import numpy as np
def sym(col,lo=.35,hi=.65):
    H,W=col.shape; best=0
    for ax in np.arange(W*lo,W*hi,.5):
        n=int(min(ax,W-ax))
        if n<4: continue
        i=int(np.floor(ax)); c=int(np.ceil(ax)); L=col[:,i-n:i]; R=col[:,c:c+n][:,::-1]; k=min(L.shape[1],R.shape[1]); L,R=L[:,-k:],R[:,-k:]
        a=(L==R).mean(); p,q=L.mean(),R.mean(); ch=p*q+(1-p)*(1-q); best=max(best,(a-ch)/(1-ch+1e-9))
    return 100*best
def mide(R):
    R.monta(); s=R.solido(); arr={(x+k,y) for x,y in R.ARRECIFE+R.SUELTAS for k in(0,1)}|set(R.CHICAS); s=(s-R.MAR)|arr
    g=lambda x0,y0,x1,y1:np.array([[(x,y) in s for x in range(x0,x1)] for y in range(y0,y1)])
    roca=np.array([[(x,y) in R.ROCA for x in range(38,68)] for y in range(-6,7)]); r=np.array([[(x,y) in arr for x in range(21,42)] for y in range(-3,21)])
    e=g(38,2,68,17); o=g(3,2,26,20); w=[(sym(g(x,y,x+15,y+10),.45,.55),x,y) for x in range(3,54) for y in range(1,9) if g(x,y,x+15,y+10).mean()>.15]
    print('entero %.0f | oeste %.0f | este %.0f | acantilado %.0f | arrecife izq-der %.0f arriba-abajo %.0f | pantallas: media %.0f, sobre 60: %d de %d'%(sym(g(3,-3,68,21)),sym(o),sym(e),sym(roca),sym(r),sym(r.T),np.mean([v[0] for v in w]),sum(v[0]>60 for v in w),len(w)))
if __name__=='__main__': mide(importlib.import_module(sys.argv[1]))
