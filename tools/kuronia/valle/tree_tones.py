# tono.py : the drawing of Route 102's trees with the greens of the light trees, darkest for darkest
import os; os.environ['ESTACION']='verano'; os.environ['ARBOL']='claro'
import sys; sys.path[:0]=['/tmp/kt/mg','/tmp/rz']; os.chdir('/tmp/kt/mg')
import numpy as np, ruta1 as r
from PIL import Image
from pals import lab
verde=lambda q:(q[...,3]>200)&(q[...,1].astype(int)>=q[...,0].astype(int)-2)&(q[...,1].astype(int)>q[...,2].astype(int)-8)
def rampa(k):
    a=np.array(r.S[k]); p=a[verde(a)&(a[...,:3].astype(int).sum(-1)>125)][:,:3]; L=lab(p)[:,0]; o=np.argsort(L,kind='stable'); return p[o]
R={'c':rampa('hs'),'f':rampa('h')}; borde=np.array((41,41,25))
G=np.array(Image.open('arb/grande.png')); g=G[verde(G)][:,:3]; u=np.unique(g,axis=0); u=u[np.argsort(lab(u)[:,0])]; print('verdes de la 102',u.tolist())
cnt=np.array([(g==c).all(1).sum() for c in u]); q=(np.cumsum(cnt)-cnt/2)/cnt.sum()
for t,ra in R.items():
    M={tuple(c):ra[min(int(v*len(ra)),len(ra)-1)] for c,v in zip(u,q)}
    # the darkest greens are the drawing's own lines: they keep being the darkest of the light tree
    for n in('grande','debajo','fino'):
        a=np.array(Image.open(f'arb/{n}.png')); o=a.copy(); m=verde(a); lu=lab(u)
        px=a[m][:,:3]; d=((lab(px)[:,None]-lu[None])**2).sum(-1).argmin(1); o[m,:3]=np.array([M[tuple(u[i])] for i in d])
        Image.fromarray(o).save(f'arb_claro/{n}_{t}.png')
    print(t,[tuple(map(int,v)) for v in M.values()])
