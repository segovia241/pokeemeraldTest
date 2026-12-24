# capas.py : every cell as two layers: what lies on the ground, and what stands in front of whoever walks there
import pickle,numpy as np
from pals import v5,v8
TR=-1
def capas(d,x0=0,y0=0,w=None,h=None):
    W,H=d['W'],d['H']; w=w or W; h=h or H; B=np.array(d['base'].convert('RGB')).astype(int); im=d['im'].astype(int); pas=d['pas']
    pad=128; al_del=np.zeros((H*16+2*pad,W*16+2*pad),bool); al_mis=al_del.copy()       # opaque or shaded pixels: of sprites whose foot is lower than the cell, and of those of the same row
    yy=np.arange(H*16+2*pad)-pad; fila=yy//16
    for pie,i,b,x,y in d['sp']:
        X,Y=int(x*16)+pad,int(y*16)+pad; hh,ww=b.shape[:2]; m=b[...,3]>0; f=fila[Y:Y+hh][:,None]
        al_del[Y:Y+hh,X:X+ww]|=m&(f<pie-1); al_mis[Y:Y+hh,X:X+ww]|=m&(f>=pie-1)
    c=lambda a:a[pad:-pad,pad:-pad]; al_del,al_mis=c(al_del),c(al_mis); out={}
    for cy in range(y0,y0+h):
        for cx in range(x0,x0+w):
            s=np.s_[cy*16:cy*16+16,cx*16:cx*16+16]; g=v5(B[s]); f=v5(im[s]); de=al_del[s]; mi=al_mis[s]; walk=(cx,cy) in pas
            top=np.full((16,16,3),TR); 
            if walk and de[:15].any():                       # someone passes behind: the front layer covers him, the rest is ground
                top[de]=f[de]; bot=g.copy(); q=mi&~de; bot[q]=f[q]; tipo=0
            else: q=de|mi; top[q]=f[q]; bot=g; tipo=1
            out[cx-x0,cy-y0]=[bot,top,tipo,walk]
    return out
def losas(cel):
    """the four 8x8 pieces of each layer; ground wholly covered is dropped"""
    for c in cel:
        b,t=c[0].copy(),c[1].copy()
        for q in(np.s_[:8,:8],np.s_[:8,8:],np.s_[8:,:8],np.s_[8:,8:]):
            tq=t[q]; lleno=(tq[...,0]>=0).all()
            if lleno and c[2]==1: yield b,q,None,tq
            else: yield b,q,b[q],(tq if (tq[...,0]>=0).any() else None)
def nor(a): return min(q.astype(np.int8).tobytes() for q in(a,a[:,::-1],a[::-1],a[::-1,::-1]))
