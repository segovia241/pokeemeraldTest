from PIL import Image; import numpy as np
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
A=np.array(Image.open('/mnt/user-data/uploads/b8050402-image.jpg').convert('RGB')).astype(float)
sx,px,sy,py=1.636,.784,1.634,.892
nx=int((494-px)/sx); ny=int((490-py)/sy)
yc=py+(np.arange(ny)+.5)*sy-.5; xc=px+(np.arange(nx)+.5)*sx-.5
Y,X=np.meshgrid(yc,xc,indexing='ij'); O=np.dstack([nd.map_coordinates(A[...,k],[Y,X],order=3,mode='nearest') for k in range(3)]).clip(0,255)
Image.fromarray(O.astype(np.uint8)).save('orig.png'); print(O.shape)
def pieza(x0,y0,x1,y1,name,nc=40):
    a=O[y0:y1,x0:x1].copy(); H,W=a.shape[:2]
    gris=(np.abs(a-np.array([163,163,163])).max(-1)<14); blanco=a.min(-1)>236
    osc=a.max(-1)<95
    # outside: flood from the border through white and shadow grey
    libre=(blanco|gris); l,n=nd.label(np.pad(libre,1,constant_values=True)); fuera=(l==l[0,0])[1:-1,1:-1]
    # keep pixels: largest component not outside
    m=~fuera; l,n=nd.label(m,np.ones((3,3))); m=l==1+np.argmax(nd.sum(m,l,range(1,n+1))); m=nd.binary_fill_holes(m); m=nd.binary_opening(m,np.ones((3,3)))
    pts=a[m]; g=pts.mean(1,keepdims=True); f=np.hstack([g*1.0,(pts-g)*2.6]); _,lab=kmeans2(f,nc,minit='++',seed=3,iter=60); c=np.array([np.median(pts[lab==i],axis=0) if (lab==i).any() else np.zeros(3) for i in range(nc)]); g2=c.mean(1,keepdims=True); c=(g2+(c-g2)*1.12).clip(0,255); 
    q=np.zeros((H,W,4),np.uint8); cc=np.round(c).astype(np.uint8); q[m,:3]=cc[lab]; q[m,3]=255
    ys,xs=np.where(m); q=q[ys.min():ys.max()+1,xs.min():xs.max()+1]; im=Image.fromarray(q); im.save(name+'.png'); print(name,im.size,(x0+xs.min(),y0+ys.min())); return im
P=[pieza(14,12,110,135,'casa1'),pieza(108,12,202,135,'casa2'),pieza(201,12,296,135,'casa3'),pieza(14,140,107,262,'centro'),pieza(107,140,268,297,'labc')]
o=Image.new('RGB',(1500,1050),(142,204,120)); x=5;y=5
for i in P[:4]: b=i.resize((i.width*4,i.height*4),0); o.paste(b,(x,y),b); x+=b.width+8
b=P[4].resize((P[4].width*4,P[4].height*4),0); o.paste(b,(5,460),b); o.save('rec.png')
