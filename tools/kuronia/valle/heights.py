# alturas.py : terrain from a true height field. Ground of level k stands at 2k units, water of level k at 2k-1; every drop shows its rock (or its fall)
from painter import *
U=13                                                           # pixels a unit stands for
def roca_tex(pal,seed=3,T=64):
    """facets of broken stone, repeating every T pixels: lit from the upper left"""
    r=np.random.default_rng(seed); n=T//8; pts=[((i+.5+r.uniform(-.38,.38)+(j%2)*.5)*8%T,(j+.5+r.uniform(-.34,.34))*8,r.random()) for j in range(n) for i in range(n)]
    yy,xx=np.mgrid[0:T,0:T]; D=np.stack([np.hypot((xx-px+T/2)%T-T/2,((yy-py+T/2)%T-T/2)*.84) for px,py,_ in pts]); o=np.argsort(D,0); d1=np.take_along_axis(D,o[:1],0)[0]; d2=np.take_along_axis(D,o[1:2],0)[0]; k=o[0]
    P=np.array(pts); dx=((xx-P[k,0]+T/2)%T-T/2); dy=((yy-P[k,1]+T/2)%T-T/2); s=.47+.16*P[k,2]-.032*dx-.058*dy; e=d2-d1; s[e<1.0]=.25; s[(e>=1.0)&(e<1.9)]-=.05; return np.clip(s,0,1)
class Alto(Mapa):
    def campo(s,h,agua):                                       # h: units per cell; agua: which cells are water
        s.hc,s.ac=h,agua; Hh,Ww=s.h*16,s.w*16; top=int(h.max()); s.hp=np.zeros((Hh,Ww),int)
        for t in range(1,top+1):
            c={(x,y) for y in range(-2,s.h+2) for x in range(-2,s.w+2) if h[min(max(y,0),s.h-1),min(max(x,0),s.w-1)]>=t}
            s.hp[s.forma(c,6)]=t
        s.ap=s.hp%2==1
    def pinta(s):
        P=s.P; h=s.hp; Hh,Ww=h.shape; yy,xx=np.mgrid[0:Hh,0:Ww]; s.suelo()
        A=P['agua']; r=np.random.default_rng(3); pat=np.zeros((32,32),int)
        for _ in range(17): x,y=r.integers(0,28),r.integers(0,32); pat[y,x:x+r.integers(2,5)]=1; pat[(y+1)%32,x+1:x+r.integers(2,4)]=2
        q=pat[yy%32,(xx+(yy//32%2)*13)%32]; s.im[s.ap]=A[1]; s.im[s.ap&(q==1)]=A[2]; s.im[s.ap&(q==2)]=A[0]
        cara=np.zeros((Hh,Ww),int); alto=np.zeros((Hh,Ww),int); src=np.zeros((Hh,Ww),bool); lib=np.ones((Hh,Ww),bool)
        for d in range(1,U*8):                                  # the nearest edge above whose face reaches down here
            u=np.roll(h,d,0); a=np.roll(s.ap,d,0); u[:d]=h[:d]; k=lib&((u-h)*U>=d); cara[k]=d; alto[k]=(u-h)[k]*U; src[k]=a[k]; lib&=~k
        s.cara=cara; R=np.array(P['roca'],float); tx=roca_tex(R); T=tx[yy%64,xx%64]
        def piedra(k,luz): 
            v=np.clip(T*luz,0,.999)*(len(R)-1); i=v.astype(int); f=np.round((v-i)*2)/2; c=R[i]*(1-f[...,None])+R[np.minimum(i+1,len(R)-1)]*f[...,None]; s.im[k]=c[k]
        ro=(cara>0)&~src; t=cara/np.maximum(alto,1); piedra(ro,1.34-.66*t); s.im[ro&(cara>=alto-1)]=R[0]
        # sides and backs of every height: rock seen from above
        def corrida(dx,dy):                                     # how far to lower ground in that direction
            o=np.full((Hh,Ww),99); 
            for d in range(1,14):
                z=np.roll(h,(-dy*d,-dx*d),(0,1)); m=(z<h)&(o==99)
                if dx: m[:, -d:]&=dx<0; m[:, :d]&=dx>0
                if dy: m[-d:]&=dy<0; m[:d]&=dy>0
                o[m]=d
            return o
        l,r_,n,su=corrida(-1,0),corrida(1,0),corrida(0,-1),corrida(0,1); w=np.array((0,1,1,2,1,0,0,1,2,2,1,0,-1,0,1,0)); wy=w[yy%16]; wx=w[(xx+5)%16]
        tierra=(~s.ap)&(cara==0); lado=tierra&((l<=8+wy)|(r_<=8+wy)); fondo=tierra&(n<=2+(wx>1)); labio=tierra&(su<=4+wx)
        piedra(lado,1.25); s.im[lado&((l<=1)|(r_<=1))]=R[0]; s.im[lado&((l==2)|(r_==2))]=R[1]
        piedra(labio&~lado,1.75); piedra(fondo&~lado,1.0); s.im[fondo&(n<=1)]=R[0]
        rocoso=lado|fondo|labio; e=nd.distance_transform_edt(~(rocoso|ro)); f_=tierra&~rocoso; s.im[f_&(e<=1)]=P['borde'][0]; s.im[f_&(e>1)&(e<=3.2)]=P['borde'][1]
        dk=(cara==0)&~s.ap; ab=np.zeros((Hh,Ww),int); c_=np.full(Ww,99)       # soft shade at the foot of a wall
        for y in range(Hh): c_=np.where(ro[y],0,c_+1); ab[y]=c_
        s.im[f_&(ab<=3)]*=.86
        # water: falls, the rock going under, the foam
        fa=(cara>0)&src; rr=np.random.default_rng(5); la=rr.integers(0,9,32); co=rr.integers(0,4,32); k=co[xx%32]; ph=(cara+la[xx%32]*3)%15
        x8=xx%16; s.im[fa]=A[0]; f0=np.array(P['hondo'][1],float); s.im[fa&(cara>alto*.42)&(cara<alto*.7)]=f0; hilo=np.array((0,1,2,1,0,0,2,1,0,1,1,2,0,0,1,0))[x8]; lon=np.array((9,14,20,11,6,8,17,12,5,10,15,21,7,6,13,8))[x8]
        s.im[fa&(hilo==1)&((cara+x8*5)%17<8)]=A[2]; s.im[fa&(hilo==2)&(cara<lon)]=A[3]; s.im[fa&(hilo==2)&((cara+x8*3)%13<4)]=A[4]
        cr=np.array((2,3,5,7,6,4,3,2,2,4,6,8,6,4,3,2))[x8]; s.im[fa&(cara>=2)&(cara<=cr)]=A[4]; s.im[fa&(cara==cr+1)]=A[3]
        q8=np.array((3,4,5,5,4,3,3,4,6,6,5,4,3,3,4,4))[x8]; s.im[fa&(alto-cara<q8)]=A[4]; s.im[fa&(alto-cara>=q8)&(alto-cara<q8+3)&((xx+yy)%3==0)]=A[4]
        agua=s.ap&(cara==0); bajo=np.full((Hh,Ww),99); c_=np.full(Ww,99); c2=np.full(Ww,99); esp=np.full((Hh,Ww),99)
        for y in range(Hh): c_=np.where(ro[y]&s.ap[y],0,c_+1); bajo[y]=c_; c2=np.where(fa[y],0,c2+1); esp[y]=c2
        hon=np.array(P['hondo'],float); m_=agua&(bajo<=9+w[xx%16]); s.im[m_]=hon[0]; s.im[m_&(T>.5)]=hon[1]
        dl=corrida(-1,0),corrida(1,0)
        def arriba(dx):
            o=np.full((Hh,Ww),99)
            for d in range(1,8):
                z=np.roll(h,-dx*d,1); m=(z>h)&(o==99)
                if dx>0: m[:,-d:]=0
                else: m[:,:d]=0
                o[m]=d
            return o
        al,ar=arriba(-1),arriba(1); z=agua&~m_; s.im[z&((al<=5)|(ar<=5))]=hon[1]; s.im[agua&((bajo==1)|(al==1)|(ar==1))]=A[4]
        up=np.full((Hh,Ww),99)
        for d in range(1,3): q_=np.roll(h,-d,0); m=(q_>h)&(up==99); m[-d:]=0; up[m]=d
        s.im[agua&(up==1)]=A[4]; s.im[agua&(esp<=2)]=A[4]; s.im[agua&(esp>2)&(esp<=6)&((xx*3+yy*5)%7<2)]=A[4]; s.im[agua&(esp==3+(x8%5==2))]=A[3]
        s.libre=tierra&~rocoso
def lee(ops,W,H,base): 
    g=[[base]*W for _ in range(H)]
    for v,d in ops:
        for ys,l in d.items():
            y0,y1=(ys,ys) if isinstance(ys,int) else ys
            for y in range(max(y0,0),min(y1,H-1)+1):
                for a,b in l:
                    for x in range(max(a,0),min(b,W-1)+1): g[y][x]=v
    n={'a':1,'b':3,'c':5,'d':7}; h=np.array([[n[c] if isinstance(c,str) else 2*c for c in r] for r in g]); return h,h%2==1
