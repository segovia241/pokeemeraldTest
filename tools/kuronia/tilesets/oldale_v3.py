exec(open('/tmp/kt/final.py').read().split("base=town(")[0])
N=set()
def a(x0,x1,y0,y1): N.update((x,y) for x in range(x0,x1+1) for y in range(y0,y1+1))
a(11,12,-5,13); a(5,16,6,7); a(6,7,8,13); a(-8,7,10,11); a(6,12,12,13); a(8,9,12,24); a(8,16,15,16); a(1,9,17,18)
skins.sand.clear(); skins.sand.update(N)
amb=KZ.crop((1504,0,1552,48)); near=lambda x,y:min(TREES,key=lambda t:abs(t[0]-x)+abs(t[1]-y))
skins.OVR.update(amber=amb,props=[(kz(1040,1006,64,50),7,19)],tree={near(18,2):amb,near(13,18):amb}, clear=skins.OVR['clear']|{(13,2),(10,20)},
 beds=[('b',13,4),('r',13,5),('f',13,8),('w',13,9),('b',13,10),('w',5,8),('b',5,9),('r',10,14),('b',11,14),('w',12,14),('f',17,15),('b',17,16),('r',10,17),('w',4,8),('f',1,19),('r',5,19),('w',3,19)])
ok=lambda p:p in N
from collections import deque
q=deque([(11,0)]); seen={(11,0)}
while q:
    x,y=q.popleft()
    for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if n in N and n not in seen: seen.add(n); q.append(n)
print('puertas:',[(d,(d[0],d[1]+1) in seen) for d in DOOR],'salidas:',[(p,p in seen) for p in ((11,-3),(-3,10),(8,21))])
base=town('KV','KE'); base.resize((1200,1200),0).save('/tmp/ref/v3_base.png')

skins.EXTRA[:]=[(who('clerk_m'),4,11),(who('lass'),17,16),(who('veteran_m'),10,13),(who('artist'),0,10),(who('nate'),12,8)]
for p,d,x,y in (('zigzagoon','R',4,18),('taillow','R',7,8),('skitty','D',13,16)): skins.EXTRA.append((mon(p)[d][0],x,y))
im=town('KV','KE'); im.resize((1200,1200),0).save('/tmp/ref/v3.png')
from PIL import Image as I
a=np.array(base)[48:368,48:368].astype(int); print('camino %.0f'%(100*((a[...,0]>205)&(a[...,1]>185)&(a[...,2]<185)&(a[...,2]>90)&(a[...,0]>=a[...,1])).mean()))
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
c=I.open('/tmp/ref/cmp3.png'); o=I.new('RGB',(1616,1700),'#14161c'); o.paste(c,(0,0)); d=ImageDraw.Draw(o); o.paste(base.resize((800,800),0),(408,900)); d.text((416,862),'Pueblo Escaso v3 (propuesta)',font=F(26),fill='#ffd24a'); o.save('/tmp/ref/cmp3b.png')
