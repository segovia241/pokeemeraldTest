# r102n.py VAR : Route 102 again, with heights. Terraces are regions; their rim is Oldale's rock wall, crossed by the stairs Oldale has.
import sys,json,os; sys.path[:0]=['/tmp/kt']
import ruta as Q, villa as V, cesped; from ruta3 import *
from ruta103 import KZ_,OR
import ruta102 as OLD_
M.W=112; M.OR=None
XE,DX=53,64; OLD=OLD_.OLD
VAR=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else int(os.environ.get('VAR','1'))
UP=lambda x0,x1,y1,y0=-24:{(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)}
P={}
def plan(n,**k): P[n]=k
exec(open('/tmp/kt/r102n_planes.py').read())
p=P[VAR]; H=p['H']; SUB=p['stairs']
wall={}; PUENTE=p.get('puente')
for L in H:
    for x,y in L:
        i=lambda a,b:(x+a,y+b) in L
        if not all((i(-1,0),i(1,0),i(0,-1),i(0,1))): wall[x,y]=OR.P3[0 if not i(-1,0) else 2 if not i(1,0) else 1,0 if not i(0,-1) else 2 if not i(0,1) else 1]
        else:
            for a,b in ((-1,-1),(1,-1),(-1,1),(1,1)):
                if not i(a,b): wall[x,y]=OR.IN[0 if a>0 else 1,0 if b>0 else 1]
PASO=set(); Y0=p.get('y0',-4)
for k,x,y,n in SUB:                                             # S/N: x is the first tread; W/E: y is
    ow=OR.wall
    if k=='S':
        wall[x-1,y]=ow[7,19]; wall[x+n,y]=ow[10,19]
        for i in range(n): wall[x+i,y]=ow[8,19]; PASO.add((x+i,y))
    if k=='N':
        wall[x-1,y]=ow[10,1]; wall[x+n,y]=ow[13,1]
        for i in range(n): wall[x+i,y]=ow[11,1]; PASO.add((x+i,y))
    if k in 'WE':
        f=(lambda b:b.transpose(0)) if k=='E' else (lambda b:b)
        wall[x,y-1]=f(ow[0,9]); wall[x,y+n]=f(ow[0,12])
        for i in range(n): wall[x,y+i]=f(ow[0,10+min(i,1)]); PASO.add((x,y+i))
LAKE=p.get('lake',set()); COSE={(x,y) for x in range(-24,1) for y in (6,7,8)}|{(x,y) for x in range(XE,90) for y in (10,11)}
GRASS=p['grass']; LEDGE=p['ledge']; SAND=p['sand']|{(x,y) for x in range(-24,1) for y in (7,8)}|{(x,y) for x in range(XE,95) for y in (10,11)}
SAND-=set(wall)-PASO
OPEN=(p['open']|COSE|LAKE|SAND|GRASS|set(LEDGE)|set(wall))
Q.OPEN=OLD_.OPEN; OLD_.OPEN.clear(); OLD_.OPEN.update(OPEN)
Q.sandR=SAND-PASO; Q.lakeR=LAKE; Q.LEDGE=LEDGE; Q.GRASS=GRASS-SAND-set(wall)-LAKE; Q.LILYR=p.get('lily',{})
if p.get('hex'):
    def bosque_():                                              # rows set off by one cell, as in the map Joaquin sent; near the seam, Oldale's own lattice
        t=[]; par={y:next((x%2 for x,z in OLD if z==y),0) for y in range(-14,44,2)}; lib=lambda x,y:(x,y) not in OPEN and (x,y+1) not in OPEN
        for y in range(-16,42,2):
            x=-22
            while x<=XE:
                q=par.get(y,0) if x>=42 else (y//2)%2
                if x%2==q and lib(x,y) and lib(x+1,y): t.append((x,y)); x+=2
                else: x+=1
        return t
    OLD_.bosque=bosque_
Q.TR=sorted(set(OLD_.bosque()+[t for t in OLD if t[0]>XE]+p.get('trees',[])),key=lambda t:(t[1],t[0]))
Q.tcR={(x+a,y+b) for x,y in Q.TR for a in(0,1) for b in(0,1)}; Q.GRASS-=Q.tcR; Q.GOLD=p['gold']
W_=set(wall); cl=lambda l:[q for q in l if q not in W_]
Q.SLR,Q.BUR,Q.ROR=cl(p['slim']),cl(p['bush']),cl(p['rock']); Q.FLR={k:cl(v) for k,v in dict(o=p['fo'],b=p['fb'],w=p['fw'],r=[]).items()}
Q.LOG=p['log']; Q.STUMP=p['stump']; Q.SIGNS=p['signs']; BAYAS=p['bayas']; OLD_.BAYAS[:]=BAYAS; OLD_.OBJ[:]=p['obj']
GENTE=[(who(n),x,y) for n,x,y in p['gente']]; MONS=p['mons']; PT=set()
if PUENTE: x0,y0,w=PUENTE; PT={(x,y) for x in range(x0,x0+w) for y in (y0,y0+1)}
CAIDA=p.get('caida')                                            # x0,y0,w,h of the waterfall
if CAIDA:
    for C_ in [CAIDA]+p.get('caidas',[]):
     for x in range(C_[0],C_[0]+C_[2]):
        for y in range(C_[1],C_[1]+C_[3]): wall.pop((x,y),None)
    W_=set(wall)
def caida(): return sum((caida1(c) for c in [CAIDA]+p.get('caidas',[])),[])
def caida1(CAIDA):
    x0,y0,w,h=CAIDA; b=KZ_.crop((672,480,720,496)).convert('RGBA'); a=np.array(b).astype(float); m=(a[...,2]>a[...,0]+40); a[m,0]=np.clip(a[m,0]+18,0,255); a[m,1]=np.clip(a[m,1]+44,0,255); b=Image.fromarray(a.astype(np.uint8))
    def fila(j):                                                # the foam only at the foot
        c=b.copy()
        if j<h-1: c.paste(b.crop((0,0,48,8)),(0,8))
        return c
    o=[]
    for j in range(h):
        f=fila(j)
        for i in range(w): o.append((f.crop((0,0,16,16)) if i==0 else f.crop((32,0,48,16)) if i==w-1 else f.crop((16,0,32,16)),x0+i,y0+j))
    return o
def arcos():                                                    # the sheet's stone bridge, as many arches as the river asks for
    x0,y0,w=PUENTE; b=KZ_.crop((736,881,848,996)).convert('RGBA'); a=np.array(b); q=a.astype(int); a[(q[...,1]>q[...,0]+6)&(q[...,1]>q[...,2]+6)]=0; b=Image.fromarray(a); n=p['arcos']; W=112+64*(n-1); o=Image.new('RGBA',(W,115)); o.paste(b.crop((0,0,80,115)),(0,0))
    for k in range(1,n): o.paste(b.crop((16,0,80,115)),(16+64*k,0))
    o.paste(b.crop((80,0,112,115)),(16+64*n,0)); return o
def puente():
    if p.get('arcos'): return arcos()
    x0,y0,w=PUENTE; b=KZ_.crop((656,885,736,944)); a=np.array(b); q=a.astype(int); a[(q[...,1]>q[...,0]+6)&(q[...,1]>q[...,2]+6)]=0; b=OLD_.V and Image.fromarray(a); s=5*16; o=Image.new('RGBA',(w*16,59))
    o.paste(b.crop((0,0,32,59)),(0,0)); mid=b.crop((32,0,48,59)); [o.paste(mid,(i*16,0)) for i in range(2,w-2)]; o.paste(b.crop((48,0,80,59)),(w*16-32,0)); return o
def solido(): return (LAKE-PT)|Q.tcR|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(Q.STUMP)|set(Q.SIGNS)|{(x+a,y) for x,y in Q.LOG for a in(0,1)}|set(BAYAS)|(W_-PASO)
def alcance(a,no=()):
    s=solido()|set(no); q=[a]; v={a}
    while q:
        x,y=q.pop()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+dx,y+dy)
            if n in s or n in v or not -1<=n[0]<=XE or not Y0<=n[1]<=20: continue
            if (n in PT)!=((x,y) in PT) and dy: continue
            if n in LEDGE:
                if dy!=1: continue
                n=(n[0],n[1]+1)
                if n in s or n in v: continue
            v.add(n); q.append(n)
    return v
def variantes(ya):                                              # the same tree in other palettes, in drifts, never beside the seam
    if not p.get('hex'): return {}
    def tono(b,ramp):
        a=np.array(b.convert('RGBA')); q=a[...,:3].astype(float); l=q.mean(-1); m=(a[...,3]>128)&(q[...,1]>=q[...,0]-4); r=np.array(ramp,float); t=np.clip((l-28)/(150-28),0,1)*(len(r)-1); i=np.clip(t.astype(int),0,len(r)-2); f=(t-i)[...,None]; c=r[i]*(1-f)+r[i+1]*f; a[m,:3]=c[m]; return Image.fromarray(a)
    v=V.TONE['tree'](OR.raw[0]) if 'tree' in V.TONE else OR.raw[0]; v=v.crop((v.width//2-24,v.height-48,v.width//2+24,v.height)); G_=g48
    LI=tono(v,[(34,58,36),(70,104,42),(116,152,52),(160,190,70),(200,218,100)]); TE_=tono(v,[(28,50,54),(46,84,78),(74,122,100),(112,160,122),(158,198,146)])
    on=lambda x,y,k:np.sin(x*.41+k)+np.sin(y*.63+k*2.1)+np.sin((x+y)*.29+k*.7); rng=np.random.default_rng(4); o={}
    for x,y in Q.TR:
        if (x,y) in ya or x>=42: continue
        a,b,c=on(x,y,1.3)+rng.normal(0,.55),on(x,y,4.1)+rng.normal(0,.55),rng.random()
        if a>1.0: o[x,y]=LI
        elif b>1.05: o[x,y]=TE_
        elif c<.05: o[x,y]=G_
    return o
COST=OLD_.COST; cesped.QUIETO_X=[(45+17,111)]
def monta(people=()):
    V.TONE['ground']=lambda im:cesped.detail(G0(im),2,avoid=Q.used_()|W_|COST|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(Q.STUMP)|{(x+a,y) for x,y in Q.LOG for a in (0,1)}|{(x,y) for l in V.BD.values() for x,y in l},gold=[],lean=True,calm=True,stamps=STAMPS['on']); W=setupR(plant(),people); W['tree']={k:g48 for k in [min(Q.TR,key=lambda t:abs(t[0]-g[0])+abs(t[1]-g[1])) for g in Q.GOLD]}; W['tree'].update(variantes(W['tree'])); W['clear']=set(wall)|{(x,y) for x,y in LAKE}
    n=len(LAKE)+len(V.LILY); R=[(b,x,y) for (x,y),b in sorted(wall.items(),key=lambda k:(k[0][1],k[0][0]))]; W['props']=W['props'][:n]+R+(caida() if CAIDA else [])+([(puente(),PUENTE[0],PUENTE[1]+(5 if p.get('arcos') else 1))] if PUENTE else [])+W['props'][n:]+OLD_.huerto(); return W
def revisa():
    monta(); O,Pq=(XE,11),(0,7); G=Q.GRASS; r=alcance(O); w=alcance(Pq); s=r|w
    print('VAR',VAR,'oeste',Pq in r,'| sin hierba',Pq in alcance(O,G),'| vuelve',O in w,'| vuelve sin hierba',O in alcance(Pq,G))
    print('hierba %.0f%% de %d'%(100*len(G&s)/len(s),len(s)),'perdida',sorted(G-s),'obj',[q in s for q in p['obj']],'bayas',[any((x+a,y+b) in s for a,b in((0,1),(1,0),(-1,0),(0,-1))) for x,y in BAYAS],'fuera',[q[-2:] for q in GENTE+MONS if tuple(q[-2:]) not in s|LAKE],'arbol/claro',sorted(Q.tcR&(OPEN-W_))[:6],'arbol/muro',sorted(Q.tcR&W_)[:4])
    g={tuple(q[-2:]) for q in GENTE[1:]}; k=alcance(O,g); print('con gente',Pq in k,O in alcance(Pq,g),'suelo inalcanzable',sorted((OPEN-W_-LAKE-solido()-set(LEDGE)-s)&{(x,y) for x in range(0,XE) for y in range(Y0+1,19)})[:30])
    us=SAND|G|g|set(p['obj'])|{tuple(q[-2:]) for q in MONS}|{q for l in V.BD.values() for q in l}; li=s-us
    print('claros',[(x,y) for x,y in sorted(li) if all((x+i,y+j) in li for i in range(3) for j in range(3))])
def dibuja():
    mz=[]
    for q,d_,x,y in MONS:
        try: mz.append((mon(q)[d_][0],x,y))
        except Exception as z: print('sin sprite',q,repr(z)[:50])
    monta(GENTE+mz); U=M.town('KV','x'); m=shots(*U,-3,Y0,58,20-Y0); m.save(f'/tmp/ref/n{VAR}.png'); m.resize((m.width*2,m.height*2),0).save('/tmp/ref/z.png'); return m
if __name__=='__main__': revisa(); dibuja()
