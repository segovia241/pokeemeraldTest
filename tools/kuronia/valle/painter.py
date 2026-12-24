# base.py : a painter for maps of our own, free of the game's old palettes: organic shores, cliffs, trees in several tones
import sys,contextlib,io; sys.path[:0]=['/tmp/kt']
with contextlib.redirect_stdout(io.StringIO()): 
    from r102n import OR,V,M,who,mon,plant,g48
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
KA=Image.open('/tmp/ref/kz_all.png').convert('RGB'); BG=np.array(KA.getpixel((2,2)))
def pz(x0,y0,x1,y1,sombra=False):
    a=np.array(KA.crop((x0,y0,x1,y1)).convert('RGBA')); q=a[...,:3].astype(int); f=np.abs(q-BG).sum(-1)<14; s=np.abs(q-np.array((92,58,96))).sum(-1)<34; a[f]=0; a[s]=(60,34,30,70) if sombra else 0; return Image.fromarray(a)
def rampa(b,ramp,lo=30,hi=215,m=None):
    a=np.array(b.convert('RGBA')); q=a[...,:3].astype(float); l=q@np.array((.3,.59,.11)); k=a[...,3]>128
    if m is not None: k&=m(q)
    r=np.array(ramp,float); t=np.clip((l-lo)/(hi-lo),0,1)*(len(r)-1); i=np.clip(t.astype(int),0,len(r)-2); f=(t-i)[...,None]; c=r[i]*(1-f)+r[i+1]*f; a[k,:3]=c[k]; return Image.fromarray(a)
follaje=lambda q:q[...,1]>=q[...,0]-6
R_=lambda d:{(x,y) for y,l in d.items() for a,b in l for x in range(a,b+1)}
class Mapa:
    def __init__(s,w,h,pal): s.w,s.h,s.P=w,h,pal; s.im=np.zeros((h*16,w*16,3)); s.capa=[]; s.rng=np.random.default_rng(8)
    def celdas(s,c):
        m=np.zeros((s.h+4,s.w+4),bool)
        for x,y in c:
            if -2<=x<s.w+2 and -2<=y<s.h+2: m[y+2,x+2]=1
        return m
    def forma(s,c,r=6,onda=(0,0,1,1,1,0,0,-1,-1,0,0,1,1,0,-1,0)):  # cells to a soft outline; the wobble repeats every tile, so the pieces do too
        m=np.kron(s.celdas(c),np.ones((16,16),bool)); d=nd.distance_transform_edt
        m=d(~(d(m)>r))>0 if 0 else m
        ab=d(d(m)<=r)>0; e=d(m)>r; op=d(~e)<=r; g=~op; e2=d(g)>r; m=~(d(~e2)<=r)
        H,W=m.shape; o=np.array(onda); f=d(m)-d(~m); yy,xx=np.mgrid[0:H,0:W]; m=f+o[xx%16]*.9+o[(yy+5)%16]*.9>0; return m[32:-32,32:-32]
    def suelo(s):
        P=s.P; H,W=s.im.shape[:2]; s.im[:]=P['suelo'][1]; r=np.random.default_rng(1); pat=np.zeros((4,32,32),int)
        for k in range(4):
            for _ in range(26):
                x,y=r.integers(0,30),r.integers(0,32); v=r.choice((1,2,2)); pat[k,y,x:x+r.integers(2,4)]=v
        for y in range(0,H,32):
            for x in range(0,W,32):
                p=pat[r.integers(0,4)][:H-y,:W-x]; b=s.im[y:y+32,x:x+32]; b[p==1]=P['suelo'][2]; b[p==2]=P['suelo'][0]
    def tierra(s,c):
        m=s.forma(c,7); P=s.P['tierra']; d=nd.distance_transform_edt(m); s.im[m]=P[1]; s.im[m&(d<=1.5)]=P[3]; s.im[m&(d>1.5)&(d<=3)]=P[0]; r=np.random.default_rng(2); H,W=m.shape
        for _ in range(int(m.sum()/70)):
            x,y=r.integers(0,W-3),r.integers(0,H)
            if m[y,x:x+3].all() and d[y,x]>4: s.im[y,x:x+r.integers(1,4)]=P[r.choice((0,2,2))]
    def sombras(s,c,t):                                         # wide soft stains on the lawn
        m=s.forma(c,9); s.im[m]=s.im[m]*(1-t)+np.array(s.P['mancha'])*t
    def agua(s,c,orilla=9):
        P=s.P['agua']; m=s.forma(c,6); s.mA=m; H,W=m.shape; yy,xx=np.mgrid[0:H,0:W]; s.im[m]=P[1]; r=np.random.default_rng(3); pat=np.zeros((32,32),int)
        for _ in range(20): x,y=r.integers(0,28),r.integers(0,32); pat[y,x:x+r.integers(2,5)]=1; pat[(y+1)%32,x+1:x+r.integers(2,4)]=2
        q=pat[yy%32,(xx+(yy//32%2)*13)%32]; s.im[m&(q==1)]=P[2]; s.im[m&(q==2)]=P[0]
        n=np.zeros((H,W),int); c_=np.full(W,99)                 # how far below the bank above
        for y in range(H): c_=np.where(m[y],c_+1,0); n[y]=c_
        d=nd.distance_transform_edt(m); w=np.array((0,1,1,0,0,1,2,2,1,0,0,1,1,2,1,0))[xx%16]; b=orilla+w-1; O=s.P['orilla']
        s.im[m&(d<=5)&(n>b)]=P[3]; cara=m&(n<=b)&(n>0); t=n/np.maximum(b,1); s.im[cara]=O[1]; s.im[cara&(t<.34)]=O[2]; s.im[cara&(t>.72)]=O[0]; s.im[cara&(((xx*5+n*3)%11)<2)&(t>.2)]=O[0]
        es=m&(n>b)&((n<=b+1)|((d<=1.6)&(n>b))); s.im[es]=P[4]; s.im[m&(n==b+2)&(xx%7<4)]=P[3]
        g=~m; e=nd.distance_transform_edt(g); s.im[g&(e<=1)]=O[0]; s.im[g&(e>1)&(e<=2.3)]=O[3]
    def cascada(s,x0,y0,w,h):
        P=s.P['agua']; X,Y,W,H=x0*16,y0*16,w*16,h*16; r=np.random.default_rng(5); col=r.integers(0,4,32); lar=r.integers(0,7,32)
        for x in range(W):
            k=col[x%32]
            for y in range(H):
                c=(P[1],P[3],P[1],P[2])[k]; 
                if (y+lar[x%32]*3)%14<4 and k in(1,3): c=P[4] if k==1 else P[3]
                if y<5-(x%5==2)-(x%3==1)*2: c=P[4]
                if y>H-7+lar[(x+3)%32]%4: c=P[4]
                elif y>H-10 and x%4<2: c=P[3]
                if x in(0,W-1): c=P[0]
                s.im[Y+y,X+x]=c
            for y in range(H,H+4+lar[(x*2)%32]%3):
                if (x*3+y*5)%7<4: s.im[Y+y,X+x]=P[4]
    def pega(s,b,px,py,pie=None): s.capa.append((py+b.height if pie is None else pie,len(s.capa),b,int(px),int(py)))
    def muro(s,L,quita=(),ramp=None):
        o={}
        for x,y in L:
            if not(-1<=x<=s.w and -1<=y<=s.h) or (x,y) in quita: continue
            i=lambda a,b:(x+a,y+b) in L
            if not all((i(-1,0),i(1,0),i(0,-1),i(0,1))): o[x,y]=OR.P3[0 if not i(-1,0) else 2 if not i(1,0) else 1,0 if not i(0,-1) else 2 if not i(0,1) else 1]
            else:
                for a,b in ((-1,-1),(1,-1),(-1,1),(1,1)):
                    if not i(a,b): o[x,y]=OR.IN[0 if a>0 else 1,0 if b>0 else 1]
        return {k:rampa(b,ramp,25,225) for k,b in o.items()}
    def fin(s):
        im=Image.fromarray(np.clip(s.im,0,255).astype(np.uint8)).convert('RGBA')
        for _,_,b,x,y in sorted(s.capa,key=lambda t:t[:2]):
            c=Image.new('RGBA',im.size); c.paste(b.convert('RGBA'),(x,y)); im=Image.alpha_composite(im,c)
        return im.convert('RGB')
