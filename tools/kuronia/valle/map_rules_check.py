"""Checks any sketch made with the painter against the mapping guide. Call revisar(globals()) at the end of a sketch."""
import numpy as np
from scipy import ndimage as nd
def _recta(M):
    r=0
    for A in (M,M.T):
        for y in range(1,A.shape[0]):
            for s in (1,-1):
                n=0
                for v in (A[y].astype(int)-A[y-1]==s):
                    n=n+1 if v else 0; r=max(r,n)
    return r
def _hueco(L):
    """side and corner of the largest square of plain ground"""
    H,W=L.shape; D=np.zeros((H+1,W+1),int); b=(0,0,0)
    for y in range(H):
        for x in range(W):
            if L[y,x]: D[y+1,x+1]=1+min(D[y,x],D[y,x+1],D[y+1,x]); b=max(b,(D[y+1,x+1],x,y))
    return b[0],(b[1]-b[0]+1,b[2]-b[0]+1)
def copas(g):
    W,H=g['W'],g['H']; t=np.zeros((H*16,W*16),bool)
    for x,y,k in g['ARB']:
        a=np.array(g['S'][k])[...,3]>200; X,Y=(x-2)*16,(y+1)*16-a.shape[0]; y0,x0=max(Y,0),max(X,0); s=a[y0-Y:H*16-Y,x0-X:W*16-X]; t[y0:y0+s.shape[0],x0:x0+s.shape[1]]|=s
    return t
def revisar(g,ordenado=None,costa=False,pueblo=False,ruta=False):
    """ordenado: mask of the one place that is regular on purpose (a ring, a plaza); it is left out of the sand rules"""
    W,H=g['W'],g['H']; P,G,WA,libre=g['P2'].copy(),g['HI'],g['WA'],g['libre']
    if ordenado is not None: P&=~ordenado
    t=copas(g); tc=t.reshape(H,16,W,16).mean((1,3))>.25
    lb,n=nd.label(P); z=[int((lb==k).sum()) for k in range(1,n+1)] or [0]; lg,ng=nd.label(G)
    occ=np.zeros((H,W),bool)
    for x,y in g['OCU']:
        if 0<=x<W and 0<=y<H: occ[y,x]=1
    for x,y in g.get('puesto',()): occ[y,x]=1
    for x,y in g.get('AD',()): occ[y,x]=1
    vacio=libre&~g['P2']&~G&~g['PV2']&~occ&~tc; vacio&=~g.get('ARENA',np.zeros((H,W),bool)); lado,donde=_hueco(vacio)        # open sand is what a beach is
    alto=np.zeros((H,W),int)
    for k,(M,_) in enumerate(g['NIV']): alto[M]=k+1
    liso=100*vacio.sum()/libre.sum(); caras=[M&~np.roll(M,-1,0) for M,_ in g['NIV'][1:]]; fr0=0
    for C in caras:
        C=C.copy(); C[-1]=0
        for f in C:
            n=0
            for v in f: n=n+1 if v else 0; fr0=max(fr0,n)
    # screens (15x10) that show something high: rock or water
    al=np.isin(g['TI'],('alto','pie','lado','canto'))|(g['PC'] if pueblo else False);        # in a town a building breaks the flat ground as rock does
    pant=[(al[y:y+10,x:x+15].sum()>=12) for y in range(0,H-9,3) for x in range(0,W-14,3)]
    fr=max([_recta(M&~np.roll(M,-1,0)) for M,_ in g['NIV'][1:]] or [0])
    toca=0
    for k in range(1,ng+1):
        q=nd.binary_dilation(lg==k)&~(lg==k); toca+=bool((q&(~libre|tc|g['P2'])).any())
    tierra_=~WA; k_=1/tierra_.mean() if costa else 1/(1-g['PC'].mean()) if pueblo else 1        # on a coast, trees and grass are counted over the land; in a town, over what the buildings leave
    filas=[('árboles (copas, % del mapa)',round(t.mean()*100*k_,1),32,40),('agua o hielo %',round(WA.mean()*100,1),*((24,45) if costa else (10,20))),('hierba alta %',round(G.mean()*100*k_,1),5,9),('mancha de camino más grande',max(z),0,30),
           ('manchas de camino',sum(v>3 for v in z),min(8,round(8*W*H/2970)),20),('borde recto más largo del camino',_recta(P),0,7),('mayor cuadrado de suelo vacío (lado)',lado,0,5),('suelo liso, % de lo pisable',round(liso,1),0,35),('pared recta más larga (casillas)',fr0,0,14),('pantallas de 15x10 con roca, orilla o casa %' if pueblo else 'pantallas de 15x10 con roca u orilla %',round(100*np.mean(pant)),80,100),('alturas distintas',len(np.unique(alto))-1,2,5),('manchas de hierba que tocan pared, árbol o camino %',round(100*toca/max(ng,1)),90,100)]
    if ruta:           # a short route may have only a pond (Hoenn Adventures' Route 101: about 7 % of the map)
        filas=[(a,v,4 if a.startswith('agua') else lo,40 if a.startswith('mancha de camino') else hi) for a,v,lo,hi in filas]
    if pueblo:         # a town has no tall grass and its path is one street that joins the doors; water is optional
        fuera=('hierba alta %','mancha de camino más grande','manchas de camino','manchas de hierba que tocan pared, árbol o camino %')
        filas=[(a,v,0 if a.startswith('agua') else lo,10 if a.startswith('borde recto') else hi) for a,v,lo,hi in filas if a not in fuera]
    for a,v,lo,hi in filas: print(('bien ' if lo<=v<=hi else 'MAL  ')+f'{a}: {v}  (entre {lo} y {hi})'+(f'  en {donde}' if 'vacío' in a else ''))
    return {a:v for a,v,_,_ in filas}
