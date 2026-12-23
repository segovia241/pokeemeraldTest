# villa2.py : Littleroot, compact: four columns and four rows less than villa.py, the wood laid again round it.
import sys; sys.path[:0]=['/tmp/kt']
import villa as V; from villa import *
DC,DR={1,14,15,16},{2,12,21,25}
mp=lambda p:None if p[0] in DC or p[1] in DR else (p[0]-sum(d<p[0] for d in DC),p[1]-sum(d<p[1] for d in DR))
mm=lambda s:{q for q in map(mp,s) if q}
wood0=V.TC; OPEN={p for p in mm({(x,y) for x in range(-1,30) for y in range(1,28) if (x,y) not in wood0}) if not (p[1]<3 and p[0]>11) and p not in {(0,5),(0,6),(0,7),(23,6),(23,7),(23,8),(23,9),(24,8),(24,9)}}
sand=rows([(y,9,10) for y in range(-16,3)]+[(3,9,11),(4,9,11),(5,9,11),(6,9,11),(7,9,11),(8,8,11),(9,4,12),(10,4,14),(11,12,19),(12,14,19),(13,14,15),(14,14,16),(15,14,17),(16,15,17),(17,15,18),(18,15,18),(19,14,17),(20,5,16),(21,8,15),(17,4,6),(18,4,6),(19,4,9)])
lake=rows([(11,10,11),(12,9,11),(13,9,12),(14,9,12),(15,9,12),(16,9,13),(17,7,13),(18,7,13)])
DV2=[mp(d) for d in V.DV]
OPEN|=sand|lake|{(x,y) for x in (9,10) for y in range(-20,0)}|{(x,y) for x in range(7,12) for y in (0,1)}
h1={(x,y) for x in range(3,10) for y in range(2,8)}; h2={(x,y) for x in range(17,23) for y in range(4,10)}; h3={(x,y) for x in range(2,9) for y in range(12,18)}
OPEN|=h1|h2|h3
# the wood: 2x2 trees, row pair by row pair, packed against the clearing
T2=[]
for y in range(-16,40,2):
    x0,x1=-22,46; free=lambda x:(x,y) not in OPEN and (x,y+1) not in OPEN; seg=[]; s0=None
    for x in range(x0,x1+2):
        if x<=x1 and free(x): s0=x if s0 is None else s0
        elif s0 is not None: seg.append((s0,x-1)); s0=None
    for a,b in seg:
        if a==x0 and b!=x1: T2+=[(x,y) for x in range(b-1,a,-2)]
        else: T2+=[(x,y) for x in range(a+(0 if a!=x0 else (y//2)%2),b,2)]
T2.sort(key=lambda t:(t[1],t[0])); tc={(x+a,y+b) for x,y in T2 for a in (0,1) for b in (0,1)}
used=sand|lake|tc|h1|h2|h3
def setup2(people=False):
    V.SANDV,V.LAKE,V.TV,V.TC,V.DV=sand,lake,T2,tc,DV2
    V.SL=[p for p in sorted(mm(set(V.SL0)))+[(19,16)] if p not in used|{(4,11),(5,11),(6,11),(7,11),(8,11),(18,15),(12,4)}]; V.BUSH=[p for p in sorted(mm(set(V.BUSH0)))+[(4,11),(5,11),(7,11),(13,20)] if p not in used]
    V.ROCK=[p for p in sorted(mm(set(V.ROCK0))) if p not in used|{(12,8)}]; V.LILY={(10,13):39,(10,17):40,(12,17):41,(9,15):39}
    occ=set(V.SL)|set(V.BUSH)|set(V.ROCK)|{(2,8),(16,10),(12,8),(3,17),(7,1),(8,1),(17,14),(18,14)}
    V.BD={k:[p for p in (mp(q) for q in l) if p and p not in used and p not in occ] for k,l in V.BD0.items()}
    for k,l in dict(b=[(12,3),(16,20),(20,10)],o=[(11,2),(18,15),(8,11),(13,12)],w=[(13,13),(6,20),(1,9)],r=[(6,11)]).items(): V.BD[k]=V.BD[k]+[p for p in l if p not in used]
    V.setup('A'); W=M.OVR
    gold=[min(T2,key=lambda t:abs(t[0]-6)+abs(t[1]-22)),min(T2,key=lambda t:abs(t[0]-19)+abs(t[1]-13))]; W['tree']={k:g48 for k in gold}
    keep=len(lake)+len(V.LILY)+len(V.ROCK); W['props']=W['props'][:keep]+[(blue(box_),2,8),(box_,16,10),(kz(1409,895,14,16),3,17),(tn_bench,7,1),(tn_bench,17,14)]; W['signs']=[(12,8)]
V.SL0,V.BUSH0,V.ROCK0,V.BD0=list(V.SL),list(V.BUSH),list(V.ROCK),dict(V.BD)
if __name__=='__main__':
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); P='/home/claude/pokeemeraldTest/previews/mapa/'
    a0={(x,y) for x in range(-2,30) for y in range(0,28) if (x,y) not in wood0}; a1={(x,y) for x in range(-2,30) for y in range(0,28) if (x,y) not in tc}; print('casillas despejadas',len(a0),'->',len(a1))
    setup2(); base=shots(*M.town('KV','x'),-4,-2,30,28)
    M.EXTRA[:]=[(who('nate'),11,6),(who('lass'),15,11),(who('youngster'),15,19),(who('scientist_m'),6,18),(who('mom'),6,9)]
    for p,dd,x,y in (('lotad','D',10,15),('surskit','R',12,16),('taillow','R',12,10),('skitty','D',18,11),('zigzagoon','R',11,20)): M.EXTRA.append((mon(p)[dd][0],x,y))
    m=shots(*M.town('KV','x'),-4,-2,30,28); m.resize((m.width*3,m.height*3),0).save(P+'villa_raiz_compacta_boceto.png')
    import villa as V_; old=Image.open(P+'villa_raiz_nueva_boceto.png').resize((480,464),0)
    o=Image.new('RGB',(1460,760),'#14161c'); d=ImageDraw.Draw(o)
    for k,(t,q) in enumerate((('Antes',old),('Compacta',m))): o.paste(q.resize((q.width*3//2,q.height*3//2),Image.LANCZOS),(k*732,44)); d.text((k*732+8,9),t,font=F_(22),fill='#ffd24a')
    o.save('/tmp/out/villa_antes_compacta.png')
