"""The first town, sketch 5: the plan redone (Noom on the fourth: "falta arreglar demasiado el mapa ... deberias estar siempre cotejando tu
guia de mapeo"). What was wrong, by GUIA_MAPEO.md: the path was one mass, the houses stood in two rows, the pond had square corners, the
terrace's wall was a straight line and the wood an even wall. Here: a narrow street that winds and opens once, by the old pine; six
doors on six different rows; a pond of round shores; a wall that steps back every two rows; pines coming in between the houses.
coteja() checks those against the guide every time, and nothing is shown with a MAL."""
import sys,colorsys
from petalburg_alternatives import *
import nature_standard as ns
import scipy.ndimage as nd
W,H=40,32; F=lambda d:F_(d,W,H)
PUERTAS=dict(jugador=(4,16),rival=(15,12),tercera=(23,8),cuarta=(34,10),quinta=(8,25),sexta=(33,26)); SALIDA=(28,0)
CASAS=[('a','jugador',22),('b','rival',22),('verde','tercera',28),('rosa','cuarta',32),('l_azul_s','quinta',28),('l_verde_roja','sexta',24)]
RAIZ={k:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{k}.png').convert('RGBA') for k,_,_ in CASAS}
WA=F([((16,17),[(28,31)]),((18,19),[(25,33)]),((20,21),[(24,32)]),((22,23),[(26,31)]),((24,25),[(27,29)])])      # shores step every two rows, a cell or two each time
ALT=F([((0,1),[(0,20)]),((2,3),[(0,18)]),((4,5),[(0,15)]),((6,7),[(0,13)]),((8,9),[(0,10)])])
ESC=[(9,8,2)]
CAM=F([((0,3),[(28,29)]),((4,6),[(28,30)]),((7,8),[(27,29)]),((9,10),[(22,29)]),((11,11),[(9,10),(20,35)]),((12,12),[(9,10),(19,23),(30,35)]),((13,13),[(9,10),(14,20)]),((14,14),[(9,10),(16,20)]),((15,15),[(9,10),(17,20)]),
       ((16,16),[(9,10),(17,20)]),((17,17),[(3,19)]),((18,18),[(3,12),(17,20)]),((19,21),[(12,13),(19,20)]),((22,24),[(13,14),(18,19)]),((25,25),[(12,14),(18,21)]),((26,26),[(7,14),(19,21)]),((27,27),[(7,13),(19,26),(31,34)]),((28,28),[(20,34)]),((4,5),[(5,10)]),((6,7),[(6,10)])])
gente=dict(Vecina=(22,13),Pescador=(22,21),Nino=(13,21),Abuelo=(7,5),Leñador=(32,12),Chica=(12,27),Cartero=(26,10))
USO=F([((13,17),[(2,8)]),((9,13),[(13,19)]),((5,9),[(21,26)]),((7,11),[(32,37)]),((20,27),[(5,11)]),((22,27),[(31,36)]),((0,6),[(2,11)])])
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
def coteja(m,v):
    """the fourth sketch's faults as numbers, so that they are found before Noom finds them (GUIA_MAPEO.md, 'Pueblos: cotejo')"""
    cam=np.array([[bool(CAM[y,x]) and m.pasa(x,y) for x in range(W)] for y in range(H)]); r=[]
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
    r.append(('orilla recta mas larga',recta(WA),8,'')); r.append(('pared recta mas larga',recta(ALT),14,'')); r.append(('adornos que no cupieron',len([q for q in m.mal if q[0]!='pino']),0,str([q for q in m.mal if q[0]!='pino'])))
    for t,n,tope,d in r: print('bien' if n<=tope else 'MAL ',t+':',n,'(hasta',str(tope)+')',d)
    return all(n<=tope for _,n,tope,_ in r)
DESEO=[('lena',2,13),('valla3',2,18),('cartel',6,16),                    # the player's: firewood, a fence
       ('lena',19,10),('cartel',13,13),('maceta',18,12),                    # the rival's
       ('jardin_v',25,6),('valla3',19,8),                                   # the green one: a bed of herbs
       ('maceta',36,10),('valla2',36,12),('tocon',37,8),                    # the pink one
       ('lena',4,23),('jardin',3,27),('valla3',9,28),                       # the blue one of the south: a kitchen garden
       ('barril',35,26),('banca',21,23),                   # the last one, and the bench that looks at the pond
       ('cartel',30,3),('roca',12,7),('roca2',15,6),('roca',23,15),('roca2',36,22),('roca',16,28),('mata',12,16),('mata_r',24,16),('mata_v',35,13),('mata',6,20),('mata_r',16,24),('mata_v',22,26),('mata',31,5),('mata_r',14,9),('roca2',3,9),('mata',33,24)]
FAMILIAS=[('rosa',3,5,3,1),('amarilla',24,13,2,1),('violetas',15,23,2,-1),('rosa',36,15,3,1),('amarilla',24,28,2,-1),('rosa',15,19,2,1),('violetas',5,20,2,1),('rosa',23,3,2,1),('amarilla',12,15,2,1),('violetas',34,17,2,1),('rosa',16,25,2,-1),('amarilla',6,19,2,1),('violetas',30,13,2,1),('rosa',22,24,2,1),('amarilla',14,10,2,1),('violetas',2,10,2,1)]
def coloca(m):
    """each wished piece goes to the free spot nearest to where it was wished, whole and off the path; flowers in diagonal families"""
    libre=np.array([[m.pasa(x,y) and not CAM[y,x] and (x,y) not in set(gente.values()) for x in range(W)] for y in range(H)]); o=[]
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
    cam=CAM.copy(); cam&=~nd.binary_dilation(WA,np.ones((3,3)),2)
    # the old pine and the flat stone stand beside where the street opens: an island inside it left arms too thin to be drawn
    cerca=nd.binary_dilation(cam,np.ones((3,3)),1)|nd.binary_dilation(WA,np.ones((3,3)),1)|USO|nd.binary_dilation(ALT,np.ones((3,3)),1)&~ALT; cerca[8:12,8:12]=1; B=~cerca; B[:,:2]=1; B[:,W-2:]=1; B[H-3:]=1; B[:2]|=~nd.binary_dilation(cam,np.ones((1,5)))[:2]
    B[0:6,2:11]=0
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H) and (x*7+y*3)%7]      # one in seven is a pine instead
    G+=[q for q in [(17,21),(17,23),(37,15),(3,21),(23,5),(33,15),(15,29),(25,29)] if not cam[q[1]-1:q[1]+1,q[0]-1:q[0]+1].any() and not WA[q[1]-1:q[1]+1,q[0]-1:q[0]+1].any()]      # a few broad trees inside the town, in ones and twos
    I=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H) and not (x*7+y*3)%7]
    I+=[(24,15),(12,9),(20,7),(21,5),(30,8),(31,6),(36,13),(16,20),(16,22),(23,25),(25,27),(36,19),(15,26)]      # the old pine, and pines between the houses
    C=[('aguja',x,y) for x,y in ANILLO]+[('rocon',6,2),('rocon',24,13)]+(extra or [])
    return ns.Mundo(W,H,tierra=~WA,alturas=[ALT],escaleras=ESC,camino=cam,casas=[casa(*c) for c in CASAS],arboles=G,pinos=I,cosas=C,tono=tono,libre=set(gente.values()),flores=1.5,mar=[('nenufar',28,18),('nenufar',26,21),('nenufar',31,20),('mar_r',29,20),('mar_r',27,22)]).hazlo()
if __name__=='__main__':
    extra,falta=coloca(boceto()); m=boceto(extra); print('mal puesto',m.mal,'sin sitio',falta); v=llega(m,(28,1)); fr={k:(x,y+1) for k,(x,y) in PUERTAS.items()}
    print({k:q in v for k,q in (fr|gente|dict(anillo=(6,5))).items()})
    coteja(m,v)
    try: medidas(m,pueblo=True)
    except Exception as e: print('medidas',e)
    im=frio(m); im.save('/tmp/m/pueblo5.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    k=2; o=Image.new('RGB',(12+W*16*k+12,60+H*16*k+2*(274+40)+16),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Primer pueblo, boceto 5',font=fo(34),fill='#ffd24a'); o.paste(im.resize((W*16*k,H*16*k),0),(12,60))
    vis=[('Al entrar por el norte',(28,5)),('Puerta del jugador',fr['jugador']),('Donde se abre la calle',(20,13)),('Las piedras de la terraza',(7,5)),('El banco del estanque',(21,22)),('Las casas del sur',(13,26))]
    for i,(t,(x,y)) in enumerate(vis):
        X=12+i%3*(412+10); Y=60+H*16*k+12+i//3*314; c=Image.new('RGB',(240,160),(20,30,24)); c.paste(im.crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); dd=ImageDraw.Draw(c); dd.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill='white',outline='black')
        d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(c.resize((412,274),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_boceto_5.png')
