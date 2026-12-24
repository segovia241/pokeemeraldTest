from littleroot_v3_sketch_8 import *
X0,W1,H1=4,32,29
def nor(q): return min(q.tobytes(),q[:,::-1].copy().tobytes(),q[::-1].copy().tobytes(),q[::-1,::-1].copy().tobytes())
g=lambda a:(a//8*8).astype(np.uint8)
full=g(np.array(m.im.convert('RGB')))[:H1*16,X0*16:(X0+W1)*16]; base=g(BASE)[:H1*16,X0*16:(X0+W1)*16]
def tiles(a): return {nor(a[y:y+8,x:x+8]) for y in range(0,a.shape[0],8) for x in range(0,a.shape[1],8)}
print('compuesto',len(tiles(full)),'colores',len(np.unique(full.reshape(-1,3),axis=0))); tb=tiles(base); print('suelo',len(tb),'colores',len(np.unique(base.reshape(-1,3),axis=0)))
# overlay: pixels that props change, on transparent
dif=(full!=base).any(-1); ov=np.dstack([full*dif[...,None],dif.astype(np.uint8)*255]); to=tiles(ov); print('encima',len(to)-1,'suma',len(tb)+len(to)-1)
q=set(); 
for y in range(0,H1*16,16):
    for x in range(0,W1*16,16): q.add(full[y:y+16,x:x+16].tobytes())
print('metatiles',len(q))
# where the overlay goes, by piece
def solo(b):
    a=np.array(b); a=np.dstack([g(a[...,:3])*(a[...,3:]>0),(a[...,3]>0).astype(np.uint8)*255]); h=-a.shape[0]%8; w=-a.shape[1]%8; a=np.pad(a,((h,0),(0,w),(0,0))); return tiles(a)
C_={n:len(solo(IMG[n])) for n in IMG}; print('casas',C_); print('arboles',{k:len(solo(S[k])) for k in S if not k.endswith('s') and k!='V'})
