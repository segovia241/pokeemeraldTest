"""The first town of the new region, sketch 2. Noom on the first: "ese no es el estilo que estabamos trabajando y esta muy simetrico, revisa
tu guia". So, by GUIA_MAPEO.md: the pond and a wall of rock come first; the path is trodden ground whose width never stops changing and
that turns in steps, with a square where the three ways meet; the houses are out of line, each on its own ground (one up on the terrace);
the way out is off the middle; and the wood is whatever is not within two cells of something one uses."""
import sys
from petalburg_alternatives import *
import nature_standard as ns
import scipy.ndimage as nd
from cherry_island_sketch_2 import rizo
W,H=30,26; F=lambda d:F_(d,W,H)
PUERTAS=dict(jugador=(6,7),rival=(22,8),vecino=(6,19)); CASAS=[('a','jugador',False),('b','rival',False),('verde','vecino',False)]
WA=F([((13,14),[(20,24)]),((15,16),[(18,24)]),((17,18),[(17,23)]),((19,20),[(16,21)])])
ALT=F([((0,6),[(0,14)]),((7,8),[(0,12)]),((9,10),[(0,10)])])
ESC=[(8,9,2)]
CAM=F([((0,3),[(19,20)]),((4,5),[(18,20)]),((6,6),[(18,21)]),((7,7),[(5,9),(18,21)]),((8,8),[(6,9),(17,22)]),((9,9),[(15,23)]),((10,10),[(13,22)]),((11,11),[(11,20)]),((12,12),[(8,18)]),((13,13),[(8,17)]),((14,14),[(9,16)]),((15,15),[(9,14)]),((16,16),[(10,13)]),((17,17),[(9,12)]),((18,18),[(9,11)]),((19,19),[(8,10)]),((20,20),[(5,9)])])
gente=dict(Vecina=(14,12),Pescador=(16,14),Nino=(11,18))
USO=F([((3,8),[(2,10)]),((4,9),[(21,25)]),((15,21),[(3,8)])])       # the houses' own ground
RAIZ={k:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{k}.png').convert('RGBA') for k in ('a','b','verde')}; XP=dict(a=22,b=22,verde=35)
def casa(k,donde,espejo):
    """Littleroot's own houses (Noom: "usa las casas que estabamos usando en villa raiz"), the door's cell the lowest row of the picture"""
    b=RAIZ[k]; xp=XP[k]; x,y=PUERTAS[donde]
    if espejo: b=b.transpose(0); xp=b.width-xp
    return (b,x*16+8-xp,y*16)
def tono(x,y):
    X,Y=x//2,y//2; return np.sin(X*1.1+Y*.7+1)+np.sin(Y*1.3-X*.6+2)+np.sin(X*2.3+Y*2.9)>.1
def boceto():
    cam=CAM.copy(); cam[9:21]=rizo(CAM,5,.3)[9:21]; cam&=~nd.binary_dilation(WA,np.ones((3,3)),2)
    cerca=nd.binary_dilation(cam,np.ones((3,3)),1)|nd.binary_dilation(WA,np.ones((3,3)),2)|USO|nd.binary_dilation(ALT,np.ones((3,3)),1)&~ALT; cerca[9:12,0:11]=1; B=~cerca
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H)]
    I=[(15,6),(16,4),(26,12),(14,17),(11,2),(6,13)]
    C=[('lena',2,5),('valla3',2,8),('cartel',17,4),('cartel',10,20),('valla3',3,21),('maceta',25,8),('rosa',2,19),('amarilla',2,16),('roca',9,22),
       ('roca',12,10),('roca2',16,8),('mata_v',23,10),('mata_r',13,17),('rosa',17,6)]
    return ns.Mundo(W,H,tierra=~WA,alturas=[ALT],escaleras=ESC,camino=cam,casas=[casa(*c) for c in CASAS],arboles=G,pinos=I,cosas=C,tono=tono,libre=set(gente.values()),mar=[('nenufar',21,15),('nenufar',19,18),('nenufar',22,17),('mar_r',20,19),('mar_r',23,14)]).hazlo()
if __name__=='__main__':
    m=boceto(); print('mal puesto',m.mal); v=llega(m,(19,1)); fr={k:(x,y+1) for k,(x,y) in PUERTAS.items()}
    print({k:q in v for k,q in (fr|gente).items()})
    walk=np.array([[m.pasa(x,y) for x in range(W)] for y in range(H)]); vistas={(x,y):100*walk[max(0,y-5):y+5,max(0,x-7):x+8].sum()//150 for x,y in v}
    peor=max(vistas,key=vistas.get); print('vista con mas suelo pisable:',peor,vistas[peor],'%; media',sum(vistas.values())//len(vistas),'%')
    try: medidas(m,pueblo=True)
    except Exception as e: print('medidas',e)
    im=m.im.convert('RGB'); im.save('/tmp/m/pueblo2.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    k=3; o=Image.new('RGB',(12+W*16*k+12,60+H*16*k+2*(320+40)+16),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Primer pueblo, boceto 2',font=fo(34),fill='#ffd24a'); o.paste(im.resize((W*16*k,H*16*k),0),(12,60))
    vis=[('Al entrar por el norte',(19,4)),('Puerta del jugador',fr['jugador']),('Puerta del rival',fr['rival']),('Puerta del vecino',fr['vecino']),('Banco del estanque',(15,15)),('Plaza',(13,12))]
    for i,(t,(x,y)) in enumerate(vis):
        X=12+i%3*(480+12); Y=60+H*16*k+12+i//3*360; c=Image.new('RGB',(240,160),(20,30,24)); c.paste(im.crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); dd=ImageDraw.Draw(c); dd.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill='white',outline='black')
        d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(c.resize((480,320),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_boceto_2.png')
