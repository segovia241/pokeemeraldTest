# viejos.py : the maps already in the game as layers of pixels, with their trees found and given the two tones
import numpy as np,json
from render import R,ts
from pals import v5,v8
from PIL import Image
ORG=dict(R=(0,0),L=(2,28))                     # where each map starts, counted in cells of Route 101
MAPA=dict(O=('OldaleTown','oldale'),A=('Route102','route102'),B=('Route103','route103'))
def lay(n): return next(l for l in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if l.get('name')==n+'_Layout')
def carga(k):
    n,t=MAPA[k]; l=lay(n); g=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']); T,M,at,P=ts(t); P5=v5(P); H,W=g.shape
    C=np.full((2,H*16,W*16,3),-1,np.int16); ids={}
    def capa(i,c):
        o=np.full((16,16,3),-1,np.int16)
        for q in range(4):
            v=int(M[i,c*4+q]); a=T[v&1023]; a=a[:,::-1] if v&1024 else a; a=a[::-1] if v&2048 else a; r=o[q//2*8:q//2*8+8,q%2*8:q%2*8+8]; r[a>0]=P5[v>>12][a[a>0]]
        return o
    for y in range(H):
        for x in range(W):
            i=int(g[y,x]&1023)
            if i not in ids: ids[i]=(capa(i,0),capa(i,1))
            for c in(0,1): C[c,y*16:y*16+16,x*16:x*16+16]=ids[i][c]
    return dict(g=g,C=C,at=at[g&1023],T=T,M=M,P=P5,raw=(T,M,at,P))
def junta(C): return np.where(C[1][...,:1]>=0,C[1],C[0])
def abre(n): a=np.array(Image.open(n).convert('RGBA')); return np.where(a[...,3:]>0,v5(a[...,:3]),-1),a[...,3]>0
A_='/tmp/kt/mg/'
OLD={n:abre(f'{A_}arb/{n}.png') for n in('grande','debajo','fino')}; NEW={(n,t):abre(f'{A_}arb_claro/{n}_{t}.png')[0] for n in OLD for t in 'cp'}
def fresco(x,y):                                       # by groups of two by two trees: fewer different edges between tones
    X,Y=x//4*2,y//4*2; return np.sin(X*1.1+Y*.7+1)+np.sin(Y*1.3-X*.6+2)+np.sin(X*2.3+Y*2.9)>.1
def igual(a,b,tol=2): return (np.abs(a-b).max(-1)<=tol)
def busca(F):
    """feet (cells, right column for the big one) of the trees in the picture"""
    H,W=F.shape[0]//16,F.shape[1]//16; pad=64; G=np.full((F.shape[0]+2*pad,F.shape[1]+2*pad,3),-9); G[pad:-pad,pad:-pad]=F; out=[]
    for n,(w,cx0,cx1,y0,y1) in dict(grande=(64,24,40,2,18),fino=(16,3,13,14,26)).items():
        t,m=OLD[n]
        for y in range(-1,H+3):
            for x in range(-1,W+2):
                X=(x-2)*16+pad if n=='grande' else x*16+pad; Y=(y-2)*16+pad
                if Y<0 or Y+48>G.shape[0] or X<0 or X+w>G.shape[1]: continue
                s=np.s_[y0:y1,cx0:cx1]; z=G[Y:Y+48,X:X+w][s]; mm=m[s]&(z[...,0]>-9)
                if mm.sum()<18: continue
                if igual(z,t[s])[mm].mean()>.86: out.append((n,x,y))
    return out
def pinta(C,ARB,ox,oy):
    """every pixel of a tree, in either layer, takes the colour of its tone"""
    N=C.copy(); H,W=C.shape[1:3]; hecho=np.zeros((2,H,W),bool)
    for n,x,y in sorted(ARB,key=lambda t:-t[2]):
        t='p' if fresco(x+ox,y+oy) else 'c'; X=(x-2)*16 if n=='grande' else x*16; Y=(y-2)*16; w=64 if n=='grande' else 16
        for v in(('debajo','grande') if n=='grande' else ('fino',)):
            a,m=OLD[v]; b=NEW[v,t]
            y0,x0=max(Y,0),max(X,0); y1,x1=min(Y+48,H),min(X+w,W)
            if y1<=y0 or x1<=x0: continue
            s=np.s_[y0-Y:y1-Y,x0-X:x1-X]
            for c in(0,1):
                z=C[c,y0:y1,x0:x1]; k=m[s]&igual(z,a[s])&~hecho[c,y0:y1,x0:x1]&(z[...,0]>=0); N[c,y0:y1,x0:x1][k]=b[s][k]; hecho[c,y0:y1,x0:x1]|=k
    # the fill at the foot of a tree is a block of its own colour: deep shade between trees, whatever their tones, and lawn at the edge of the wood
    G=[(x,y) for n,x,y in ARB if n=='grande']; S=set(G); rel=np.array(v5(np.array((80,136,64)))); som,cesp=v5(np.array((38,98,62))),v5(np.array((131,189,98)))
    F_=junta(C)
    for x,y in G:
        for lado in(-1,1):
            X0=(x-1)*16-1 if lado<0 else x*16+6; X1=X0+11; Y0=y*16; y0,y1,x0,x1=max(Y0,0),min(Y0+16,H),max(X0,0),min(X1,W)
            if y1<=y0 or x1<=x0: continue
            k=igual(F_[y0:y1,x0:x1],rel,0); junto=any((x+lado*d,y+e) in S for d in(1,2,3) for e in(-1,0,1)) or not 0<x+lado*2<W//16
            for c in(0,1): z=N[c,y0:y1,x0:x1]; z[k&(z[...,0]>=0)&igual(C[c,y0:y1,x0:x1],rel,0)]=som if junto else cesp
    return N,hecho
MUNDO=dict(O=(0,-34),A=(-61,-31),B=(6,-62),R=(0,0),L=(2,28))
def todo(k):
    """layers of the map with its trees recoloured, those half hidden too"""
    d=carga(k); C=d['C']; F=junta(C); ARB=busca(F); ox,oy=MUNDO[k]; N,h=pinta(C,ARB,ox,oy); hh=h.any(0); H,W=F.shape[:2]; mas=[]
    while len(mas)<40:
        cand=[]
        for y in range(-1,H//16+3):
            for x in range(-1,W//16+2):
                t,m=OLD['debajo']; X=(x-2)*16; Y=(y-2)*16; y0,x0=max(Y,0),max(X,0); y1,x1=min(Y+48,H),min(X+64,W)
                if y1-y0<8 or x1-x0<8: continue
                s=np.s_[y0-Y:y1-Y,x0-X:x1-X]; lib=m[s]&~hh[y0:y1,x0:x1]; ok=lib&igual(F[y0:y1,x0:x1],t[s],1)
                if ok.sum()>=60 and ok.sum()/lib.sum()>.55: cand.append((ok.sum(),x,y))
        if not cand: break
        n,x,y=max(cand); mas.append(('grande',x,y)); N,h=pinta(C,ARB+mas,ox,oy); hh=h.any(0)
    d.update(N=N,ARB=ARB+mas,hecho=h); print(k,'ocultos',mas); return d
if __name__=='__main__':
    import pickle
    for k in MAPA:
        d=todo(k); pickle.dump(d,open(f'/tmp/rz/v_{k}.pk','wb')); Image.fromarray(v8(np.maximum(junta(d['N']),0)).astype(np.uint8)).save(f'/tmp/rz/nuevo_{k}.png')
