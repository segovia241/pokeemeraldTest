# oldale_rom.py [--write] : Oldale Town (v5 sketch) into the game: layers, collisions, two tilesets of its own.
import sys,re,pickle; sys.path[:0]=['/tmp/kt']
import types
src=open('/tmp/kt/skins.py').read()
def r(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:80]); return s.replace(a,b)
src=r(src,"H, W = O['grid'].shape; OX, OY = 8, 5","H, W, OX, OY = 46, 54, 17, 13")
i=src.index("    for _, _, b, x, y in sorted(L,"); src=src[:i]+'''    OVR['bare'] = im.copy(); U = im.copy(); F = im.copy(); OV = Image.new('RGBA', im.size)
    for fy, _, b, x, y in sorted(L, key=lambda q: (q[0], q[1])):
        c = Image.new('RGBA', im.size); c.paste(b, (x, y)); F = Image.alpha_composite(F, c); cut_ = (fy + OY) * 16
        a = np.array(c); lo = a.copy(); lo[:cut_] = 0; hi = a.copy(); hi[cut_:] = 0
        U = Image.alpha_composite(U, Image.fromarray(lo)); OV.paste(Image.fromarray(hi), (0, 0), Image.fromarray(np.where(hi[..., 3] > 127, 255, 0).astype(np.uint8)))
    return U, OV, F
'''
src=r(src,'KE=[((548, 1245, 70, 83), 17), ((548, 1389, 70, 83), 17), c3, m3]','KE=[((548, 1245, 70, 83), 18), ((548, 1389, 70, 83), 18), c3, (m3[0], 23)]')
m=types.ModuleType('skins'); m.__file__='/tmp/kt/skins.py'; sys.modules['skins']=m; exec(compile(src,'skins','exec'),m.__dict__)
# the chain of sketch scripts, with their files patched on the way
import builtins; real=builtins.open
class S_(str): pass
def patched(p,*a,**k):
    f=real(p,*a,**k)
    if p in('/tmp/kt/final4.py','/tmp/kt/final3.py'):
        t=f.read(); import io
        if p.endswith('4.py'):
            t=r(t,"t=np.clip((l-l[lawn].mean())/40,-1,1)","t=l*0"); t=r(t,"np.clip((l[M]-ls)/12,-1,1)","(l[M]*0)")
            t=r(t,"bx,by=x+int(r.integers(2,8)),y+int(r.integers(3,10))","v_=int(r.integers(0,2)); bx,by=x+(1,8)[v_],y+(4,9)[v_]")
        else: t=r(t,"a(11,12,-5,13)","a(11,12,-20,13)"); t=r(t,"a(-8,7,10,11)","a(-20,7,10,11)"); t=r(t,"a(8,9,12,24)","a(8,9,12,40)")
        return io.StringIO(t)
    return f
builtins.open=patched
s=real('/tmp/kt/final8.py').read(); s=s[:s.index("base=town('KV','KE')")]
s=r(s,"for y in (-6,-4,-2): left(y,8 if y!=-2 else 7,9)","for y in (-14,-12,-10,-8,-6,-4,-2): left(y,(8 if y>-6 else 10) if y!=-2 else 7,14)")
s=r(s,"for y in (-6,-4,-2): right(y,14 if y!=-4 else 15)","for y in (-14,-12,-10,-8,-6,-4,-2): right(y,14 if y!=-4 else 15,11)")
s=r(s,"def left(y,lim,n=6)","def left(y,lim,n=9)"); s=r(s,"def right(y,lim,n=6)","def right(y,lim,n=8)"); s=r(s,"left(0,6,8)","left(0,6,12)")
s=r(s,"[left(y,-1) for y in (20,22,24)]","[left(y,1) for y in (20,22,24,26,28,30)]"); s=r(s,"T+=[(x,y) for y in (21,23,25) for x in (1,3,5)]","T+=[(x,y) for y in (21,23,25,27,29,31) for x in (1,3,5)]")
s=r(s,"[right(y,14) for y in (20,22,24)]","[right(y,14,11) for y in (20,22,24,26,28,30)]"); s=r(s,"T+=[(11,22),(12,24),(11,26)]","T+=[(11,22),(12,24),(11,26),(12,28),(12,30)]")
s=r(s,"(17,16)}|{(x,y)","(17,16),(10,20),(7,20)}|{(x,y)"); s=r(s,"((15,19),(6,20),(1,1))","((15,19),(6,20),(1,1),(11,20))")
s=r(s,"('f',7,21)","('b',7,21)")
s=r(s,"('r',7,14)","('r',7,14),('b',6,14)"); s=r(s,"(17,16),(10,20),(7,20)}","(17,16),(10,20),(7,20),(6,14)}")
exec(s)
builtins.open=real
# no ferns: they read as tall grass thrown about (Joaquin). The lawn is Littleroot's, level 3
import cesped
import json,os; E1=25; ARB=json.load(open('/tmp/kt/arboles.json')) if os.path.exists('/tmp/kt/arboles.json') else None
_T=[t for t in TREES if t[1]<E1 and not(t[1]>=22 and t[0] in(1,3,5))]+[(x,y) for x in(1,3,5) for y in(22,24)]
if ARB is None: json.dump([list(t) for t in _T],open('/tmp/kt/arb_O.json','w')); sys.exit()
TREES[:]=sorted(_T+[(x-2,y+30) for x,y in ARB['R'] if y<14],key=lambda t:(t[1],t[0])); cesped.QUIETO[:]=[(13+E1-7,13+E1+9)]
wc={(x+a,y+b) for x,y in TREES for a in(0,1) for b in(0,1)}
W['beds']=[b for b in W['beds'] if b[0]!='f']; O['bush_']=[]; ON=dict(on=True); G_=W['tone']['ground']
W['tone']['ground']=lambda im: cesped.detail(G_(im),3,avoid={(x,y) for _,x,y in W['beds']}|set(W['slims'])|set(O['slims_'])|set(W['signs']),lean=True,calm=True,stamps=ON['on'])
U,OV,FULL=town('KV','KE'); BEDS=W['beds']; W['beds']=[]; ON['on']=False; town('KV','KE'); F0=m.OVR['bare']; W['beds']=BEDS; ON['on']=True
import pickle
sl_=[p for p in O['slims_'] if p not in W['clear']]+W['slims']; rocks=[p for p in ids(57) if p not in W['clear'] and p in O['solid']]
house={(a,b) for (x,y),(l_,r_,t_) in zip(DOOR,((14,18,1),(1,5,12),(13,18,10),(4,7,2))) for a in range(l_,r_+1) for b in range(t_,y+1)}
ferns={p for p in O['bush_'] if p not in W['clear']}|{(x,y) for k,x,y in W['beds'] if k=='f'}
props={(15,19),(6,20),(1,1),(11,20)}
block=(set(wall)-stair)|{(7,18),(10,18)}|wc|set(sl_)|set(rocks)|house|ferns|set(W['signs'])|{(2,9),(3,9),(15,8),(16,8)}|{(a,b) for a in (8,9,10) for b in (10,11)}|{(8,3),(8,4),(9,3),(9,4)}|props
block|={(x,-3) for x in range(6,14)}|{(-4,10),(-4,11)}
block-=set(DOOR)
bx0,by0,bw,bh=-10,-8,38,34
walk={(8,16)}; q=[(8,16)]
while q:
    x,y=q.pop()
    for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if n not in walk and n not in block and n not in DOOR and bx0<=n[0]<bx0+bw and by0<=n[1]<by0+bh: walk.add(n); q.append(n)
if __name__=='__main__':
    esc=[p for p in walk if p[0] in(bx0,bx0+bw-1) or p[1] in(by0,by0+bh-1)]; print('se escapa',esc); print('puertas',[(x,y+1) in walk for x,y in DOOR])
    pickle.dump(dict(U=U,OV=OV,F=FULL,F0=F0,beds=BEDS,walk=walk,door=DOOR,box=(bx0,by0,bw,bh)),open('/tmp/kt/c_O.pkl','wb'))
    X=lambda x:(x+17)*16; Y=lambda y:(y+13)*16
    im=FULL.convert('RGB').crop((X(bx0),Y(by0),X(bx0+bw),Y(by0+bh))); im.save('/tmp/ref/rom_art.png'); c=im.copy(); d=ImageDraw.Draw(c,'RGBA')
    for x,y in walk: d.rectangle(((x-bx0)*16,(y-by0)*16,(x-bx0)*16+15,(y-by0)*16+15),fill=(40,120,255,95))
    o=np.array(OV); 
    c.resize((bw*32,bh*32),0).save('/tmp/ref/rom_col.png')
    a=np.array(im)
    t={a[y:y+8,x:x+8].tobytes() for y in range(0,a.shape[0],8) for x in range(0,a.shape[1],8)}; mt={a[y:y+16,x:x+16].tobytes() for y in range(0,a.shape[0],16) for x in range(0,a.shape[1],16)}; print('tiles sin voltear',len(t),'metatiles',len(mt),'colores',len(np.unique(a.reshape(-1,3)//8,axis=0)))
