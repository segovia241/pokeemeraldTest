exec(open('/tmp/kt/final4.py').read().split("base=town('KV','KE')")[0])
G=S['GS']
def mv(t):
    x,y=t
    if y>=20 and x<=7 or y>=18 and x>=11 and x<30 and y>=18: return (x,y+1)
    if x<=0 and 12<=y<20: return (x-1,y)
    return t
new=[mv(t) for t in skins.TREES]; col=min(t[0] for t in new)
skins.TREES[:]=sorted(new,key=lambda t:(t[1],t[0])); skins.OVR['tree']={mv(k):v for k,v in skins.OVR['tree'].items()}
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
W_=[(384,0,12)]+[(392,0,y) for y in range(13,19)]+[(400,0,19)]+[(379,x,19) for x in range(1,6)]+[(397,6,19)]
E_=[(385,18,7)]+[(393,18,y) for y in range(8,17)]+[(401,18,17)]+[(379,x,17) for x in range(12,18)]+[(396,11,17)]
wall={(x,y) for _,x,y in W_+E_}; assert not wall&N,wall&N
skins.OVR['props']=list(skins.OVR['props'])+[(rock(i),x,y) for i,x,y in W_+E_]
skins.OVR['clear']=set(skins.OVR['clear'])|wall|{(18,y) for y in range(5,18)}
skins.OVR['beds']=[b for b in skins.OVR['beds'] if (b[1],b[2]) not in wall and b[1:]!=(10,17)]+[('f',0,11+99)][:0]+[('r',5,20),('f',11,18),('b',19,9)]
base=town('KV','KE'); base.resize((1200,1200),0).save('/tmp/ref/v5_base.png')

base.crop((130,240,400,380)).resize((1080,560),0).save('/tmp/ref/z2.png')

skins.EXTRA[:]=[(who('clerk_m'),4,11),(who('lass'),16,16),(who('veteran_m'),10,13),(who('artist'),0,10),(who('nate'),12,8)]
for p,d,x,y in (('zigzagoon','R',4,18),('taillow','R',7,8),('skitty','D',13,16)): skins.EXTRA.append((mon(p)[d][0],x,y))
im=town('KV','KE'); im.resize((1200,1200),0).save('/tmp/ref/v5.png')
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
A=Image.open('/tmp/ref/ha_o.png').convert('RGB').crop((100,68,500,468)); o=Image.new('RGB',(1620,846),'#14161c'); d=ImageDraw.Draw(o)
for k,(t,m) in enumerate((('Hoenn Adventures',A),('Pueblo Escaso v5',base.convert('RGB')))): o.paste(m.resize((800,800),0),(k*820,46)); d.text((k*820+8,9),t,font=F(24),fill='#ffd24a')
o.save('/tmp/out/escaso_v5_adventures.png')
