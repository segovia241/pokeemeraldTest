"""Route 104: to the south the beach with Mr. Briney's cottage on its bluff; to the north the lake with the twins' island and the flower shop. The wood between them is Petalburg Woods."""
import petalburg_sketch_1 as p
from petalburg_alternatives import *
import seaside_pieces as PR
W,H=40,80; F=lambda d:F_(d,W,H)
PIEZAS.update(sombrilla=PR.SOMBRILLA,sombrilla2=PR.SOMBRILLA2,toalla=PR.TOALLA,toalla2=PR.TOALLA2,castillo=PR.CASTILLO,cubo=PR.CUBO,cangrejo=PR.CANGREJO,estrella=PR.ESTRELLA,concha=PR.CONCHA,caracol=PR.CARACOL,boya=PR.BOYA,caja=T(112,95,1,2),duna=T(108,84),
    poste=Image.fromarray(np.array(T(79,98,1,3,agua=False))),poste2=T(80,98,1,3,agua=False))
def en(k,xp,x,y,esp=False):
    b=ED[k]
    if esp: b=b.transpose(0); xp=b.width-xp
    return (b,x*16+8-xp,(y+1)*16)
# land, row by row: first column of the plateau. The beach is what lies between it and the sea
TI_=np.zeros((H,W),bool)
for a,b,x in ((0,37,0),(38,40,6),(41,43,8),(44,46,10),(47,49,12),(50,55,14),(56,58,20),(59,61,22),(62,64,24),(65,67,26),(68,71,27),(72,79,32)): TI_[a:b+1,x:]=1
PLA=F([((38,40),[(0,5)]),((41,43),[(1,7)]),((44,45),[(5,9)]),((56,58),[(15,19)]),((59,60),[(15,21)]),((61,63),[(16,23)]),((64,67),[(15,25)]),((68,69),[(16,26)]),((70,71),[(17,26)]),((72,73),[(17,31)]),((74,75),[(20,31)]),((76,77),[(22,31)]),((78,79),[(26,31)])])
LAGO=F([((9,10),[(17,34)]),((11,12),[(15,36)]),((13,16),[(13,37)]),((17,18),[(14,37)]),((19,20),[(16,35)]),((21,21),[(20,33)])]); LAGO[8:10,20:31]=1
ISLA=F([((11,12),[(23,28)]),((13,16),[(21,30)]),((17,18),[(23,31)])]); LAGO&=~ISLA
TI_&=~LAGO
A1=F([((36,42),[(16,29)]),((36,44),[(19,29)])]); A2=F([((0,3),[(28,39)]),((0,5),[(32,39)]),((0,7),[(35,39)])]); A3=F([((0,3),[(0,12)]),((0,5),[(0,10)]),((6,7),[(0,8)]),((8,9),[(0,5)])])
CAM=F([((36,40),[(10,11)]),((41,42),[(10,13)]),((43,44),[(11,14)]),((45,46),[(13,15),(20,23)]),((45,45),[(22,27)]),((46,47),[(22,25)]),((48,50),[(21,23)]),((51,51),[(16,24)]),((52,52),[(15,25)]),((53,53),[(16,18),(23,26)]),((54,54),[(24,26)]),
  ((60,61),[(32,36)]),((61,63),[(33,39)]),((63,64),[(31,36)]),((67,68),[(27,30)]),((65,66),[(29,31)]),
  ((0,1),[(15,17)]),((2,3),[(16,19)]),((4,5),[(18,22)]),((5,6),[(21,25)]),((13,14),[(24,26)]),((15,16),[(25,29)]),((24,25),[(27,31)]),((25,26),[(24,28)]),((24,25),[(16,21)]),((25,26),[(12,17)]),((19,21),[(5,6)]),((22,23),[(5,8)]),((24,25),[(7,11)]),((26,30),[(10,11)])])
HIE=F([((38,39),[(12,14)]),((39,40),[(13,15)]),((40,41),[(14,15)]),((39,42),[(8,9)]),((43,44),[(9,10)]),((44,46),[(10,12)]),((55,56),[(27,29)]),((56,57),[(20,33)]),((58,58),[(21,31)]),((59,59),[(22,31)]),((60,60),[(22,29)]),((61,61),[(23,28)]),((62,62),[(24,27)]),
  ((8,9),[(6,9)]),((9,11),[(6,10)]),((12,12),[(7,9)]),((26,27),[(29,33)]),((25,26),[(32,34)]),((24,24),[(33,35)]),((0,1),[(20,27)]),((2,3),[(21,27)]),((3,4),[(24,31)])])
BOS=F([((28,35),[(0,39)]),((36,37),[(0,9),(12,39)]),((38,41),[(28,31),(36,39)]),((38,39),[(16,31),(34,35)]),((42,45),[(28,29),(36,39)]),((46,49),[(28,31),(36,39)]),((50,53),[(28,29),(36,39)]),((54,55),[(36,39)]),((56,59),[(34,39)]),((64,67),[(36,39)]),((66,67),[(34,35)]),((68,79),[(34,39)]),((72,79),[(32,33)]),
  ((0,25),[(0,1)]),((26,27),[(0,7),(12,19)]),((0,1),[(0,13)]),((2,3),[(4,9)]),((4,5),[(6,7)]),((0,1),[(32,39)]),((2,7),[(38,39)]),((8,27),[(38,39)]),((26,27),[(36,39)]),((8,17),[(10,11)]),((12,17),[(8,9)]),((8,9),[(12,13)]),((2,3),[(12,13)]),((10,13),[(2,5)]),((18,21),[(10,13)]),((4,5),[(28,29)]) if 0 else ((22,23),[(38,39)])])
BOS[28:32,10:12]=0; BOS[36:42,32:34]=0; BOS[26:30,10:12]=0
TONO=lambda x,y:fresco(x+3,y+7)
GENTE=dict(BugCatcher=(17,60),Girl1=(25,49),Haley=(33,23),Boy1=(27,64),Woman=(26,46),Girl2=(28,75),Briney=(12,52),Ivan=(28,5),ExpertF=(35,3),Florist=(8,19),Gina=(26,15),Mia=(27,15),Winston=(20,24),Cindy=(12,43),Billy=(20,68),Boy2=(5,24),Darian=(15,60),Rival=(17,52),
  PP=(4,39),Pokeball=(33,47),XAcc=(37,24),Potion=(3,5))
BAYAS=[(34,2),(35,2),(36,2),(22,41),(23,41),(24,41),(3,21),(3,22),(3,23),(3,24)]
_t=T(114,127,3,1,agua=False)
def muelle(m,x0,x1,y):
    """the same bridge laid from west to east, three high"""
    for x in range(x0,x1+1): m.p(T(114,126 if x==x0 else 128 if x==x1 else 127,3,1).transpose(Image.Transpose.ROTATE_90),x,y); m.PU.update((x,y+j) for j in range(3)); m.esc.update((x,y+j) for j in range(3))
def arena_(m):
    """the beach dressed: wind ripples in drifts, the tide mark, footprints from one stair to the other"""
    ll=set(); ok=lambda x,y:m.ARENA[y,x] and (x,y) not in m.OCU|m.esc|ll|set(GENTE.values())
    def s_(b,x,y):
        if ok(x,y): m.p(b,x,y); ll.add((x,y))
    h=[(17,56),(17,57),(18,58),(18,59),(19,60),(19,61),(19,62),(20,63),(22,67),(22,68),(23,69),(24,70),(25,71),(27,72),(28,72)]
    for x,y in h: s_(PR.HUELLA_V,x,y)
    for x0,y0,n,k in ((17,59,2,0),(20,62,1,1),(17,63,3,2),(22,65,3,0),(17,67,2,1),(22,70,2,2),(19,71,1,0),(24,73,3,1),(27,76,3,0),(23,75,2,2),(27,78,2,1),(1,41,2,0),(3,40,2,1),(7,44,2,2),(4,38,2,0)):
        for i in range(n): s_(PR.ONDAS[(k+i)%3],x0+i,y0+(i==2))
    d=nd.distance_transform_cdt(~m.WA,'chessboard'); r=np.random.default_rng(4); L=PR.ALGA+PR.CHINAS+[PR.CONCHA,PR.CARACOL]
    for i,(y,x) in enumerate(zip(*np.where(m.ARENA&(d==2)))):
        if i%2==0: s_(L[int(r.choice(6,p=[.28,.26,.12,.12,.12,.10]))],x,y)
class Ruta(p.Mundo):
    def pinta(s):
        if not getattr(s,'_hecho',0): s._hecho=1; arena_(s); muelle(s,10,14,51); s.base=s.im.copy(); s.cosa(PR.BOTE,11,54.6,pie=56.2); s.hojas=[(pie,i,np.array(b),x,y) for pie,i,b,x,y in s.sp]
        super().pinta()
def ruta104():
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(BOS[d,a] for a in(x-1,x) for d in(y-1,y) if a<W and d<H)]
    mar=[('mar1',5,49),('mar_r',7,50),('mar_a',4,53),('mar3',6,58),('mar_r2',4,59),('mar_a2',8,61),('mar2',4,65),('mar_r',6,66),('mar_a',7,70),('mar1',4,75),('mar_r2',6,76),('mar_a',18,78),('mar_r',21,79),('boya',9,57),('boya',9,71),('boya',7,46),
         ('nenufar',17,13),('nenufar',18,13),('nenufar',17,14),('nenufar',34,18),('nenufar',35,18),('nenufar',17,19),('nenufar',33,12),('mar_a2',35,15),('mar_r',19,18),('mar_r2',34,16)]
    cos=[('cartel',20,51) if 0 else ('cartel',24,50),('cartel',30,64),('cartel',26,7) if 0 else ('cartel',21,3) if 0 else ('cartel',20,3),('cartel',8,21),('cartel',18,23),('roca',26,51),('lena',21,53) if 0 else ('mata_r',20,53),('sombrilla2',21,64),('toalla',20,66),('castillo',20,72),('cubo',22,72),('sombrilla',26,74),('toalla2',29,75),('estrella',18,65),('cangrejo',24,76),('caja',18,57),('caja',19,57),('duna',21,61),('duna',25,67),('duna',26,70),('duna',30,73),('duna',2,38),('duna',6,43),('concha',3,42),('concha',19,70),('caracol',29,78),('estrella',2,40),
      ('mata_r',26,48),('violetas',33,51),('rosa',30,52),('mata_v',35,44),('rosas',30,54),('tocon',17,41) if 0 else ('tocon',18,41),('roca',26,42),('roca2',34,60) if 0 else ('roca2',22,55),('aguja',13,48),('aguja2',30,62) if 0 else ('roca',31,60),('rocon3',14,49) if 0 else ('roca',14,53),
      ('jardin',9,23),('jardin_v',12,23),('maceta',3,19),('maceta_a',7,19),('mata_r',9,20),('rosa',22,14),('violetas',28,14) if 0 else ('violeta',29,14),('roca',30,6),('valla2',12,24) if 0 else ('mata_v',25,23),('rosas',22,23),('amarilla',15,7),('roca2',33,8),('violeta',35,9),('tronco',13,2) if 0 else ('tocon',14,3),('amarilla',30,5),('roca',26,24) if 0 else ('mata',35,24),('roca',34,60) if 0 else ('roca2',31,5),('tronco',4,7) if 0 else ('tocon',3,7),('roca2',14,6),('roca',20,3) if 0 else ('mata_r',19,7),('mata_r',34,5)]
    pin=[(26,40),(27,41),(17,40),(16,45) if 0 else (24,44) if 0 else (15,42),(27,50),(27,53),(32,66),(33,69),(31,69) if 0 else (32,68),(14,4),(15,6) if 0 else (17,6),(33,3),(28,1) if 0 else (33,6) if 0 else (12,5),(15,22),(24,22) if 0 else (35,22),(34,8) if 0 else (36,9),(22,15) if 0 else (29,2) if 0 else (18,8),(2,8),(4,8),(20,1),(32,42),(35,46),(31,51),(34,54)]
    casas=[en('h47',15,17,50),en('m_domo_v2',72,5,18)]
    f=nd.binary_dilation(TI_|PLA,np.ones((3,3)),5); f=nd.gaussian_filter(f.astype(float),1.3)>.45; f[:36]=1
    m=Ruta(W,H,tierra=TI_,alturas=[A1,A2,A3],camino=CAM,hierba=HIE,casas=casas,arboles=G,pinos=pin,cosas=cos,mar=mar,escaleras=[(16,53,3),(28,69,3),(23,42,3),(29,1,3),(6,5,2)],saltos=[(55,30,35)],huerto=BAYAS,tono=TONO,libre=set(GENTE.values()),playa=PLA,fondo=f,llano=LAGO,puentes=[(23,6,12),(28,17,23)],flores=1.).hazlo(); return m
BOLA=np.zeros((16,16,4),np.uint8); _y,_x=np.mgrid[0:16,0:16]; _d=(_x-7.5)**2+(_y-8.5)**2; BOLA[_d<27]=(50,40,44,255); BOLA[(_d<18)&(_y<8)]=(214,66,60,255); BOLA[(_d<18)&(_y>9)]=(244,240,232,255); BOLA[8:10,7:9]=(244,240,232,255)
SAL=dict(petalia=(39,62),bosqueS=(10,38),bosqueE=(32,42),bosqueN=(10,29),ferrica=(16,0),casa=(17,51),tienda=(5,19),playa=(20,60),muelle=(12,52),bayasS=(23,42),bayasN=(33,2),alto=(2,5),desvio=(33,49))
def alcanza(m,a,h=True):
    v={a}; pl=[a]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in v or not m.pasa(*q) or (not h and m.HI[q[1],q[0]]) or (q in m.REP and y>q[1]) or (q in m.REP and q[1]==y and (x,y) not in m.REP): continue
            v.add(q); pl.append(q)
    return v
if __name__=='__main__':
    m=ruta104(); print('mal',m.mal)
    for t,a in(('desde Petalia',(39,62)),('desde el norte',(16,0)),('desde el claro',(32,42))):
        v,w=alcanza(m,a),alcanza(m,a,False); print(t,{k:'libre' if q in w else 'hierba' if q in v else '-' for k,q in SAL.items()}); 
    v=alcanza(m,(39,62))|alcanza(m,(16,0))|alcanza(m,(32,42)); print('gente aislada',[k for k,q in GENTE.items() if q not in v and not any((q[0]+a,q[1]+b) in v for a,b in((0,1),(0,-1),(1,0),(-1,0)))],'en hierba',[k for k,q in GENTE.items() if m.HI[q[1],q[0]]],'sobre algo',[k for k,q in GENTE.items() if not m.pasa(*q)])
    medidas(m,ruta=True,costa=True); sin=lambda x,y:m.ARENA[y,x]
    q_=m.pasa; m.pasa=lambda x,y:q_(x,y) and not m.ARENA[y,x]; print('por el prado, sin hierba (no debe)',(17,51) in alcanza(m,(39,62),False),'con',(17,51) in alcanza(m,(39,62))); m.pasa=q_; m.im.convert('RGB').save('/tmp/m/r104.png')
    PE=dict(BugCatcher=('preschooler_m',2),Girl1=('school_kid_f',0),Haley=('lass',2),Boy1=('school_kid_m',0),Woman=('pokefan_f',0),Girl2=('lass',1),Briney=('gentleman',3),Ivan=('fisherman',0),ExpertF=('veteran_f',2),Florist=('waitress',0),Gina=('preschooler_f',0),Mia=('preschooler_f',0),Winston=('school_kid_m',0),Cindy=('rosa',2),Billy=('youngster',3),Boy2=('backpacker_m',0),Darian=('fisherman',2),Rival=('rival',0))
    D='/home/claude/pokeemeraldTest/graphics/object_events/pics/people/kuronia/'; im=m.im.copy(); L=[]
    for k,(x,y) in GENTE.items():
        if k in PE:
            q=Image.open(D+PE[k][0]+'.png'); a=np.array(q); c=np.array(q.convert('RGBA')); c[a==0]=0; f={0:0,1:1,2:2,3:2}[PE[k][1]]; b=Image.fromarray(c[:32,f*32:f*32+32]); b=b.transpose(0) if PE[k][1]==3 else b; L.append((y,b,x*16-8,y*16-16))
        else: L.append((y,Image.fromarray(BOLA),x*16,y*16))
    for y,b,X,Y in sorted(L,key=lambda t:t[0]): im.alpha_composite(b,(max(X,0),max(Y,0)))
    im=im.convert('RGB'); im.save('/tmp/m/r104g.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    o=Image.new('RGB',(2*1280+36,60+44*32+20+2*(520+44)),'#14161c'); d=ImageDraw.Draw(o)
    for t,X,y0 in(('Norte: el lago y la floristería (hacia Férrica)',12,0),('Sur: la playa del Sr. Arenque (hacia Petalia)',1304,36)):
        d.text((X,12),t,font=fo(34),fill='#ffd24a'); o.paste(im.crop((0,y0*16,640,(y0+(36 if y0==0 else 44))*16)).resize((1280,(36 if y0==0 else 44)*32),0),(X,60))
    V=[('La casa y el muelle',10,45),('La playa',15,60),('El prado: aquí se pisa hierba',20,54),('El claro secreto, solo de bajada',25,45),('La floristería',1,14),('Las gemelas en la isla',19,10),('La terraza de las bayas',25,0),('La cala: solo con Surf',0,37)]
    for i,(t,x,y) in enumerate(V): X=12+i%4*646; Y=60+44*32+12+i//4*484; d.text((X,Y),t,font=fo(24),fill='#7fe3b0'); o.paste(im.crop((x*16,y*16,x*16+240,y*16+160)).resize((636,424),0),(X,Y+36))
    o=o.crop((0,0,o.width,60+44*32+12+2*484)); o.save('/home/claude/pokeemeraldTest/previews/mapa/ruta104_boceto.png'); o.resize((o.width*2//3,o.height*2//3)).save('/tmp/m/r104b.png')
