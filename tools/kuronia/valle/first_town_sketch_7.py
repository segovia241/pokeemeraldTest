"""The first town, sketch 7: the sixth's plan in the standard's sketching system (Noom, 28 Dec 2026: "utiliza el otro sistema"), which has
the wall of rock, the stairs and the guide's measures, with what people built taken from Ikarus so that fewer sources are mixed: the six
houses (three models), the old tree where the street opens, the benches and the signs (exported by tools/kuronia/tilesets/first_town.py
to houses/ik_*.png). The ground, the rock, the water and the wood are the standard's, as in the six maps of the game."""
import sys,colorsys
from petalburg_alternatives import *
import nature_standard as ns
import scipy.ndimage as nd
W,H=40,32; F=lambda d:F_(d,W,H)
PUERTAS=dict(jugador=(4,17),rival=(15,12),tercera=(23,8),cuarta=(34,10),quinta=(8,25),sexta=(33,26)); SALIDA=(28,0)
CASAS=[('ik_house','jugador',24),('ik_house','rival',24),('ik_green','tercera',24),('ik_straw','cuarta',24),('ik_straw','quinta',24),('ik_green','sexta',24)]
RAIZ={k:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{k}.png').convert('RGBA') for k,_,_ in CASAS}
WA=F([((16,17),[(28,31)]),((18,19),[(25,33)]),((20,21),[(24,32)]),((22,23),[(26,30)])])      # shores step every two rows, a cell or two each time
ALT=F([((0,1),[(0,19)]),((2,3),[(0,17)]),((4,5),[(0,15)]),((6,9),[(0,12)])])      # one wall, from the west edge to the north one
ESC=[(8,8,2)]      # in the wall, not at its end: rock on both sides of the steps
PORCHE={d for k,d,_ in CASAS if k=='ik_green'}      # the green cottage's lowest row is a porch under its door
FRENTE={k:(x,y+(2 if k in PORCHE else 1)) for k,(x,y) in PUERTAS.items()}
SENDAS=[[(28,0),(28,4),(27,8),(25,11)],[FRENTE['tercera'],(24,10),(25,11)],[FRENTE['cuarta'],(31,13),(28,11),(25,11)],[(25,11),(21,13),(18,15)],[FRENTE['rival'],(17,14),(18,15)],
        [(8,11),(9,14),(10,17)],[FRENTE['jugador'],(7,19),(10,17),(14,16),(18,15)],[(18,15),(17,18),(18,21)],[(18,21),(15,23),(12,26),FRENTE['quinta']],[(18,21),(21,24),(24,27),(29,28),FRENTE['sexta']],[(8,7),(8,5),(6,5)]]
def camino():
    """trodden ground between the doors: each line is walked cell by cell stamping two cells, three now and then, a cell aside now and
    then; a pad three wide in front of every door; where the lines meet it opens by itself. What is not two cells deep is taken away,
    because it would not be drawn."""
    r=np.random.default_rng(7); c=np.zeros((H,W),bool)
    for senda in SENDAS:
        for (x0,y0),(x1,y1) in zip(senda,senda[1:]):
            n=max(abs(x1-x0),abs(y1-y0)); ancho=2; lado=0
            for i in range(n+1):
                if i%3==0: ancho=2+(r.random()<.12); lado=int(r.integers(-1,1)) if 1<i<n-1 and r.random()<.6 else 0
                x=x0+round((x1-x0)*i/n); y=y0+round((y1-y0)*i/n); c[max(0,y+lado):y+lado+ancho,max(0,x+lado):x+lado+ancho]=True
    for x,y in FRENTE.values(): c[y:y+2,x-1:x+2]=True
    return nd.binary_opening(c,np.ones((2,2)))
CAM=camino()
gente=dict(Vecina=(19,15),Pescador=(22,21),Nino=(17,17),Abuelo=(6,4),Leñador=(31,13),Chica=(11,27),Cartero=(26,12))
VIEJO=(21,18)      # the old tree's lowest row, its left cell: three cells wide, four high
USO=F([((15,19),[(20,24)]),((14,18),[(2,8)]),((9,13),[(13,19)]),((5,9),[(21,25)]),((7,11),[(32,36)]),((22,26),[(6,10)]),((23,27),[(31,36)]),((0,5),[(2,11)])])
ANILLO=[(3,1),(9,1),(2,3),(10,3)]      # the standing stones, in pairs across the flat one
def casa_(k,donde,xp):
    b=RAIZ[k]; x,y=PUERTAS[donde]; return (b,x*16+8-xp,(y+2)*16)
def casa(k,donde,xp):
    b=RAIZ[k]; x,y=PUERTAS[donde]; return (b,x*16+8-xp,(y+(2 if donde in PORCHE else 1))*16)
def casa_vieja(k,donde,xp):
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
def coteja(m,v):
    """the fourth sketch's faults as numbers, so that they are found before Noom finds them (GUIA_MAPEO.md, 'Pueblos: cotejo')"""
    cam=CAMF; r=[]
    cv={p:100*cam[max(0,p[1]-5):p[1]+5,max(0,p[0]-7):p[0]+8].sum()//150 for p in v}; peor=max(cv,key=cv.get); r.append(('camino en la vista que mas tiene, %',cv[peor],45,str(peor)))
    ys=sorted(y for _,y in PUERTAS.values()); r.append(('puertas en la misma fila (pares)',sum(1 for a,b in zip(ys,ys[1:]) if a==b),0,str(ys)))
    xs=sorted(x for x,_ in PUERTAS.values()); r.append(('puertas en la misma columna (pares)',sum(1 for a,b in zip(xs,xs[1:]) if a==b),0,str(xs)))
    def recta(M):
        b=0
        for A in (M,M.T):
            for y in range(1,A.shape[0]):
                e=A[y]!=A[y-1]; n=0
                for x in range(A.shape[1]):
                    n=n+1 if e[x] else 0; b=max(b,n)
        return b
    lab,n=nd.label(cam); r.append(('trozos de camino (el de la terraza va aparte)',n,2,''))
    r.append(('puertas sin camino delante',sum(1 for x,y in FRENTE.values() if not cam[y,x]),0,''))
    r.append(('casillas de camino sin dos de fondo',int((cam&~nd.binary_opening(cam,np.ones((2,2)))).sum()),0,''))
    r.append(('borde recto mas largo del camino',recta(cam),7,''))
    r.append(('casas de otro estilo',sum(1 for k,_,_ in CASAS if k.startswith('l_') or k.startswith('h')),0,''))
    cara=ALT&~np.roll(ALT,-1,0); tapada=sum(1 for y,x in zip(*np.nonzero(cara)) for ax,ay in m.arboles+m.pinos if abs(ax-x)<=1 and y-2<=ay<=y+5 and x>1)
    r.append(('arboles sobre la cara de la pared',tapada,0,''))
    r.append(('orilla recta mas larga',recta(WA),8,'')); r.append(('pared recta mas larga',recta(ALT),14,'')); r.append(('adornos que no cupieron',len([q for q in m.mal if q[0]!='pino']),0,str([q for q in m.mal if q[0]!='pino'])))
    for t,n,tope,d in r: print('bien' if n<=tope else 'MAL ',t+':',n,'(hasta',str(tope)+')',d)
    return all(n<=tope for _,n,tope,_ in r)
DESEO=[('lena',1,14),('valla3',1,19),('ik_cartel',6,18),                    # the player's: firewood, a fence
       ('lena',19,10),('ik_cartel',13,13),('maceta',18,12),                    # the rival's
       ('jardin_v',25,6),('valla3',19,8),                                   # the green one: a bed of herbs
       ('maceta',36,10),('valla2',36,12),('tocon',37,8),                    # the pink one
       ('lena',4,24),('jardin',10,23),('valla3',4,27),                      # the blue one of the south: a kitchen garden
       ('barril',36,26),('valla3',35,28),('jardin_v',29,25),                # the red one of the south: herbs and a fence
       ('ik_banco',21,23),('ik_banco',27,13),('rocon3',4,11),('mata_r',6,12),('mata',12,20),('roca',22,18),('mata_v',27,15),('mata_r',33,14),('tocon',14,7),('mata',13,9),('roca2',15,8),('ik_cartel',30,3),('rocon3',23,14),('roca',12,13),('roca2',16,18),('roca',26,14),('tocon',19,26)]
FAMILIAS=[('rosa',3,3,3,1),('amarilla',12,15,3,1),('violetas',23,17,2,1),('rosa',30,14,3,1),('amarilla',26,26,2,-1),('rosa',14,24,2,1),('violetas',21,10,2,1),('rosa',16,9,2,1)]
for n_,f_ in (('ik_banco','bench'),('ik_cartel','sign')): ns.PIEZAS[n_]=Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/ik_{f_}.png').convert('RGBA')
def coloca(m):
    """each wished piece goes to the free spot nearest to where it was wished, whole and off the path; flowers in diagonal families"""
    orilla=nd.binary_dilation(WA,np.ones((3,3)),2)|(nd.binary_dilation(ALT,np.ones((3,3)),1)&~nd.binary_erosion(ALT,np.ones((3,3)),1))
    libre=np.array([[m.pasa(x,y) and not orilla[y,x] and not CAMF[y,x] and (x,y) not in set(gente.values()) for x in range(W)] for y in range(H)]); o=[]
    def cabe(x,y,w,h): return 0<=x and x+w<=W and y-1>=0 and y+h<=H and libre[y-1:y+h,x:x+w].all()
    def pon(k,x,y,r=3):
        w,h=(max(1,-(-v//16)) for v in ns.PIEZAS[k].size)
        for d in range(r+1):
            for dy in range(-d,d+1):
                for dx in range(-d,d+1):
                    if max(abs(dx),abs(dy))==d and cabe(x+dx,y+dy,w,h): libre[y+dy-1:y+dy+h,x+dx:x+dx+w]=False; o.append((k,x+dx,y+dy)); return True
        return False
    falta=[q for q in DESEO if not pon(*q)]
    for k,x,y,n,d in FAMILIAS:
        for i in range(n): pon(k,x+i,y+i*d,1)
    return o,falta
def boceto(extra=None):
    global CAMF
    viejo=np.zeros((H,W),bool); viejo[VIEJO[1]-4:VIEJO[1]+2,VIEJO[0]-1:VIEJO[0]+4]=True
    cam=CAM&~viejo&~nd.binary_dilation(WA,np.ones((3,3)),2)&~(nd.binary_dilation(ALT,np.ones((3,3)),1)&~ALT); cam=nd.binary_opening(cam,np.ones((2,2)))
    cerca=nd.binary_dilation(cam,np.ones((1,3)),1)|nd.binary_dilation(WA,np.ones((3,3)),1)|USO;      # the wood comes down to the path's edge
    B=~cerca; B[:,:2]=1; B[:,W-2:]=1; B[H-3:]=1; B[:2]|=~nd.binary_dilation(cam,np.ones((1,5)))[:2]
    # nothing grows over the wall: no tree whose crown would cover its face from below, none hanging over it from above
    cara=ALT&~np.roll(ALT,-1,0); zona=np.zeros((H,W),bool)
    for y,x in zip(*np.nonzero(cara)): zona[max(0,y-3):y+6,max(0,x-1):x+2]=True
    lado=ALT&~np.roll(ALT,-1,1)
    for y,x in zip(*np.nonzero(lado)): zona[max(0,y-1):y+3,x:x+3]=True
    B&=~zona; B[0:6,2:11]=0
    CAMF=cam
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H) and (x*7+y*3)%9]      # one in nine is a pine instead
    I=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H) and not (x*7+y*3)%9]
    I+=[q for q in [(30,8),(31,6),(36,13),(13,19),(23,22),(36,19),(15,27),(27,25),(30,29)] if not zona[q[1],q[0]]]      # pines in ones and twos between the houses
    C=[('aguja',x,y) for x,y in ANILLO]+[('rocon',6,2),('rocon',0,10)]+(extra or [])
    return ns.Mundo(W,H,tierra=~WA,alturas=[ALT],escaleras=ESC,camino=cam,casas=[casa(*c) for c in CASAS]+[(Image.open('/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/ik_old_tree.png').convert('RGBA'),VIEJO[0]*16,(VIEJO[1]+1)*16)],arboles=G,pinos=I,cosas=C,tono=tono,libre=set(gente.values()),flores=.6,mar=[('nenufar',28,18),('nenufar',26,21),('nenufar',31,20),('mar_r',29,20),('mar_r',27,22)]).hazlo()
if __name__=='__main__':
    extra,falta=coloca(boceto()); m=boceto(extra); print('mal puesto',m.mal,'sin sitio',falta); v=llega(m,(28,1)); fr=dict(FRENTE)
    print({k:q in v for k,q in (fr|gente|dict(anillo=(6,5))).items()})
    coteja(m,v)
    try: medidas(m,pueblo=True)
    except Exception as e: print('medidas',e)
    im=frio(m); im.save('/tmp/m/pueblo7.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    k=2; o=Image.new('RGB',(12+W*16*k+12,60+H*16*k+2*(274+40)+16),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Primer pueblo, boceto 7',font=fo(34),fill='#ffd24a'); o.paste(im.resize((W*16*k,H*16*k),0),(12,60))
    vis=[('Al entrar por el norte',(28,5)),('Puerta del jugador',fr['jugador']),('Donde se abre la calle',(19,14)),('La escalera y la pared',(9,10)),('El banco del estanque',(21,22)),('La cabaña del sureste',fr['sexta'])]
    for i,(t,(x,y)) in enumerate(vis):
        X=12+i%3*(412+10); Y=60+H*16*k+12+i//3*314; c=Image.new('RGB',(240,160),(20,30,24)); c.paste(im.crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); dd=ImageDraw.Draw(c); dd.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill='white',outline='black')
        d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(c.resize((412,274),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_boceto_7.png')
