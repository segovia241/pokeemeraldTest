"""Petalburg City, sketch 2: the pieces Noom circled (dome gym, red Center, blue house) and no Mart; a pond garden where it stood."""
import petalburg_sketch_1 as p
from petalburg_alternatives import *
F=p.F
def boceto():
    p.CAM[:]=F([((6,8),[(6,7)]),((9,9),[(6,7),(14,16)]),((10,10),[(5,9),(13,16)]),((11,11),[(0,3),(5,17)]),((12,12),[(0,17)]),((13,13),[(3,9),(12,16)]),((14,15),[(12,15)]),((16,16),[(14,16)]),((17,17),[(15,29)]),((18,18),[(15,21),(24,29)]),((19,19),[(14,17)]),((20,20),[(14,16)]),((21,21),[(9,16)]),((22,22),[(9,15)]),((23,23),[(13,16)]),((24,24),[(15,17)]),((25,25),[(16,18)]),((26,26),[(16,21)]),((27,27),[(17,20)])])
    B=p.BOS.copy(); B[10:14,26:28]=1; B[0:2]=1
    casas=[pon_('h51',29,'casa'),pon_('h62',59,'gim'),pon_('h51',29,'uno',0,True),pon_('l_centro2',40,'cen'),pon_('h51',29,'dos')]
    G=[(x,y) for y in range(1,31,2) for x in range(1,31,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if a<30 and d<30)]
    I=[(8,15),(8,14),(20,3),(21,5),(8,19),(25,14),(25,20),(17,22),(4,3),(27,15),(11,3)]
    C=[('cartel',17,10),('cartel',18,19),('cartel',8,9),('valla3',9,9),('valla2',4,9),('mata_r',11,8),('barril',9,6),('lena',4,6),('banca',22,10),('jardin',21,13) if 0 else ('jardin_v',22,20),('banca',13,24),('valla3',25,25),('rosa',17,20),('violetas',9,8) if 0 else ('amarilla',10,8),('roca',14,27),('rosa',24,26),('mata_v',21,10),('mata_r',24,10),('rosa',25,10),('tocon',23,14),('roca',20,14),('mata_r',13,17),('rosa',7,20) if 0 else ('roca2',12,19),('mata_v',18,24),('rosa',24,22),('violeta',20,9)]
    return p.Mundo(30,30,tierra=~p.WA,camino=p.CAM,casas=casas,arboles=G,pinos=I,cosas=C,tono=p.TONO,libre=set(p.gente.values()),firme={(27,8),(27,9)},huerto=[(x,y) for x in(25,26,27) for y in(23,24)],mar=[('mar_r',3,24),('mar2',5,27),('mar_a',9,27),('nenufar',3,19),('nenufar',4,19),('nenufar',5,22),('nenufar',10,26),('nenufar',7,26),('nenufar',24,6),('nenufar',25,8),('mar_r2',23,8),('nenufar',4,17)]).hazlo()
if __name__=='__main__':
    m=boceto(); print('mal',m.mal); v=llega(m,(0,11)); print({k:q in v for k,q in (dict(blasco=(7,6),gimnasio=(15,9),casa1=(10,21),centro=(20,17),casa2=(20,26),ruta102=(29,17))|p.gente).items()})
    esc=[(x,y) for y in range(10,14) for x in range(0,15)]+[(15,y) for y in range(9,18)]+[(16,10),(16,11)]+[(x,17) for x in range(15,28)]+[(26,16),(26,15),(27,16),(7,6),(7,7),(7,8),(7,9)]; print('escena tapada',[q for q in esc if not m.pasa(*q)])
    print('rodeos',(6,11) in llega(m,(0,11),{(4,y) for y in range(10,14)}),(12,12) in llega(m,(0,11),{(8,y) for y in range(10,14)})); medidas(m,pueblo=True)
    im=m.im.convert('RGB'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    o=Image.new('RGB',(1464,60+1440+364+10),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Ciudad Petalia, boceto 2',font=fo(34),fill='#ffd24a'); o.paste(im.resize((1440,1440),0),(12,60))
    for i,(t,x,y) in enumerate([('Gimnasio y casa de Blasco',5,1),('Centro y jardín del estanque',15,8),('Casa junto al lago',4,14)]): X=12+i*484; d.text((X,1508),t,font=fo(20),fill='#7fe3b0'); o.paste(im.crop((x*16,y*16,x*16+240,y*16+160)).resize((472,315),0),(X,1536))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/petalia_boceto_2.png')
