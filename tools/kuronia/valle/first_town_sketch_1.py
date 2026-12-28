"""The first town of the new region, sketch 1 (Noom, 28 Dec 2026: "haz un pueblo con 3 casas bien hecho, en una esta el rival, tu ve como
organizas"). A plan of our own: three houses around a bend of the path, a pond with a bench to look at it from, one way out to the north.
Made looking from where the player stands (GUIA_MAPEO.md): the sheet shows the screen from each door and from the way out."""
import sys
from petalburg_alternatives import *
import nature_standard as ns
W,H=26,24; F=lambda d:F_(d,W,H)
PUERTAS=dict(jugador=(6,8),rival=(18,9),vecino=(7,17)); SALIDA=(12,0)
WA=F([((13,13),[(17,20)]),((14,16),[(16,21)]),((17,18),[(17,21)]),((19,19),[(18,20)])])
CAM=F([((0,8),[(12,13)]),((9,9),[(5,14)]),((10,10),[(5,19)]),((11,12),[(11,12)]),((13,14),[(11,14)]),((15,17),[(11,12)]),((18,19),[(6,12)])])      # every stretch two cells wide
BOS=F([((0,1),[(0,10),(15,25)]),((2,3),[(0,3),(22,25)]),((4,21),[(0,1),(24,25)]),((22,23),[(0,25)]),((20,21),[(2,5),(14,23)]),((18,19),[(2,3)])])
CASAS=[('h13','jugador',False),('h16','rival',True),('h19','vecino',False)]
gente=dict(Vecina=(10,11),Pescador=(15,15),Nino=(5,12))
def casa(k,donde,espejo):
    b=P_(k); xp=PUERTA[k]; x,y=PUERTAS[donde]
    if espejo: b=b.transpose(0); xp=b.width-xp
    return (b,x*16+8-xp,(y+1)*16-b.height+16*0)
def boceto():
    casas=[]
    for k,d,e in CASAS:
        b,x,y=casa(k,d,e); casas.append((b,x,(PUERTAS[d][1]+1)*16))
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(BOS[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H)]
    I=[(3,5),(21,5),(15,4),(19,3),(4,15),(13,19),(6,20),(3,11),(23,11)]
    C=[('cartel',14,5),('tocon',16,2),('rosa',17,4),('mata_v',9,2),('roca',10,4),('valla2',3,11),('rosa',3,16),('mata_r',4,19),('cartel',14,7),('cartel',10,16),('banca',13,15),('lena',3,8),('valla2',20,10),('tocon',22,10),
       ('mata_r',9,12),('rosa',8,11),('mata_v',4,12),('tronco',3,13),('mata',21,7),('rosa',9,20),('roca',23,18),('violetas',9,21),('amarilla',10,13),('mata_r',15,3),('amarilla',13,17),('rosa',4,17)]
    return ns.Mundo(W,H,tierra=~WA,camino=CAM,casas=casas,arboles=G,pinos=I,cosas=C,tono=lambda x,y:(x+y)%7<3,libre=set(gente.values()),huerto=[],mar=[('nenufar',18,15),('nenufar',20,17),('nenufar',19,14),('mar_r',17,17)]).hazlo()
if __name__=='__main__':
    m=boceto(); print('mal puesto',m.mal); v=llega(m,(12,1)); fr={k:(x,y+1) for k,(x,y) in PUERTAS.items()}
    print({k:q in v for k,q in (fr|gente|dict(banca=(13,14))).items()})
    walk=np.array([[m.pasa(x,y) for x in range(W)] for y in range(H)]); vistas={(x,y):100*walk[max(0,y-5):y+5,max(0,x-7):x+8].sum()//150 for x,y in v}
    peor=max(vistas,key=vistas.get); print('vista con mas suelo pisable:',peor,vistas[peor],'%; media',sum(vistas.values())//len(vistas),'%')
    try: medidas(m,pueblo=True)
    except Exception as e: print('medidas',e)
    im=m.im.convert('RGB'); im.save('/tmp/m/pueblo1.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    k=3; o=Image.new('RGB',(12+W*16*k+12,60+H*16*k+2*(320+40)+16),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Primer pueblo, boceto 1',font=fo(34),fill='#ffd24a'); o.paste(im.resize((W*16*k,H*16*k),0),(12,60))
    vis=[('Al entrar por el norte',(12,3)),('Puerta del jugador',fr['jugador']),('Puerta del rival',fr['rival']),('Puerta del vecino',fr['vecino']),('Banco del estanque',(13,14)),('Centro del pueblo',(11,11))]
    for i,(t,(x,y)) in enumerate(vis):
        X=12+i%3*(480+12); Y=60+H*16*k+12+i//3*360; c=Image.new('RGB',(240,160),(20,30,24)); c.paste(im.crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); dd=ImageDraw.Draw(c); dd.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill='white',outline='black')
        d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(c.resize((480,320),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_boceto_1.png')
