# outlines for the HGSS rooms: tells furniture from room (floor, wall, rug), then draws its edge
import numpy as np, sys
from PIL import Image,ImageDraw,ImageFont
H='/tmp/dl/pack/GBA-Tileset-Patches/HGSS Graphics Style Patch/previews/'
def load(n): return np.array(Image.open(H+n+'.png').convert('RGB')).astype(int)
def furniture(a,boxes,room):
    """boxes: rectangles (px) holding objects; room: colours of floor, wall and rug around them. What the outside reaches through room colours is not furniture."""
    h,w=a.shape[:2]; m=np.zeros((h,w),bool); lab=np.zeros((h,w),int)
    for k,(x0,y0,x1,y1) in enumerate(boxes):
        s=a[y0:y1,x0:x1]; b=np.zeros(s.shape[:2],bool)
        for c in room: b|=(np.abs(s-np.array(c)).sum(-1)<=6)
        free=np.zeros_like(b); H_,W_=b.shape
        todo=[(y,x) for y in range(H_) for x in range(W_) if (y in(0,H_-1) or x in(0,W_-1)) and b[y,x]]
        for p in todo: free[p]=1
        while todo:
            y,x=todo.pop()
            for q in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
                if 0<=q[0]<H_ and 0<=q[1]<W_ and b[q] and not free[q]: free[q]=1; todo.append(q)
        ob=~free; r=np.zeros_like(ob); c_=np.zeros_like(ob)              # what lies between two edges of a piece belongs to it
        for y in range(H_):
            i=np.where(ob[y])[0]
            if len(i): r[y,i[0]:i[-1]+1]=1
        for x in range(W_):
            i=np.where(ob[:,x])[0]
            if len(i): c_[i[0]:i[-1]+1,x]=1
        free=~(ob|(r&c_))
        m[y0:y1,x0:x1]|=~free; lab[y0:y1,x0:x1]=np.where(~free,k+1,lab[y0:y1,x0:x1])
    return m,lab
INK=np.array([41,49,74])
def outline(a,lab,mode):
    o=a.copy(); h,w=lab.shape
    for y in range(h):
        for x in range(w):
            k=lab[y,x]
            if mode=='dentro':
                if k and any(not(0<=y+e<h and 0<=x+d<w) or lab[y+e,x+d]!=k for d,e in((1,0),(-1,0),(0,1),(0,-1))): o[y,x]=(a[y,x]*.28+INK*.72)
            elif not k and any(0<=y+e<h and 0<=x+d<w and lab[y+e,x+d] for d,e in((1,0),(-1,0),(0,1),(0,-1))): o[y,x]=INK
    return o
def pal(a,cells): return {tuple(c) for x,y in cells for c in a[y*16:y*16+16,x*16:x*16+16].reshape(-1,3)}
