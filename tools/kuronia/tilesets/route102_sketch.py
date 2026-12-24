# ruta102.py : Route 102, "the lily pond": a pond in the middle of the wood with a way on each side of it. Going west one climbs through the
# grass of the north bank; coming back one jumps a ledge to the south bank, which has none. Sketch.
import sys,json,os; sys.path[:0]=['/tmp/kt']
import ruta as Q, villa as V, cesped; from ruta3 import *
from ruta103 import cel,quita,KZ_
M.W=112; M.OR=None
XE,DX=53,64                                                    # the last column; Oldale's x + DX = ours
OLD=[(x+DX,y) for x,y in json.load(open('/tmp/kt/arb_O2.json')) if y>=-8]
VAR=int(os.environ.get('VAR','1'))
# --- plan ------------------------------------------------------------------------------------------------------------------
OPEN=R_({
 1:[(7,10)],2:[(5,12),(21,26)],3:[(4,14),(18,28)],4:[(3,34)],5:[(2,37)],6:[(0,16),(18,39)],7:[(0,16),(18,40)],8:[(0,16),(18,22),(30,46)],
 9:[(3,17),(19,23),(31,48)],10:[(4,22),(33,53)],11:[(6,22),(33,53)],12:[(8,48)],13:[(9,46)],14:[(10,30),(33,45)],15:[(12,28),(35,43)],16:[(14,20),(36,41)]})
OPEN|={(x,y) for x in range(-24,1) for y in (6,7,8)}|{(x,y) for x in range(53,90) for y in (10,11)}
LAKE=R_({6:[(25,29)],7:[(23,30)],8:[(22,31)],9:[(22,32)],10:[(23,32)],11:[(24,31)],12:[(26,30)]})
OPEN|=LAKE
SAND=R_({10:[(43,53)],11:[(40,53)],12:[(38,44)],9:[(36,40)],8:[(34,37)],7:[(33,35)],13:[(37,41)]})                                    # from Oldale to the fork
SAND|=R_({6:[(31,34)],5:[(24,33)],4:[(22,27)],3:[(22,24)]})                                                                            # up to the north bank
SAND|=R_({7:[(0,9)],8:[(3,8)],6:[(7,12)],5:[(10,13)],9:[(6,7)]})|{(x,y) for x in range(-24,1) for y in (7,8)}                              # Petalburg's side
SAND|=R_({13:[(15,24),(31,38)],14:[(13,19),(22,27)],12:[(32,37)]})                                                                     # the south bank
SAND|={(x,y) for x in range(53,95) for y in (10,11)}
LEDGE=[(x,10) for x in range(8,12)]+[(x,11) for x in range(13,17)]
GRASS=R_({4:[(28,33)],5:[(34,36)],6:[(35,38)],7:[(36,39)],8:[(38,41)],9:[(41,42)]})|R_({3:[(18,20)],4:[(16,20)],5:[(15,20)],6:[(18,21)],7:[(19,21)],8:[(19,20)]})
GRASS|=R_({2:[(9,12)],3:[(10,14)],4:[(12,14)]})|R_({3:[(4,6)],4:[(3,5)],5:[(3,4)]})|R_({15:[(36,41)],14:[(38,43)],16:[(37,39)]})|R_({15:[(21,27)],14:[(28,29)]})
GRASS-={(29,4),(36,5),(39,8),(16,4),(20,3),(19,6),(12,2),(41,16),(24,15),(38,14),(40,15),(4,4),(21,7)}
BAYAS=[(24,2),(25,2)]
Q.OPEN=OPEN; Q.sandR=SAND; Q.lakeR=LAKE; Q.LEDGE=LEDGE; Q.GRASS=GRASS-SAND
Q.LILYR={(24,8):39,(26,7):41,(29,10):40,(31,10):39,(25,10):40,(29,11):41,(30,11):39}
def bosque():
    t=[]; par={y:next((x%2 for x,z in OLD if z==y),0) for y in range(-8,44,2)}
    for y in range(-16,42,2):
        x0,x1=-22,94; free=lambda x:(x,y) not in OPEN and (x,y+1) not in OPEN; seg=[]; s0=None
        for x in range(x0,x1+2):
            if x<=x1 and free(x): s0=x if s0 is None else s0
            elif s0 is not None: seg.append((s0,x-1)); s0=None
        for a,b in seg:
            if b==x1: t+=[(x,y) for x in range(a,XE+1) if x%2==par.get(y,0)]          # the lattice of Oldale's wood goes on
            elif a==x0: t+=[(x,y) for x in range(b-1,a,-2)]
            else: t+=[(x,y) for x in range(a,b,2)]
    return t
Q.TR=sorted(bosque()+[t for t in OLD if t[0]>XE],key=lambda t:(t[1],t[0])); Q.TR=sorted(set(Q.TR),key=lambda t:(t[1],t[0]))
Q.tcR={(x+a,y+b) for x,y in Q.TR for a in(0,1) for b in(0,1)}; Q.GOLD=[(16,8),(31,14),(42,16),(2,4)]
Q.SLR=[(12,10),(17,11),(7,10),(17,9),(22,10),(23,12),(33,10),(33,11),(18,9),(43,8),(45,13),(34,14),(16,7),(5,9),(21,2),(26,3),(14,3),(36,4),(30,14),(12,14),(20,16),(29,15),(8,2),(44,8),(23,3) if 0 else (28,3)]
Q.BUR=[(12,11),(18,12),(21,12),(45,8),(3,9),(37,5),(22,9),(34,10),(7,3),(43,15),(15,15)]
Q.ROR=[(7,11),(17,10),(32,14),(13,3),(42,8),(20,9),(19,16),(35,15)]
Q.FLR=dict(o=[(31,7),(42,10),(9,8),(20,13),(30,5),(45,9),(6,6),(25,12),(14,8)],b=[(30,6),(41,10),(10,9),(24,13),(44,8),(13,9),(5,6),(33,12) if 0 else (31,5),(16,14)],w=[(39,11),(14,6),(12,12),(25,13),(23,5),(35,11),(8,5)],r=[])
Q.LOG=[(43,9),(13,7),(17,15)]; Q.STUMP=[(36,11),(15,5) if 0 else (11,8),(6,2)]; Q.SIGNS=[(42,11) if 0 else (44,12) if 0 else (41,10) if 0 else (46,10) if 0 else (39,10),(5,6) if 0 else (2,8) if 0 else (4,6)]
Q.FLR['b'].remove((5,6)); Q.FLR['b'].append((5,8) if 0 else (6,5))
OBJ=[(13,12) if 0 else (9,12)]; HOJAS=[]
SUELO=set(Q.SIGNS)
PLAYER=(45,11)
# people: local boy, Calvin, Rick, Tiana, boy, Allen
PUESTOS=dict(nino=(23,13),calvin=(37,12),rick=(17,6),tiana=(9,5),chico=(41,13),allen=(30,3) if 0 else (27,5))
GENTE=[(who('nate'),*PLAYER),(who('preschooler_m'),*PUESTOS['nino']),(who('youngster'),*PUESTOS['calvin']),(who('school_kid_m'),*PUESTOS['rick']),(who('lass'),*PUESTOS['tiana']),(who('school_kid_f'),*PUESTOS['chico']),(who('youngster'),*PUESTOS['allen'])]
MONS=[('surskit','D',28,9),('lotad','R',24,9),('ralts','D',7,4) if 0 else ('zigzagoon','R',26,14),('taillow','L',44,11),('wurmple','R',38,13),('poochyena','L',12,7),('taillow','R',20,14)]
def solido(): return LAKE|Q.tcR|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(Q.STUMP)|set(Q.SIGNS)|{(x+a,y) for x,y in Q.LOG for a in(0,1)}|set(BAYAS)
def alcance(a,no=()):
    s=solido()|set(no); q=[a]; v={a}
    while q:
        x,y=q.pop()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=(x+dx,y+dy)
            if n in s or n in v or not -1<=n[0]<=XE or not -2<=n[1]<=19: continue
            if n in LEDGE:
                if dy!=1: continue
                n=(n[0],n[1]+1)
                if n in s or n in v: continue
            v.add(n); q.append(n)
    return v
def huerto():
    a=KZ_.crop((256,240,304,288)); t=Image.new('RGBA',(32,16)); 
    for i,sx in ((0,0),(1,32)): t.paste(a.crop((sx,0,sx+16,8)),(i*16,0)); t.paste(a.crop((sx,40,sx+16,48)),(i*16,8))
    q=np.array(t); z=q.astype(int); q[(z[...,1]>z[...,0]+6)]=0; t=Image.fromarray(q); L=[(t.crop((i*16,0,i*16+16,16)),x,y) for i,(x,y) in enumerate(BAYAS)]
    G='/home/claude/pokeemeraldTest/graphics/object_events/'
    def obj(f,w,h,pal=None,k=0):
        b=Image.open(G+'pics/'+f); z=np.array(b)[:h,k*w:k*w+w]; p=np.array([list(map(int,l.split())) for l in open(G+'palettes/'+pal).read().split('\n')[3:19]]) if pal else np.array(b.getpalette()[:48]).reshape(-1,3); o=np.zeros(z.shape+(4,),np.uint8); o[...,:3]=p[z%16]; o[...,3]=(z%16>0)*255; return Image.fromarray(o)
    for n,(x,y),p in zip(('oran','pecha'),BAYAS,('npc_3.pal','npc_2.pal')): f=Image.open(G+f'pics/berry_trees/{n}.png'); L.append((obj(f'berry_trees/{n}.png',16,32,p,f.width//16-1),x,y))
    return L+[(obj('misc/ball_poke.png',16,32),x,y) for x,y in OBJ]
SOLO_TIERRA=False
COST={(x,y) for x in range(45,100) for y in range(-10,40)}      # beside the seam: nothing but wood, path and plain lawn
cesped.QUIETO_X=[(45+17,111)]
def monta(people=()):
    V.TONE['ground']=lambda im:cesped.detail(G0(im),2,avoid=Q.used_()|COST|set(V.SL)|set(V.BUSH)|set(V.ROCK)|set(Q.STUMP)|{(x+a,y) for x,y in Q.LOG for a in (0,1)}|{(x,y) for l in V.BD.values() for x,y in l},gold=[],lean=True,calm=True,stamps=STAMPS['on']); W=setupR(plant(),people); W['tree']={k:g48 for k in [min(Q.TR,key=lambda t:abs(t[0]-g[0])+abs(t[1]-g[1])) for g in Q.GOLD]}
    h=huerto(); W['props']=W['props']+(h[:2] if SOLO_TIERRA else h); return W
if __name__=='__main__':
    monta(); O,P=(XE,11),(0,7); G=Q.GRASS; r=alcance(O); w=alcance(P)
    print('al oeste',P in r,'| sin hierba',P in alcance(O,G),'| vuelve',O in w,'| vuelve sin hierba',O in alcance(P,G)); s=r|w
    print('hierba %.0f%% de %d'%(100*len(G&s)/len(s),len(s)),'perdida',sorted(G-s),'| objetos',[p in s for p in OBJ],'bayas',[any((x+a,y+b) in s for a,b in((0,1),(1,0),(-1,0),(0,-1))) for x,y in BAYAS],'| gente fuera',[p[-2:] for p in GENTE+MONS if tuple(p[-2:]) not in s|LAKE],'| arboles sobre claro',sorted(Q.tcR&OPEN)[:8])
    gente={tuple(g[-2:]) for g in GENTE[1:]}; k=alcance(O,gente); k2=alcance(P,gente); print('con gente: oeste',P in k,'este',O in k2,'objeto',[p in k|k2 for p in OBJ])
    us=SAND|G|gente|set(OBJ)|{tuple(p[-2:]) for p in MONS}|{p for l in V.BD.values() for p in l}; li={p for p in s if p not in us}
    print('claros de 3x3',[(x,y) for x,y in sorted(li) if all((x+i,y+j) in li for i in range(3) for j in range(3))])
    mz=[]
    for p,q,x,y in MONS:
        try: mz.append((mon(p)[q][0],x,y))
        except Exception as z: print('sin sprite',p,repr(z)[:50])
    monta(GENTE+mz); U=M.town('KV','x'); m=shots(*U,-3,-3,58,23); m.save('/tmp/ref/r102.png'); m.resize((m.width*2,m.height*2),0).save('/tmp/ref/z.png')
    P_='/home/claude/pokeemeraldTest/previews/mapa/'; m.resize((m.width*2,m.height*2),0).save(P_+'ruta102_boceto.png')
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); H=Image.open('/tmp/ha/ruta102.png').convert('RGB'); w=1500; a=H.resize((w,H.height*w//H.width),0); b=m.resize((w,m.height*w//m.width),Image.LANCZOS); o=Image.new('RGB',(w+16,a.height+b.height+96),'#14161c'); d=ImageDraw.Draw(o)
    d.text((8,8),'Hoenn Adventures',font=F_(26),fill='#ffd24a'); o.paste(a,(8,44)); d.text((8,52+a.height),'La nuestra',font=F_(26),fill='#7fe3b0'); o.paste(b,(8,90+a.height)); o.save('/tmp/out/ruta102_vs_adventures.png')
