"""Beach umbrellas seen as the rest of the map is, from the front and a little above, with their pole and their shadow."""
import numpy as np
from PIL import Image
K=(56,48,56,255); BL=((250,248,240),(214,216,214)); SOM=(200,186,144,255)
def sombrilla(c,giro=0.,R=17,alto=13,ras=6.5):
    a=np.zeros((48,48,4),np.uint8); n=np.zeros((48,48),int)-1; cx,cy=23.5,20.; g=np.deg2rad(giro)
    yy,xx=np.mgrid[0:48,0:48]; a[((xx-27)/13.)**2+((yy-41.5)/4.2)**2<1]=SOM
    for t in np.linspace(0,1,120):                                      # pole
        x=cx+np.sin(g)*(-t*22)+0; y=cy+t*22*np.cos(g); X=int(round(x)); Y=int(round(y)); a[Y,X-1]=K; a[Y,X]=(236,226,206,255); a[Y,X+1]=(176,150,122,255); a[Y,X+2]=K
    la=np.linspace(0,np.pi/2,90); ph=np.linspace(-np.pi,np.pi,720); P,L=np.meshgrid(ph,la); o=np.argsort(np.cos(P).ravel(),kind='stable'); P=P.ravel()[o]; L=L.ravel()[o]
    ond=1.+.0*P; x=R*np.sin(L)*np.sin(P); y=-alto*np.cos(L)+ras*np.sin(L)*np.cos(P); y=y+1.8*np.clip((L-1.)/.57,0,1)*np.abs(np.cos(P*4))*(np.cos(P)>-.2)
    X=np.round(cx+x*np.cos(g)-y*np.sin(g)).astype(int); Y=np.round(cy+x*np.sin(g)+y*np.cos(g)).astype(int); pan=(np.floor((P+np.pi+np.pi/8)/(np.pi/4)).astype(int))%2; som=((x/R+ .55*np.cos(P)*np.sin(L)-.6*np.cos(L))>.42).astype(int)
    n[Y,X]=pan*2+som
    for v in range(4): a[n==v,:3]=(BL,c)[v//2][v%2]; a[n==v,3]=255
    from scipy import ndimage as nd
    d=nd.binary_fill_holes(n>=0); h=d&(n<0); i=nd.distance_transform_edt(n<0,return_indices=True)[1]; a[h]=a[i[0][h],i[1][h]]; a[h,3]=255; p=np.pad(d,1); b=d&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); a[b]=K
    tx,ty=cx+alto*np.sin(g),cy-alto*np.cos(g); a[int(ty)-1:int(ty)+1,int(tx):int(tx)+2]=K; return Image.fromarray(a)
AZ=((92,186,202),(56,146,174)); RO=((242,146,136),(208,108,112))
