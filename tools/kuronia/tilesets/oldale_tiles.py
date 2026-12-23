# oldale_tiles.py [--write] : the layers of oldale_rom.py -> palettes, tiles, metatiles, map, doors.
import sys,pickle; sys.path[:0]=['/tmp/kt']
import a_rom2 as A, numpy as np
from PIL import Image
D=pickle.load(open('/tmp/kt/oldale_rom.pkl','rb')); bx,by,bw,bh=D['box']; walk=D['walk']; DO=D['door']
U,OV,F=(np.array(D[k]) for k in('U','OV','F')); CX=lambda x:(x+17)*16; CY=lambda y:(y+13)*16
at=lambda a,x,y:a[CY(y):CY(y)+16,CX(x):CX(x)+16]
e=A.Edificio(); e.fijos=4
def cell(x,y):
    if (x,y) in walk:
        o=at(OV,x,y); return A.v555(at(U,x,y)[...,:3]),np.where(o[...,3]>127,A.v555(o[...,:3]),A.T)
    return A.v555(at(F,x,y)[...,:3]),np.full((16,16),A.T)
B={**{(x,-2):'MB_NORTH_ARROW_WARP' for x in(11,12)},**{(x,21):'MB_SOUTH_ARROW_WARP' for x in(8,9)},**{(-3,y):'MB_WEST_ARROW_WARP' for y in(10,11)}}
for d in DO: e.cel.append(cell(*d)+('MB_ANIMATED_DOOR',))
ref=[]
for y in range(by,by+bh):
    for x in range(bx,bx+bw):
        if (x,y) in DO: ref.append(DO.index((x,y))); continue
        e.cel.append(cell(x,y)+(B.get((x,y),0),)); ref.append(len(e.cel)-1)
if __name__=='__main__':
    o=Image.new('RGB',(4*330,330))
    for i,d in enumerate(DO): o.paste(Image.fromarray(at(F,*d)[...,:3]).resize((320,320),0),(i*330,0))
    o.save('/tmp/ref/doors.png')
    e.cocina(); pickle.dump((e.P,e.tiles,e.meta,e.id,ref),open('/tmp/kt/oldale_tiles.pkl','wb'))
    # draw it back from the tiles
    def draw(mt):
        m,_=mt; o=np.zeros((16,16,3),np.uint8)
        for k,v in enumerate(m):
            t=e.tiles[v&1023]; t=t[:,::-1] if v&1024 else t; t=t[::-1] if v&2048 else t; p=np.array([[0,0,0]]+[list(A.rgb(np.array(c))) for c in e.P[v>>12]]); Y,X=k%4//2*8,k%2*8; q=o[Y:Y+8,X:X+8]; q[t>0]=p[t][t>0]
        return o
    pic=[draw(m) for m in e.meta]; im=np.zeros((bh*16,bw*16,3),np.uint8)
    for n,i in enumerate(ref): y,x=divmod(n,bw); im[y*16:y*16+16,x*16:x*16+16]=pic[e.id[i]]
    Image.fromarray(im).save('/tmp/ref/rom_tiles.png'); Image.fromarray(im[100:460,120:620]).resize((1500,1080),0).save('/tmp/ref/z.png')
