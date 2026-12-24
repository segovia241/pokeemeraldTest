# ruta6.py : Route 101 with a path worn by feet: it wears out inside the tall grass, comes back beyond it, and its branch leads to the shore.
import sys; sys.path[:0]=['/tmp/kt']
import ruta5 as Z5; from ruta5 import *; import ruta as Q, villa as V
from scipy.ndimage import gaussian_filter
Q.sandR={p for p in Q.sandR if not(p[0]>=9 and p[1] in (13,14,15))}|R_({13:[(12,14)],14:[(9,14)],15:[(9,12)]})
Q.sandR-={(4,7),(4,8),(7,8),(8,12)}; Q.sandR|={(5,8),(6,8)}
Q.STUMP=[(16,14)]; Q.BUR=[(10,12) if b==(10,11) else b for b in Q.BUR if b!=(13,13)]; Q.FLR['b']=[p for p in Q.FLR['b'] if p not in ((12,13),)]+[(15,13)]
TRAIL=[(6.3,12.3),(6.2,11.2),(5.8,10.2),(5.8,9.3),(6.1,8.4)]                 # through the grass, in cells
EXTRA=[]    # where the sand just fades
Q.GRASS|={(5,9),(6,9),(5,10),(6,10),(5,11),(6,11)}; Q.GRASS-=Q.sandR|set(Q.STUMP)
WORN={(5,9),(6,9),(5,10),(6,10),(5,11),(6,11)}
def worn(im):
    a=np.array(im); H,W=a.shape[:2]; ox,oy=17,13; Y,X=np.mgrid[0:H,0:W]; sx,sy=(X+.5)/16-ox,(Y+.5)/16-oy
    c=a[(oy+14)*16+4:(oy+14)*16+12,(ox+10)*16:(ox+11)*16,:3].reshape(-1,3); u,n=np.unique(c,axis=0,return_counts=True); S=u[n.argmax()].astype(int); edge=(S*.86+np.array([-6,6,-14])).clip(0,255).astype(int)
    q=a[...,:3].astype(int); lawn=(q[...,1]>q[...,0]+18)
    r=np.random.default_rng(11); no=gaussian_filter(r.random((H//2+1,W//2+1)),1.1); no=(no-no.mean())/no.std(); no=np.kron(no,np.ones((2,2)))[:H,:W]
    def dist(pl):
        best=np.full((H,W),9.); t=np.zeros((H,W)); L=len(pl)-1
        for i,((x0,y0),(x1,y1)) in enumerate(zip(pl,pl[1:])):
            k=np.clip(((sx-x0)*(x1-x0)+(sy-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1); d=np.hypot(sx-x0-k*(x1-x0),sy-y0-k*(y1-y0)); m=d<best; best[m]=d[m]; t[m]=((i+k)/L)[m]
        return best,t
    d,t=dist(TRAIL); v=1.15-d*1.05-.26*np.sin(np.pi*t)**2+no*.2; m=v>.36; near=d+0
    for e in EXTRA: d,t=dist(e); m|=(.95-d*1.5-t*.75+no*.3)>.42
    m&=lawn|(near<.95); from scipy.ndimage import binary_dilation,label
    l,k=label(m); 
    for i in range(1,k+1):
        if (l==i).sum()<5: m[l==i]=False
    ring=binary_dilation(m)&~m&lawn; a[ring,:3]=(a[ring,:3]*.45+np.array([96,150,74])*.55).astype(np.uint8); a[m,:3]=S; sp=m&((X*7+Y*13)%29==0); a[sp,:3]=edge
    return Image.fromarray(a)
def trodden(b,k=0):
    """the plant as it stays where people walk: smaller, whole"""
    q=b.crop((0,0,16,18)).resize((11,12),Image.NEAREST); o=Image.new('RGBA',b.size); o.alpha_composite(q,((1,5,3)[k%3],b.size[1]-12-k%2)); return o
def setup6(people=()):
    W=setup3(people); g0=V.TONE['ground']; W['tone']['ground']=lambda im:worn(g0(im)); p=plant(); W['props']=[(trodden(b,x+2*y) if (x,y) in WORN and b.size==p.size else b,x,y) for b,x,y in W['props']]; return W
GENTE=[(who('nate'),7,15),(who('youngster'),12,2),(who('lass',1),13,13)]; MONS=[('taillow','R',7,6),('wurmple','R',17,12),('lotad','D',13,9),('zigzagoon','R',2,10),('poochyena','L',4,15)]
if __name__=='__main__':
    setup6(); sur,nor=(7,18),(10,0); r=reach(sur); land={p for p in r if 0<=p[1]<=18}; G=Q.GRASS
    print('pasos',pasos(sur,nor),pasos(nor,sur),pasos(nor,sur,G),'sin hierba',nor in reach(sur,G),'hierba %.0f%%'%(100*len(G&land)/len(land)),'fuera',sorted(G-r),[p[-2:] for p in GENTE+MONS if tuple(p[-2:]) not in r|Q.lakeR])
    setup6(GENTE+[(mon(p)[d][0],x,y) for p,d,x,y in MONS]); U=M.town('KV','x'); P='/home/claude/pokeemeraldTest/previews/mapa/'
    m=shots(*U,-6,-4,31,27); m.resize((m.width*3,m.height*3),0).save(P+'ruta101_v6_boceto.png'); m.crop((60,40,420,390)).resize((1080,1050),0).save('/tmp/ref/z.png')
