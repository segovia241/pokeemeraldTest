import os; REP=int(os.environ.get('REP','2'))                   # how the upper clearing is parted from the lower path
EV=os.environ.get('EV','A')                        # where the rival waits: A the seaside clearing, B a small rock platform
# ruta103.py : Route 103, "the lookout": wood, a rock headland over the sea where the rival waits, a channel through a reef, and the far shore. Sketch.
import sys; sys.path[:0]=['/tmp/kt']
import ruta as Q, villa as V, cesped; from ruta3 import *
M.W=112; M.OR=None
import oldale_rom as OR
OR.W0=112
KZ_=V.KZ
_caja=R_
def cel(cx,cy): return KZ_.crop((cx*16,cy*16,cx*16+16,cy*16+16))
def quita(b):                                                  # the lawn painted in a piece goes, ours shows
    a=np.array(b); q=a.astype(int); a[(q[...,1]>q[...,0]+6)&(q[...,1]>q[...,2]+6)]=0; return Image.fromarray(a)
# --- plan ------------------------------------------------------------------------------------------------------------------
SUR,ESTE=26,70
OPEN=R_({6:[(11,24)],7:[(10,23)],8:[(6,23)],9:[(5,22)],10:[(4,22)],11:[(4,21)],12:[(5,21)],13:[(5,22)],14:[(6,22)],15:[(7,24)],16:[(8,21)],17:[(9,16)],18:[(10,14)]})|{(x,y) for x in range(10,14) for y in range(18,42)}
OPEN|=R_({4:[(61,62)],5:[(61,62)],6:[(48,52),(60,63)],7:[(47,54),(60,63)],8:[(41,56),(60,60)],9:[(41,63)],10:[(41,63)],11:[(41,63)],12:[(41,60)],13:[(42,55)],14:[(43,53)],15:[(44,51)],16:[(46,50)]})|{(x,y) for x in range(62,100) for y in range(8,12)}
sandR=R_({**({7:[(16,20)],8:[(13,20)]} if EV=='A' else {8:[(13,18)]}),9:[(10,16)],10:[(9,12)],13:[(9,12)],14:[(9,20)],15:[(11,22)],16:[(11,12)],17:[(11,12)]})|{(x,y) for x in (11,12) for y in range(16,42)}
sandR|=R_({9:[(57,63)],10:[(47,63)],11:[(42,58)],12:[(42,50)]})|{(x,y) for x in range(61,100) for y in (9,10)}
PERFIL=[(-4,20,32),(-1,21,33),(2,22,35),(3,24,36),(6,25,36),(8,24,38),(10,23,40),(12,22,40),(14,23,41),(16,25,40),(18,27,40),(20,28,41),(99,28,40)]   # the strait runs aslant: up to the row, first and last cell of water
def orilla(y): return next((l,r) for t,l,r in PERFIL if y<=t)
ISLA=R_({-1:[(27,29)],0:[(26,30)],1:[(26,31)],2:[(28,31)]})
MAR={(x,y) for y in range(-20,44) for x in range(orilla(y)[0],orilla(y)[1]+1)}-ISLA
HONDO=R_({4:[(28,34)],5:[(28,34)],6:[(27,34)],7:[(27,36)],8:[(27,36)],9:[(26,37)],10:[(26,38)],11:[(26,38)],12:[(25,38)],13:[(26,37)],14:[(28,37)],15:[(29,37)],16:[(31,38)],17:[(31,38)]})|R_({y:[(33,38)] for y in range(18,44)})
HONDO={p for p in HONDO if all((p[0]+a,p[1]+b) in MAR for a in (-1,0,1) for b in (-1,0,1))}
for _ in range(4): HONDO={(x,y) for x,y in HONDO if any(all(q in HONDO for q in ((x+a,y),(x,y+b),(x+a,y+b))) for a in (-1,1) for b in (-1,1))}
LEDGE=[(x,11) for x in range(9,22)]
GRASS=R_({8:[(6,8)],9:[(5,8)],10:[(4,8)],11:[(4,8)],12:[(5,8)],13:[(5,7)],14:[(6,7)]})|R_({9:[(16,17)],10:[(14,17)]})|R_({12:[(15,18)],13:[(16,17)],16:[(15,20)],15:[(17,19)]})|R_({13:[(44,48)],14:[(43,50)],15:[(44,51)],16:[(46,49)]})|R_({12:[(56,59)],13:[(54,55)]})-{(5,9),(4,11),(47,13),(44,15)}
FR=lambda q:{p for p in q if not(p[0]<=24 and 7<=p[1]<=13)}
sandR=FR(sandR)|R_({13:[(9,12)]}); GRASS=FR(GRASS)|(R_({8:[(6,8)],9:[(5,8)],10:[(4,8)],11:[(4,8)],12:[(5,8)],13:[(5,7)]})-{(5,9),(4,11)})
if REP==1:                                                      # three short ledges, each higher than the last, going up towards the sea
    LEDGE=[(x,12) for x in range(9,13)]+[(x,11) for x in range(14,18)]+[(x,10) for x in range(19,23)]
    sandR|=R_({7:[(15,20)],8:[(11,20)],9:[(9,16)],10:[(9,12)]}); GRASS|=R_({9:[(17,18)],10:[(15,17)],12:[(15,18)],13:[(16,18)]}); NUDO=dict(S=[(13,11),(18,11)],B=[(13,12)],R=[(18,10)])
elif REP==2:                                                    # a tongue of the wood comes in; one short ledge is left by the sea
    LEDGE=[(x,11) for x in range(17,22)]; OPEN-={(x,y) for x in range(9,15) for y in (10,11)}
    sandR|=R_({7:[(11,20)],8:[(9,20)],9:[(15,18)]}); GRASS|=R_({10:[(17,18)]})|R_({12:[(15,18)],13:[(14,17)]}); NUDO=dict(S=[(15,11),(9,12)],B=[(16,11),(15,10)],R=[(16,10)])
else:                                                           # a wild hedge of bushes, rocks and saplings, with the way down at its end
    LEDGE=[(x,11) for x in range(18,22)]
    sandR|=R_({7:[(15,20)],8:[(11,20)],9:[(9,16)]}); GRASS|=R_({9:[(17,18)],10:[(16,17)]})|R_({12:[(11,13)],13:[(14,17)]}); NUDO=dict(S=[(10,11),(13,11),(16,11)],B=[(11,11),(12,10),(14,11),(17,11)],R=[(9,11),(12,11),(15,11)])
# --- the trodden ground: it goes where feet go (the way in, the wood's grass, the foot of the ledge, the landing, the berries), wide where people stop
CAM=int(os.environ.get('CAM','2'))                              # 0 the first ribbon, 1 one worn way, 2 the same way with the lawn growing back over it in places
if CAM:
    sandR=R_({7:[(13,19)],8:[(9,20)],9:[(9,12),(17,21)],10:[(19,21)],12:[(8,10),(19,21)],13:[(8,11),(17,21)],14:[(9,20)],15:[(10,17)],16:[(11,14)],17:[(11,13)],18:[(12,13)],19:[(12,13)],20:[(11,13)],21:[(11,12)]})|{(x,y) for x in (11,12) for y in range(22,42)}
    sandR|=R_({8:[(49,52),(66,71)],9:[(48,54),(62,100)],10:[(46,57),(60,68),(72,100)],11:[(41,49),(55,62)],12:[(41,47),(57,60)]})
    if CAM==2: sandR-=R_({7:[(13,14)],8:[(13,14)],14:[(15,16)],15:[(15,17)],18:[(11,13)],19:[(11,13)],10:[(53,54)],9:[(53,54)],11:[(61,62)]})|{(x,y) for x in range(61,65) for y in (8,9,10)}|{(60,10),(13,20)}
    GRASS=(GRASS-R_({y:[(9,24)] for y in (12,13,16)})-R_({12:[(52,60)],13:[(52,56)]}))|R_({12:[(13,16)],13:[(13,15)],15:[(19,21)],16:[(16,20)]})|R_({12:[(50,54)],13:[(52,55)]})
    NUDO=dict(S=[(15,11),(12,12)],B=[(16,11),(15,10)],R=[(16,10)])
# --- rock: rectangles, one over another -----------------------------------------------------------------------------------------
def meseta(filas):
    """a brown plateau of any outline, given by the last row of every column; its face takes the last two. Where two columns end at
    different rows (two or more apart) the corner is the sheet's own inner one"""
    B={x:y1 for a,b,y1 in filas for x in range(a,b+1)}; o={}; assert all(abs(B[x]-B[x+1]) in (0,*range(2,30)) for x in B if x+1 in B)
    for x,y1 in B.items():
        l,r_=B.get(x-1,-99),B.get(x+1,-99)
        for y in range(-14,y1+1):
            if y1>l>-99 and y in (l-1,l): c=(35,36+y-l+1)
            elif y1>r_>-99 and y in (r_-1,r_): c=(34,36+y-r_+1)
            else: c=(34+(0 if y>l else 2 if y>r_ else 1),32+(3 if y==y1 else 2 if y==y1-1 else 1))
            o[x,y]=quita(cel(*c))
    return o
CERROS=[[(33,34,-2),(35,36,0),(37,43,5),(44,46,2),(47,51,-1),(52,57,1),(58,62,-2),(63,68,-5)],[(39,46,-2),(47,49,-5)]]
ROCA={}
for c in CERROS:
    for k,b in meseta(c).items(): ROCA[k]=Image.alpha_composite(ROCA[k],b) if k in ROCA else b
ALTO=set(); ESCALON=set()
if EV=='B':
    PL={(x,y) for x in range(14,22) for y in range(2,8 if x>15 else 6)}; FO=lambda x:7 if x>15 else 5
    for x,y in PL:
        b=FO(x); c=[34+(0 if (x-1,y) not in PL else 2 if (x+1,y) not in PL else 1),32+(0 if (x,y-1) not in PL else 3 if y==b else 2 if y==b-1 else 1)]
        if x==16 and y in (4,5): c=[35,36+y-4]
        ROCA[x,y]=quita(cel(*c))
    for j in (0,1):
        for x,n in ((16,208),(19,216)): ROCA[x,6+j]=OR.on_(ROCA[x,6+j],OR.steps(n))
        for x in (17,18): ROCA[x,6+j]=OR.rgba(OR.G(209))
    ALTO={(x,y) for x in range(17,21) for y in range(3,6)}|{(x,y) for x in (15,16) for y in (3,)}; ESCALON={(x,y) for x in (17,18) for y in (6,7)}
PIEDRAS=([(15,3),(20,3)] if EV=='B' else [])+[(38,2),(42,3),(36,-3),(45,0),(54,-1),(60,-5),(44,-4),(26,1),(30,0)]; MATAS=[]
def mar(cx,x,y,S):
    i=lambda a,b:(x+a,y+b) in S
    if not all((i(-1,0),i(1,0),i(0,-1),i(0,1))): c=(cx+(0 if not i(-1,0) else 2 if not i(1,0) else 1),25+(0 if not i(0,-1) else 2 if not i(0,1) else 1))
    else:
        c=(cx+1,26)
        for a,b in ((-1,-1),(1,-1),(-1,1),(1,1)):
            if not i(a,b): c=(cx+(0 if a>0 else 1),28+(0 if b>0 else 1))
    return cel(*c)
def espuma(b):
    o=Image.new('RGBA',(16,16)); o.paste(b,(0,1)); a=np.array(o); k=a[...,3]>128; g=np.pad(k,1); n=(g[:-2,1:-1]|g[2:,1:-1]|g[1:-1,:-2]|g[1:-1,2:])&~k; n[:7]=0; a[~k]=0; a[n]=(214,236,250,255); return Image.fromarray(a)
def frio(b,k,luz=1.):
    a=np.array(b.convert('RGBA')).astype(float); l=a[...,:3].mean(-1,keepdims=True); az=(a[...,2:3]>a[...,0:1]+40); t=np.clip(l/255*luz,0,1); ramp=np.array([[30,44,78],[66,84,122],[112,132,166],[168,186,208],[226,236,246]],float); f=t*4; i=np.clip(f.astype(int),0,3)[...,0]; f=f-i[...,None]; c=ramp[i]*(1-f)+ramp[i+1]*f
    a[...,:3]=np.where(az,a[...,:3],a[...,:3]*(1-k)+c*k); return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def mar_al_pie(b):                                             # its foot and foam in this sea's blue
    a=np.array(b); q=a.astype(int); m=(a[...,3]>128)&(q[...,2]>q[...,0]+60); a[m,:3]=(120,196,250); return Image.fromarray(a)
PENA_=kz(864,596,30,28); PENITA_=kz(865,660,15,14)
def oscuro(b): a=np.array(b).astype(float); a[...,:3]*=(.80,.72,.66); return Image.fromarray(a.astype(np.uint8))
KG=kz(896,596,30,28); KM=kz(352,626,32,29)
ROCAS={1:(mar_al_pie(frio(PENA_,.85,.86)),espuma(frio(PENITA_,.85,.86))),2:(frio(KM,.55,1.25),espuma(frio(PENITA_,.95,.62))),3:(mar_al_pie(oscuro(warm(PENA_))),espuma(oscuro(warm(PENITA_))))}
PENAS,PENITA=[],None
def rocas(k):
    global PENITA; PENAS[:]=[ROCAS[k][0],ROCAS[k][0].transpose(0)]; PENITA=ROCAS[k][1]
rocas(1)
ARRECIFE=[(23,1),(33,1),(28,17),(32,17),(34,18),(38,17)]
SUELTAS=[(22,-5),(30,6),(28,-4),(32,21),(36,20)]; CHICAS=[(30,18),(31,17),(36,18),(37,17),(33,13),(26,8),(28,12),(35,8),(25,-2),(34,14),(30,20)]
TOPE={(x,y) for x,y in MAR if y in (1,17,18) and not all((x+a,y+b) in MAR for a in (-1,0,1) for b in (-1,0,1))}   # the bank beside a rock: no way round it
AURA=(20,7) if EV=='A' else (19,4)
NADAN=[(30,9),(36,14)]
Q.OPEN=OPEN|MAR|set(ROCA)|ISLA|set(ROCA)
Q.sandR=sandR; Q.lakeR=set(); Q.LEDGE=LEDGE; Q.GRASS=set(GRASS)-sandR; Q.LILYR={}
def bosque():
    t=[]
    for y in range(-16,42,2):
        x0,x1=-22,94; free=lambda x:(x,y) not in Q.OPEN and (x,y+1) not in Q.OPEN; seg=[]; s0=None
        for x in range(x0,x1+2):
            if x<=x1 and free(x): s0=x if s0 is None else s0
            elif s0 is not None: seg.append((s0,x-1)); s0=None
        for a,b in seg:
            if a==x0 and b!=x1: t+=[(x,y) for x in range(b-1,a,-2)]
            else: t+=[(x,y) for x in range(a+(0 if a!=x0 else (y//2)%2),b,2)]
    return sorted(t,key=lambda t:(t[1],t[0]))
Q.TR=sorted(bosque()+[(27,-1)],key=lambda t:(t[1],t[0])); Q.tcR={(x+a,y+b) for x,y in Q.TR for a in (0,1) for b in (0,1)}; Q.GOLD=[(46,6),(19,4) if EV=='A' else (12,2),(56,14),(46,6)]
Q.SLR=[(9,8),(9,7),(12,6),(23,8),(4,10),(3,9),(9,16),(8,15),(14,17),(20,17),(19,16),(13,18),(5,13),(6,15),(29,0),(31,1),(48,6),(47,7),(54,7),(41,8),(57,8),(59,8),(61,8),(43,13),(52,14),(55,14),(61,13),(10,18),(22,16),(23,15),(45,8)]
Q.BUR=([(20,6)] if EV=='A' else [])+[(10,7),(22,8),(14,18),(16,17),(44,8),(52,6),(56,8),(58,8),(62,8),(63,8),(26,0),(53,14),(42,13)]; Q.ROR=[(23,6),(13,17),(42,8),(53,9),(41,12),(62,7)]
Q.FLR=dict(o=[(15,6),(22,7),(13,12),(10,15),(48,7),(54,11),(20,13),(43,9),(61,5)],b=[(14,7),(17,6),(21,9),(12,12),(9,14),(52,7),(21,14),(28,1),(60,6)],w=[(14,10),(24,6),(50,8),(51,12),(46,9),(21,11)],r=[])
Q.SLR=NUDO['S']+[p for p in Q.SLR if not(9<=p[0]<=24 and 9<=p[1]<=13)]; Q.BUR=NUDO['B']+Q.BUR; Q.ROR=NUDO['R']+Q.ROR; _b=set(LEDGE)|{p for l in NUDO.values() for p in l}|GRASS|sandR
Q.FLR={k:[p for p in l if not(9<=p[0]<=24 and 9<=p[1]<=13)]+[p for p in v if p not in _b and p in OPEN] for (k,l),v in zip(Q.FLR.items(),([(20,13),(19,9)],[(21,9),(12,12)],[(14,9) if REP!=2 else (19,10),(22,13)],[]))}
if CAM==2: Q.FLR['w'].append((62,9)); Q.FLR['b'].append((14,18))
Q.LOG=([] if CAM else [(13,17)])+[(13,6),(54,9) if not CAM else (55,8)]; Q.STUMP=[(22,6),(42,14),(63,7)]; Q.SIGNS=[(10,16),(43,10)]
if CAM: Q.SLR=[p for p in Q.SLR if p not in ((14,17),(13,18),(13,17),(57,8))]; Q.ROR=[p for p in Q.ROR if p not in ((13,17),(53,9))]+[(54,8)]; Q.BUR=[p for p in Q.BUR if p not in ((16,17),(14,18),(56,8))]
BANCO=[]; BAYAS=[(49,6),(50,6),(51,6)]; CORTA=[(60,8)]; OBJ=[(29,2),(62,4)]
ball=None
def solido(): return (Q.tcR|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(Q.STUMP)|set(Q.SIGNS)|{(x+a,y) for x,y in Q.LOG+BANCO for a in (0,1)}|(set(ROCA)-ALTO-ESCALON)|set(BAYAS)|MAR|set(PIEDRAS)|set(MATAS))
def alcance(a,no=(),surf=False,corte=False):
    s=solido()|set(no)|(set() if corte else set(CORTA)); arr={(x+k,y) for x,y in ARRECIFE+SUELTAS for k in (0,1)}|set(CHICAS)|TOPE
    if surf: s=(s-MAR)|arr
    q=[a]; v={a}
    while q:
        x,y=q.pop()
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+dx,y+dy)
            if n in s or n in v or not -6<=n[1]<=SUR or not -2<=n[0]<=ESTE: continue
            if n in LEDGE:
                if dy!=1: continue
                n=(n[0],n[1]+1)
                if n in s or n in v: continue
            v.add(n); q.append(n)
    return v
MATA=kz(225,208,14,16) if 0 else quita(kz(208,204,16,20))
def huerto():
    a=KZ_.crop((256,240,304,288)); t=Image.new('RGBA',(48,16)); t.paste(a.crop((0,0,48,8)),(0,0)); t.paste(a.crop((0,40,48,48)),(0,8)); q=np.array(t); z=q.astype(int); q[(z[...,1]>z[...,0]+6)]=0; t=Image.fromarray(q); L=[(t.crop((i*16,0,i*16+16,16)),x,y) for i,(x,y) in enumerate(BAYAS)]
    G='/home/claude/pokeemeraldTest/graphics/object_events/'
    def obj(f,w,h,pal=None,k=0):
        b=Image.open(G+'pics/'+f); z=np.array(b)[:h,k*w:k*w+w]; p=np.array([list(map(int,l.split())) for l in open(G+'palettes/'+pal).read().split('\n')[3:19]]) if pal else np.array(b.getpalette()[:48]).reshape(-1,3); o=np.zeros(z.shape+(4,),np.uint8); o[...,:3]=p[z%16]; o[...,3]=(z%16>0)*255; return Image.fromarray(o)
    for n,(x,y),p in zip(('cheri','leppa','cheri'),BAYAS,('npc_3.pal','npc_2.pal','npc_3.pal')): f=Image.open(G+f'pics/berry_trees/{n}.png'); L.append((obj(f'berry_trees/{n}.png',16,32,p,f.width//16-1),x,y))
    L+=[(obj('misc/ball_poke.png',16,32),x,y) for x,y in OBJ]+[(obj('misc/cuttable_tree.png',16,16),x,y) for x,y in CORTA]+[(obj('people/swimmer_f_water.png',16,32),30,9),(obj('people/swimmer_m_water.png',16,32),36,14)]
    return L
def monta(people=()):
    V.TONE['ground']=groundC; W=setupR(plant(),people); W['tree']={k:g48 for k in [min(Q.TR,key=lambda t:abs(t[0]-g[0])+abs(t[1]-g[1])) for g in Q.GOLD]}
    P=[(mar(39,x,y,MAR),x,y) for x,y in sorted(MAR,key=lambda p:(p[1],p[0]))]+[(mar(42,x,y,HONDO),x,y) for x,y in sorted(HONDO)]
    P=[(b,x,y) for b,x,y in P]; R=[(b,x,y) for (x,y),b in ROCA.items()]
    W['props']=P+R+W['props']+[(PENAS[(x*3+y)%2],x,y) for x,y in ARRECIFE+SUELTAS]+[(PENITA,x,y) for x,y in CHICAS]+[(V.tn_bench,x,y) for x,y in BANCO]+[(V.boulder,x,y) for x,y in PIEDRAS]+[(MATA,x,y) for x,y in MATAS]+huerto(); return W
GENTE=[(who('lass'),*AURA),(who('nate'),11,19),(who('school_kid_m'),15,16),(who('veteran_m'),44,10),(who('fisherman'),41,10),(who('pokefan_m'),48,13),(who('preschooler_f'),56,12),(who('preschooler_f'),57,12),(who('waitress'),60,11),(who('worker_26'),63,6),(who('gentleman'),58,9)]
MONS=[('wingull','L',22,12) if REP==1 else ('wingull','L',22,10),('taillow','R',12,13) if REP!=2 else ('taillow','R',13,12),('zigzagoon','R',17,13),('wingull','R',32,8),('tentacool','D',34,11),('poochyena','L',7,12),('taillow','L',49,9)]
if __name__=='__main__':
    monta(); r=alcance((11,22)); t=alcance((11,22),surf=True); G=Q.GRASS; alto=(AURA[0]-1,AURA[1])
    print('llega al mirador',alto in r,'| sin hierba',alto in alcance((11,22),G),'| vuelve sin hierba',(11,22) in alcance(alto,G),'| este a pie',(70,10) in r,'| este surfeando',(70,10) in t,'| fuera por mar',[p for p in t if p in MAR and (p[1]<=-5 or p[1]>=SUR)][:3])
    e=alcance((70,10)); print('hierba oeste',len(G&r),'de',len([p for p in r if p not in ALTO]),'| este',len(e),'| bayas',[(x,y+1) in e for x,y in BAYAS],'objetos',[p in e for p in OBJ],[p in alcance((70,10),corte=True) for p in OBJ],'| hierba perdida',sorted(G-r-e),'| gente',[p[-2:] for p in GENTE+MONS if tuple(p[-2:]) not in r|e|t])
    mz=[]
    for p,q,x,y in MONS:
        try: mz.append((mon(p)[q][0],x,y))
        except Exception as z: print('sin sprite',p,repr(z)[:50])
    monta(GENTE+mz); U=M.town('KV','x'); m=shots(*U,-3,-6,73,29); m.save('/tmp/ref/r103.png'); w=37*16; m.save(f'/tmp/ref/cam{CAM}.png'); o=Image.new('RGB',(w,m.height*2+8),'#14161c'); o.paste(m.crop((0,0,w,m.height)),(0,0)); o.paste(m.crop((m.width-w,0,m.width,m.height)),(0,m.height+8)); o.resize((o.width*5//2,o.height*5//2),Image.LANCZOS).save('/tmp/ref/z.png')
    P='/home/claude/pokeemeraldTest/previews/mapa/'; m.resize((m.width*2,m.height*2),0).save(P+'ruta103_boceto.png')
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    V_=[('Al llegar de Pueblo Escaso',11,17),('Tu rival, junto al mar',19,7),('El islote del canal',29,3),('La otra orilla y las bayas',49,8)]; o=Image.new('RGB',(2*728-8,2*528-8),'#14161c'); d=ImageDraw.Draw(o)
    for k,(t,x,y) in enumerate(V_): c=shots(*U,x-7,y-5,16,11).crop((0,8,240,168)); X,Y=k%2*728,k//2*528; o.paste(c.resize((720,480),0),(X,Y+40)); d.text((X+6,Y+6),t,font=F_(24),fill='#7fe3b0')
    o.save(P+'ruta103_vistas_boceto.png')
    o=Image.new('RGB',(3*484-4,520),'#14161c'); d=ImageDraw.Draw(o)
    for k,t in ((1,'1  Gris azulada (la del mapa)'),(2,'2  Oscura con espuma'),(3,'3  Marrón, como la orilla')): rocas(k); monta(GENTE+mz); c=shots(*M.town('KV','x'),23,-1,15,15); o.paste(c.resize((480,480),0),((k-1)*484,40)); d.text(((k-1)*484+6,8),t,font=F_(20),fill='#ffd24a')
    o.save(P+'ruta103_rocas_boceto.png')
