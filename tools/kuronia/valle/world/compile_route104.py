"""comp104.py : Route 104 as two tilesets, N (the lake) and S (the beach). They are never on screen together, so each has the 1024 tiles and the 13 palettes for itself. Output: /tmp/rz/comp104.pk, in the shape of compilado.pk"""
import sys; sys.path[:0]=['/tmp/rz']
import numpy as np,pickle
src=open('/tmp/rz/compila2.py').read(); a=src.index("from pals import *"); b=src.index("R1=P_('ruta2')"); c=src.index("t5=lambda"); d_=src.index("# ---------------------------------------------------------------- cells")
exec(src[a:b]+src[c:d_])                                          # the trees: AB, BA, SW, FIJO, ARBOL
D=pickle.load(open('/tmp/rz/std_104.pk','rb')); W,H=D['W'],D['H']; Q=[np.s_[:8,:8],np.s_[:8,8:],np.s_[8:,:8],np.s_[8:,8:]]; LIM=1008; AG=300
FILAS=dict(N=(0,45),S=(39,88)); ALC=dict(N=(0,44),S=(40,88))
SP={**{(x,6):100 for x in range(14,18)},**{(x,38):101 for x in(10,11)},**{(x,45):100 for x in(10,11,32,33)},**{(40,y):98 for y in(68,69,70,71)}}
CE=capas(D); CEL={}; COL={}
for (x,y),(bo,to,tipo,walk) in CE.items():
    ok=(x,y) in D['pas']; wa=D['WA'][y,x]; rep=(x,y) in D['REP']; pu=(x,y) in D['PUERTA']
    at=105 if pu else SP.get((x,y),0) if (x,y) in SP else 2 if D['HI'][y,x] and ok else 0 if ok and (x,y) in D['PU'] else 21 if wa else 59 if rep else 33 if D['ARENA'][y,x] and ok else 0
    if wa and 31<=x<=33 and y<=17 and (x,y) not in D['PU']: at=0; agua=False          # the river above the falls and the falls: nobody goes there
    else: agua=wa and (x,y) not in D['OCU'] and (x,y) not in D['PU']
    q=[]; tq=[]
    for s in Q:
        T=to[s]; full=(T[...,0]>=0).all(); tq.append(T if (T[...,0]>=0).any() else None); q.append(None if full and tipo==1 else bo[s])
    CEL[x,y]=dict(q=q+tq,at=at|tipo<<12); COL[x,y]=1<<10 if pu else (3<<12|1<<10) if rep else 3<<12 if ok else 1<<12 if agua else 1<<10
def ts(k):
    o={q:c for q,c in CEL.items() if ALC[k][0]<=q[1]<ALC[k][1]}
    for i,a in RESERVA.get(k,{}).items(): v=v5(a.astype(int)); o['id',i]=dict(q=[v[s] for s in Q]+[None]*4,at=(21 if i==368 else 0)|1<<12)
    return o
nue=lab(v8(np.array([(0,0,0)])))
class Set_: pass
def compila(k,UM,nlib=11,cx=.45,seeds=6):
    cel=ts(k); U={}
    for c in cel.values():
        for a in c['q']:
            if a is None: continue
            t=a[a[...,0]>=0]
            if np.mean([tuple(v) in ARBOL for v in t.tolist()])>.97: continue
            z=np.sort(t[:,0]*1024+t[:,1]*32+t[:,2]).tobytes(); U.setdefault(z,[t,0])[1]+=1
    t=[u for u,_ in U.values()]; w=[min(n,30)**cx for _,n in U.values()]
    HS,_,e=agrupa(t,w,nlib,seeds=seeds,it=25,fijas=[AB]); PAL={2:AB,0:BA,**dict(zip([1,3,4,5,6,7,8,9,10,11,12],HS))}; print(k,'dibujos',len(t),'error de paleta',round(float(e),2))
    LP={i:lab(v8(np.array(p))) for i,p in PAL.items()}; MEM={}; ERR=[]
    def cod(a,ps=None):
        ky=a.tobytes()
        if ky in MEM: return MEM[ky]
        m=a[...,0]>=0; col=a[m]; L=lab(v8(col)); best=None
        for i,p in PAL.items():
            if i==0: continue
            d=((L[:,None]-LP[i][None])**2).sum(-1); ix=d.argmin(1)+1
            if i==2: ix=np.array([FIJO.get(tuple(q),z) for q,z in zip(col.tolist(),ix)]); er=np.sqrt(d[np.arange(len(ix)),ix-1])
            else: er=np.sqrt(d.min(1))
            s=(er**1.5).mean()
            if best is None or s<best[0]: best=(s,i,ix,er)
        s,i,ix,er=best; o=np.zeros((8,8),np.uint8); o[m]=ix; MEM[ky]=(i,o,float(er.mean())); return MEM[ky]
    J=Set_(); J.t={0:np.zeros((8,8),np.uint8)}; J.b={}; J.V={}                        # V: by palette, the variants that exist, as colours
    CC={i:np.concatenate([[[0,0,0]],l,np.full((15-len(l),3),999.)]) for i,l in LP.items()}; junt=[]
    var=lambda a:((0,a),(1,a[:,::-1]),(2,a[::-1]),(3,a[::-1,::-1]))
    libres=[i for i in range(1,LIM) if not AG<=i<AG+8]; pos=[0]
    def mete(o,i=None):
        if i is None:
            i=libres[pos[0]] if pos[0]<len(libres) else 5000+pos[0]; pos[0]+=1
        J.t[i]=o
        for f,v in var(o): J.b.setdefault(v.tobytes(),(i,f))
        J.L.append((i,o)); return i
    J.L=[]
    def coloca(o,p):
        if not o.any(): return 0
        for v,pp in ((o,p),)+(((SW[o].astype(np.uint8)*(o>0),0),) if p==2 else ()):
            q=J.b.get(v.astype(np.uint8).tobytes())
            if q: return q[0]|q[1]<<10|pp<<12
        m=o>0; X=CC[p][o]; best=None
        if UM>0 and len(J.L):
            if J.__dict__.get('n',0)!=len(J.L): 
                J.A=np.array([v for i,q in J.L for _,v in var(q)]); J.I=[(i,f) for i,q in J.L for f in range(4)]; J.n=len(J.L)
            ok=((J.A>0)==m).all((1,2)); 
            if ok.any():
                c_=CC[p][J.A[ok]]; e=np.sqrt(((c_-X)**2).sum(-1)); e=np.where(m,e,0); me=e.sum((1,2))/m.sum(); e=np.maximum(me,e.max((1,2))/8); j=int(e.argmin())
                if e[j]<UM: i,f=J.I[np.where(ok)[0][j]]; junt.append(e[j]); return i|f<<10|p<<12
        i=mete(o.astype(np.uint8)); return i|p<<12
    def dos(a):
        p,o,er=cod(a)
        if er<4: return (coloca(o,p),0),er
        m=a[...,0]>=0; L=lab(v8(a[m])); Dd={i:np.sqrt(((L[:,None]-l[None])**2).sum(-1)) for i,l in LP.items() if i}
        s,i,j=min((np.minimum(Dd[i].min(1),Dd[j].min(1)).mean(),i,j) for i in Dd for j in Dd if i!=j)
        if s>er*.75: return (coloca(o,p),0),er
        di,dj=Dd[i].min(1),Dd[j].min(1); o1=np.zeros((8,8),np.uint8); o2=o1.copy(); o1[m]=Dd[i].argmin(1)+1; o2[m]=np.where(dj<di,Dd[j].argmin(1)+1,0); return (coloca(o1,i),coloca(o2,j)),float(s)
    # plain water moves: its four tiles stay together
    from collections import Counter
    cw=Counter()
    for c in cel.values():
        if c['at']&255==21 and all(a is not None for a in c['q'][:4]) and c['at']>>12==1 or 0: cw[b''.join(a.astype(np.int16).tobytes() for a in c['q'][:4])]+=1
    lb=cw.most_common(1)[0][0]; liso=np.frombuffer(lb,np.int16).reshape(4,8,8,3); PZ=[cod(a.astype(np.int64))[:2] for a in liso]
    for j,(p,o) in enumerate(PZ): J.t[AG+j]=o; J.b.setdefault(o.tobytes(),(AG+j,0))
    PC=[]; cla=None                                          # the clear water by the beach moves too
    if k=='S':
        x0,y0=12,64; c=cel[x0,y0]; assert c['at']&255==21 and c['at']>>12==1; cla=b''.join(a.astype(np.int16).tobytes() for a in c['q'][:4]); assert cla!=lb and cw[cla]>=10,cw[cla]
        cl=np.frombuffer(cla,np.int16).reshape(4,8,8,3); PC=[cod(a.astype(np.int64))[:2] for a in cl]; J.claro=(PC,cl)
        for j,(p,o) in enumerate(PC): J.t[AG+4+j]=o; J.b.setdefault(o.tobytes(),(AG+4+j,0))
    META={}; MB={}; MA={}; ID={}; n_=[0]; RES=set(RESERVA.get(k,{}))
    def meta(e,at,alta=False):
        q=(tuple(e),at)
        if alta and q in MA: return MA[q]
        if q in MB and not alta: return MB[q]
        i=next(i for i in range(1023 if alta else 0,-1 if alta else 1024,-1 if alta else 1) if i not in META and i not in RES); META[i]=q; (MA if alta else MB).setdefault(q,i); return i
    fre=Counter(a.tobytes() for c in cel.values() for a in c['q'] if a is not None)
    orden=sorted(cel,key=lambda q:(q not in D['PUERTA'],-sum(fre[a.tobytes()] for a in cel[q]['q'] if a is not None)))
    for q in orden:
        c=cel[q]; e=[]
        if c['at']>>12==1 and all(a is not None for a in c['q'][:4]) and b''.join(a.astype(np.int16).tobytes() for a in c['q'][:4])==lb: e=[AG+j|PZ[j][0]<<12 for j in range(4)]
        elif cla and c['at']>>12==1 and all(a is not None for a in c['q'][:4]) and b''.join(a.astype(np.int16).tobytes() for a in c['q'][:4])==cla: e=[AG+4+j|PC[j][0]<<12 for j in range(4)]
        else: e=[0]*4
        e+=[0]*4
        for n,(a,b) in enumerate(zip(c['q'][:4],c['q'][4:])):
            if a is not None and not e[n]:
                if b is None: (e[n],e[n+4]),er=dos(a.astype(np.int64))                   # nothing over it: the second tile may go on top (over whoever walks there only if somebody could)
                else: p,o,er=cod(a.astype(np.int64)); e[n]=coloca(o,p)
                ERR.append((er,q))
                if b is None and e[n+4] and c['at']>>12==0: p,o,er=cod(a.astype(np.int64)); e[n],e[n+4]=coloca(o,p),0
            if b is not None:
                if a is None and c['at']>>12==1: (e[n],e[n+4]),er=dos(b.astype(np.int64)) 
                else: p,o,er=cod(b.astype(np.int64)); e[n+4]=coloca(o,p)
                ERR.append((er,q))
        if q[0]=='id': META[q[1]]=(tuple(e),c['at'])
        else: ID[q]=meta(e,c['at'],k=='S' and q[1]>=80)
    fuera=sum(i>=LIM for i in J.t); E=np.array([e for e,_ in ERR]); print(k,'UM',UM,'tiles',len(J.t),'sobran',fuera,'metatiles',len(META),'juntados',len(junt),'error medio %.2f 99%% %.1f'%(E.mean(),np.percentile(E,99)),[(round(a,1),b) for a,b in sorted(ERR,key=lambda t:-t[0])[:5]])
    J.PAL,J.META,J.ID,J.PZ,J.liso,J.fuera=PAL,META,ID,PZ,liso,fuera; return J
# what Route 105 has in its first rows, with our pictures: the sea is one, and Mr. Briney's boat goes through
SEA=next(q for q,c in CEL.items() if q[1]>60 and c['at']&255==21 and c['at']>>12==1 and all((q[0]+a,q[1]+b) in CEL and not D['OCU']&{(q[0]+a,q[1]+b)} and CEL[q[0]+a,q[1]+b]['at']&255==21 for a in(-1,0,1) for b in(-1,0,1)) and len({v.tobytes() for v in [np.array(D['base'].convert('RGB'))[q[1]*16:q[1]*16+16,q[0]*16:q[0]*16+16]]})==1 and (np.array(D['im'])[q[1]*16:q[1]*16+16,q[0]*16:q[0]*16+16]==np.array(D['im'])[86*16:87*16,4*16+0:5*16]).all()) if 0 else (12,84)
im_=np.array(D['im']); cel_=lambda x,y:im_[y*16:y*16+16,x*16:x*16+16]
from collections import Counter
cu_=Counter(cel_(x,y).tobytes() for x in range(0,30) for y in range(46,88) if CEL[x,y]['at']&255==21); LISA=np.frombuffer(cu_.most_common(1)[0][0],np.uint8).reshape(16,16,3)
print('mar liso',cu_.most_common(3)[0][1],[(x,y) for x in range(0,30) for y in range(46,88) if (cel_(x,y)==LISA).all()][:4])
def roca(n):                                              # a rock of ours, two by two, on the plain sea
    sys.path[:0]=['/tmp/kt/mg']; import estandar as es; g=Image.fromarray(np.tile(LISA,(2,2,1))).convert('RGBA'); g.alpha_composite(es.PIEZAS[n],(0,0)); a=np.array(g.convert('RGB')); return [a[:16,:16],a[:16,16:],a[16:,:16],a[16:,16:]]
from PIL import Image
R1_,R2_=roca('mar1'),roca('mar3'); TR=[cel_(36,84),cel_(37,84),cel_(36,85),cel_(37,85)]
CARA=cel_(16,63) if 0 else cel_(18,63); LADO=cel_(14,56); ESQ=cel_(14,63)
R105={368:LISA,**dict(zip((336,337,344,345),R1_)),**dict(zip((373,374,381,382),R2_)),**dict(zip((370,372,180,380),R1_)),**dict(zip((468,469,476,477),TR)),**dict(zip((484,485),TR[2:])),486:TR[2],487:TR[3],378:LADO,386:ESQ,121:CARA,137:CARA}
RESERVA=dict(S=R105)

if __name__=='__main__':
    O={k:compila(k,0,seeds=24) for k in 'NS'}
    ALTAS=sorted({v for q,v in O['S'].ID.items() if q[1]>=80}); print('de la union',len(ALTAS),min(ALTAS))
    pickle.dump(dict(PAL={k:j.PAL for k,j in O.items()},J={k:(j.t,j.META) for k,j in O.items()},ID={k:j.ID for k,j in O.items()},PZ={k:(j.PZ,j.liso) for k,j in O.items()},CLARO=O['S'].claro,COL=COL,W=W,H=H,AG=AG,ALC=ALC),open('/tmp/rz/comp104.pk','wb'))
    im=np.zeros((H*16,W*16*2,3),np.uint8)
    for n,k in enumerate('NS'):
        T,M=O[k].t,O[k].META; P=O[k].PAL
        def meta(i):
            o=np.zeros((16,16,3),np.uint8)
            for n_,v in enumerate(M[i][0]):
                if not v: continue
                a=T[v&1023]; a=a[:,::-1] if v&1024 else a; a=a[::-1] if v&2048 else a; p=v8(np.array([(0,0,0)]+list(P[v>>12])+[(31,0,31)]*15))[:16]; y,x=n_%4//2*8,n_%2*8; r=o[y:y+8,x:x+8]; r[a>0]=p[a[a>0]]
            return o
        for (x,y),i in O[k].ID.items(): im[y*16:y*16+16,(x+n*W)*16:(x+n*W)*16+16]=meta(i)
        d=abs(im[:,n*W*16:(n+1)*W*16].astype(int)-D['im'].astype(int)).max(-1)[ALC[k][0]*16:ALC[k][1]*16]; print(k,'diferencia media',round(d.mean(),2),'>32',round((d>32).mean(),4))
        if k=='S':
            z=np.concatenate([meta(i) for i in RESERVA['S']],1); Image.fromarray(z).resize((z.shape[1]*3,48),0).save('/tmp/m/res.png')
    Image.fromarray(im).save('/tmp/rz/c_104.png')
