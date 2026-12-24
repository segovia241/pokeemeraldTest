# cesped.py : detail for the flat lawn, in whole-cell patterns so that it still fits the GBA's tiles.
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as dist
BASE,DARK,LITE=(136,194,104),(104,164,82),(168,218,124)
P_BASE,P_DARK,P_LITE=(106,170,84),(84,146,70),(128,190,98)
V=[dict(d=[(2,2,2,1),(9,5,2,2),(5,11,1,2),(13,13,2,1),(12,1,1,1)],l=[(6,3,2,2),(12,9,2,1),(1,8,1,1),(7,14,2,1)]),
   dict(d=[(4,1,1,2),(11,3,2,1),(1,9,2,2),(8,12,2,1),(14,8,1,1)],l=[(8,6,2,1),(3,13,2,2),(13,12,1,1),(1,4,1,1)]),
   dict(d=[(7,2,2,2),(1,5,1,1),(13,7,2,1),(4,13,2,1),(10,10,1,1)],l=[(2,9,2,1),(11,13,2,2),(12,2,1,1),(5,6,1,1)])]
BLADES={'a':(["  #    #   "," #o#  #o#  "," #oo##oo## ","#oo#oo#oo#o","#ooo#oo#oo#"," ##ooooo## ","   #####   "]),
        'b':(["    #    "," # #o# # ","#o##o##o#","#oo#o#oo#"," #oo#oo# ","  #####  "]),
        'c':(["  #   #  "," #o# #o# ","#oo###oo#","#ooo#ooo#"," ##ooo## ","   ###   "]),
        'd':([" #  # ","## ## "," #o#o#"," #o#o#"])}
SHROOM=[" ### ","#rwr#","#rrr#"," #w# "," #w# "]
STONE=[" ## ","#gl#","#gg#"," ## "]
CLOVER=[" ## ","#oo#","#oo#"," ## "]
def stamp(a,ok,x,y,lines,col):
    for j,l in enumerate(lines):
        for i,c in enumerate(l):
            if c in col and 0<=y+j<a.shape[0] and 0<=x+i<a.shape[1] and ok[y+j,x+i]: a[y+j,x+i,:3]=col[c]
QUIETO=[]; QUIETO_X=[]
def detail(im,level,avoid=set(),gold=(),org=(17,13),seed=7,lean=False,stamps=True,calm=False):   # lean: one ground pattern in the cells an edge crosses; stamps=False: the ground without tufts
    a=np.array(im); H,W=a.shape[:2]; h,w=H//16,W//16; q=a[...,:3].astype(int)
    lawn=(q[...,1]>q[...,0]+30)&(q[...,1]>q[...,2]+50)&(q[...,1]>165); ok=dist(np.pad(lawn,1,mode='edge'))[1:-1,1:-1]>1.4
    from scipy.ndimage import binary_closing
    lawnf=binary_closing(lawn,iterations=1)
    full=(ok&lawnf).reshape(h,16,w,16).all((1,3))
    r=np.random.default_rng(seed); Y,X=np.mgrid[0:H,0:W]
    patch=np.zeros((H,W),bool)
    if level>=2:                                          # darker patches: a few blobs on the grid of cell corners, the edge the same for every like corner
        n=r.random((h+1,w+1)); s=(n+np.roll(n,1,0)+np.roll(n,1,1)+np.roll(n,(1,1),(0,1)))/4; c=(s>(.62 if calm else .53)).astype(float)
        for y0,y1 in QUIETO: c[max(0,y0):y1+1]=0        # rows beside the seam of two maps: one tone
        for x0,x1 in QUIETO_X: c[:,max(0,x0):x1+1]=0
        fy,fx=(Y%16+.5)/16,(X%16+.5)/16; cy,cx=Y//16,X//16; v=c[cy,cx]*(1-fy)*(1-fx)+c[cy,cx+1]*(1-fy)*fx+c[cy+1,cx]*fy*(1-fx)+c[cy+1,cx+1]*fy*fx
        wob=np.array([0,1,1,0,-1,-1,0,1,0,-1,0,1,1,-1,-1,0])*.045; patch=(v+wob[Y%16]*((X//2)%2*2-1)+wob[(X+5)%16]*((Y//2)%2*2-1))>.5
    a[lawnf&ok,:3]=BASE; a[lawnf&ok&patch,:3]=P_BASE
    for cy in range(h):
        for cx in range(w):
            v=V[(cx*5+cy*3+(cx*cy)%4)%3 if not lean or full[cy,cx] else 0]
            for k,(cd,cp) in (('d',(DARK,P_DARK)),('l',(LITE,P_LITE))):
                for x,y,dx,dy in v[k]:
                    s=np.s_[cy*16+y:cy*16+y+dy,cx*16+x:cx*16+x+dx]; m=ok[s]&lawnf[s]; p=patch[s]; b=a[s]; b[m&~p,:3]=cd; b[m&p,:3]=cp
    if not stamps: return Image.fromarray(a)
    def fits(x,y,l): hh,ww=len(l),max(map(len,l)); return y+hh<=H and x+ww<=W and ok[y:y+hh,x:x+ww].all()
    G,GO=(70,128,58),(158,214,108); busy=lambda cx,cy:(cx-org[0],cy-org[1]) in avoid
    spots=dict(a=[(2,5)],b=[(5,8),(1,2)],c=[(3,3),(6,9)],d=[(2,2),(9,8),(5,11)])
    for cy in range(h):
        for cx in range(w):
            if busy(cx,cy): continue
            if calm and r.random()<.5: continue
            u=r.random(); big={1:.16,2:.20,3:.24}[level]
            if u<big: k='abc'[int(r.integers(3))]
            elif u<big+.34: k='d'
            else: k=None
            if k:
                for t in spots[k]:
                    x,y=cx*16+t[0],cy*16+t[1]
                    if fits(x,y,BLADES[k]): stamp(a,ok,x,y,BLADES[k],{'#':G,'o':GO}); 
                    if k!='d': 
                        if fits(x,y,BLADES[k]): break
                continue
            if level>=2 and u<big+.50:
                for x,y in ((2,3),(9,6),(4,10),(11,12)):
                    if fits(cx*16+x,cy*16+y,CLOVER): stamp(a,ok,cx*16+x,cy*16+y,CLOVER,{'#':(74,138,66),'o':(126,194,92)})
                for x,y in ((7,8),(13,4),(3,14)):
                    if ok[cy*16+y,cx*16+x]: a[cy*16+y,cx*16+x,:3]=(240,248,216)
            elif level>=3 and u<big+.60:
                col=((250,250,236),(250,214,90),(230,170,214))[int(r.integers(3))]
                for x,y in ((3,4),(11,7),(6,12)):
                    if not ok[cy*16+y-1:cy*16+y+3,cx*16+x-1:cx*16+x+2].all(): continue
                    for i,j in ((0,-1),(-1,0),(1,0),(0,1)): a[cy*16+y+j,cx*16+x+i,:3]=col
                    a[cy*16+y,cx*16+x,:3]=(232,150,60); a[cy*16+y+2,cx*16+x,:3]=G
            elif level>=3 and u<big+.65:
                x,y=cx*16+6,cy*16+7
                if fits(x,y,SHROOM): stamp(a,ok,x,y,SHROOM,{'#':(96,60,48),'r':(214,122,92),'w':(244,228,204)})
            elif level>=3 and u<big+.69:
                for x,y in ((4,5),(9,10)):
                    if fits(cx*16+x,cy*16+y,STONE): stamp(a,ok,cx*16+x,cy*16+y,STONE,{'#':(92,104,96),'g':(150,158,150),'l':(206,212,204)})
    if level>=3:                                          # golden leaves under the golden trees
        for gx,gy in gold:
            x0,y0=(gx+org[0])*16-20,(gy+org[1])*16+6
            if lean: r=np.random.default_rng(3)
            for _ in range(110):
                x,y=x0+int(r.integers(0,72)),y0+int(r.integers(0,42))
                if y+1<H and x+1<W and ok[y,x]: a[y,x:x+2,:3]=((222,180,62),(196,140,48))[int(r.integers(2))]; a[y+1,x,:3]=(160,112,44)
    return Image.fromarray(a)
