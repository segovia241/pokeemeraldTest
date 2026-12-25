"""Petalburg City, three new layouts with the dome gym and the red Center: A the lake in the middle, B the Center on a terrace, C the Center by the lake."""
import petalburg_sketch_1 as p
from petalburg_alternatives import *
F=p.F
def en(k,xp,x,y,esp=False):
    b=ED[k]
    if esp: b=b.transpose(0); xp=b.width-xp
    return (b,x*16+8-xp,(y+1)*16)
def hace(WA,CAM,BOS,casas,I,C,mar,gente,alturas=(),esc=(),huerto=(),firme=()):
    B=BOS.copy(); G=[(x,y) for y in range(1,31,2) for x in range(1,31,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if a<30 and d<30)]
    return p.Mundo(30,30,tierra=~WA,camino=CAM,casas=casas,arboles=G,pinos=I,cosas=C,tono=p.TONO,libre=set(gente.values()),huerto=huerto,mar=mar,alturas=alturas,escaleras=esc,firme=firme).hazlo()
BL=('h51',29,7,5); GI=('h62',59,15,8); FIJ=[('cartel',17,10),('cartel',8,9),('valla3',9,9),('valla2',4,9),('mata_r',11,8),('barril',9,6),('lena',4,6),('amarilla',10,8)]
NO={(0,1):[(0,29)],(2,9):[(0,3)],(2,15):[(28,29)],(28,29):[(0,29)],(20,27):[(28,29)]}
def bos(*e): return F(list(NO.items())+list(e))
def A():
    WA=F([((20,21),[(11,16)]),((22,23),[(10,17)]),((24,27),[(10,18)])]); WA[22:26,13:17]=0
    CAM=F([((6,8),[(6,7)]),((9,9),[(6,7),(14,16)]),((10,10),[(5,9),(13,16)]),((11,11),[(0,3),(5,18)]),((12,12),[(0,19)]),((13,13),[(4,8),(12,24)]),((14,14),[(4,6),(13,25)]),((15,15),[(1,3),(14,25)]),((16,16),[(1,2),(19,27)]),((17,17),[(1,2),(21,29)]),((18,18),[(1,2),(20,29)]),((19,20),[(1,2),(20,21)]),((21,22),[(1,5),(20,21)]),((23,25),[(20,21)]),((26,27),[(20,25)])])
    g=dict(Mama=(19,16),Gimnasio=(12,13),Caballero=(19,14),Chico=(19,24),Ball1=(15,23),Ball2=(3,26))
    m=hace(WA,CAM,bos(((14,29),[(0,0)]),((14,15),[(8,9)]),((24,27),[(0,1)]),((2,5),[(20,27)]),((6,11),[(26,27)]),((24,27),[(6,7)])),[en(*BL),en(*GI),en('l_centro2',40,23,12),en('i_verde',24,4,20),en('h16',30,24,25)],
      [(3,14),(3,15),(9,16),(9,18),(14,23),(20,7),(21,7),(27,14),(2,22),(8,23),(20,12)],
      FIJ+[('cartel',22,19),('banca',11,16),('banca',18,19) if 0 else ('roca',10,16),('rosa',9,17),('roca2',9,19),('jardin',17,16) if 0 else ('mata_v',13,17),('mata_r',19,19),('jardin_v',25,18) if 0 else ('rosa',28,16),('flores_c',12,10) if 0 else ('roca2',10,9),('violeta',20,9),('tocon',4,24),('roca',8,21),('rosa',2,24),('mata_v',5,22),('amarilla',22,21),('mata_r',22,25),('roca',14,17),('rosa',18,18),('violeta',18,8),('jardin_a',24,28) if 0 else ('rosa',27,27),('valla2',26,20),('amarilla',19,22)],
      [('nenufar',12,21),('nenufar',12,24),('nenufar',12,26),('nenufar',18,26),('mar_r',11,23),('mar_a',17,24),('mar2',12,27),('nenufar',14,20)],g,firme=()); return m,g,dict(blasco=(7,6),gimnasio=(15,9),centro=(23,13),casa1=(4,21),casa2=(24,26),ruta102=(29,17))
def B():
    WA=F([((16,17),[(2,5)]),((18,20),[(2,6)]),((21,22),[(2,6)]),((23,24),[(2,8)]),((25,27),[(3,11)])]); M=F([((0,13),[(20,29)]),((0,3),[(19,29)])]); M=F([((0,13),[(20,29)])])
    CAM=F([((6,8),[(6,7)]),((9,9),[(6,7),(14,16)]),((10,10),[(5,9),(13,16)]),((11,11),[(0,3),(5,17)]),((12,12),[(0,18)]),((13,13),[(3,9),(12,18)]),((14,14),[(13,19)]),((15,15),[(14,24)]),((16,16),[(13,16),(19,27)]),((17,17),[(20,29)]),((18,18),[(22,29)]),((8,9),[(21,24)]),((10,10),[(22,24)]),((17,18),[(12,15)]),((19,20),[(12,15)]),((21,22),[(10,14)]),((19,20),[(22,24)]),((21,22),[(20,23)]),((23,25),[(18,21)]),((26,27),[(18,22)])])
    g=dict(Mama=(17,15),Gimnasio=(12,13),Caballero=(26,9),Chico=(13,26),Ball1=(28,6),Ball2=(2,26))
    m=hace(WA,CAM,bos(((14,15),[(0,1),(6,7)]),((16,29),[(0,1)]),((2,5),[(26,27)]),((20,25),[(26,29)]),((26,27),[(26,27)]),((24,27),[(14,15)])),[en(*BL),en(*GI),en('l_centro2',40,23,7),en('h40',40,10,20),en('i_verde',24,20,25)],
      [(8,15),(8,14),(20,10),(27,12),(28,15),(17,21),(25,20),(16,23),(25,25),(20,20)],
      FIJ+[('cartel',20,14) if 0 else ('cartel',18,18),('banca',26,10),('jardin',26,8),('mata_v',28,10),('rosa',20,8),('violeta',21,11),('roca',12,15),('tocon',13,23) if 0 else ('roca',12,14),('banca',13,24) if 0 else ('mata_r',13,18),('jardin_v',26,19) if 0 else ('amarilla',27,19),('rosa',19,20) if 0 else ('rosa',17,19),('violeta',19,19),('violetas',18,22) if 0 else ('mata_v',24,23),('valla3',22,27) if 0 else ('roca',24,27),('rosa',9,22),('amarilla',26,14) if 0 else ('roca2',26,14)],
      [('mar_r',3,24),('mar2',5,27),('mar_a',9,27),('nenufar',3,19),('nenufar',4,19),('nenufar',5,22),('nenufar',10,26),('nenufar',7,26),('nenufar',4,17)],g,alturas=[M],esc=[(22,11,3)],huerto=[(x,y) for x in(23,24) for y in(24,25)] if 0 else ()); return m,g,dict(blasco=(7,6),gimnasio=(15,9),centro=(23,8),casa1=(10,21),casa2=(20,26),ruta102=(29,17))
def C_():
    WA=F([((16,17),[(2,5)]),((18,20),[(2,6)]),((21,22),[(2,6)]),((23,24),[(2,8)]),((25,27),[(3,11)]),((4,5),[(22,26)]),((6,7),[(21,26)])])
    CAM=F([((6,8),[(6,7)]),((9,9),[(6,7),(14,16)]),((10,10),[(5,9),(13,16)]),((11,11),[(0,3),(5,17)]),((12,12),[(0,19)]),((13,13),[(3,9),(12,20)]),((14,14),[(13,17),(19,21)]),((15,15),[(14,17),(20,25)]),((16,16),[(14,16),(21,27)]),((17,17),[(14,29)]),((18,18),[(14,20),(23,29)]),((19,19),[(14,18)]),((20,20),[(14,17)]),((21,21),[(9,16)]),((22,22),[(9,15)]),((23,23),[(12,15)]),((24,24),[(14,16)]),((25,26),[(15,17)]),((27,27),[(15,21)])])
    g=dict(Mama=(19,16),Gimnasio=(12,13),Caballero=(20,10),Chico=(13,26),Ball1=(27,5),Ball2=(2,26))
    m=hace(WA,CAM,bos(((14,15),[(0,1),(6,7)]),((16,29),[(0,1)]),((20,21),[(26,27)])),[en(*BL),en(*GI),en('l_centro2',40,10,20),en('h32',20,24,14),en('h12',27,20,26)],
      [(8,15),(8,14),(20,3),(23,20),(27,20),(8,19),(18,19),(25,20),(13,25)],
      FIJ+[('cartel',18,20) if 0 else ('cartel',13,17),('banca',21,9) if 0 else ('banca',21,10),('mata_v',20,10) if 0 else ('mata_v',23,10),('jardin',20,20) if 0 else ('rosa',18,21),('valla3',25,26),('rosa',24,27) if 0 else ('amarilla',27,27),('banca',12,24) if 0 else ('roca',18,15),('jardin_v',17,15) if 0 else ('violetas',17,15),('rosa',19,9),('amarilla',27,16) if 0 else ('mata_r',28,16),('violeta',22,13),('rosa',27,9),('roca',28,19),('tocon',21,19),('roca2',14,27) if 0 else ('roca',14,26)],
      [('mar_r',3,24),('mar2',5,27),('mar_a',9,27),('nenufar',3,19),('nenufar',4,19),('nenufar',5,22),('nenufar',10,26),('nenufar',7,26),('nenufar',4,17),('nenufar',24,5),('nenufar',25,7),('mar_r2',22,7)],g,huerto=[(x,y) for x in(26,27) for y in(23,24)],firme={(27,8),(27,7)} if 0 else {(x,8) for x in range(24,28)}); return m,g,dict(blasco=(7,6),gimnasio=(15,9),centro=(10,21),casa1=(24,15),casa2=(20,27),ruta102=(29,17))
T_=[('A','El lago en medio, con isla y casas en las dos orillas',A),('B','El Centro en alto, con escalera y mirador',B),('C','El Centro junto al lago, las casas al este',C_)]
if __name__=='__main__':
    import petalburg_sketch_2 as petalia2; im=[('Boceto 2 (el de antes)',petalia2.boceto().im.convert('RGB'))]
    for n,t,f in T_:
        m,g,pu=f(); v=llega(m,(0,11)); print('==',n,'mal',m.mal); print('  no llega',[k for k,q in (pu|g).items() if q not in v])
        es=[(x,y) for y in range(10,14) for x in range(0,15)]+[(15,y) for y in range(9,18)]+[(16,10),(16,11)]+[(x,17) for x in range(15,28)]+[(26,16),(26,15),(7,6),(7,7),(7,8),(7,9)]; print('  escena tapada',[q for q in es if not m.pasa(*q)],'rodeos',(6,11) in llega(m,(0,11),{(4,y) for y in range(10,14)}),(12,12) in llega(m,(0,11),{(8,y) for y in range(10,14)}))
        medidas(m,pueblo=True); im.append((f'{n}  {t}',m.im.convert('RGB')))
    fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); o=Image.new('RGB',(12+2*972,2*1012+8),'#14161c'); d=ImageDraw.Draw(o)
    im=im[1:]+im[:1]
    for i,(t,b) in enumerate(im): X,Y=12+i%2*972,8+i//2*1012; d.text((X,Y+4),t,font=fo(28),fill='#ffd24a' if i<3 else '#9aa0ab'); o.paste(b.resize((960,960),0),(X,Y+46))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/petalia_distribuciones.png')
