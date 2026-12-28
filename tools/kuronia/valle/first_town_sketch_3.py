"""The first town, sketch 3: the same plan as the second, smaller (Noom: "muy grande a mi parecer"). 22 x 19 cells: the map measures what
its three houses ask and no more."""
import sys
from petalburg_alternatives import *
import nature_standard as ns
import scipy.ndimage as nd
from cherry_island_sketch_2 import rizo
W,H=25,20; DX=2; F=lambda d:F_([(r,[(a+DX if a else 0,b+DX) for a,b in c]) for r,c in d],W,H)      # the plan was drawn two cells to the left: the wood needs that margin
PUERTAS=dict(jugador=(4+DX,5),rival=(15+DX,6),vecino=(4+DX,14)); CASAS=[('a','jugador',False),('b','rival',False),('verde','vecino',False)]
WA=F([((11,12),[(14,18)]),((13,14),[(13,18)]),((15,16),[(12,16)])])
ALT=F([((0,6),[(0,10)]),((7,9),[(0,8)])])
ESC=[(7+DX,8,2)]
CAM=F([((0,2),[(12,13)]),((3,5),[(11,13)]),((6,6),[(3,8),(11,14)]),((7,7),[(3,8),(11,16)]),((8,8),[(10,16)]),((9,9),[(9,13)]),((10,10),[(8,12)]),((11,11),[(7,11)]),((12,12),[(7,10)]),((13,13),[(7,9)]),((14,14),[(7,9)]),((15,16),[(3,8)])])      # every arm two rows deep: a single row is not drawn
gente=dict(Vecina=(11+DX,9),Pescador=(13+DX,10),Nino=(8+DX,13))
USO=F([((1,6),[(1,9)]),((2,7),[(14,20)]),((10,16),[(1,6)])])       # the houses' own ground
RAIZ={k:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{k}.png').convert('RGBA') for k in ('a','b','verde')}; XP=dict(a=22,b=22,verde=35)
def casa(k,donde,espejo):
    """Littleroot's own houses (Noom: "usa las casas que estabamos usando en villa raiz"), the door's cell the lowest row of the picture"""
    b=RAIZ[k]; xp=XP[k]; x,y=PUERTAS[donde]
    if espejo: b=b.transpose(0); xp=b.width-xp
    return (b,x*16+8-xp,(y+1)*16)
def tono(x,y):
    X,Y=x//2,y//2; return np.sin(X*1.1+Y*.7+1)+np.sin(Y*1.3-X*.6+2)+np.sin(X*2.3+Y*2.9)>.1
def boceto():
    cam=CAM.copy(); cam&=~nd.binary_dilation(WA,np.ones((3,3)),2)
    cerca=nd.binary_dilation(cam,np.ones((3,3)),1)|nd.binary_dilation(WA,np.ones((3,3)),2)|USO|nd.binary_dilation(ALT,np.ones((3,3)),1)&~ALT; cerca[8:11,2:11]=1; B=~cerca; B[:,:2]=1; B[:,W-2:]=1; B[H-3:]=1; B[:2]|=~nd.binary_dilation(cam,np.ones((1,5)))[:2]
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H)]
    I=[(11+DX,4),(10+DX,15),(20+DX,9),(2,9)]
    C=[(n,x+DX,y) for n,x,y in [('lena',1,4),('valla2',1,6),('cartel',9,16),('valla2',19,7),('roca',9,7),('mata_r',10,13),('rosa',1,13),('amarilla',1,12),('rosa',18,15),('mata_v',10,16)]]
    return ns.Mundo(W,H,tierra=~WA,alturas=[ALT],escaleras=ESC,camino=cam,casas=[casa(*c) for c in CASAS],arboles=G,pinos=I,cosas=C,tono=tono,libre=set(gente.values()),mar=[('nenufar',16+DX,12),('nenufar',14+DX,14),('nenufar',15+DX,16),('mar_r',17+DX,13)]).hazlo()
if __name__=='__main__':
    m=boceto(); print('mal puesto',m.mal); v=llega(m,(12+DX,1)); fr={k:(x,y+1) for k,(x,y) in PUERTAS.items()}
    print({k:q in v for k,q in (fr|gente).items()})
    walk=np.array([[m.pasa(x,y) for x in range(W)] for y in range(H)]); vistas={(x,y):100*walk[max(0,y-5):y+5,max(0,x-7):x+8].sum()//150 for x,y in v}
    peor=max(vistas,key=vistas.get); print('vista con mas suelo pisable:',peor,vistas[peor],'%; media',sum(vistas.values())//len(vistas),'%')
    try: medidas(m,pueblo=True)
    except Exception as e: print('medidas',e)
    im=m.im.convert('RGB'); im.save('/tmp/m/pueblo3.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    k=3; o=Image.new('RGB',(12+W*16*k+12,60+H*16*k+2*(229+40)+16),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Primer pueblo, boceto 3',font=fo(34),fill='#ffd24a'); o.paste(im.resize((W*16*k,H*16*k),0),(12,60))
    vis=[('Al entrar por el norte',(12+DX,3)),('Puerta del jugador',fr['jugador']),('Puerta del rival',fr['rival']),('Puerta del vecino',fr['vecino']),('Orilla del estanque',(12+DX,10)),('Plaza',(10+DX,9))]
    for i,(t,(x,y)) in enumerate(vis):
        X=12+i%3*(344+8); Y=60+H*16*k+12+i//3*269; c=Image.new('RGB',(240,160),(20,30,24)); c.paste(im.crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); dd=ImageDraw.Draw(c); dd.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill='white',outline='black')
        d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(c.resize((344,229),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_boceto_3.png')
