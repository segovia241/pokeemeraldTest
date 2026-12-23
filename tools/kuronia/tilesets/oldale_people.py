import sys,pickle; sys.path.insert(0,'/tmp/kt')
from PIL import Image,ImageDraw; import numpy as np
from vida_m import mon
P='/home/claude/pokeemeraldTest/graphics/object_events/pics/people/'
O=pickle.load(open('/tmp/kt/o6.pkl','rb')); free,lake=O['seen'],O['lake']; OX,OY=8,5
deep={(x,y) for x,y in lake if all((x+a,y+b) in lake for a in(-1,0,1) for b in(-1,0,1))}
M={p:mon(p) for p in 'zigzagoon seedot taillow skitty wurmple'.split()}
def person(f,i=0):
    m=Image.open(P+f); a=m.convert('RGBA'); b=a.getpixel((0,0)); x=np.array(a); x[(x==np.array(b)).all(-1)]=0; return Image.fromarray(x).crop((i*16,0,i*16+16,32))
import collections
def way(a,b,ok):
    q=collections.deque([a]); par={a:None}
    while q:
        c=q.popleft()
        if c==b: break
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            n=(c[0]+d[0],c[1]+d[1])
            if n in ok and n not in par: par[n]=c; q.append(n)
    assert b in par,(a,b); o=[b]
    while par[o[-1]]: o.append(par[o[-1]])
    return o[::-1]
near=lambda p,ok:min(ok,key=lambda c:(c[0]-p[0])**2+(c[1]-p[1])**2)
N_=lambda x,y:near((x,y),free)
STILL=[('seedot','D',N_(12,14)),('taillow','R',N_(7,9)),('taillow','L',N_(13,24)),('skitty','D',N_(22,10)),('wurmple','R',N_(20,15))]
def rt(a,b,ok): w=way(near(a,ok),near(b,ok),ok); return w+w[-2:0:-1]
WALK=[('zigzagoon',rt((1,23),(5,23),free))]
EMP=(5,15); assert all((5,y) in free and (6,y) in free for y in range(8,16)),[(x,y) for x in (5,6) for y in range(8,16) if (x,y) not in free]
PEOPLE=[('mart_employee.png',0,EMP),('maniac.png',1 if 0 else 0,N_(-3,17)),('girl_3.png',0,N_(19,14)),('expert_m.png',0,N_(8,18)),]
used={c for *_,c in STILL}|{c for _,_,c in PEOPLE}; print('en agua',[s for s in []],'bloqueados',[c for c in used if c not in free and c not in deep]); print(WALK)
def frame(k,N=24):
    b=Image.open(f'/tmp/kt/o6/f{k//2%8}.png').convert('RGBA'); L=[]
    for p,d,(x,y) in STILL: L.append((y*16,M[p][d][k//3%2],x*16-8,y*16-17))
    for f,i,(x,y) in PEOPLE: L.append((y*16,person(f,i),x*16,y*16-17))
    for p,w in WALK:
        t=k/N*len(w); i=int(t); u=t-i; a,c=w[i%len(w)],w[(i+1)%len(w)]; x,y=a[0]+(c[0]-a[0])*u,a[1]+(c[1]-a[1])*u
        d='R' if c[0]>a[0] else 'L' if c[0]<a[0] else 'D' if c[1]>a[1] else 'U'; L.append((y*16+.1,M[p][d][k//2%2],round(x*16)-8,round(y*16)-17-(6 if p=='beautifly' else 0)))
    for _,m,x,y in sorted(L,key=lambda q:q[0]): b.alpha_composite(m,(x+OX*16,y+OY*16))
    top=np.array(Image.open(f'/tmp/kt/o6/f{k//2%8}.png').convert('RGBA')); top[O['over']==-1]=0; b.alpha_composite(Image.fromarray(top)); return b.convert('RGB')
fs=[frame(k) for k in range(24)]
fs[5].crop((64,16,608,560)).resize((1088,1088),0).save('/tmp/out/pueblo_escaso_boceto.png')
g=[f.crop((100,48,596,560)).resize((744,768),0).quantize(200,dither=0) for f in fs]; g[0].save('/tmp/out/pueblo_escaso_boceto.gif',save_all=True,append_images=g[1:],duration=190,loop=0)
