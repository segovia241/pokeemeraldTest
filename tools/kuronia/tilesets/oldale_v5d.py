s7=open('/tmp/kt/final7.py').read(); exec(s7[:s7.index("def build(cx,cy)")].replace("print('puertas'","pass;('puertas'"))
# --- the terrace: every row by its left and right end, every column by its top and bottom -----------------------------
TOP={**{x:2 for x in range(0,9)},**{x:1 for x in range(9,14)},**{x:0 for x in range(14,20)}}
BOT={**{x:19 for x in range(0,14)},**{x:18 for x in range(14,20)}}
def LR(y):
    L=2 if y<6 else 1 if y<9 else 0 if y<18 else 1
    R=19 if y<7 else 18 if y<9 else 19 if y<16 else 17
    return L,R
PL={(x,y) for y in range(0,20) for x in range(LR(y)[0],LR(y)[1]+1) if TOP[x]<=y<=BOT[x]}
P3=ring(70,32); IN={}
for j in (0,1):
    for k in (0,1):
        a=np.array(KZ.crop(((70+k)*16,(35+j)*16,(70+k)*16+16,(35+j)*16+16))); q=a.astype(int); a[((q[...,1]>q[...,0]+6)&(q[...,1]>q[...,2]+6))|(a[...,3]<200)]=0; IN[k,j]=Image.fromarray(a)
wall={}
for x,y in PL:
    i=lambda a,b:(x+a,y+b) in PL
    if not all((i(-1,0),i(1,0),i(0,-1),i(0,1))): wall[x,y]=P3[0 if not i(-1,0) else 2 if not i(1,0) else 1,0 if not i(0,-1) else 2 if not i(0,1) else 1]
    else:
        for a,b in ((-1,-1),(1,-1),(-1,1),(1,1)):
            if not i(a,b): wall[x,y]=IN[0 if a>0 else 1,0 if b>0 else 1]
# --- stairs -------------------------------------------------------------------------------------------------------------
rockcells=set(wall)
for x,n in ((7,208),(10,216)): wall[x,19]=on_(wall[x,19],steps(n))
for x in (8,9): wall[x,19]=rgba(G(209))
for x,n in ((10,217),(13,218)): wall[x,1]=on_(P3[1,0],steps(n))
for x in (11,12): wall[x,1]=steps(500)
wall[0,9]=on_(wall[0,9],steps(191)); wall[0,10],wall[0,11]=cell[0,10],cell[0,11]; wall[0,12]=on_(P3[0,1],steps(207))
# --- path: fewer straight edges ------------------------------------------------------------------------------------------
for c in ((1,17),(1,18),(12,13)): N.discard(c)
N.update({(8,8),(13,8),(10,14)}); skins.sand.clear(); skins.sand.update(N)
assert not (N&set(wall))-{(8,19),(9,19),(11,1),(12,1),(0,10),(0,11)},(N&set(wall))
# --- wood: tidy inside, its edge follows the terrace and steps by groups ---------------------------------------------------
T=[]
def left(y,lim,n=6): T.extend((lim-1-2*k,y) for k in range(n))
def right(y,lim,n=6): T.extend((lim+2*k,y) for k in range(n))
for y in (-6,-4,-2): left(y,8 if y!=-2 else 7,9)
left(0,6,8); left(2,1); left(4,1); left(6,0); left(8,-1); [left(y,-1) for y in (12,14,16)]; left(18,0)
for y in (-6,-4,-2): right(y,14 if y!=-4 else 15)
for y in (0,2,4): right(y,20)
right(6,20); right(8,20); right(10,20); right(12,21); right(14,20); right(16,18); right(18,18)
[left(y,-1) for y in (20,22,24)]; T+=[(x,y) for y in (21,23,25) for x in (1,3,5)]
[right(y,14) for y in (20,22,24)]; T+=[(11,22),(12,24),(11,26)]
GOLD=[(11,17)]; skins.TREES[:]=sorted(set(T+GOLD),key=lambda t:(t[1],t[0])); W['tree']={k:g48 for k in GOLD}
wc={(x+a,y+b) for x,y in skins.TREES for a in (0,1) for b in (0,1)}; assert not wc&set(wall),wc&set(wall); assert not wc&N,wc&N
# --- small things ----------------------------------------------------------------------------------------------------------
W['signs']=[(8,5),(10,4),(1,9)]; W['logs']=[(2,9),(15,8)]
W['clear']=set(wall)|{(8,5),(15,8),(16,8),(0,6),(1,7),(9,1),(10,20),(7,15),(2,4),(18,7),(18,12),(18,17),(0,5),(1,5),(10,2),(18,9),(10,-1),(3,20),(2,20),(12,20),(11,20),(11,17),(12,17),(10,17),(13,2),(17,16)}|{(x,y) for x in range(-1,3) for y in range(1,6)}
W['slims']=[(7,1),(8,1),(9,-2),(20,12),(20,13),(3,7),(13,-3),(11,21)]
b_=lambda *c:[(k,x,y) for k,x,y in c]
W['beds']=b_(('b',13,4),('r',13,5),('f',13,9),('b',13,10),('b',5,8),('r',4,7),('f',2,8),('b',14,17),('r',15,17),('f',16,17),('f',17,15),('b',18,16-1),('r',7,14),('f',3,4),('b',3,5),('r',18,5),('f',17,8),('b',10,2),('f',9,4),('w',13,14),('b',12,14),('r',11,14),('f',10,-1),('b',13,0),('r',10,21),('f',7,21))
W['beds']=[b for b in W['beds'] if b[1:] not in wall and b[1:] not in N]
IK=ikset(1); boulder=key(IK(57),IK(0),IK(1))
W['props']=[(kz(1040,1006,64,50),7,18)]+[(b,x,y) for (x,y),b in wall.items()]+[(boulder,x,y) for x,y in ((15,19),(6,20),(1,1))]
# --- checks ------------------------------------------------------------------------------------------------------------------
stair={(8,19),(9,19),(11,1),(12,1),(0,10),(0,11)}; q=deque([(11,-3)]); seen={(11,-3)}; solid=(set(wall)-stair)|{(7,18),(10,18)}
while q:
    x,y=q.popleft()
    for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if n in N and n not in seen and n not in solid: seen.add(n); q.append(n)
print('puertas',[(d[0],d[1]+1) in seen for d in DOOR],'salidas',[p in seen for p in ((11,-3),(-3,10),(8,21))])
def runs(S):
    r=0
    for dx,dy,ox,oy in ((1,0,0,-1),(1,0,0,1),(0,1,-1,0),(0,1,1,0)):
        for x,y in S:
            if (x+ox,y+oy) in S: continue
            n=1
            while (x+dx*n,y+dy*n) in S and (x+dx*n+ox,y+dy*n+oy) not in S: n+=1
            r=max(r,n)
    return r
print('recta mas larga del muro',runs(PL),'antes',20)
base=town('KV','KE'); base.resize((1200,1200),0).save('/tmp/ref/v8_base.png')

sys.path.insert(0,'/home/claude/pokeemeraldTest/tools/kuronia/tilesets')
src=open('/home/claude/pokeemeraldTest/tools/kuronia/tilesets/map_metrics.py').read(); ns2={'np':np}; exec(src[src.index('def runs'):src.index('def ha_map')],ns2)
house=set()
for (x,y),(l_,r_,t_) in zip(DOOR,((14,18,2),(1,5,13),(13,17,11),(4,7,3))): house|={(a,b) for a in range(l_,r_+1) for b in range(t_,y+1)}
sl=[p for p in O['slims_'] if p not in W['clear']]+W['slims']
free=(PL-solid-house-wc-set(sl))|{(x,y) for x,y in N if (x,y) not in solid}
col=np.array([[(x,y) not in free for x in range(0,20)] for y in range(0,20)]); print('simetria %.0f (meta <40)'%(100*ns2['sym'](col)))
skins.EXTRA[:]=[(who('clerk_m'),5,11),(who('lass'),15,16),(who('veteran_m'),10,13),(who('artist'),3,10),(who('nate'),12,8)]
for p,dd,x,y in (('zigzagoon','R',5,18),('taillow','R',7,8),('skitty','D',12,16)): skins.EXTRA.append((mon(p)[dd][0],x,y))
bad=[e[1:] for e in skins.EXTRA if e[1:] not in free]; print('bloqueados',bad)
town('KV','KE').resize((1200,1200),0).save('/tmp/ref/v8.png')
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
A=Image.open('/tmp/ref/v7_base.png').convert('RGB'); o=Image.new('RGB',(1620,846),'#14161c'); d=ImageDraw.Draw(o)
for k,(t,m) in enumerate((('Antes: cuadrado',A),('Ahora',base.convert('RGB')))): o.paste(m.resize((800,800),0),(k*820,46)); d.text((k*820+8,9),t,font=F(24),fill='#ffd24a')
o.save('/tmp/out/escaso_antes_ahora.png')
