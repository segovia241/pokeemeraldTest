# ruta103.py : Route 103, "the lookout": wood, a rock headland over the sea where the rival waits, a channel through a reef, and the far shore. Sketch.
import sys; sys.path[:0]=['/tmp/kt']
import ruta as Q, villa as V, cesped; from ruta3 import *
M.W=112; M.OR=None
import oldale_rom as OR
OR.W0=112
KZ_=V.KZ
def cel(cx,cy): return KZ_.crop((cx*16,cy*16,cx*16+16,cy*16+16))
def quita(b):                                                  # the lawn painted in a piece goes, ours shows
    a=np.array(b); q=a.astype(int); a[(q[...,1]>q[...,0]+6)&(q[...,1]>q[...,2]+6)]=0; return Image.fromarray(a)
# --- plan ------------------------------------------------------------------------------------------------------------------
SUR,ESTE=26,70
OPEN=R_({4:[(15,24)],5:[(13,24)],6:[(11,24)],7:[(9,23)],8:[(6,23)],9:[(5,22)],10:[(4,22)],11:[(4,21)],12:[(5,21)],13:[(5,22)],14:[(6,22)],15:[(7,22)],16:[(8,19)],17:[(9,16)],18:[(10,14)]})|{(x,y) for x in range(10,14) for y in range(18,42)}
OPEN|=R_({6:[(49,55),(60,61)],7:[(41,45),(49,55),(60,61)],8:[(41,55),(60,61)],9:[(41,63)],10:[(41,63)],11:[(41,63)],12:[(41,62)],13:[(42,60)],14:[(44,57)],15:[(47,54)]})|{(x,y) for x in range(62,100) for y in range(8,12)}
sandR=R_({5:[(17,20)],6:[(16,20)],7:[(16,18)],8:[(13,17)],9:[(10,16)],10:[(9,12)],13:[(9,12)],14:[(9,20)],15:[(11,22)],16:[(11,12)],17:[(11,12)]})|{(x,y) for x in (11,12) for y in range(16,42)}
sandR|=R_({9:[(61,63)],10:[(42,46),(58,63)],11:[(42,50),(56,61)],12:[(45,58)],13:[(49,56)]})|{(x,y) for x in range(61,100) for y in (9,10)}
def orilla(y):
    l=22 if y<=-4 else 23 if y<=0 else 24 if y<=2 else 25 if y<=6 else 24 if y<=8 else 23 if y<=10 else 22 if y<=12 else 23 if y<=15 else 21 if y<=17 else 19 if y<=20 else 20
    r=37 if y<=6 else 40 if y<=12 else 41 if y<=14 else 38 if y<=16 else 37 if y<=19 else 36
    return l,r
MAR={(x,y) for y in range(-20,44) for x in range(orilla(y)[0],orilla(y)[1]+1)}
HONDO=R_({y:[(29,34)] for y in range(-20,3)})|R_({3:[(28,34)],4:[(28,35)],5:[(27,35)],6:[(27,36)],7:[(27,37)],8:[(27,37)],9:[(26,37)],10:[(26,37)],11:[(26,37)],12:[(26,37)],13:[(27,37)],14:[(27,37)],15:[(27,36)]})|R_({y:[(26,33)] for y in range(16,44)})
LEDGE=[(x,11) for x in range(9,22)]
GRASS=R_({8:[(6,8)],9:[(5,8)],10:[(4,8)],11:[(4,8)],12:[(5,8)],13:[(5,7)],14:[(6,7)]})|R_({9:[(18,20)],10:[(17,21)]})|R_({12:[(15,18)],13:[(15,17)],16:[(15,18)]})|R_({14:[(45,48),(56,57)],15:[(47,50)]})-{(5,9),(4,11)}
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
CERROS=[[(38,40,2),(41,46,5),(47,58,2),(59,64,5),(65,68,2)],[(43,51,-1),(52,57,-4)],[(62,68,-2)]]
ROCA={}
for c in CERROS:
    for k,b in meseta(c).items(): ROCA[k]=Image.alpha_composite(ROCA[k],b) if k in ROCA else b
ALTO=set(); ESCALON=set()
PIEDRAS=[(39,0),(44,3),(54,-1),(62,3),(47,-3),(59,-3),(66,-4)]; MATAS=[(49,-4),(57,0),(41,-3)]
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
ARRECIFE=[(24,2),(26,1),(28,0),(30,1),(32,0),(34,1),(36,2),(19,18),(21,19),(23,18),(25,17),(27,16),(29,17),(31,16),(33,17),(35,16),(37,15)]
SUELTAS=[(26,-3),(33,-4),(35,-2),(28,20),(31,21),(34,20),(29,-3),(24,21)]; CHICAS=[(28,4),(35,6),(33,13),(26,7),(38,12),(30,-2),(26,20),(25,14)]
Q.OPEN=OPEN|MAR|set(ROCA)|{(x,y) for x in range(38,69) for y in range(-20,0)}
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
Q.TR=bosque(); Q.tcR={(x+a,y+b) for x,y in Q.TR for a in (0,1) for b in (0,1)}; Q.GOLD=[(48,6),(57,6),(18,2)]
Q.SLR=[(9,8),(10,7),(12,5),(15,4),(23,8),(24,4),(4,10),(3,9),(9,16),(8,15),(14,17),(18,16),(19,16),(13,18),(5,13),(6,15),(48,8),(47,9),(51,9),(54,9),(56,9),(43,13),(43,14),(46,15),(55,14),(58,13),(61,12),(62,12),(59,8),(63,7),(56,8),(47,8),(10,18)]
Q.BUR=[(11,6),(22,8),(14,18),(16,17),(44,7),(49,14),(49,8),(60,13),(57,8),(58,8),(61,8),(62,8),(63,8)]; Q.ROR=[(23,6),(13,17),(41,8),(46,8),(53,13)]
Q.FLR=dict(o=[(15,6),(22,7),(13,12),(10,15),(50,7),(55,8),(59,12),(20,13)],b=[(14,7),(23,4),(21,8),(12,12),(9,14),(56,7),(60,12),(21,14)],w=[(14,10),(16,4),(24,6),(44,9),(53,14)],r=[])
Q.LOG=[(13,16),(13,6)]; Q.STUMP=[(51,14),(22,5)]; Q.SIGNS=[(10,16),(43,9)]
BANCO=[]; BAYAS=[(52,7),(53,7),(54,7)]; TIERRA=R_({7:[(52,54)]}); CORTA=[(60,8)]; OBJ=[(42,7),(61,7)]
ball=None
def solido(): return (Q.tcR|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(Q.STUMP)|set(Q.SIGNS)|{(x+a,y) for x,y in Q.LOG+BANCO for a in (0,1)}|(set(ROCA)-ALTO-ESCALON)|set(BAYAS)|MAR|set(PIEDRAS)|set(MATAS))
def alcance(a,no=(),surf=False,corte=False):
    s=solido()|set(no)|(set() if corte else set(CORTA)); arr={(x+k,y) for x,y in ARRECIFE+SUELTAS for k in (0,1)}|set(CHICAS)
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
    L+=[(obj('misc/ball_poke.png',16,32),x,y) for x,y in OBJ]+[(obj('misc/cuttable_tree.png',16,16),x,y) for x,y in CORTA]+[(obj('people/swimmer_f_water.png',16,32),31,7),(obj('people/swimmer_m_water.png',16,32),31,13)]
    return L
def monta(people=()):
    V.TONE['ground']=groundC; W=setupR(plant(),people); W['tree']={k:g48 for k in [min(Q.TR,key=lambda t:abs(t[0]-g[0])+abs(t[1]-g[1])) for g in Q.GOLD]}
    P=[(mar(39,x,y,MAR),x,y) for x,y in sorted(MAR,key=lambda p:(p[1],p[0]))]+[(mar(42,x,y,HONDO),x,y) for x,y in sorted(HONDO)]
    P=[(b,x,y) for b,x,y in P]; R=[(b,x,y) for (x,y),b in ROCA.items()]
    W['props']=P+R+W['props']+[(PENAS[(x*3+y)%2],x,y) for x,y in ARRECIFE+SUELTAS]+[(PENITA,x,y) for x,y in CHICAS]+[(V.tn_bench,x,y) for x,y in BANCO]+[(V.boulder,x,y) for x,y in PIEDRAS]+[(MATA,x,y) for x,y in MATAS]+huerto(); return W
GENTE=[(who('lass'),19,5),(who('nate'),11,19),(who('school_kid_m'),15,16),(who('veteran_m'),44,10),(who('fisherman'),41,11),(who('pokefan_m'),48,13),(who('preschooler_f'),53,11),(who('preschooler_f'),54,11),(who('waitress'),60,11),(who('worker_26'),60,7),(who('gentleman'),57,9)]
MONS=[('wingull','L',23,5),('taillow','R',12,10),('zigzagoon','R',17,13),('wingull','R',30,9),('tentacool','D',33,11),('poochyena','L',7,12),('taillow','L',52,13)]
if __name__=='__main__':
    monta(); r=alcance((11,22)); t=alcance((11,22),surf=True); G=Q.GRASS; alto=(19,5)
    print('llega al mirador',alto in r,'| sin hierba',alto in alcance((11,22),G),'| vuelve sin hierba',(11,22) in alcance(alto,G),'| este a pie',(70,10) in r,'| este surfeando',(70,10) in t,'| fuera por mar',[p for p in t if p in MAR and (p[1]<=-5 or p[1]>=SUR)][:3])
    e=alcance((70,10)); print('hierba oeste',len(G&r),'de',len([p for p in r if p not in ALTO]),'| este',len(e),'| bayas',[(x,y+1) in e for x,y in BAYAS],'objetos',[p in e for p in OBJ],[p in alcance((70,10),corte=True) for p in OBJ],'| hierba perdida',sorted(G-r-e),'| gente',[p[-2:] for p in GENTE+MONS if tuple(p[-2:]) not in r|e|t])
    mz=[]
    for p,q,x,y in MONS:
        try: mz.append((mon(p)[q][0],x,y))
        except Exception as z: print('sin sprite',p,repr(z)[:50])
    monta(GENTE+mz); U=M.town('KV','x'); m=shots(*U,-3,-6,73,29); m.save('/tmp/ref/r103.png'); w=37*16; o=Image.new('RGB',(w,m.height*2+8),'#14161c'); o.paste(m.crop((0,0,w,m.height)),(0,0)); o.paste(m.crop((m.width-w,0,m.width,m.height)),(0,m.height+8)); o.resize((o.width*5//2,o.height*5//2),Image.LANCZOS).save('/tmp/ref/z.png')
    P='/home/claude/pokeemeraldTest/previews/mapa/'; m.resize((m.width*2,m.height*2),0).save(P+'ruta103_boceto.png')
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    V_=[('Al llegar de Pueblo Escaso',11,17),('Tu rival, junto al mar',19,6),('El canal entre los arrecifes',29,5),('La otra orilla y las bayas',52,9)]; o=Image.new('RGB',(2*728-8,2*528-8),'#14161c'); d=ImageDraw.Draw(o)
    for k,(t,x,y) in enumerate(V_): c=shots(*U,x-7,y-5,16,11).crop((0,8,240,168)); X,Y=k%2*728,k//2*528; o.paste(c.resize((720,480),0),(X,Y+40)); d.text((X+6,Y+6),t,font=F_(24),fill='#7fe3b0')
    o.save(P+'ruta103_vistas_boceto.png')
    o=Image.new('RGB',(3*484-4,520),'#14161c'); d=ImageDraw.Draw(o)
    for k,t in ((1,'1  Gris azulada (la del mapa)'),(2,'2  Oscura con espuma'),(3,'3  Marrón, como la orilla')): rocas(k); monta(GENTE+mz); c=shots(*M.town('KV','x'),23,-1,15,15); o.paste(c.resize((480,480),0),((k-1)*484,40)); d.text(((k-1)*484+6,8),t,font=F_(20),fill='#ffd24a')
    o.save(P+'ruta103_rocas_boceto.png')
