"""Littleroot's interiors into the game: two tilesets (primary + secondary) per building, made from the drawings of boceto7.py."""
import sys,struct,os,collections; sys.path.insert(0,'/tmp/kt')
import boceto7 as b, numpy as np
from PIL import Image
ROOT='/home/claude/pokeemeraldTest/'; J=lambda *p:os.path.join(ROOT,*p)
NEGRO=0; T=-1; UMBRAL=1.6
v555=lambda c:(np.asarray(c).astype(int)[...,0]>>3)|(np.asarray(c).astype(int)[...,1]>>3)<<5|(np.asarray(c).astype(int)[...,2]>>3)<<10
rgb=lambda v:np.stack([(v&31)*255//31,(v>>5&31)*255//31,(v>>10&31)*255//31],-1)
MB={}
import re
k=0
for l in open(J('include/constants/metatile_behaviors.h')):
    m=re.match(r'\s+(MB_\w+)(\s*=\s*(\w+))?,',l)
    if m:
        if m[3]: k=int(m[3],0)
        MB[m[1]]=k; k+=1
def viejo(p,s,ids):
    """metatiles of the original game as 16x16 RGBA pictures, with their attributes"""
    out={}
    G=[J('data/tilesets/primary',p),J('data/tilesets/secondary',s)]; px=[]; pal=[]
    for g in G: a=np.array(Image.open(g+'/tiles.png')); px.append(np.concatenate([a[y:y+8,x:x+8][None] for y in range(0,a.shape[0],8) for x in range(0,a.shape[1],8)])%16)
    for i in range(13): pal.append(np.array([list(map(int,l.split())) for l in open(G[i>5]+f'/palettes/{i:02d}.pal').read().split('\n')[3:19]]))
    for t in ids:
        g=t>=512; o=np.zeros((16,16,4)); m=struct.unpack_from('<8H',open(G[g]+'/metatiles.bin','rb').read(),16*(t-512*g)); at=struct.unpack_from('<H',open(G[g]+'/metatile_attributes.bin','rb').read(),2*(t-512*g))[0]
        for k,e in enumerate(m):
            n=e&1023; q=px[n>=512]; q=q[n-512*(n>=512)] if n-512*(n>=512)<len(q) else np.zeros((8,8),int)
            if e&1024: q=q[:,::-1]
            if e&2048: q=q[::-1]
            Y,X=k%4//2*8,k%2*8; f=np.dstack([pal[e>>12][q],np.where(q>0,255,0)]) if e>>12<13 else np.zeros((8,8,4)); r=o[Y:Y+8,X:X+8]; r[q>0]=f[q>0]
        out[t]=(o,at)
    return out
def combina(cols,cnt,umbral):
    """join colours closer than the threshold (Lab), the commoner one stays"""
    cols=sorted(cols,key=lambda c:-cnt[c]); L=b.lab_(rgb(np.array(cols))); rep=[]; M={}
    for i,c in enumerate(cols):
        if rep:
            d=np.sqrt(((L[rep]-L[i])**2).sum(1)); j=int(d.argmin())
            if d[j]<umbral: M[c]=cols[rep[j]]; continue
        rep.append(i); M[c]=c
    return M
def empaca(sets,n=13,cap=15,tries=60):
    sets=[s for s in set(map(frozenset,sets)) if s]; sets=[s for s in sets if not any(s<t for t in sets)]; rng=np.random.default_rng(1)
    if any(len(s)>cap for s in sets): return
    for k in range(tries):
        orden=sorted(sets,key=lambda s:-len(s)+(rng.random()*3 if k else 0)); P=[set() for _ in range(n)]; ok=True
        for s in orden:
            c=[(len(s-p),len(p),i) for i,p in enumerate(P) if len(p|s)<=cap]
            if not c: ok=False; break
            P[min(c)[2]]|=s
        if ok: return P
class Edificio:
    def __init__(z): z.cel=[]                       # (U 16x16 v555, O 16x16 v555 or T, behaviour)
    def cell(z,u,t,x,y): 
        U=v555(u[y*16:y*16+16,x*16:x*16+16]); q=t[y*16:y*16+16,x*16:x*16+16]; return U,np.where(q[...,3]>0,v555(q[...,:3]),T)
    def cocina(z):
        """colours -> palettes -> tiles -> metatiles"""
        cnt=collections.Counter(); 
        for U,O,_ in z.cel: cnt.update(U.ravel().tolist()); cnt.update(O[O!=T].tolist())
        print('  colores',len(cnt))
        ts=lambda q:[q[y:y+8,x:x+8] for y in(0,8) for x in(0,8)]
        cols=sorted(cnt); ix={c:i for i,c in enumerate(cols)}; L=b.lab_(rgb(np.array(cols))); D=((L[:,None]-L[None])**2).sum(-1); N=len(cols)
        uq={}
        for U,O,_ in z.cel:
            for q in ts(U)+ts(O):
                v=np.bincount([ix[c] for c in q[q!=T].tolist()],minlength=N) if (q!=T).any() else None
                if v is not None: uq.setdefault(v.tobytes(),[v,0])[1]+=1
        W=np.array([v for v,_ in uq.values()],float); n=np.array([min(k,12)**.6 for _,k in uq.values()]); W2=W*n[:,None]; rng=np.random.default_rng(4); mejor=None
        def paleta(w,k=15):
            """the k colours that serve these pixels best: greedy, then swaps"""
            sel=[]; d=np.full(N,1e4); usa=np.where(w>0)[0]
            if not len(usa): return []
            for _ in range(min(k,len(usa))):
                g=(w[usa,None]*np.minimum(d[usa,None],D[usa][:,usa])).sum(0); c=usa[int(g.argmin())]
                if c in sel: break
                sel.append(c); d=np.minimum(d,D[:,c])
            return sel
        for intento in range(70):
            C0=[W[int(rng.integers(len(W)))]]
            while len(C0)<13:                                          # k-means++ over the tiles
                pals=[np.where(c>0)[0] for c in C0]; cost=np.min([(W*D[:,p].min(1)).sum(1) for p in pals],0)*n; C0.append(W[int(rng.choice(len(W),p=cost/cost.sum()))])
            pals=[list(np.where(c>0)[0])[:15] for c in C0]
            for _ in range(25):
                A=np.array([(W*D[:,p].min(1)).sum(1) if len(p) else np.full(len(W),1e12) for p in pals]); a=A.argmin(0); tot=(A.min(0)*n).sum(); nu=[paleta(W2[a==k].sum(0)) for k in range(13)]
                for k in range(13):
                    if not nu[k]: nu[k]=list(np.where(W[int((A.min(0)*n).argmax())]>0)[0])[:15]
                if nu==pals: break
                pals=nu
            A=np.array([(W*D[:,p].min(1)).sum(1) for p in pals]); tot=(A.min(0)*n).sum()
            if mejor is None or tot<mejor[0]: mejor=(tot,pals)
        pals=mejor[1]; A=np.array([(W*D[:,p].min(1)).sum(1) for p in pals]); P=[[cols[c] for c in p] for p in pals]
        E=np.concatenate([np.repeat(np.sqrt(D[:,pals[a]].min(1)),(w*1).astype(int)) for w,a in zip(W,A.argmin(0))]); print('  error medio %.2f, 99%% de los pixeles bajo %.1f, peor %.1f'%(E.mean(),np.percentile(E,99),E.max()))
        C=z.cel
        z.P=[list(p) for p in P]; z.tiles=[np.zeros((8,8),int)]; idx={bytes(64):(0,0)}
        z.meta=[]; memo={}
        Dp=np.array([D[:,p].min(1) for p in pals]); err=[]
        def pone(n,pi):
            if not n.any(): return 0
            for fl,v in((0,n),(1,n[:,::-1]),(2,n[::-1]),(3,n[::-1,::-1])):
                if v.tobytes() in idx: return idx[v.tobytes()][0]|fl<<10|pi<<12
            idx[n.tobytes()]=(len(z.tiles),0); z.tiles.append(n); return len(z.tiles)-1|pi<<12
        def tile(q,dos=False):
            """8x8 pixels -> tile; with dos, -> two tiles, the second one over the first with the pixels another palette draws better"""
            if not (q!=T).any(): return (0,0) if dos else 0
            w=np.bincount([ix[c] for c in q[q!=T].tolist()],minlength=N); co=(w*Dp).sum(1); pi=int(co.argmin()); pj=None
            if dos and co[pi]>w.sum()*UMBRAL:
                c2=[(( w*np.minimum(Dp[x],Dp[y])).sum(),x,y) for x in range(13) for y in range(13) if x!=y]; m=min(c2)
                if m[0]<co[pi]*.7: pi,pj=m[1],m[2]
            A=np.zeros((8,8),np.uint8); B=np.zeros((8,8),np.uint8)
            for yy in range(8):
                for xx in range(8):
                    if q[yy,xx]==T: continue
                    c=ix[q[yy,xx]]; A[yy,xx]=D[c,pals[pi]].argmin()+1; e=Dp[pi,c]
                    if pj is not None and Dp[pj,c]<Dp[pi,c]: B[yy,xx]=D[c,pals[pj]].argmin()+1; e=Dp[pj,c]
                    err.append(e**.5)
            return (pone(A,pi),pone(B,pj) if pj is not None else 0) if dos else pone(A,pi)
        z.id=[]
        for U,O,k in C:
            at=MB[k] if isinstance(k,str) else k
            if isinstance(k,int) and k>>12==1 and (O!=T).any():         # decoration below the player: over the ground, one tile for every ground
                p=[tile(u,True) if not (o!=T).any() else (tile(u),tile(o)) for u,o in zip(ts(U),ts(O))]; m=tuple(x[0] for x in p)+tuple(x[1] for x in p)
            elif (O!=T).any(): m=tuple(tile(q) for q in ts(U)+ts(O))
            else: p=[tile(q,True) for q in ts(U)]; m=tuple(x[0] for x in p)+tuple(x[1] for x in p); at|=1<<12
            if (m,at) not in memo or len(z.id)<z.fijos: memo.setdefault((m,at),len(z.meta)); z.id.append(len(z.meta)); z.meta.append((m,at))
            else: z.id.append(memo[m,at])
        print('  final: error medio %.2f, 99%% bajo %.1f, peor %.1f'%(np.mean(err),np.percentile(err,99),max(err)))
        print('  tiles',len(z.tiles),'metatiles',len(z.meta)); assert len(z.tiles)<=1024 and len(z.meta)<=1024
    def escribe(z,nombre):
        for part,(d,pals) in enumerate((('primary',range(6)),('secondary',range(6,13)))):
            g=J('data/tilesets',d,nombre); os.makedirs(g+'/palettes',exist_ok=True); tl=z.tiles[part*512:part*512+512] or [np.zeros((8,8),int)]; h=-(-len(tl)//16); a=np.zeros((h*8,128),np.uint8)
            for i,t in enumerate(tl): a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
            im=Image.fromarray(a,'P'); im.putpalette(sum(([i*17]*3 for i in range(16)),[])); im.save(g+'/tiles.png',bits=4)
            for i in range(16):
                c=[0]+(z.P[i] if i in pals else []); c+=[0]*(16-len(c)); open(f'{g}/palettes/{i:02d}.pal','w',newline='').write('\r\n'.join(['JASC-PAL','0100','16']+[' '.join(map(str,rgb(np.array(q)))) for q in c])+'\r\n')
            me=z.meta[part*512:part*512+512] or [((0,)*8,0)]
            open(g+'/metatiles.bin','wb').write(b''.join(struct.pack('<8H',*m) for m,_ in me)); open(g+'/metatile_attributes.bin','wb').write(b''.join(struct.pack('<H',a) for _,a in me))
def casa(f1,f2,o1,o2,nombre,esp):
    """o1,o2: offsets of the original coordinates in each floor; esp: the girl's house is the other way round"""
    e=Edificio(); V=viejo('building','brendans_mays_house',[0x293,0x268,0x270,0x25A,0x25B,2]); z1,z1on,z2,z2on=f1(),f1(True),f2(),f2(True)
    c1,c1n,c2,c2n=z1.capas(),z1on.capas(),z2.capas(),z2on.capas(); mx=lambda x,w:w-1-x if esp else x
    beh=lambda t:V[t][1]&0xff
    esp1,esp2={},{}                                                     # cell -> fixed metatile
    def pega(u,q,x,y): u=u.copy(); b.put(u,q,x*16,y*16); return u
    caja=[(5+o1[0],4+o1[1]),(7,9) if not esp else (10,10)]; libro=(mx(3,11)+o1[0],7+o1[1])
    lib=b.X['libro']; ul=c1[0].copy(); b.put(ul,lib,libro[0]*16+(6 if not esp else 2)-(0 if not esp else 0),libro[1]*16-3)
    F=[e.cell(*c1,0,0)+(0,)]                                            # 0: nothing (black)
    F.append(e.cell(pega(c1[0],V[0x270][0],*caja[0]),c1[1],*caja[0])+(beh(0x270),)); F.append(e.cell(pega(c1[0],V[0x268][0],*caja[1]),c1[1],*caja[1])+(beh(0x268),)); F.append(e.cell(ul,c1[1],*libro)+(beh(0x293),))
    pcx=mx(0,9)+o2[0]; 
    for on in(c2,c2n):
        for y in(0,1): F.append(e.cell(*on,pcx,y)+(0,))
    tv1=[(x+o1[0],y+o1[1]) for y in(3,4) for x in((3,4) if not esp else (6,7))]; t2=[(x+o2[0],y+o2[1]) for y in(0,1) for x in((3,4) if not esp else (5,6))]
    for on,cs in((c1,tv1),(c1n,tv1),(c2,t2),(c2n,t2)):
        for x,y in cs: F.append(e.cell(*on,x,y)+('MB_TELEVISION' if y==cs[-1][1] else 0,))
    for i,(x,y) in enumerate(tv1): esp1[x,y]=8+i
    for i,(x,y) in enumerate(t2): esp2[x,y]=16+i
    esp2[pcx,0]=4; esp2[pcx,1]=5
    e.fijos=len(F); assert e.fijos==24,len(F); e.cel=F[:]
    puerta1=(mx(8,11)+o1[0],2+o1[1]); sal=[(mx(x,11)+o1[0],8+o1[1]) for x in(8,9)]; B1={puerta1:'MB_NON_ANIMATED_DOOR',**{q:'MB_SOUTH_ARROW_WARP' for q in sal}}
    puerta2=(mx(7,9)+o2[0],1+o2[1]); B2={puerta2:'MB_NON_ANIMATED_DOOR',((2 if not esp else 4)+o2[0],1):'MB_REGION_MAP'}
    ax=7 if not esp else 3
    for y in range(4):
        for x in range(4): B2[ax+x,3+y]='MB_HOLDS_LARGE_DECORATION' if x in(1,2) and y in(1,2) else 'MB_HOLDS_SMALL_DECORATION'
    ref=[]
    for z,c,fx,B,pas in((z1,c1,esp1,B1,[puerta1]+sal),(z2,c2,esp2,B2,[puerta2])):
        for y in range(z.h):
            for x in range(z.w):
                if (x,y) in fx: ref.append(fx[x,y]); continue
                e.cel.append(e.cell(*c,x,y)+(B.get((x,y),0),)); ref.append(len(e.cel)-1)
    e.cocina(); e.escribe(nombre); i=0
    for z,pas,lay in((z1,[puerta1]+sal,'1F'),(z2,[puerta2],'2F')):
        g=np.zeros((z.h,z.w),'<u2')
        for y in range(z.h):
            for x in range(z.w):
                col=(x,y) in z.solid and (x,y) not in pas; g[y,x]=e.id[ref[i]]|col<<10|(0 if col or (x,y) in pas else 3)<<12; i+=1
        d=J('data/layouts',f'LittlerootTown_{"Mays" if esp else "Brendans"}House_{lay}'); open(d+'/map.bin','wb').write(g.tobytes()); open(d+'/border.bin','wb').write(struct.pack('<4H',*[1<<10]*4))
        print('  ',lay,z.w,z.h)
    return e
def labo():
    e=Edificio(); e.fijos=0; zs=[b.lab(),b.lab(True)]; sal=[(10,12),(11,12)]
    for z in zs:
        c=z.capas()
        for y in range(z.h):
            for x in range(z.w): e.cel.append(e.cell(*c,x,y)+('MB_SOUTH_ARROW_WARP' if (x,y) in sal else 0,))
    e.cocina(); e.escribe('kuronia_lab'); i=0; neg=e.id[0]
    for z,n in zip(zs,('ProfessorBirchsLab','ProfessorBirchsLabWithTable')):
        g=np.zeros((z.h,z.w),'<u2')
        for y in range(z.h):
            for x in range(z.w): col=(x,y) in z.solid and (x,y) not in sal; g[y,x]=e.id[i]|col<<10|(0 if col or (x,y) in sal else 3)<<12; i+=1
        d=J('data/layouts','LittlerootTown_'+n); open(d+'/map.bin','wb').write(g.tobytes()); open(d+'/border.bin','wb').write(struct.pack('<4H',*[neg|1<<10]*4))
if __name__=='__main__':
    print('Bruno'); casa(b.b1,b.b2,(3,0),(3,0),'kuronia_house_blue',False)
    print('Aura'); casa(b.m1,b.m2,(0,2),(0,0),'kuronia_house_pink',True)
    print('Laboratorio'); labo()
