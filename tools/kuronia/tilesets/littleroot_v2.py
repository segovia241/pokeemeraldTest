# villa.py : Littleroot Town, same plan, with Oldale's pieces. Sketch, and the layers the ROM writer needs.
import sys; sys.path[:0]=['/tmp/kt']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from oldale_rom import *
import oldale_rom as OR
M=sys.modules['skins']; OX,OY,W0,H0=8,5,44,39
M.H=OR.H=50; M.W=58
EMPTY=Image.new('RGBA',(16,16))
rows=lambda r:{(x,y) for y,a,b in r for x in range(a,b+1)}
SANDV=rows([(y,10,11) for y in range(-14,5)]+[(5,10,12),(6,10,12),(7,11,12),(8,11,12),(9,9,12),(10,5,14),(11,5,16),(12,12,23),(13,15,23),(14,15,18),(15,15,18),(16,17,20),(17,17,20),(18,19,21),(19,19,22),(20,19,22),(21,19,21),(22,18,21),(23,6,20),(24,9,19),(19,5,7),(20,5,7),(21,5,7),(22,5,10)])
LAKE=rows([(13,11,12),(14,10,12),(15,10,14),(16,10,16),(17,10,16),(18,10,18),(19,8,18),(20,8,18),(21,11,15)])
ROWS={1:[[0,2,4,6],[13]],3:[[0,2],[14,16,18,20,22,24,26]],5:[[0,2],[15,17,19],[27]],7:[[-1],[16,18],[28]],9:[[-2],[27]],11:[[0],[25]],13:[[-1],[22]],15:[[0],[23]],17:[[0],[23]],19:[[1],[24]],21:[[0,2],[23]],23:[[1,3],[7],[21]],25:[[0,2,4],[8],[21]]}
wd=set()
for y in range(-15,40,2):
    g=ROWS.get(y,[[8],[12]] if y<1 else [[0]]); wd|={(x,y) for q in g for x in q}|{(x,y) for x in range(min(g[0])-2,-20,-2)}|{(x,y) for x in range(max(g[-1])+2,46,2)}
TV=sorted({(x,y+1) for x,y in wd},key=lambda t:(t[1],t[0]))
SL=[(3,8),(9,8),(13,5),(13,8),(15,9),(20,9),(18,10),(4,12),(8,12),(3,13),(4,13),(5,13),(7,13),(8,13),(9,13),(22,17),(23,20),(17,25),(14,13),(9,12),(11,26),(12,26),(14,26),(15,26),(16,26),(19,26),(20,25),(3,20),(6,26)]
BD=dict(o=[(6,9),(13,14),(11,12),(20,14),(13,25),(2,16),(24,12),(3,23),(13,4),(4,22),(16,22)],b=[(7,9),(1,10),(15,15),(3,21),(22,18),(23,11),(14,14),(10,25),(19,11)],r=[(8,9),(2,10),(12,3),(13,13),(3,22),(9,4),(21,16),(20,11),(17,22),(24,19)],w=[(12,4),(14,15),(2,17),(9,14),(8,3),(16,14),(10,21),(19,14)])
ROCK=[(14,6),(2,13),(13,9),(24,14),(9,25),(22,23)]; BUSH=[(12,2),(2,12),(17,21),(10,12),(17,10),(21,17)]
DV=[(5,8),(22,10),(6,18)]
# --- the lake: the sheet's own ring, with the same rock as Oldale's wall
def lakecell(x,y):
    i=lambda a,b:(x+a,y+b) in LAKE
    if not all((i(-1,0),i(1,0),i(0,-1),i(0,1))): c=(45+(0 if not i(-1,0) else 2 if not i(1,0) else 1),25+(0 if not i(0,-1) else 2 if not i(0,1) else 1))
    else:
        c=(46,26)
        for a,b in ((-1,-1),(1,-1),(-1,1),(1,1)):
            if not i(a,b): c=(45+(0 if a>0 else 1),28+(0 if b>0 else 1))
    return KZ.crop((c[0]*16,c[1]*16,c[0]*16+16,c[1]*16+16))
LILY={(11,16):39,(12,18):40,(16,19):41,(13,20):39,(14,17):41}
def lily(k):
    a=np.array(KZ.crop((k*16,480,k*16+16,496))); q=a.astype(int); a[(q[...,2]>q[...,1]+30)&(q[...,2]>q[...,0]+60)]=0; return Image.fromarray(a)
box_=kz(1457,885,14,26); 
def blue(b):
    a=np.array(b); q=a.astype(int); m=(q[...,0]>q[...,2]+40); a[m,0],a[m,2]=q[m,2]//2+20,q[m,0]; a[m,1]=np.clip(q[m,1]+50,0,255); return Image.fromarray(a)
TC={(x+a,y+b) for x,y in TV for a in (0,1) for b in (0,1)}
SETS=dict(A=[((643,1397,93,89),22,12),((643,1253,93,89),22,12)],B=[((1481,1236,78,92),29,0),((1760,1393,64,81),24,0)],C=[((1152,1374,64,98),24,0),((1232,1241,64,86),24,0)])
LAB=((265,1810,94,110),47)
def door_():
    o=Image.new('RGBA',(14,14),(88,176,226,255)); d=ImageDraw.Draw(o); d.rectangle((0,0,13,1),fill=(84,154,198,255)); d.rectangle((0,4,13,5),fill=(84,154,198,255)); d.rectangle((0,6,13,11),fill=(114,190,232,255)); d.rectangle((6,0,7,13),fill=(78,78,78,255)); d.rectangle((0,13,13,13),fill=(50,42,38,255)); return o
DOORP=door_()
def setup(st):
    M.sand.clear(); M.sand.update(SANDV); M.TREES[:]=TV; O['slims_']=list(SL); O['bush_']=list(BUSH); M.ns['PROPS'][57]=[]; M.ns['BEDS']={}; M.DOOR=DV
    M.town.__globals__['DOOR']=DV
    fam=[]
    for b,d,_ in SETS[st]: fam.append((kz(*b),('c',d)))
    lab=kz(*LAB[0]); a=np.array(lab); gl=np.array(kz(1377,1124,62,63))                        # the Mart's glass door instead of the boarded one
    pane=Image.fromarray(gl[40:60,18:30]); lab.paste(Image.new('RGBA',(16,16),(56,48,48,255)),(39,92)); lab.paste(DOORP,(40,93)); fam.append((lab,('c',LAB[1]))); M.family=lambda f:fam
    W=M.OVR; W.clear()
    GOLDV=[(7,24),(22,14)]
    L=[(lakecell(x,y),x,y) for x,y in sorted(LAKE)]+[(lily(k),x,y) for (x,y),k in LILY.items()]
    L+=[(boulder,x,y) for x,y in ROCK]+[(blue(box_),3,9),(box_,20,11),(kz(1409,895,14,16),4,19)]
    bench=tn_bench; L+=[(bench,8,2),(bench,20,15)]
    W.update(tone=TONE,amber=EMPTY,tree={k:g48 for k in GOLDV},clear=set(),signs=[(14,9)],logs=[],slims=[],props=L,beds=[(k,x,y) for k,l in BD.items() for x,y in l if (x,y) not in SANDV|TC|LAKE|{(8,3),(9,4),(20,11),(2,17),(9,14),(3,21),(20,14)}])
    M.EXTRA[:]=[]
TONE=dict(OR.W['tone']) if 'tone' in OR.W else None
tn_bench=O['bench_']; N0=M.nature
def nat(n):
    q=list(N0(n)); I=ikset(1); q[3]=key(I(50),I(0),I(1)); return tuple(q)
M.nature=nat
def shots(U,OV,F,x0=-8,y0=-5,w=W0,h=H0): X,Y=(x0+17)*16,(y0+13)*16; return F.convert('RGB').crop((X,Y,X+w*16,Y+h*16))
if __name__=='__main__':
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); R3={}
    for st in 'ABC': setup(st); R3[st]=shots(*M.town('KV','x'),-2,-1,30,29)
    setup('A'); M.EXTRA[:]=[(who('nate'),12,8),(who('lass'),17,12),(who('youngster'),19,22),(who('scientist_m'),7,20),(who('mom'),8,10)]
    for p,dd,x,y in (('lotad','D',13,16),('surskit','R',14,19),('taillow','R',14,11),('skitty','D',22,12),('zigzagoon','R',13,23)): M.EXTRA.append((mon(p)[dd][0],x,y))
    P='/home/claude/pokeemeraldTest/previews/mapa/'
    m=shots(*M.town('KV','x'),-2,-1,30,29); m.resize((m.width*3,m.height*3),0).save(P+'villa_raiz_nueva_boceto.png')
    old=Image.open('/tmp/kt/o3/town.png').convert('RGB').crop((96,64,576,528)); o=Image.new('RGB',(1460,1500),'#14161c'); d=ImageDraw.Draw(o)
    for k,(t,q) in enumerate((('Ahora en la ROM',old),('1  casa azul y casa roja',R3['A']),('2  casa naranja y casa rosa',R3['B']),('3  casas de madera',R3['C']))): x,y=k%2*732,k//2*750; o.paste(q.resize((728,704),Image.LANCZOS),(x,y+42)); d.text((x+8,y+9),t,font=F_(22),fill='#ffd24a')
    o.save(P+'villa_raiz_nueva_opciones.png')
