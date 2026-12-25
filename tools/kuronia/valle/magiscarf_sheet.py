import numpy as np
from PIL import Image
from scipy import ndimage as nd
A=np.array(Image.open(__file__.rsplit('/',2)[0]+'/tilesets/magiscarf/tileset_ver3.png').convert('RGB'))
H,W=A.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
B0=(A==255).all(-1); B1=(A==(229,236,232)).all(-1)
par=((yy//16+xx//16)%2)
# which parity is white
s=(B0&(par==0)).sum()>(B0&(par==1)).sum()
bg=np.where((par==0)==s,B0,B1)
RGBA=np.dstack([A,np.where(bg,0,255).astype(np.uint8)])
def t(x,y,w=1,h=1): return Image.fromarray(RGBA[y*16:(y+h)*16,x*16:(x+w)*16])
