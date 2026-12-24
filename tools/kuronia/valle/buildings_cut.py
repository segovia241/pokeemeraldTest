"""Every building we have, cut out, numbered and measured."""
import numpy as np,json,os
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
R='/home/claude/pokeemeraldTest/tools/kuronia/'
def piezas(a,caja,umbral=1200,junta=1):
    x0,y0,x1,y1=caja; s=a[y0:y1,x0:x1]; m=s[...,3]>250
    l,n=nd.label(nd.binary_dilation(m,np.ones((3,3)),iterations=junta) if junta else m,np.ones((3,3))); out=[]
    for i,q in enumerate(nd.find_objects(l)):
        z=(l[q]==i+1)&m[q]
        if z.sum()<umbral: continue
        ys,xs=np.where(z); b=s[q].copy(); b[~z]=0; b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]; out.append((x0+q[1].start,y0+q[0].start,Image.fromarray(b)))
    return out
if __name__=='__main__':
    a=np.array(Image.open('/mnt/user-data/uploads/3800afa8-image.png').convert('RGBA'))
    print(np.unique(a[1080:2300,540:,3],return_counts=True))
    P=piezas(a,(536,1080,2240,1640))+piezas(a,(0,1795,2240,2240))
    print(len(P)); [print(i,x,y,b.size) for i,(x,y,b) in enumerate(P)]
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14); o=Image.new('RGB',(1500,3200),(110,160,90)); d=ImageDraw.Draw(o); X=Y=h=0
    for i,(x,y,b) in enumerate(P):
        if X+b.width+10>1500: X=0; Y+=h+22; h=0
        d.text((X,Y),str(i),font=f,fill='yellow'); o.paste(b,(X,Y+16),b); X+=b.width+10; h=max(h,b.height)
        b.save(f'/tmp/kt/mg/edif/h{i:02d}.png')
    o.crop((0,0,1500,Y+h+24)).save('/tmp/m/cat0.png')
