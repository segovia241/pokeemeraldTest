# villa_rom.py : compact Littleroot (approved sketch, lawn level 3) -> layers and collisions for the ROM.
import sys; sys.path[:0]=['/tmp/kt']
import villa3 as T, villa as V, cesped, pickle; from villa3 import *
import json,os; ARB=json.load(open('/tmp/kt/arboles.json')) if os.path.exists('/tmp/kt/arboles.json') else None
import villa2 as V2; E0=-4                               # the seam with Route 101
_T=[t for t in V2.T2 if t[1]>=E0]
if ARB is None: json.dump([list(t) for t in _T],open('/tmp/kt/arb_L.json','w')); sys.exit()
_T=sorted(_T+[(x+2,y-28) for x,y in ARB['R'] if y>=8],key=lambda t:(t[1],t[0])); V2.T2[:]=_T; V2.tc.clear(); V2.tc|={(x+a,y+b) for x,y in _T for a in (0,1) for b in (0,1)}; V2.used|=V2.tc
cesped.QUIETO[:]=[(13+E0-9,13+E0+8)]
LV=3; ST=dict(on=True)
def ground(im):
    return cesped.detail(G0(im),LV,avoid=used|set(V.SL)|set(V.BUSH)|set(V.ROCK)|{(x,y) for l in V.BD.values() for x,y in l},gold=list(M.OVR['tree']),lean=True,stamps=ST['on'])
V.TONE['ground']=ground
setup2(); W=M.OVR; W['beds']=[b for b in W['beds'] if b[1:]!=(2,19)]; W['props']=[(b,11,14) if (x,y)==(9,15) and (x,y) in V.LILY and b.size==(16,16) and i>=len(lake) else (b,x,y) for i,(b,x,y) in enumerate(W['props'])]; V.LILY[11,14]=V.LILY.pop((9,15)); BLUE,RED,LABD=DV2
house=lambda x0,x1,y0,y1:{(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)}
DO=[(18,8),(4,6),(5,16)]                                 # May, Brendan, lab: the painted doors are one cell above the front of the houses
HS=house(3,8,3,6)|house(6,8,7,7)|house(17,22,5,8)|house(20,22,9,9)|house(2,8,12,16)
block=tc|lake|HS|set(V.SL)|set(V.BUSH)|set(V.ROCK)|{(2,8),(16,10),(12,8),(3,17),(7,1),(8,1),(17,14),(18,14)}|{(x,y) for k,x,y in W['beds'] if k=='f'}
block-=set(DO)
def flood(b):
    q=[(9,3)]; w={(9,3)}
    while q:
        x,y=q.pop()
        for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if n not in w and n not in b and n not in DO and n[1]>=E0 and -16<n[0]<40 and n[1]<40: w.add(n); q.append(n)
    return w
walk=flood(block)
xs=[p[0] for p in walk]; ys=[p[1] for p in walk]
bx0,by0=min(xs)-8,E0; bw,bh=max(xs)+9-bx0,max(ys)+7-by0
if __name__=='__main__':
    print('andable',min(xs),max(xs),min(ys),max(ys),'mapa',bx0,by0,bw,bh,'puertas',[(x,y+1) in walk for x,y in DO])
    U,OV,F=M.town('KV','x'); BD_=W['beds']; W['beds']=[b for b in BD_ if b[0]=='f']; ST['on']=False; M.town('KV','x'); F0=W['bare']; W['beds']=BD_; ST['on']=True   # the ground alone: no tufts, flowers, trees or houses
    pickle.dump(dict(U=U,OV=OV,F=F,F0=F0,walk=walk,door=DO,box=(bx0,by0,bw,bh),lake=lake,lily=V.LILY,beds=W['beds']),open('/tmp/kt/c_L.pkl','wb'))
    im=shots(U,OV,F,bx0,by0,bw,bh); im.save('/tmp/ref/rom_art.png'); c=im.resize((bw*32,bh*32),0); d=ImageDraw.Draw(c,'RGBA')
    for x,y in walk: d.rectangle(((x-bx0)*32,(y-by0)*32,(x-bx0)*32+31,(y-by0)*32+31),fill=(40,120,255,80),outline=(255,255,255,60))
    f=ImageFont.load_default()
    for x in range(bx0,bx0+bw): d.text(((x-bx0)*32+8,2),str(x),fill='yellow',font=f)
    for y in range(by0,by0+bh): d.text((2,(y-by0)*32+10),str(y),fill='yellow',font=f)
    c.save('/tmp/ref/rom_col.png')
    a=np.array(im)//8; t=set()
    for y in range(0,a.shape[0],8):
        for x in range(0,a.shape[1],8): q=a[y:y+8,x:x+8]; t.add(min(q.tobytes(),q[:,::-1].tobytes(),q[::-1].tobytes(),q[::-1,::-1].tobytes()))
    print('tiles',len(t))
