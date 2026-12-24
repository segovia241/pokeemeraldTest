# ruta.py : Route 101, remade with Littleroot's pieces: a rock-shored lake, a ledge to come back over, tall grass in the way up. Sketch.
import sys; sys.path[:0]=['/tmp/kt']
import villa3 as T3, villa as V, cesped; from villa3 import *
R_=lambda d:{(x,y) for y,l in d.items() for a,b in l for x in range(a,b+1)}
OPEN=R_({0:[(12,15)],1:[(11,16)],2:[(9,18)],3:[(8,20)],4:[(6,21)],5:[(5,21)],6:[(4,20)],7:[(4,21)],8:[(3,22)],9:[(2,22)],10:[(1,22)],11:[(0,21)],12:[(0,21)],13:[(0,21)],14:[(0,21)],15:[(0,22)],16:[(1,22)],17:[(0,22)],18:[(1,21)],19:[(1,21)],20:[(2,19)],21:[(3,18)],22:[(4,17)],23:[(6,13)],24:[(7,12)]})|{(x,y) for x in range(8,12) for y in range(25,42)}|{(x,y) for x in range(12,16) for y in range(-20,0)}
sandR=R_({3:[(12,14)],4:[(11,14)],5:[(9,13)],6:[(8,12)],7:[(7,12)],8:[(6,11)],9:[(5,9)],10:[(5,8)],16:[(9,11)],17:[(8,12)],18:[(8,16)],19:[(7,16)],20:[(7,11)]})|{(x,y) for x in (9,10) for y in range(21,42)}|{(x,y) for x in (13,14) for y in range(-20,3)}
lakeR=R_({8:[(16,18)],9:[(15,20)],10:[(15,20)],11:[(14,20)],12:[(14,20)],13:[(14,19)],14:[(14,19)],15:[(15,18)]})
LEDGE=[(x,13) for x in range(4,9)]+[(x,14) for x in range(10,14)]   # a tree stands in the step between the two
GRASS=R_({3:[(16,19)],4:[(17,20)],5:[(17,20)],6:[(18,20)],7:[(19,21)],8:[(20,22)],9:[(21,22)],10:[(1,2)],11:[(0,4)],12:[(0,3)],13:[(0,3)],14:[(0,3)],15:[(0,3)],16:[(1,2)],17:[(0,2)],18:[(1,2)],21:[(3,5)],22:[(4,7)],23:[(6,7)]})|R_({5:[(6,7)],6:[(4,6)],7:[(4,5)],16:[(19,22)],17:[(18,22)],18:[(18,21)],19:[(18,20)],20:[(16,18)]})
GRASS-={(17,4),(20,5),(20,22),(22,17),(19,18),(5,22),(3,15),(0,11),(2,16)}
SLR=[(9,13),(8,3),(16,2),(5,5),(3,8),(2,10),(13,7),(14,8),(21,11),(21,13),(13,15),(20,15),(4,20),(12,22),(13,22),(15,21),(8,23),(20,3),(10,3),(22,10),(15,5)]
BUR=[(18,2),(7,4),(3,9),(12,12),(20,8),(12,16),(22,15),(14,21),(3,20),(11,24),(17,8)]
ROR=[(10,11),(13,10),(20,14),(5,14),(12,24),(16,6)]
FLR=dict(o=[(9,4),(4,8),(11,9),(14,16),(12,21),(16,16),(8,21),(21,6)],b=[(15,3),(3,10),(12,10),(13,16),(21,15),(3,19),(15,1)],w=[(11,13),(10,10),(19,2),(17,17),(7,16),(2,19),(17,21),(13,12)],r=[])
LOG=[(6,4),(11,20)]; STUMP=[(17,19)] ; SIGNS=[(12,3-1),(7,17)]; SIGNS=[(11,2),(7,17)]
OPEN|=sandR|lakeR
def wood():
    t=[]
    for y in range(-16,42,2):
        x0,x1=-22,46; free=lambda x:(x,y) not in OPEN and (x,y+1) not in OPEN; seg=[]; s0=None
        for x in range(x0,x1+2):
            if x<=x1 and free(x): s0=x if s0 is None else s0
            elif s0 is not None: seg.append((s0,x-1)); s0=None
        for a,b in seg:
            if a==x0 and b!=x1: t+=[(x,y) for x in range(b-1,a,-2)]
            else: t+=[(x,y) for x in range(a+(0 if a!=x0 else (y//2)%2),b,2)]
    return sorted(t,key=lambda t:(t[1],t[0]))
TR=wood(); tcR={(x+a,y+b) for x,y in TR for a in (0,1) for b in (0,1)}
def ledge_():
    q=np.array(KZ.crop((16,594,80,610)).convert('RGBA')); a=q[...,3]>200; rgb=q[...,:3].astype(float); l=rgb.mean(-1,keepdims=True)
    ramp=np.array([[52,34,30],[104,64,48],[150,98,68],[196,150,104],[226,190,140]],float); t=np.clip((l-40)/130,0,1)*4; i=np.clip(t.astype(int),0,3); f=t-i; c=ramp[i[...,0]]*(1-f)+ramp[i[...,0]+1]*f
    o=np.zeros_like(q); o[a,:3]=c[a]; o[a,3]=255; o=Image.fromarray(o); g=lambda x:o.crop((x,0,x+16,16)); return g(0),[g(16),g(32)],g(48)
LILYR={(16,11):39,(18,13):40,(17,10):41,(16,14):39}
def setupR(grass,people=()):
    V.SANDV,V.LAKE,V.TV,V.TC=sandR,lakeR,TR,tcR; V.DV=[]; occ=lakeR|tcR|GRASS|set(LEDGE)|set(SIGNS)|{(x+a,y) for x,y in LOG for a in (0,1)}|set(STUMP)
    V.SL=[p for p in SLR if p not in occ|sandR]; V.BUSH=[p for p in BUR if p not in occ|sandR|set(V.SL)]; V.ROCK=[p for p in ROR if p not in occ|sandR|set(V.SL)|set(V.BUSH)]
    V.LILY={p:k for p,k in LILYR.items() if p in lakeR}; busy=occ|sandR|set(V.SL)|set(V.BUSH)|set(V.ROCK); V.BD={k:[p for p in l if p not in busy] for k,l in FLR.items()}
    V.setup('A'); W=M.OVR; M.DOOR=[]; M.town.__globals__['DOOR']=[]; M.family=lambda f:[]
    W['tree']={k:g48 for k in [min(TR,key=lambda t:abs(t[0]-19)+abs(t[1]-21)),min(TR,key=lambda t:abs(t[0]-1)+abs(t[1]-7))]}; W['signs']=list(SIGNS)
    a,m,b=ledge_(); keep=len(lakeR)+len(V.LILY)+len(V.ROCK); W['props']=W['props'][:keep]+[(a if (x-1,y) not in LEDGE else b if (x+1,y) not in LEDGE else m[x%2],x,y) for x,y in LEDGE]+[(kz(81,209,31,16),x,y) for x,y in LOG]+[(kz(97,193,16,16),x,y) for x,y in STUMP]+[(grass,x,y) for x,y in sorted(GRASS)]
    M.EXTRA[:]=list(people); return W
used_=lambda:sandR|lakeR|tcR|GRASS|set(LEDGE)
def groundR(im): return cesped.detail(G0(im),3,avoid=used_()|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(STUMP)|{(x+a,y) for x,y in LOG for a in (0,1)}|{(x,y) for l in V.BD.values() for x,y in l},gold=list(M.OVR['tree']),lean=True)
V.TONE['ground']=groundR
BWD='/home/claude/segovia241/NoomEngine/_templates/project_base/graphics/bw2_campo/mapas/texturas/aspertia_city/kusa_ec%d.png'
def tall(k=.6):
    """Black 2's grass, a step towards the hues of the wood so that it does not shout"""
    o=Image.new('RGBA',(16,18)); 
    for i in (3,2,1): o.alpha_composite(Image.open(BWD%i).convert('RGBA'),(0,0 if i==1 else 2))
    a=np.array(o).astype(float); l=a[...,:3].mean(-1); ramp=np.array([[24,56,34],[46,96,46],[78,138,58],[122,182,76],[176,220,110]],float); t=np.clip((l-l[a[...,3]>0].min())/(np.ptp(l[a[...,3]>0])+1),0,1)*4; i=np.clip(t.astype(int),0,3); f=(t-i)[...,None]; a[...,:3]=a[...,:3]*(1-k)+(ramp[i]*(1-f)+ramp[i+1]*f)*k
    return Image.fromarray(a.astype(np.uint8))
GENTE=[(who('nate'),9,20),(who('youngster'),15,6),(who('boy') if 0 else who('lass'),12,17)]
MONS=[('taillow','R',7,10),('taillow','L',16,3),('wurmple','R',20,16),('lotad','D',18,11),('zigzagoon','R',5,10),('poochyena','L',6,15)]
def solid(): return lakeR|tcR|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(STUMP)|set(SIGNS)|{(x+a,y) for x,y in LOG for a in (0,1)}
def reach(a,no=()):
    s=solid()|set(no); q=[a]; v={a}
    while q:
        x,y=q.pop()
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+dx,y+dy)
            if n in s or n in v or not -3<=n[1]<=28: continue
            if n in LEDGE:
                if dy!=1: continue
                n=(n[0],n[1]+1)
                if n in s or n in v: continue
            v.add(n); q.append(n)
    return v
if __name__=='__main__':
    setupR(tall()); base=M.town('KV','x'); sur,nor=(9,27),(13,-2); r=reach(sur); land={p for p in r if p not in LEDGE}
    print('sube',nor in r,'| sin hierba',nor in reach(sur,GRASS),'| baja sin hierba',sur in reach(nor,GRASS),'| hierba %.0f%% del suelo'%(100*len(GRASS&land)/len(land)),'casillas',len(land),'| hierba inalcanzable',sorted(GRASS-land),'| gente fuera',[p[-2:] for p in GENTE+MONS if tuple(p[-2:]) not in land|lakeR])
    mz=[]
    for p,dd,x,y in MONS:
        try: mz.append((mon(p)[dd][0],x,y))
        except Exception as e: print('sin sprite',p,dd,repr(e)[:60])
    setupR(tall(),GENTE+mz); m=shots(*M.town('KV','x'),-6,-4,34,32); m.resize((m.width*3,m.height*3),0).save('/home/claude/pokeemeraldTest/previews/mapa/ruta101_v2_boceto.png'); m.resize((m.width*2,m.height*2),0).save('/tmp/ref/z.png')
