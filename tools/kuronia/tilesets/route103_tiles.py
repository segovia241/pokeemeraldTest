# ruta_tiles.py : the layers of ruta_rom.py -> palettes, tiles, metatiles and the frames of the tiles that move.
import sys,pickle; sys.path[:0]=['/tmp/kt']
import a_rom2 as A, numpy as np, cesped
from PIL import Image
D=pickle.load(open('/tmp/kt/c_N.pkl','rb')); bx,by,bw,bh=D['box']; walk=D['walk']; DO=[]; HON=D['hondo']; lake={p for p in D['lake'] if all((p[0]+a,p[1]+b) in D['lake'] and ((p[0]+a,p[1]+b) in HON)==(p in HON) for a in(-1,0,1) for b in(-1,0,1))}; beds={(x,y):k for k,x,y in D['beds'] if k!='f'}
U,OV,F,F0=(np.array(D[k]) for k in('U','OV','F','F0')); CX=lambda x:(x+17)*16; CY=lambda y:(y+13)*16
at=lambda a,x,y:a[CY(y):CY(y)+16,CX(x):CX(x)+16]
A.UMBRAL=float(__import__('os').environ.get('UM','5')); e=A.Edificio(); e.fijos=0
def cell(x,y,b=0):
    """under, over, behaviour. All that stands on the ground goes to the second layer, except where a treetop already uses it"""
    if (x,y) in walk and (at(OV,x,y)[:14,:,3]>127).any():   # two rows at the foot of a cell are only the tips of the grass below it
        o=at(OV,x,y); return A.v555(at(U,x,y)[...,:3]),np.where(o[...,3]>127,A.v555(o[...,:3]),A.T),b
    f,g=A.v555(at(F,x,y)[...,:3]),A.v555(at(F0,x,y)[...,:3]); d=f!=g
    for q in(np.s_[:8,:8],np.s_[:8,8:],np.s_[8:,:8],np.s_[8:,8:]):
        if d[q].mean()>.97: g[q]=f[q]; d[q]=False                    # nothing of the ground shows: one layer is enough
    if not d.any(): return f,np.full((16,16),A.T),b
    return g,np.where(d,f,A.T),(A.MB[b] if b else 0)|1<<12
deco=lambda p:(at(F,*p)[...,:3]!=at(F0,*p)[...,:3]).any(-1)
# not pond water: its reflections would show on the lawn too, which lies on the back layer
SOIL=D['bayas']; CV=D['cueva']; ESTE=70
B={**{p:'MB_OCEAN_WATER' for p in D['lake']},**{p:'MB_BERRY_TREE_SOIL' for p in SOIL},**{(ESTE,y):'MB_EAST_ARROW_WARP' for y in range(8,12)},**{p:'MB_TALL_GRASS' for p in D['grass']},**{p:'MB_JUMP_SOUTH' for p in D['ledge']}}
for d in DO: e.cel.append(cell(*d,'MB_ANIMATED_DOOR'))
ref=[]
for y in range(by,by+bh):
    for x in range(bx,bx+bw):
        if (x,y) in DO: ref.append(DO.index((x,y))); continue
        e.cel.append(cell(x,y,B.get((x,y),0))); ref.append(len(e.cel)-1)
def cueva():
    """the mouth of the cave that opens after the League, cut in the face of the cliff: its two cells"""
    f=np.concatenate([at(F,CV[0],CV[1]-1),at(F,*CV)])[...,:3].astype(int).copy(); Y,X=np.mgrid[0:32,0:16]; d=np.maximum(np.abs(X-7.5)/5.6,0); arco=((X-7.5)/5.6)**2+((Y-14)/8.)**2<=1; boca=arco&(Y<=14)|(np.abs(X-7.5)<=5.6)&(Y>14)
    borde=(((X-7.5)/7.4)**2+((Y-14)/10.)**2<=1)&(Y<=14)|(np.abs(X-7.5)<=7.4)&(Y>14); f[borde&~boca]=(74,44,32); f[boca]=(22,16,24); f[boca&(Y>27)]=(48,32,34); return A.v555(f)
NC_=len(e.cel); _q=cueva(); e.cel.append((_q[:16],np.full((16,16),A.T),0)); e.cel.append((_q[16:],np.full((16,16),A.T),'MB_NON_ANIMATED_DOOR'))
at_id=lambda x,y:e.id[ref[(y-by)*bw+x-bx]]
rgbp=lambda i:np.array([[0,0,0]]+[list(A.rgb(np.array(c))) for c in e.P[i]])
def draw(m,tiles=None):
    o=np.zeros((16,16,3),np.uint8)
    for k,v in enumerate(m):
        t=(tiles or e.tiles)[v&1023]; t=t[:,::-1] if v&1024 else t; t=t[::-1] if v&2048 else t; p=rgbp(v>>12); Y,X=k%4//2*8,k%2*8; q=o[Y:Y+8,X:X+8]; q[t>0]=p[t][t>0]
    return o
# --- frames: the cells that move, as (picture, which pixels are not transparent, layer)
def water(c,k):
    """a gap runs along the ripples; it depends on the place in the tile alone, so that shared tiles agree"""
    q=c.astype(int); blue=(q[...,2]>q[...,1]+30)&(q[...,2]>q[...,0]+60); _u,_n=np.unique(c[...,:3].reshape(-1,3),axis=0,return_counts=True); flat=_u[_n.argmax()].astype(int); o=c.copy(); rip=blue&(q.sum(-1)>flat.sum()+24)
    Y,X=np.mgrid[0:16,0:16]; L=np.abs(X%8-3.5); o[rip&((L>2.6) if k==1 else (L>1.6) if k==2 else (L<1.2) if k==3 else L<0)]=flat
    return o
def frames(p):
    c=at(F,*p)[...,:3]
    if p not in beds: return 'water',[(water(c,k),None) for k in range(4)]
    m=deco(p); c2=np.roll(c,1,0); m2=np.roll(m,1,0); m2[0]=False                    # the flowers of a bed go down a pixel
    return 'flower',[(c,m),(c2,m2)]*2
def quant(pic,mask,m):
    """a picture with the palettes metatile m already uses, as its tiles, unflipped"""
    out={}
    def near(q,v):
        P=np.array(e.P[v>>12]); d=((A.b.lab_(A.rgb(A.v555(q))).reshape(64,1,3)-A.b.lab_(A.rgb(P))[None])**2).sum(-1); return d.min(1),d.argmin(1)+1
    for k in range(4):
        s=np.s_[k//2*8:k//2*8+8,k%2*8:k%2*8+8]; q=pic[s]; lo,hi=m[k],m[k+4]; L=[]
        if mask is None:
            a=near(q,lo); L.append((lo,a[1]))
            if hi: b=near(q,hi); L.append((hi,np.where(b[0]<a[0],b[1],0)))
        elif hi: L.append((hi,np.where(mask[s].ravel(),near(q,hi)[1],0)))
        for v,t in L:
            t=t.reshape(8,8); t=t[:,::-1] if v&1024 else t; t=t[::-1] if v&2048 else t; out.setdefault(v&1023,t)
    return out
def animate():
    """moves the tiles that change to the end of the first tileset, in one block per group"""
    G={'flower':{}, 'water':{}}; cells=sorted(p for p in set(beds)|lake if bx<=p[0]<bx+bw and by<=p[1]<by+bh)
    used={}                                                 # tile -> cells that use it
    for y in range(by,by+bh):
        for x in range(bx,bx+bw):
            for v in e.meta[at_id(x,y)][0]: used.setdefault(v&1023,set()).add((x,y))
    QS={}; quiet=[]
    for p in cells:
        g,fr=frames(p); m=e.meta[at_id(*p)][0]; QS[p]=(g,[quant(*f,m) for f in fr])
    for p,(g,Q) in QS.items():
        for t in Q[0]:
            if not t or t<NCOM or t in G['flower'] or t in G['water'] or all((q[t]==Q[0][t]).all() for q in Q): continue
            if any((c not in QS and g!='water') or c in QS and any(t not in b or (a[t]!=b[t]).any() for a,b in zip(Q,QS[c][1])) for c in used[t]) or (Q[0][t]!=e.tiles[t]).any(): quiet.append((p,t)); continue
            G[g][t]=[q[t] for q in Q]
    pals={}                                                 # the sea, tile by tile: flat blue and lighter ripples, whatever cells share it
    for p in lake:
        if bx<=p[0]<bx+bw and by<=p[1]<by+bh:
            for v in e.meta[at_id(*p)][0]: pals.setdefault(v&1023,set()).add(v>>12)
    G['water']={}; Lx=np.abs(np.arange(8)-3.5)[None].repeat(8,0)
    for t,ps in pals.items():
        if t<NCOM or not t or (e.tiles[t]==0).any(): continue
        T_=np.asarray(e.tiles[t]); m=np.bincount(T_.ravel()).argmax(); ok=True
        for q in ps:
            C=A.rgb(np.array(e.P[q])).reshape(-1,3).astype(int)[T_-1]; f=A.rgb(np.array(e.P[q])).reshape(-1,3).astype(int)[m-1]; ok&=bool((C[...,2]>C[...,0]+60).all() and (C.sum(-1)>=f.sum()-6).all())
        rip=T_!=m
        if ok and 0<rip.sum()<=20: G['water'][t]=[np.where(rip&z,m,T_) for z in (Lx<0,Lx>2.6,Lx>1.6,Lx<1.2)]
    print('quietos',len(quiet),quiet[:12]); order=list(G['flower'])+list(G['water']); n=len(e.tiles); rest=[i for i in range(n) if i not in set(order)]
    k=min(512,n)-len(order); new=rest[:k]+order+rest[k:]; pos={o:i for i,o in enumerate(new)}; e.tiles=[e.tiles[i] for i in new]
    e.meta=[(tuple((v&~1023)|pos[v&1023] if v else 0 for v in m),a) for m,a in e.meta]
    out={}; i=k
    for g in G:
        out[g]=(i,[np.array([G[g][t][f] for t in G[g]]) for f in range(4)]); i+=len(G[g])
        for q,t in enumerate(G[g]): e.tiles[out[g][0]+q]=G[g][t][0]
    return out
def junta():
    import a_rom3 as A3; A3.UMB=float(__import__('os').environ.get('UMB','5'))
    CP,CT,CM,CK=pickle.load(open('/tmp/kt/m_C2.pkl','rb')); clave=lambda c:(c[0].tobytes(),c[1].tobytes(),c[2]); mio=[i for i,c in enumerate(e.cel) if clave(c) not in CK]
    e.P,e.tiles,e.meta,ids=A3.cocina([e.cel[i] for i in mio],13-len(CP),CP,CT,CM); e.id=[CK.get(clave(c)) for c in e.cel]
    for i,j in zip(mio,ids): e.id[i]=j
    from union103 import franja
    malo=[p for p in franja('N') if at_id(*p)>=len(CM)]; assert not malo,malo[:5]
    global NCOM; NCOM=len(CT)
if __name__=='__main__':
    junta(); AN=animate(); print({k:(v[0],len(v[1][0])) for k,v in AN.items()}); print('cueva',e.id[NC_:NC_+2]); pickle.dump((e.P,e.tiles,e.meta,e.id,ref,AN),open('/tmp/kt/t_N.pkl','wb'))
    Z=[]
    for f in range(4):
        ti=list(e.tiles)
        for s,fr in AN.values():
            for q,t in enumerate(fr[f]): ti[s+q]=t
        pic=[draw(m,ti) for m,_ in e.meta]; im=np.zeros((bh*16,bw*16,3),np.uint8)
        for n,i in enumerate(ref): y,x=divmod(n,bw); im[y*16:y*16+16,x*16:x*16+16]=pic[e.id[i]]
        Image.fromarray(im).save(f"/tmp/ref/t_N{f or ''}.png")

