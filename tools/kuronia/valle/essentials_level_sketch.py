"""The same piece of Route 102, now and as the good RPG Maker maps do it: deep staggered woods, shade on the ground, two lawns, things in families, one path, light."""
import sys,io,contextlib; sys.path[:0]=['/tmp/kt/mg','/tmp/rz']
import numpy as np; from PIL import Image,ImageDraw,ImageFont; from scipy import ndimage as nd
from nature_standard import *; import nature_standard as EST_, route102_heights as ALT_; F_x=None
cap={}; R_=EST_.Mundo
class Espia(R_):
    def __init__(s,W,H,**k): cap.clear(); cap.update(k,W=W,H=H); super().__init__(W,H,**k)
ALT_.Mundo=Espia
with contextlib.redirect_stdout(io.StringIO()): AHORA=ALT_.ruta102h(1)[0]
K=dict(cap); W,H=K.pop('W'),K.pop('H'); FO=np.zeros((H+4,W+4),bool)
for x,y in K['arboles']: FO[max(y-1,0):y+1,max(x-1,0):x+1]=1
FO=FO[:H,:W]; F=lambda l:sum((np.pad(np.ones((b-a+1,d-c+1),bool),((a,H-b-1),(c,W-d-1))) for a,b,c,d in l),np.zeros((H,W),bool))
C0=K['camino'].copy(); C0[13:20,19:30]=0; C0[8:13,24:36]=0; C0[11:14,0:9]=0
CAM=C0|F([(12,13,0,9),(15,16,20,25),(16,17,22,27),(17,18,25,29),(11,16,24,25),(11,12,24,29),(10,11,27,32),(9,10,30,35)]); HI=K['hierba']&~CAM
def redonda(M):
    """the corners of the tall grass bitten off, so that it is no rectangle"""
    o=M.copy(); r=np.random.default_rng(5)
    for y in range(1,H-1):
        for x in range(1,W-1):
            if M[y,x] and sum((M[y-1,x],M[y+1,x],M[y,x-1],M[y,x+1]))==2 and not(M[y-1,x] and M[y+1,x]) and not(M[y,x-1] and M[y,x+1]) and r.random()<.75: o[y,x]=0
    return o
HI=redonda(HI)|F([(9,9,25,25),(18,18,17,17),(20,20,34,38)])&~CAM&~FO
def suelo():
    k=dict(K,arboles=[],pinos=[],cosas=[],hierba=HI,camino=CAM,flores=0,mar=K['mar']+[('nenufar',31,17),('nenufar',38,13),('mar_r2',30,13)]); 
    with contextlib.redirect_stdout(io.StringIO()): return R_(W,H,**k).hazlo()
G0=suelo(); Q=lambda x,y,w=1,h=1:T(x,y,w,h).convert('RGBA')
CES={tuple(c) for c in np.array(CESPED)[...,:3].reshape(-1,3)}
hondo=nd.distance_transform_edt(np.pad(FO,6,constant_values=True))[6:-6,6:-6]
def filas():
    """staggered: each row of trees half a tree beside the one before"""
    for y in range(0,H+3):
        if y%2: continue
        for x in range((y//2)%2,W+2,2):
            c=[(a,b) for a in(x-1,x) for b in(y-1,y) if 0<=a<W and 0<=b<H]
            if c and all(FO[b,a] for a,b in c): yield x,y,max(hondo[b,a] for a,b in c)
COSAS=[  # (piece, x, y of its foot): in families, each with a reason
 ('musgo',18,7),('hel',20,7),('fl',18,8),('fl',19,8),('fl2',20,8),('fl2',21,8),('fl',19,9),('mus1',17,8),
 ('tocon',24,8),('set',26,8),('mat',23,8),('fl',22,9),('set2',26,7),
 ('mat',9,11),('fl2',12,10),('fl2',11,10),('mat',14,10),
 ('rosas',12,14),('mat',15,14),('mata_r',11,15) if 0 else ('fl',16,14),('fl',17,14),('musgo2',9,14),('mus1',11,14),
 ('rocon',14,18) if 0 else ('mat',18,17),('torre',28,20) if 0 else ('musgo',24,20),('mus1',26,20),('hel',23,20),('fl',27,19),('fl',28,20),('fl',28,19),('arb',21,20),
 ('arb',26,14),('fl3',27,14),('fl3',27,15) if 0 else ('mat',27,14),
 ('arb',41,18),('mata_v',40,19) if 0 else ('fl2',40,18),('fl2',41,19),('mat',39,18) if 0 else ('mat2',42,17),
 ('hel',33,8),('fl',34,8),('mus2',35,8),('violeta',38,9),('fl2',37,9),('fl2',39,9),('fl2',38,10),('mat',40,9),
 ('musgo2',42,13),('mus2',41,13),('fl',42,14),('mat',41,15),('tronco',30,20) if 0 else ('mat2',31,19),('fl3',28,18),('fl3',30,19),('cartel',12,11),('tronco',18,18),('aguja',17,18)]
P=dict(musgo=Q(82,75,2,2),musgo2=Q(84,75,2,2),hel=Q(86,75,2,2),torre=Q(88,74,2,3),mus1=Q(81,74),mus2=Q(83,74),tocon=Q(38,29,2,2),fl=Q(103,83),fl2=Q(104,83),fl3=Q(103,84),mat=Q(105,83),mat2=Q(106,84),set=Q(107,83),set2=Q(107,84),arb=Q(33,37,2,3)); P.update({k:v for k,v in PIEZAS.items() if k not in P})
CON=[Q(32,0,4,4)]*2; CH=[Q(32,8,4,4)]*2; RED=[Q(32,13,4,4)]*2; ALTO=[Q(32,17,4,7),Q(36,17,4,7)]
def sinpie(b,filas=20):
    """without the ring painted under it: the shade is ours. Only the trunk and what hangs over it stay"""
    a=np.array(b); r=a[...,:3].astype(int); h=a.shape[0]; borde=(r.sum(-1)<190)|(r[...,0]>r[...,1]+4)&(r[...,0]>r[...,2]+25)
    for x in range(a.shape[1]):
        ys=[y for y in range(h) if a[y,x,3] and borde[y,x]]; fin=max(ys) if ys else -1; a[max(fin+1,h-filas):,x]=0
    return Image.fromarray(a)
PLANO=False                                                  # to count tiles: a darker tone is the same tile with another palette
def oscuro(b,k):
    k=0 if PLANO else k
    a=np.array(b).astype(float); a[...,:3]*=np.array((1-.30*k,1-.20*k,1-.14*k)); return Image.fromarray(a.clip(0,255).astype(np.uint8))
def pinta(estilo,luz=True):
    g=np.array(G0.im.convert('RGB')).astype(float); h_,w_=g.shape[:2]; cod=np.array(G0.im.convert('RGB')).astype(int)@(65536,256,1); ces=np.isin(cod,[a<<16|b<<8|c for a,b,c in CES]); yy,xx=np.mgrid[0:h_,0:w_]
    # two lawns: the open middle, sunlit; what is by the wood, fresher. The edge goes by cells with round corners, so it is a set of tiles
    r=np.random.default_rng(3); n=nd.gaussian_filter(r.random((H,W)),1.6); n=(n-n.min())/(n.max()-n.min()); cl=(n>.52)&(nd.distance_transform_edt(~FO)>1.5)
    s=nd.gaussian_filter(np.kron(cl,np.ones((16,16))).astype(float),6)+.05*np.sin(xx*np.pi/4)*np.sin(yy*np.pi/4); m=ces&(s>.5); b=ces&(s>.42)&(s<=.5)&((xx+yy)%2==0); g[m|b]=g[m|b]*(1 if PLANO else np.array((1.09,1.045,.90)))
    esp=[]; som=np.zeros((h_,w_),bool)
    def elip(cx,cy,a,b): som[((xx-cx)/a)**2+((yy-cy)/b)**2+.10*np.sin(xx*np.pi/4)<1]=1
    R=list(filas())
    libre_arriba=lambda x,y,n:any(0<=c<H and 0<=d<W and not FO[c,d] for c in range(y-n,y-1) for d in(x-1,x))
    for x,y,d in R:
        k=min(1,max(0,(d-1.6)/2.2)); q=(((x//2)%4)*3+((y//2)%4)*2+((y//2)%2))%5          # the wood repeats itself every eight cells
        if estilo=='nuestros': b=oscuro(sinpie(ARBOL['p' if d>2.3 else 'c'],12),.5 if k>.6 else 0); esp.append((y+1,b,x*16-32,(y+1)*16-48))
        else:
            sur=y+1<H and not FO[min(y+1,H-1),min(x,W-1)]
            if not libre_arriba(x,y,6) and (sur or q<2): t=ALTO[q%2] if (x//2)%4!=1 else RED[0]
            elif libre_arriba(x,y,4): t=(CH if q%2 else RED)[0]
            else: t=(CH,RED,RED,CH,RED)[q][0]
            t=oscuro(sinpie(t),.75 if hondo[min(y,H-1),min(x,W-1)]>2.9 else 0); esp.append((y+1,t,x*16-32+0,(y+1)*16-t.height))
        elip(x*16+5,(y+1)*16-4,27,13)
    ya={(x-i,y-j) for x,y,_ in R for i in(0,1) for j in(0,1)}
    for y in range(H):                                          # what the staggering leaves open at the edge: bushes and slim trees
        for x in range(W):
            if FO[y,x] and (x,y) not in ya:
                b=(Q(32,37,1,3),Q(35,37,1,3))[(x+y)%2] if estilo!='nuestros' else PINO['c' if (x+y)%2 else 'p']; esp.append((y+1,oscuro(sinpie(b),.15) if estilo!='nuestros' else b,x*16,(y+1)*16-48)); elip(x*16+11,(y+1)*16-2,10,6)
    som|=np.kron(FO&(hondo>1),np.ones((16,16),bool))
    for c in COSAS:
        k,x,y=c; b=P[k]; w=b.width//16
        if any(FO[y,min(x+i,W-1)] or G0.P2[y,x+i] or not G0.libre[y,x+i] for i in range(w)): print('mal',c); continue
        if k in('fl','fl2','fl3','mat','mat2'): esp.append((y+.1,b,x*16,(y+1)*16-b.height)); continue
        if G0.HI[y,x]: print('hierba',c); continue
        esp.append((y+1,b,x*16,(y+1)*16-b.height)); 
        if k not in('set','set2','violetas','rosas','rosa','violeta'): elip(x*16+w*8+4,(y+1)*16-3,w*8+2,5)
    rocas=~ces; g[som]=g[som]*np.array((.70,.80,.79)); im=Image.fromarray(g.clip(0,255).astype(np.uint8)).convert('RGBA'); L=Image.new('RGBA',(w_+256,h_+256)); L.paste(im,(128,128))
    for y,b,X,Y in sorted(esp,key=lambda t:(t[0],t[2])): L.alpha_composite(b.convert('RGBA'),(int(X)+128,int(Y)+128))
    im=L.crop((128,128,128+w_,128+h_)).convert('RGB')
    if luz:
        a=np.array(im).astype(float); t=(xx+yy*.62); z=np.zeros((h_,w_))
        for c,w,f in((330,34,.13),(400,16,.08),(560,46,.12),(640,14,.07),(760,30,.10)): z=np.maximum(z,f*np.clip(1.25-abs(t-c)/w,0,1)*np.clip(1.15-yy/330,0,1))
        z=np.round(z*40)/40; a+= (np.array((255,250,205))-a)*z[...,None]; im=Image.fromarray(a.clip(0,255).astype(np.uint8))
    return im
def vista():
    """the cells that some walkable cell brings on screen"""
    v=np.zeros((H,W),bool)
    for y in range(H):
        for x in range(W):
            if G0.pasa(x,y) and not FO[y,x]: v[max(y-5,0):y+6,max(x-7,0):x+8]=1
    return v
def tiles(im,V=None):
    a=np.array(im.convert('RGB')); a=(a>>3).astype(np.uint8); h,w=a.shape[0]//8,a.shape[1]//8; v=set()
    for y in range(h):
        for x in range(w):
            if V is not None and not V[y//2,x//2]: continue
            t=a[y*8:y*8+8,x*8:x*8+8]; v.add(min(q.tobytes() for q in(t,t[:,::-1],t[::-1],t[::-1,::-1])))
    return len(v)
def gente(im,L):
    im=im.convert('RGBA')
    for n,f,x,y in L: b=Image.open('/home/claude/pokeemeraldTest/graphics/object_events/pics/people/kuronia/'+n+'.png'); a=np.array(b); p=np.array(b.getpalette()[:48]).reshape(16,3); q=a[:32,abs(f)*32:abs(f)*32+32]; q=q[:,::-1] if f<0 else q; im.alpha_composite(Image.fromarray(np.dstack([p[q%16],(q>0)*255]).astype(np.uint8)),(x*16-8,y*16-16))
    return im.convert('RGB')
if __name__=='__main__':
    Z=[('AHORA',AHORA.im.convert('RGB')),('A  nuestros árboles, mejor colocados, con sombra y luz',pinta('nuestros')),('B  árboles altos de Magiscarf, con sombra y luz',pinta('magiscarf'))]
    PLANO=True; V=vista(); nb,na=tiles(pinta('magiscarf',False),V),tiles(pinta('nuestros',False),V); print('tiles, con los tonos por paleta: ahora',tiles(AHORA.im,V),'A',na,'B',nb,'de 1008'); PLANO=False
    N=[('nate',0,24,12),('youngster',-2,35,10),('bug_catcher',0,18,10),('lass',2,27,18)]; Z=[(t,gente(i,N)) for t,i in Z]
    C=(8*16,2*16,42*16,25*16); ft=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); w,h=(C[2]-C[0])*2,(C[3]-C[1])*2; o=Image.new('RGB',(w,3*(h+44)),(22,26,36)); d=ImageDraw.Draw(o)
    for i,(t,im) in enumerate(Z): d.text((10,i*(h+44)+7),t,font=ft(26),fill=(250,240,200)); o.paste(im.crop(C).resize((w,h),0),(0,i*(h+44)+44))
    o.save('/tmp/m/ne.png')
    S=[(17,3),(24,7),(10,9)]; o=Image.new('RGB',(3*488+8,3*(3*0+320+8)+44),(22,26,36)); d=ImageDraw.Draw(o)
    for i,(t,im) in enumerate(Z):
        d.text((i*488+8,8),t.split('  ')[0] if i else t,font=ft(26),fill=(250,240,200))
        for j,(x,y) in enumerate(S): o.paste(im.crop((x*16,y*16,x*16+240,y*16+160)).resize((480,320),0),(i*488+4,44+j*328))
    o.save('/tmp/m/ne_pant.png'); print(o.size)
