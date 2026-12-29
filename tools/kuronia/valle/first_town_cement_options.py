"""The first town's streets in cement instead of earth (Noom, 28 Dec 2026: "hagamos en su lugar algo de cemento"): the sixth sketch's plan
with its path paved three ways, for him to choose. 1: plain slabs, drawn here; 2 and 3: the brick and the cobbles of the sheet he sent
(Magiscarf's, credited). A kerb, a darker line, runs where the paving meets the grass. Writes previews/mapa/primer_pueblo_cemento_opciones.png."""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import first_town_sketch_6 as f
S=Image.open('/home/claude/pokeemeraldTest/tools/kuronia/tilesets/magiscarf/tileset_ver3.png').convert('RGB')
def losa():
    t=np.full((16,16,3),(176,180,184),np.uint8); t[0,:]=t[:,0]=(150,154,160); t[1,1:]=t[1:,1]=(190,194,198); t[9,5]=t[4,11]=(160,164,170); return Image.fromarray(t)
TEX=[('1. Losas de cemento lisas',losa()),('2. Ladrillo claro',S.crop((105*16,64*16,106*16,65*16))),('3. Adoquín gris',S.crop((113*16,64*16,114*16,65*16)))]
def pavimenta(im,cam,tex):
    o=im.copy(); a=np.asarray(tex).astype(int); bord=tuple(int(v*.62) for v in a.reshape(-1,3).mean(0)); d=ImageDraw.Draw(o); H,W=cam.shape
    for y in range(H):
        for x in range(W):
            if not cam[y,x]: continue
            o.paste(tex,(x*16,y*16))
            for dx,dy,box in ((0,-1,(0,0,15,0)),(0,1,(0,15,15,15)),(-1,0,(0,0,0,15)),(1,0,(15,0,15,15))):
                X,Y=x+dx,y+dy
                if not(0<=X<W and 0<=Y<H) or not cam[Y,X]: d.rectangle((x*16+box[0],y*16+box[1],x*16+box[2],y*16+box[3]),fill=bord)
    return o
if __name__=='__main__':
    extra,_=f.coloca(f.boceto()); m=f.boceto(extra); base=f.frio(m); cam=f.CAMF; fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    w,h=base.size; o=Image.new('RGB',(w*2+36,(h+44)*2+12+ (220)),'#14161c'); d=ImageDraw.Draw(o)
    for i,(t,tex) in enumerate([('Como estaba: tierra',None)]+TEX):
        X=12+i%2*(w+12); Y=8+i//2*(h+44); im=base if tex is None else pavimenta(base,cam,tex); d.text((X,Y),t,font=fo(22),fill='#ffd24a'); o.paste(im,(X,Y+32))
        if tex is not None:
            c=im.crop((11*16,9*16,26*16,19*16)).resize((360,240),0); o.paste(c,(12+(i-1)*372,(h+44)*2+12)); 
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_cemento_opciones.png')
