exec(open('/tmp/kt/final3.py').read().split("ok=lambda p")[0])
from scipy.ndimage import distance_transform_edt as dist
import colorsys
lum=lambda a:a[...,:3]@np.array([.299,.587,.114])
def quant(a,step=8): return np.clip(np.round(a/step)*step,0,248)
def ground4(im):
    a=np.array(im).astype(float); H_,W_=a.shape[:2]; rgb=a[...,:3]
    M=(rgb[...,0]>=rgb[...,1]-26)&(rgb[...,0]>190)&(rgb[...,2]>135)&(rgb[...,0]>rgb[...,2]+50)           # the path
    from scipy.ndimage import binary_opening, binary_closing
    M=binary_opening(binary_closing(M,iterations=2),iterations=2)
    lawn=~M; l=lum(a); lw=l[lawn].mean(); t=np.clip((l-l[lawn].mean())/40,-1,1)
    base=np.array([132,192,104.]); o=a.copy(); o[lawn,:3]=quant(base+t[lawn][:,None]*np.array([12,10,8.]),6)
    s=np.array([234,212,146.]); ls=l[M].mean(); o[M,:3]=quant(s+np.clip((l[M]-ls)/12,-1,1)[:,None]*np.array([7,8,10.]),4)
    Y,X=np.mgrid[0:H_,0:W_]%16; wob=np.array([0,0,1,1,1,0,0,-1,-1,0,0,1,1,0,-1,-1])*.8; sd=np.where(M,-dist(M)+.5,dist(~M)-.5)
    near_v=np.abs(np.gradient(sd,axis=1))>.6; sd=sd+np.where(near_v,wob[Y],wob[X]); P=sd<0        # an uneven edge that repeats every cell
    o[P&~M,:3]=s; o[~P&M,:3]=base; d=np.where(P,0,np.maximum(sd,.5)); di=np.where(P,np.maximum(-sd,.5),0)
    pk=[(2,3),(3,3),(9,1),(12,6),(13,6),(5,9),(10,11),(1,13),(2,13),(14,13),(7,15)]; f=np.zeros((16,16),bool); f[[q[1] for q in pk],[q[0] for q in pk]]=True
    o[P&(di>3)&f[Y,X],:3]=(216,186,126); g_=np.zeros((16,16),bool)
    for q in ((3,2),(4,2),(11,4),(6,7),(13,9),(14,9),(2,11),(9,13)): g_[q[1],q[0]]=True
    o[(d>4.5)&g_[Y,X],:3]=(118,178,94)
    o[(d>0)&(d<=3.2),:3]=(92,146,86); o[(d>3.2)&(d<=4.2),:3]=(112,170,94); o[(di>0)&(di<=1.1),:3]=(204,172,112)
    # blades of grass, where the lawn is free
    r=np.random.default_rng(5); blade=[(0,3),(1,1),(1,2),(1,3),(3,0),(3,1),(3,2),(3,3),(5,1),(5,2),(5,3),(6,0),(6,1)]
    for y in range(0,H_-16,16):
        for x in range(0,W_-16,16):
            if d[y:y+16,x:x+16].min()>4.5 and r.random()<.42:
                bx,by=x+int(r.integers(2,8)),y+int(r.integers(3,10))
                for i,j in blade: o[by+j,bx+i,:3]=(96,152,72)
    return Image.fromarray(o.astype(np.uint8))
def tree4(b,gold=False):
    a=np.array(b).astype(float); m=a[...,3]>0; l=lum(a)
    c=a[...,:3]*np.array([1.0,.94,.80]) ; hot=l>125; c[hot]=c[hot]*.62+np.array([112,142,62.])*.38      # the lime tips calm down
    c=c*.80+np.array([84,112,50.])*.20*(.4+l[...,None]/170); c*=np.where(l<75,.86,.95)[...,None]
    if gold:
        t=np.clip((l-50)/125,0,1)[...,None]; stops=np.array([[52,44,40],[104,78,42],[156,122,50],[200,168,56],[226,204,72]],float); k=t[...,0]*4; i=np.minimum(k.astype(int),3); f=(k-i)[...,None]; c=stops[i]*(1-f)+stops[i+1]*f
    if gold: foot=(np.array(b)[...,:3]==(104,176,92)).all(-1); c[foot]=(92,146,86)
    a[...,:3]=np.where(m[...,None],quant(c,8),0); return Image.fromarray(a.astype(np.uint8))
def vivid(b):
    a=np.array(b).astype(float); m=a[...,3]>0; l=lum(a)[...,None]; a[...,:3]=np.clip(l+(a[...,:3]-l)*1.9,0,250)*np.where(l>150,.98,.9); q=np.array(b).astype(int); leaf=m&(q[...,1]>q[...,0]+18)&(q[...,1]>q[...,2]+18)&(l[...,0]<185); a[leaf,:3]=(84,140,66); a[~m]=0; return Image.fromarray(a.astype(np.uint8))
def bush4(b):
    a=np.array(b).astype(float); a[...,:3]=a[...,:3]*.75+np.array([80,120,50])*.25; a[a[...,3]==0]=0; return Image.fromarray(a.astype(np.uint8))
def shadow4(im,b,x,y):
    a=np.array(im).astype(float); w,h=b.size; top=y+h//2
    for py in range(top,y+h):
        n=min(9,(py-top)//2+1); x0=x+w-6; a[py,x0:x+w+n,:3]*=.74
    return Image.fromarray(a.astype(np.uint8))
raw=vr_trees(); gold=tree4(raw[0],True); g48=gold.crop((8,0,56,48))
skins.OVR.update(tone=dict(ground=ground4,tree=tree4,bush=bush4,flower=vivid,shadow=shadow4),amber=gold)
skins.OVR['tree']={k:g48 for k in skins.OVR['tree']}
base=town('KV','KE'); base.resize((1200,1200),0).save('/tmp/ref/v4_base.png')

skins.EXTRA[:]=[(who('clerk_m'),4,11),(who('lass'),16,16),(who('veteran_m'),10,13),(who('artist'),0,10),(who('nate'),12,8)]
for p,d,x,y in (('zigzagoon','R',4,18),('taillow','R',7,8),('skitty','D',13,16)): skins.EXTRA.append((mon(p)[d][0],x,y))
im=town('KV','KE'); im.resize((1200,1200),0).save('/tmp/ref/v4.png')
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
A=Image.open('/tmp/ref/ha_o.png').convert('RGB').crop((100,68,500,468)); v3=Image.open('/tmp/ref/v3_base.png').convert('RGB').resize((400,400),0)
o=Image.new('RGB',(1640,1050),'#14161c'); d=ImageDraw.Draw(o)
for k,(t,m) in enumerate((('Adventures',A),('v3',v3),('v4',base.convert('RGB')))):
    x=k*550; o.paste(m.resize((540,540),Image.LANCZOS),(x,44)); o.paste(m.convert('L').convert('RGB').resize((400,400),Image.LANCZOS),(x+70,636)); d.text((x+8,8),t,font=F(24),fill='#ffd24a'); d.text((x+74,600),'solo la luz',font=F(20),fill='#fff')
    a=np.array(m).astype(float); print(t)
o.save('/tmp/ref/luz.png')
for n,m,L_,P_ in (('HA',A,None,None),):
    pass
at=lambda m,x,y:lum(np.array(m.convert('RGB')).astype(float))[y-3:y+4,x-3:x+4].mean()
print('HA cesped 165 camino 209'); print('v3 cesped %.0f camino %.0f'%(at(v3,200,185),at(v3,235,60))); print('v4 cesped %.0f camino %.0f'%(at(base,200,185),at(base,235,60)))
