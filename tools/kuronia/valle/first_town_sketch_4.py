"""The first town, sketch 4 (Noom, 28 Dec 2026: "una villa relativamente grande ... que se note que vive una cantidad mediana grande de
personas, unas 6 casas y extenso ... aplica clima y paleta ... nuestro tema sera de mitos, origen, tiempo, espacio, por lo que en cada mapa
debemos dar indicios"). A town of our own in a cold north: six houses on a street that widens into a square, a pond, pines all around, and
on the terrace above the houses a ring of old standing stones around a flat one: a sundial nobody remembers raising. That ring is the only
ordered thing on the map (GUIA_MAPEO.md, 3 and 10). The cold look is a palette of its own (frio(), cold_palette.json), not a filter."""
import sys,colorsys
from petalburg_alternatives import *
import nature_standard as ns
import scipy.ndimage as nd
W,H=40,30; F=lambda d:F_(d,W,H)
PUERTAS=dict(jugador=(6,14),rival=(17,13),tercera=(27,9),cuarta=(35,12),quinta=(9,23),sexta=(19,24)); SALIDA=(30,0)
CASAS=[('a','jugador',22),('b','rival',22),('verde','tercera',28),('rosa','cuarta',32),('escaso_azul','quinta',16),('escaso_rojo','sexta',18)]
RAIZ={k:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{k}.png').convert('RGBA') for k,_,_ in CASAS}
WA=F([((18,19),[(26,33)]),((20,21),[(24,33)]),((22,23),[(23,31)]),((24,25),[(23,28)])])
ALT=F([((0,4),[(0,18)]),((5,6),[(0,15)]),((7,8),[(0,12)])])
ESC=[(11,7,2)]
CAM=F([((0,2),[(30,31)]),((3,5),[(30,32)]),((6,8),[(29,31)]),((9,9),[(28,32)]),((10,10),[(11,12),(25,33)]),((11,11),[(11,12),(25,34)]),((12,12),[(11,12),(23,33)]),((13,13),[(11,13),(22,28),(31,36)]),((14,14),[(11,19),(21,36)]),((15,15),[(5,14),(16,30)]),((16,16),[(6,13),(15,24)]),
       ((17,17),[(12,22)]),((18,19),[(13,20)]),((20,21),[(14,19)]),((22,22),[(15,20)]),((23,23),[(16,21)]),((24,24),[(9,17)]),((25,25),[(8,21)]),((26,26),[(14,21)]),((5,6),[(7,12)])])
gente=dict(Vecina=(22,15),Pescador=(23,19),Nino=(14,18),Abuelo=(8,5),Leñador=(32,14),Chica=(12,25),Cartero=(26,12))
USO=F([((10,15),[(3,10)]),((9,14),[(15,21)]),((5,10),[(25,29)]),((8,13),[(33,37)]),((19,25),[(7,12)]),((20,26),[(17,22)]),((0,6),[(2,12)])])
ANILLO=[(3,1),(9,1),(2,3),(10,3)]      # the standing stones, in pairs across the flat one
def casa_(k,donde,xp):
    b=RAIZ[k]; x,y=PUERTAS[donde]; return (b,x*16+8-xp,(y+2)*16)
def casa(k,donde,xp):
    b=RAIZ[k]; x,y=PUERTAS[donde]; return (b,x*16+8-xp,(y+1)*16)
def tono(x,y):
    X,Y=x//2,y//2; return np.sin(X*1.1+Y*.7+1)+np.sin(Y*1.3-X*.6+2)+np.sin(X*2.3+Y*2.9)>.1
def frio(m):
    """The north's palette, color by color (Noom: "quita el filtro y actualiza la paleta haciendo un nuevo tileset"): every color of the
    standard's nature that this map uses gets its cold one, a GBA color (five bits a channel), and the table is kept in
    cold_palette.json for the town's own tileset. The houses keep their colors: they have their own palettes."""
    import json
    a=np.asarray(m.im.convert('RGB')).copy(); casa=np.zeros(a.shape[:2],bool)
    for b,px,py in m.casas:
        al=np.asarray(b)[...,3]>0; y0=py-b.height+16 if 0 else None
    for b,px,py in [casa_(*c) for c in CASAS]:
        al=np.asarray(b)[...,3]>0; h,w=al.shape; y0=py-h; casa[max(0,y0):y0+h,px:px+w]|=al[max(0,-y0):,:][:casa[max(0,y0):y0+h,px:px+w].shape[0],:casa[max(0,y0):y0+h,px:px+w].shape[1]]
    tabla={}
    for c in np.unique(a[~casa].reshape(-1,3),axis=0):
        r,g,bl=(int(v)/255 for v in c); h,s_,v=colorsys.rgb_to_hsv(r,g,bl); H_=h*360
        if 65<=H_<=175: h,s_,v=(H_+26)/360,s_*.70,v*.97; k='verde'           # grass and trees: spruce, a little grey
        elif 15<=H_<65 and s_<.62: s_,v=s_*.50,v*.98; k='tierra'             # earth and rock: toward slate
        elif 175<H_<=250: h,s_,v=(H_+4)/360,s_*.86,v*.93; k='agua'           # water: steel
        else: k='igual'
        n=tuple(min(248,int(round(x*255/8))*8) for x in colorsys.hsv_to_rgb(h,s_,v)); tabla[tuple(int(x) for x in c)]=(n,k)
    o=a.copy()
    for c,(n,k) in tabla.items(): o[(a==np.array(c,np.uint8)).all(-1)&~casa]=n
    json.dump([dict(de=list(c),a=list(n),clase=k) for c,(n,k) in sorted(tabla.items())],open('/home/claude/pokeemeraldTest/tools/kuronia/valle/cold_palette.json','w'),indent=0)
    print('paleta fria:',len(tabla),'colores de naturaleza;',len({n for n,_ in tabla.values()}),'tras pasarlos a GBA'); return Image.fromarray(o)
def boceto():
    cam=CAM.copy(); cam&=~nd.binary_dilation(WA,np.ones((3,3)),2)
    cam[15:17,17:21]=False      # an island of grass in the square: the old pine and the flat stone at its foot, on the line that goes up to the ring
    cerca=nd.binary_dilation(cam,np.ones((3,3)),1)|nd.binary_dilation(WA,np.ones((3,3)),1)|USO|nd.binary_dilation(ALT,np.ones((3,3)),1)&~ALT; cerca[7:10,0:13]=1; B=~cerca; B[:,:2]=1; B[:,W-2:]=1; B[H-3:]=1; B[:2]|=~nd.binary_dilation(cam,np.ones((1,5)))[:2]
    B[0:7,2:13]=0
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H) and (x*7+y*3)%7]      # one in seven is a pine instead
    I=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H) and not (x*7+y*3)%7]
    I+=[(18,16),(13,11),(24,6),(33,5),(36,15),(14,21),(35,17),(7,20),(22,27)]
    C=[('aguja',x,y) for x,y in ANILLO]+[('rocon',6,2),('rocon',19,15),('lena',2,13),('lena',6,22),('maceta',37,12),('cartel',33,3),('cartel',15,13),('roca',13,9),('roca2',23,17),('amarilla',10,17),('rosa',5,5),('cartel',9,17),
       ('banca',21,19),('valla3',5,17),('lena',14,10),('jardin_v',22,10),('mata_r',35,15),('valla3',6,23),('jardin',7,27),('valla3',12,27),('barril',21,25),('rosa',14,12),('rosa',15,12),('amarilla',3,15),('mata_v',16,27)]
    return ns.Mundo(W,H,tierra=~WA,alturas=[ALT],escaleras=ESC,camino=cam,casas=[casa(*c) for c in CASAS],arboles=G,pinos=I,cosas=C,tono=tono,libre=set(gente.values()),mar=[('nenufar',28,20),('nenufar',26,23),('nenufar',30,21),('mar_r',29,19),('mar_r',25,24)]).hazlo()
if __name__=='__main__':
    m=boceto(); print('mal puesto',m.mal); v=llega(m,(30,1)); fr={k:(x,y+1) for k,(x,y) in PUERTAS.items()}
    print({k:q in v for k,q in (fr|gente|dict(anillo=(6,5))).items()})
    walk=np.array([[m.pasa(x,y) for x in range(W)] for y in range(H)]); vistas={(x,y):100*walk[max(0,y-5):y+5,max(0,x-7):x+8].sum()//150 for x,y in v}
    peor=max(vistas,key=vistas.get); print('vista con mas suelo pisable:',peor,vistas[peor],'%; media',sum(vistas.values())//len(vistas),'%')
    try: medidas(m,pueblo=True)
    except Exception as e: print('medidas',e)
    im=frio(m); im.save('/tmp/m/pueblo4.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    k=2; o=Image.new('RGB',(12+W*16*k+12,60+H*16*k+2*(274+40)+16),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Primer pueblo, boceto 4',font=fo(34),fill='#ffd24a'); o.paste(im.resize((W*16*k,H*16*k),0),(12,60))
    vis=[('Al entrar por el norte',(30,5)),('Puerta del jugador',fr['jugador']),('La plaza',(20,15)),('Las piedras de la terraza',(7,5)),('Orilla del estanque',(22,21)),('Las casas del sur',(14,24))]
    for i,(t,(x,y)) in enumerate(vis):
        X=12+i%3*(412+10); Y=60+H*16*k+12+i//3*314; c=Image.new('RGB',(240,160),(20,30,24)); c.paste(im.crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); dd=ImageDraw.Draw(c); dd.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill='white',outline='black')
        d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(c.resize((412,274),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_boceto_4.png')
