"""Route 104: to the south the beach with Mr. Briney's cottage on its bluff; to the north the lake with the twins' island and the flower shop. The wood between them is Petalburg Woods."""
import petalburg_sketch_1 as p
from petalburg_alternatives import *
import seaside_pieces as PR
from beach_umbrellas import sombrilla,AZ,RO
W,H=40,80; F=lambda d:F_(d,W,H)
def clara(b):
    a=np.array(b).astype(float); q=(a[...,3]>0)&(a[...,0]>a[...,2]+18)&(a[...,0]>70); a[q,:3]=a[q,:3]*.4+np.array((214,196,160))*.6; return Image.fromarray(a.astype(np.uint8))
import nature_standard as ES_; ES_.PLANAS|={'estrella','concha','caracol','toalla','toalla2'}; ES_.COPAS.update(sombrilla=1,sombrilla2=1)
PIEZAS.update(poza=clara(T(23,177,3,3)),sombrilla=sombrilla(RO,giro=18),sombrilla2=sombrilla(AZ,giro=18),toalla=PR.TOALLA,toalla2=PR.TOALLA2,castillo=PR.CASTILLO,cubo=PR.CUBO,cangrejo=PR.CANGREJO,estrella=PR.ESTRELLA,concha=PR.CONCHA,caracol=PR.CARACOL,boya=PR.BOYA,caja=T(112,95,1,2),duna=T(108,84),
    poste=Image.fromarray(np.array(T(79,98,1,3,agua=False))),poste2=T(80,98,1,3,agua=False))
def en(k,xp,x,y,esp=False):
    b=ED[k]
    if esp: b=b.transpose(0); xp=b.width-xp
    return (b,x*16+8-xp,(y+1)*16)
# land, row by row: first column of the plateau. The beach is what lies between it and the sea; the cape cuts it in two bays
TI_=np.zeros((H,W),bool)
for a,b,x in ((0,37,0),(38,40,6),(41,43,8),(44,46,10),(47,49,12),(50,55,14),(56,58,20),(59,61,23),(62,67,19),(68,69,25),(70,72,28),(73,75,33),(76,79,31)): TI_[a:b+1,x:]=1
PLA=F([((38,40),[(0,5)]),((41,43),[(2,7)]),((44,45),[(5,9)]),((56,58),[(15,19)]),((59,61),[(15,22)]),((62,67),[(15,18)]),((68,69),[(15,24)]),((70,72),[(16,27)]),((73,74),[(18,32)]),((75,75),[(21,32)]),((76,77),[(23,30)])])
ISLOTE=F([((57,58),[(3,5)]),((59,60),[(2,7)]),((61,62),[(2,7)]),((63,64),[(4,7)]),((73,74),[(1,3)]),((75,77),[(1,5)])]); TI_|=ISLOTE
RIO=F([((0,9),[(31,33)])])
LAGO=F([((10,11),[(20,35)]),((12,13),[(17,36)]),((14,16),[(15,36)]),((17,18),[(16,37)]),((19,20),[(18,36)]),((21,22),[(22,34)])])
ISLA=F([((13,14),[(23,28)]),((15,17),[(21,30)]),((18,19),[(23,30)])]); LAGO=(LAGO&~ISLA)|RIO
TI_&=~LAGO
A1=F([((36,42),[(16,29)]),((36,44),[(19,29)])]); A2=F([((0,3),[(24,39)]),((0,7),[(28,39)])])&~RIO; A3=F([((0,3),[(0,12)]),((0,5),[(0,10)]),((6,7),[(0,8)]),((8,9),[(0,5)])]); A4=F([((36,38),[(20,29)])])
CAM=F([((36,40),[(10,11)]),((41,42),[(10,13)]),((43,44),[(11,14)]),((45,45),[(22,26)]),((46,47),[(21,25)]),((48,49),[(21,23)]),((50,50),[(16,23)]),((51,52),[(15,24)]),((53,53),[(16,18),(21,25)]),((54,54),[(23,26)]),
  ((61,61),[(32,39)]),((62,62),[(30,39)]),((63,63),[(29,39)]),((64,64),[(28,32)]),((65,65),[(22,24),(27,31)]),((66,66),[(21,24),(28,31)]) if 0 else ((64,64),[(22,24)]),((67,69),[(29,31)]),
  ((0,1),[(15,17)]),((2,3),[(16,19)]),((4,5),[(18,23)]),((6,7),[(21,24)]),((16,17),[(24,27)]),((23,25),[(27,30)]),((25,26),[(23,28)]),((24,25),[(17,21)]),((25,26),[(13,18)]),((26,27),[(9,14)]),((19,21),[(5,6)]),((22,24),[(5,7)]),((25,26),[(6,10)]),((27,30),[(10,11)])])
HIE=F([((38,39),[(12,14)]),((39,40),[(13,15)]),((40,41),[(14,15)]),((39,42),[(8,9)]),((43,44),[(9,10)]),((44,46),[(10,12)]),((55,56),[(27,30)]),((56,57),[(20,33)]),((58,58),[(21,32)]),((59,59),[(23,32)]),((60,60),[(23,30)]),((61,61),[(23,28)]),((62,62),[(24,27)]),
  ((8,9),[(6,9)]),((9,11),[(6,10)]),((12,12),[(7,9)]),((26,27),[(30,34)]),((25,25),[(32,35)]),((23,24),[(34,36)]),((1,2),[(20,23)]),((3,4),[(21,26)]),((5,5),[(24,27)])])
BOS=F([((28,35),[(0,39)]),((36,37),[(0,9),(12,39)]),((38,39),[(20,31),(34,39)]),((40,41),[(28,31),(36,39)]),((42,45),[(28,29),(34,39)]),((46,47),[(28,31),(36,39)]),((48,49),[(28,31),(34,39)]),((50,51),[(28,29),(36,39)]),((52,53),[(28,29),(36,39)]),((54,55),[(36,39)]),((56,57),[(34,39)]),((58,59),[(36,39)]),((64,65),[(36,39)]),((66,67),[(34,39)]),((68,71),[(36,39)]),((70,71),[(34,35)]),((72,79),[(34,39)]),((76,79),[(32,33)]),
  ((0,25),[(0,1)]),((26,27),[(0,5),(18,21)]),((0,1),[(0,13)]),((2,3),[(4,9)]),((4,5),[(6,7)]),((0,1),[(36,39)]),((2,27),[(38,39)]),((26,27),[(36,37)]),((8,17),[(10,11)]),((12,15),[(8,9)]),((8,11),[(12,15)]),((12,13),[(12,13)]),((2,3),[(12,13)]),((10,13),[(2,5)]),((8,9),[(16,17)])])
BOS[28:32,10:12]=0; BOS[36:42,32:34]=0; BOS[26:30,10:12]=0
TONO=lambda x,y:fresco(x+3,y+7)
GENTE=dict(BugCatcher=(18,57),Girl1=(26,50),Haley=(33,24),Boy1=(27,65),Woman=(26,47),Girl2=(29,76),Briney=(12,52),Ivan=(20,7),ExpertF=(36,5),Florist=(8,18),Gina=(26,17),Mia=(27,17),Winston=(20,24),Cindy=(12,43),Billy=(21,71),Boy2=(4,25),Darian=(15,60),Rival=(17,52),
  PP=(5,60),Pokeball=(33,47),XAcc=(37,24),Potion=(3,5))
BAYAS=[(35,3),(36,3),(37,3),(22,41),(23,41),(24,41),(3,21),(3,22),(3,23),(3,24)]
def cascada(m,x0,x1,y):
    for i in range(x1-x0+1):
        c=19+i%3; c4=19 if i==0 else 21 if x0+i==x1 else 20
        for j,(cx,cy) in enumerate(((c,177),(c,178),(c,179),(c4,180))): m.p(T(cx,cy,agua=False) if j in(0,3) else T(cx,cy),x0+i,y+j)
_t=T(114,127,3,1,agua=False)
def muelle(m,x0,x1,y):
    """the same bridge laid from west to east, three high"""
    for x in range(x0,x1+1): m.p(T(114,126 if x==x0 else 128 if x==x1 else 127,3,1).transpose(Image.Transpose.ROTATE_90),x,y); m.PU.update((x,y+j) for j in range(3)); m.esc.update((x,y+j) for j in range(3))
def arena_(m,dy=0):
    """the beach dressed: wind ripples in drifts, the tide mark, footprints from one stair to the other"""
    ll=set(); ok=lambda x,y:y<m.H and m.ARENA[y,x] and (x,y) not in m.OCU|m.plano|m.esc|ll|set(GENTE.values())
    def s_(b,x,y):
        if ok(x,y): m.p(b,x,y); ll.add((x,y))
    h=[(17,56),(17,57),(17,58),(17,59),(17,60),(16,61),(16,62),(16,63),(17,64),(17,66),(17,67),(18,68),(19,69),(22,70),(24,71),(26,72),(28,73),(30,73)]
    for x,y in h: s_(PR.HUELLA_V,x,y)
    for x0,y0,n,k in ((18,61,2,0),(16,59,1,1),(19,71,3,2),(22,69,2,0),(20,73,3,1),(25,73,2,2),(26,76,2,2),(1,41,1,0),(3,41,2,1),(7,44,2,2),(4,38,2,0)):
        for i in range(n): s_(PR.ONDAS[(k+i)%3],x0+i,y0+(i==2))
    d=nd.distance_transform_cdt(~m.WA,'chessboard'); r=np.random.default_rng(4); L=PR.ALGA+PR.CHINAS+[PR.CONCHA,PR.CARACOL]
    for i,(y,x) in enumerate(zip(*np.where(m.ARENA&(d==2)))):
        if i%2==0: s_(L[int(r.choice(6,p=[.28,.26,.12,.12,.12,.10]))],x,y)
class Ruta(p.Mundo):
    def pinta(s):
        if not getattr(s,'_hecho',0): s._hecho=1; arena_(s); muelle(s,10,14,51); muelle(s,30,34,2); cascada(s,31,33,5); s.base=s.im.copy(); s.cosa(PR.BOTE,11,54.6,pie=56.2); s.hojas=[(pie,i,np.array(b),x,y) for pie,i,b,x,y in s.sp]
        super().pinta()
CASAS=[en('h33',20,17,50),en('m_inv',40,5,18)]                 # chosen by Noom: the tiled blue cottage and the greenhouse
def ruta104(casas=None):
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(BOS[d,a] for a in(x-1,x) for d in(y-1,y) if a<W and d<H)]
    mar=[('mar1',5,48),('mar_r',7,49),('mar_a',3,52),('mar_r2',8,59),('mar_a2',1,60),('mar_a',9,63),('mar2',5,67),('mar_r',7,68),('mar_a',3,69),('mar3',7,75),('mar_r2',8,79),('mar_a2',9,72),('mar_a',18,77),('mar_r',19,78),('mar2',22,79) if 0 else ('mar_r2',22,78),('boya',9,56),('boya',9,66),('boya',7,45),('poste',10,55),('poste2',14,58) if 0 else ('poste2',9,53),('mar_r',14,64),('mar_a',13,65) if 0 else ('mar_r2',14,68),
         *[('nenufar',x,y) for x,y in((17,14),(18,14),(18,15),(17,17),(34,19),(35,19),(33,20),(35,13),(21,20),(22,20),(30,12) if 0 else (20,13),(26,21))],('mar_a2',33,15),('mar_r',34,15),('mar2',20,12) if 0 else ('mar_r2',30,11),('mar_a',29,11),('mar_r',35,11)]
    cos=[('cartel',25,51),('cartel',33,64),('cartel',20,3) if 0 else ('cartel',14,5),('cartel',8,20),('cartel',20,23),
      ('barril',15,51) if 0 else ('lena',24,48),('valla2',19,53) if 0 else ('mata_v',14,51) if 0 else ('mata_r',14,49),('jardin_v',24,48) if 0 else ('rosas',24,53) if 0 else ('mata_r',20,50),('roca',27,51),
      ('sombrilla2',19,61),('toalla',22,61),('castillo',17,72) if 0 else ('castillo',18,70),('cubo',20,70),('sombrilla',26,75),('toalla2',28,76) if 0 else ('toalla2',30,76),('estrella',17,65),('estrella',25,76),('caja',16,57),('caja',17,58) if 0 else ('barril',18,59) if 0 else ('duna',19,58),('duna',18,63),('duna',18,66),('duna',24,69),('duna',26,70) if 0 else ('duna',27,72),('duna',32,74),('duna',2,38),('duna',7,43),('duna',5,40),('concha',3,42),('concha',20,69),('caracol',24,76),('estrella',1,40),('rocon3',25,71),('roca',23,72),('cangrejo',21,73),('tronco',29,74),('tronco',2,39) if 0 else ('concha',4,38),
      ('banca',20,65),('mata_v',19,64) if 0 else ('mata_v',24,67) if 0 else ('rosa',21,63),('violetas',25,65) if 0 else ('violeta',25,64),('roca2',26,66),('mata_v',24,25) if 0 else ('mata',24,23),('valla2',22,66) if 0 else ('mata_r',25,66) if 0 else ('roca',20,63),
      ('violetas',30,50),('rosas',30,54),('amarillas',32,45) if 0 else ('mata_v',30,45),('tocon',34,52),('roca',26,42),('roca2',22,55),('tocon',33,67) if 0 else ('rocon3',34,60),('roca',33,59),('mata_r',32,70),
      # the flower field: beds in rows, the only straight lines of the north
      ('rosas',9,19),('violetas',12,19),('amarillas',9,21),('rosas',12,21),('violetas',9,23),('amarillas',12,23),('valla3',9,24),('valla3',12,24),('maceta',3,19),('maceta_a',7,19),
      ('banca',16,23),('rosa',24,15) if 0 else ('rosa',28,14),('violeta',29,16),('rosas',20,25) if 0 else ('mata_r',19,8),('amarilla',15,7),('tocon',14,4) if 0 else ('roca',13,4),('mata',35,26) if 0 else ('mata_v',35,26),('tocon',3,7),('roca2',14,7),('jardin',28,24) if 0 else ('rosa',31,24),('amarilla',38,5) if 0 else ('mata_r',37,5),('violeta',28,4),('roca',35,5)]
    pin=[(18,40),(27,41),(26,40),(15,42),(24,44),(27,49),(27,53),(33,68),(33,69),(32,65),(35,62) if 0 else (35,65),(12,4),(12,5),(17,6),(29,5),(28,0),(29,0),(35,4) if 0 else (34,5),(37,6),(15,17) if 0 else (14,16),(14,17),(36,22),(37,20) if 0 else (17,22),(32,42),(35,41) if 0 else (32,44),(35,46),(34,54) if 0 else (35,54),(4,60),(4,61),(2,76),(22,17),(16,44)]
    casas=casas or CASAS
    f=nd.binary_dilation(TI_|PLA,np.ones((3,3)),5); f=nd.gaussian_filter(f.astype(float),1.3)>.45; f[:36]=1
    Ruta.MAR='claro'                                                     # clear water by the beach, no drowned step (option 2, chosen by Noom)
    m=Ruta(W,H,tierra=TI_,alturas=[A1,A2,A3],camino=CAM,hierba=HIE,casas=casas,arboles=G,pinos=pin,cosas=cos,mar=mar,escaleras=[(16,53,3),(29,70,3),(23,42,3),(24,1,3),(6,5,2)],saltos=[(55,30,35)],huerto=BAYAS,tono=TONO,libre=set(GENTE.values()),playa=PLA,fondo=f,llano=LAGO,puentes=[(23,8,14),(28,18,24)],flores=1.).hazlo(); return m
BOLA=np.zeros((16,16,4),np.uint8); _y,_x=np.mgrid[0:16,0:16]; _d=(_x-7.5)**2+(_y-8.5)**2; BOLA[_d<27]=(50,40,44,255); BOLA[(_d<18)&(_y<8)]=(214,66,60,255); BOLA[(_d<18)&(_y>9)]=(244,240,232,255); BOLA[8:10,7:9]=(244,240,232,255)
SAL=dict(petalia=(39,62),bosqueS=(10,38),bosqueE=(32,42),bosqueN=(10,29),ferrica=(16,0),casa=(17,51),tienda=(5,19),playa=(19,60),playa2=(22,74),muelle=(12,52),bayasS=(23,42),bayasN=(35,4),mirador=(22,65),alto=(2,5),desvio=(33,49))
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
    q_=m.pasa; m.pasa=lambda x,y:q_(x,y) and not m.ARENA[y,x]; print('por el prado, sin hierba (no debe)',(17,51) in alcanza(m,(39,62),False),'con',(17,51) in alcanza(m,(39,62))); m.pasa=q_; m.im.convert('RGB').save('/tmp/m/r104b.png')
    PE=dict(BugCatcher=('preschooler_m',2),Girl1=('school_kid_f',0),Haley=('lass',2),Boy1=('school_kid_m',0),Woman=('pokefan_f',0),Girl2=('lass',1),Briney=('gentleman',3),Ivan=('fisherman',0),ExpertF=('veteran_f',2),Florist=('waitress',0),Gina=('preschooler_f',0),Mia=('preschooler_f',0),Winston=('school_kid_m',0),Cindy=('rosa',2),Billy=('youngster',3),Boy2=('backpacker_m',0),Darian=('fisherman',2),Rival=('rival',0))
    D='/home/claude/pokeemeraldTest/graphics/object_events/pics/people/kuronia/'; im=m.im.copy(); L=[]
    for k,(x,y) in GENTE.items():
        if k in PE:
            q=Image.open(D+PE[k][0]+'.png'); a=np.array(q); c=np.array(q.convert('RGBA')); c[a==0]=0; f={0:0,1:1,2:2,3:2}[PE[k][1]]; b=Image.fromarray(c[:32,f*32:f*32+32]); b=b.transpose(0) if PE[k][1]==3 else b; L.append((y,b,x*16-8,y*16-16))
        else: L.append((y,Image.fromarray(BOLA),x*16,y*16))
    for y,b,X,Y in sorted(L,key=lambda t:t[0]): im.alpha_composite(b,(max(X,0),max(Y,0)))
    im=im.convert('RGB'); im.save('/tmp/m/r104bg.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    o=Image.new('RGB',(2*1280+36,60+44*32+20+2*(520+44)),'#14161c'); d=ImageDraw.Draw(o)
    for t,X,y0 in(('Norte: el lago y la floristería (hacia Férrica)',12,0),('Sur: la playa del Sr. Arenque (hacia Petalia)',1304,36)):
        d.text((X,12),t,font=fo(34),fill='#ffd24a'); o.paste(im.crop((0,y0*16,640,(y0+(36 if y0==0 else 44))*16)).resize((1280,(36 if y0==0 else 44)*32),0),(X,60))
    V=[('La casa y el muelle',10,45),('El cabo parte la playa en dos',13,60),('La cala del castillo',18,68),('El islote: solo con Surf',0,54),('El campo de flores',2,15),('La cascada',25,0),('Las gemelas en la isla',19,11),('El prado: aquí se pisa hierba',20,54)]
    for i,(t,x,y) in enumerate([('El banco del mirador',16,60),('Salida al Bosque Petalia',5,22),('El claro secreto',25,46)]):
        X=12+i*428; Y=60+36*32+6; d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(im.crop((x*16,y*16,x*16+208,y*16+112)).resize((416,224),0),(X,Y+28))
    for i,(t,x,y) in enumerate(V): X=12+i%4*646; Y=60+44*32+12+i//4*484; d.text((X,Y),t,font=fo(24),fill='#7fe3b0'); o.paste(im.crop((x*16,y*16,x*16+240,y*16+160)).resize((636,424),0),(X,Y+36))
    o=o.crop((0,0,o.width,60+44*32+12+2*484)); o.save('/home/claude/pokeemeraldTest/previews/mapa/ruta104_boceto_2.png'); o.resize((o.width*2//3,o.height*2//3)).save('/tmp/m/r104bb.png')
