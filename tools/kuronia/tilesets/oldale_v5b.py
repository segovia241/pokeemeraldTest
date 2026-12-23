exec(open('/tmp/kt/final4.py').read().split("base=town('KV','KE')")[0])
G=S['GS']
def rock(i):
    """GS's rock edge in two courses, inside its own cell: the lower one keeps the dark foot, the upper one the lit rim."""
    b=key(G(i),G(1),G(2)); a=np.array(b).astype(float); a[a[...,3]==0]=0; m=a[...,3]>0; q=a[...,:3]
    foot=m&(q[...,0]<q[...,1]+4); l=lum(a); low=a.copy(); low[foot,:3]=(70,104,66); low[m&~foot&(l<82),:3]=(66,46,42)
    up=a.copy(); up[~(m&~foot&(l>84))]=0; dx=5 if i in (384,392,400) else -5 if i in (385,393,401) else 0; dy=-5 if i in (379,396,397,400,401) else 0
    o=Image.fromarray(low.astype(np.uint8)); U=Image.fromarray(up.astype(np.uint8))
    steps=[(dx,dy)] if not (dx and dy) else [(0,dy),(dx,0),(dx,dy)]
    for k in (.6,1):
        for x,y in steps: c=Image.new('RGBA',(16,16)); c.paste(U,(round(x*k),round(y*k))); o.alpha_composite(c)
    a=np.array(o).astype(float); m=a[...,3]>0; a[m,:3]=a[m,:3]*np.array([.98,.9,.84])
    side=i in (384,385,392,393); left=i in (384,392,400)                                # cracks: the wall reads as stones, not as a plank
    for at_,lo,hi in ((3,5,14),(9,7,14),(14,4,12)):
        for t in range(lo,hi):
            u=15-t if left and side else t; w=at_+(1 if t>10 else 0)
            for off,k in ((0,.62),(1,1.14)):
                x,y=(u,min(w+off,15)) if side else (min(w+off,15),t)
                if (not side and i in (400,401) and (x<13 if i==400 else x>2)) or not m[y,x]: continue
                a[y,x,:3]=np.clip(a[y,x,:3]*k,0,235)
    return Image.fromarray(a.astype(np.uint8))

def steps(i):
    """The stairs alone, out of GS's piece: rails, treads and their shades, without the rock and lawn round them."""
    a=np.array(rgba(G(i))).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    rail=(r>150)&(g<150)&(b<70)&(r-b>110); tread=(abs(r-g)<22)&(abs(g-b)<34)&(r>=g-4)&(r>45); dark=(r<70)&(g<75)&(b<85)
    k=rail|tread|(dark&(i in (198,199,206,207,190,191,209)))
    if i in (208,216): k=rail|(tread&((np.arange(16)[None]>12) if i==208 else (np.arange(16)[None]<3)))
    if i in (217,218): k=rail|tread
    if i==500: k=(np.arange(16)[:,None]<7)&np.ones((16,16),bool)
    o=np.array(rgba(G(i))); o[~k]=0; return Image.fromarray(o)
def on_(b,t): b=b.copy(); b.alpha_composite(t); return b
def rim():                                                   # the north edge, seen from behind: only its lit lip and a line of shade
    r_=np.array(rock(379)); o=np.zeros((16,16,4),np.uint8); o[0:4]=r_[3:7]; o[4,:]=(84,132,80,255); o[5,::2]=(100,152,86,255); return Image.fromarray(o)
X0,X1,Y0,Y1=0,19,1,19; cell={}
for y in range(Y0+1,Y1): cell[X0,y]=rock(392); cell[X1,y]=rock(393)
for x in range(X0+1,X1): cell[x,Y1]=rock(379); cell[x,Y0]=rim()
cell[X0,Y0],cell[X1,Y0],cell[X0,Y1],cell[X1,Y1]=rock(384),rock(385),rock(400),rock(401)
for x,i in ((7,208),(10,216)): cell[x,Y1]=on_(rock(379),steps(i))                        # south
for x in (8,9): cell[x,Y1]=rgba(G(209))
for x,i in ((10,217),(13,218)): cell[x,Y0]=on_(rim(),steps(i))                          # north
for x in (11,12): cell[x,Y0]=steps(500)
cell[0,9]=on_(rock(392),steps(191)); tr=rgba(G(199)); lo=tr.copy(); lo.paste(tr.crop((0,8,16,16)),(0,0)); cell[0,10]=tr; cell[0,11]=lo; cell[0,12]=on_(rock(392),steps(207))   # west
T=[(x,y) for y in range(2,20,2) if y!=10 for x in list(range(-2,-10,-2))+list(range(20,30,2))]
T+=[(x,10) for x in range(20,30,2)]
T+=[(x,y) for y in (-1,-3,-5) for x in list(range(7,-10,-2))+list(range(14,30,2))]
T+=[(x,y) for y in (21,23,25) for x in list(range(5,-10,-2))+list(range(11,30,2))]
GOLD=[(1,2),(13,17)]; skins.TREES[:]=sorted(T+GOLD,key=lambda t:(t[1],t[0]))
W=skins.OVR; W['tree']={k:g48 for k in GOLD}; W['signs']=[(8,5),(10,3),(1,9)]
W['clear']={(10,-1),(3,20),(2,20),(12,20),(11,20),(8,5),(15,8),(16,8),(0,6),(9,1),(10,20),(7,15),(2,4),(18,17),(0,5),(10,2),(18,9)}|set(cell)
W['slims']=[(9,3),(9,-1),(9,-3),(15,18),(16,18),(17,18)]
W['props']=[(kz(1040,1006,64,50),7,18)]+[(b,x,y) for (x,y),b in cell.items()]
W['beds']=[b for b in W['beds'] if b[1:] not in cell and b[1:]!=(10,17) and b[1:] not in W['clear']]+[('b',1,4),('r',2,4),('r',1,6),('f',3,2),('b',14,2),('r',13,2),('f',10,5),('f',18,16),('f',6,14),('r',5,20),('b',7,2),('w',6,1+1) ]
W['beds']=[b for b in W['beds'] if b[1:] not in ((7,2),(6,2),(14,2))]
from collections import deque
q=deque([(11,-3)]); seen={(11,-3)}; solid={k for k in cell if k not in {(8,19),(9,19),(11,1),(12,1),(0,10),(0,11)}}|{(7,18),(10,18)}
while q:
    x,y=q.popleft()
    for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if n in N and n not in seen and n not in solid: seen.add(n); q.append(n)
print('puertas',[(d[0],d[1]+1) in seen for d in DOOR],'salidas',[p in seen for p in ((11,-3),(-3,10),(8,21))])
base=town('KV','KE'); base.resize((1200,1200),0).save('/tmp/ref/v6_base.png')
skins.EXTRA[:]=[(who('clerk_m'),5,11),(who('lass'),16,16),(who('veteran_m'),10,13),(who('artist'),2,10),(who('nate'),12,8)]
for p,d,x,y in (('zigzagoon','R',4,18),('taillow','R',7,8),('skitty','D',11,16)): skins.EXTRA.append((mon(p)[d][0],x,y))
im=town('KV','KE'); im.resize((1200,1200),0).save('/tmp/ref/v6.png')
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
A=Image.open('/tmp/ref/ha_o.png').convert('RGB').crop((100,68,500,468)); o=Image.new('RGB',(1620,846),'#14161c'); d=ImageDraw.Draw(o)
for k,(t,m) in enumerate((('Hoenn Adventures',A),('Pueblo Escaso (nuestro)',base.convert('RGB')))): o.paste(m.resize((800,800),0),(k*820,46)); d.text((k*820+8,9),t,font=F(24),fill='#ffd24a')
o.save('/tmp/out/escaso_v5_adventures.png')
