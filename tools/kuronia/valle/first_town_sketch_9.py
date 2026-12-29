"""The first town, sketch 9: one author from end to end (Noom on the eighth: "esos no son sus arboles de Magiscarf"). The wood is now
Magiscarf's own trees, cut from his sheet (arboles_m()): his round ones in two tones around the town (his tall ones cover three rows more and hid the
southern houses), the snowed ones on the terrace of the old stones, his small ones where the standard had thin pines. The houses are his timbered ones and two of his domed ones.
The game's logic (what blocks, what is reached, the measures) still comes from the standard's trees, which stand on the same cells; only the
picture of each tree is his. The cold palette is not applied to his trees: their snow is his."""
import sys,colorsys
from petalburg_alternatives import *
import nature_standard as ns
import scipy.ndimage as nd
W,H=40,32; F=lambda d:F_(d,W,H)
PUERTAS=dict(jugador=(4,17),rival=(17,13),tercera=(23,8),cuarta=(34,10),quinta=(10,26),sexta=(35,27)); SALIDA=(28,0)
CASAS=[('m_mad5','jugador',40),('m_roj5','rival',40),('m_domo_v2','tercera',72),('m_mad5','cuarta',40),('m_mad7','quinta',56),('m_domo_a2','sexta',72)]
RAIZ={k:ED[k].convert('RGBA') for k,_,_ in CASAS}
WA=F([((16,17),[(28,31)]),((18,19),[(25,31)]),((20,21),[(24,30)]),((22,23),[(26,29)])])      # shores step every two rows, a cell or two each time
ALT=F([((0,1),[(0,19)]),((2,3),[(0,17)]),((4,5),[(0,15)]),((6,9),[(0,12)])])      # one wall, from the west edge to the north one
ESC=[(8,8,2)]      # in the wall, not at its end: rock on both sides of the steps
FRENTE={k:(x,y+1) for k,(x,y) in PUERTAS.items()}
SENDAS=[[(28,0),(28,4),(27,8),(25,11)],[FRENTE['tercera'],(24,10),(25,11)],[FRENTE['cuarta'],(31,13),(28,11),(25,11)],[(25,11),(21,13),(18,15)],[FRENTE['rival'],(17,14),(18,15)],
        [(8,11),(9,14),(10,17)],[FRENTE['jugador'],(7,19),(10,17),(14,16),(18,15)],[(18,15),(17,18),(18,21)],[(18,21),(15,23),(12,26),FRENTE['quinta']],[(18,21),(21,24),(24,27),(29,28),FRENTE['sexta']],[(8,7),(8,5),(6,5)]]
def camino():
    """trodden ground between the doors: each line is walked cell by cell stamping two cells, three now and then, a cell aside now and
    then; a pad three wide in front of every door; where the lines meet it opens by itself. What is not two cells deep is taken away,
    because it would not be drawn."""
    r=np.random.default_rng(7); c=np.zeros((H,W),bool)
    for senda in SENDAS:
        for (x0,y0),(x1,y1) in zip(senda,senda[1:]):
            n=max(1,abs(x1-x0),abs(y1-y0)); ancho=2; lado=0
            for i in range(n+1):
                if i%3==0: ancho=2+(r.random()<.12); lado=int(r.integers(-1,1)) if 1<i<n-1 and r.random()<.6 else 0
                x=x0+round((x1-x0)*i/n); y=y0+round((y1-y0)*i/n); c[max(0,y+lado):y+lado+ancho,max(0,x+lado):x+lado+ancho]=True
    for x,y in FRENTE.values(): c[y:y+2,x-1:x+2]=True
    return nd.binary_opening(c,np.ones((2,2)))
CAM=camino()
gente=dict(Vecina=(19,15),Pescador=(22,21),Nino=(17,18),Abuelo=(6,4),Leñador=(31,13),Chica=(13,28),Cartero=(26,12))
USO=F([((0,5),[(2,11)])])
for k_,d_,xp_ in CASAS:      # each house's own ground: a cell at each side and one row in front
    (x_,y_),w_=PUERTAS[d_],ED[k_].width//16; x0_=x_-xp_//16; USO[max(0,y_-8):y_+2,max(0,x0_-1):x0_+w_+1]=True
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
    r.append(('casas de otro autor',sum(1 for k,_,_ in CASAS if not k.startswith('m_')),0,''))
    cara=ALT&~np.roll(ALT,-1,0); tapada=sum(1 for y,x in zip(*np.nonzero(cara)) for ax,ay in m.arboles+m.pinos if abs(ax-x)<=1 and y-2<=ay<=y+5 and x>1)
    r.append(('arboles sobre la cara de la pared',tapada,0,''))
    r.append(('orilla recta mas larga',recta(WA),8,'')); r.append(('pared recta mas larga',recta(ALT),14,'')); r.append(('adornos que no cupieron',len([q for q in m.mal if q[0]!='pino']),0,str([q for q in m.mal if q[0]!='pino'])))
    for t,n,tope,d in r: print('bien' if n<=tope else 'MAL ',t+':',n,'(hasta',str(tope)+')',d)
    return all(n<=tope for _,n,tope,_ in r)
DESEO=[('lena',1,14),('valla3',1,19),('cartel',6,18),                    # the player's: firewood, a fence
       ('lena',19,10),('cartel',13,13),('maceta',18,12),                    # the rival's
       ('jardin_v',25,6),('valla3',19,8),                                   # the green one: a bed of herbs
       ('maceta',36,10),('valla2',36,12),('tocon',37,8),                    # the pink one
       ('lena',4,24),('jardin',10,23),('valla3',4,27),                      # the blue one of the south: a kitchen garden
       ('barril',36,26),('valla3',35,28),('jardin_v',29,25),                # the red one of the south: herbs and a fence
       ('banca',21,23),('rocon3',4,11),('mata_r',6,12),('mata',12,20),('roca',22,18),('mata_v',27,15),('mata_r',33,14),('tocon',14,7),('mata',13,9),('roca2',15,8),('cartel',30,3),('rocon3',23,14),('roca',12,13),('roca2',16,18),('roca',26,14),('tocon',19,26)]
FAMILIAS=[('rosa',3,3,3,1),('amarilla',12,15,3,1),('violetas',23,17,2,1),('rosa',30,14,3,1),('amarilla',26,26,2,-1),('rosa',14,24,2,1),('violetas',21,10,2,1),('rosa',16,9,2,1)]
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
HOJA=Image.open('/home/claude/pokeemeraldTest/tools/kuronia/tilesets/magiscarf/tileset_ver3.png').convert('RGBA')
_h=np.array(HOJA); _h[...,3]=np.asarray(ns.P_)[...,3]; HOJA=Image.fromarray(_h)      # his colors as they are, without the sheet's checkered ground (the painter already knows which cells it is)
def arboles_m():
    """his trees, by where they are on his sheet (cells of 16): big ones 4 wide from row 17, round ones from row 13"""
    def corta(c,y0,y1):
        a=np.array(HOJA.crop((c*16,y0,c*16+64,y1))); ys,xs=np.nonzero(a[...,3]>0); return Image.fromarray(a[ys.min():ys.max()+1])
    g=lambda c:corta(c,276,390); r=lambda c:corta(c,206,268); p=lambda c:corta(c,146,198)
    return dict(alto=g(32),r_claro=r(32),r_oscuro=r(36),r_nieve=r(40),r_nieve2=r(44),p_claro=p(32),p_oscuro=p(36),p_nieve=p(40))
def viste(base,G,I):
    """his tree's picture where each of the standard's trees stands: the big ones on their two cells, the round ones on one"""
    A=arboles_m(); o=base.convert('RGBA'); cosas=[]
    for x,y in G:
        k=('r_nieve' if (x+y)%4 else 'r_nieve2') if ALT[min(H-1,y),min(W-1,x)] else ('r_oscuro' if tono(x,y) else 'r_claro'); cosas.append((y,A[k],x*16-A[k].width//2,(y+1)*16-A[k].height))      # his round tree, the size of the standard's
    for x,y in I:
        k='p_nieve' if ALT[y,x] else ('p_oscuro' if tono(x,y) else 'p_claro'); cosas.append((y,A[k],x*16+8-A[k].width//2,(y+1)*16-A[k].height))      # his small one where a thin pine stood
    for _,im,px,py in sorted(cosas,key=lambda q:q[0]): o.alpha_composite(im,(max(-im.width+1,px),py)) if py>-im.height else None
    return o.convert('RGB')
def boceto(extra=None,desnudo=False):
    global CAMF
    cam=CAM&~nd.binary_dilation(WA,np.ones((3,3)),2)&~(nd.binary_dilation(ALT,np.ones((3,3)),1)&~ALT); cam=nd.binary_opening(cam,np.ones((2,2)))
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
    global ARB_G,ARB_I
    ARB_G,ARB_I=list(G),list(I)
    if desnudo: G,I=[],[]
    return ns.Mundo(W,H,tierra=~WA,alturas=[ALT],escaleras=ESC,camino=cam,casas=[casa(*c) for c in CASAS],arboles=G,pinos=I,cosas=C,tono=tono,libre=set(gente.values()),flores=.6,mar=[('nenufar',28,18),('nenufar',26,21),('nenufar',28,19),('mar_r',29,20),('mar_r',27,22)]).hazlo()
if __name__=='__main__':
    extra,falta=coloca(boceto()); m=boceto(extra); print('mal puesto',m.mal,'sin sitio',falta); v=llega(m,(28,1)); fr={k:(x,y+1) for k,(x,y) in PUERTAS.items()}
    print({k:q in v for k,q in (fr|gente|dict(anillo=(6,5))).items()})
    coteja(m,v)
    try: medidas(m,pueblo=True)
    except Exception as e: print('medidas',e)
    malos={(q[1],q[2]) for q in m.mal if q[0]=='pino'}; G_,I_=list(ARB_G),[q for q in ARB_I if q not in malos]; im=viste(frio(boceto(extra,True)),G_,I_); im.save('/tmp/m/pueblo9.png'); fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    k=2; o=Image.new('RGB',(12+W*16*k+12,60+H*16*k+2*(274+40)+16),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Primer pueblo, boceto 9',font=fo(34),fill='#ffd24a'); o.paste(im.resize((W*16*k,H*16*k),0),(12,60))
    vis=[('Al entrar por el norte',(28,5)),('Puerta del jugador',fr['jugador']),('Donde se abre la calle',(19,14)),('La escalera y la pared',(9,10)),('El banco del estanque',(21,22)),('La casa del sureste',fr['sexta'])]
    for i,(t,(x,y)) in enumerate(vis):
        X=12+i%3*(412+10); Y=60+H*16*k+12+i//3*314; c=Image.new('RGB',(240,160),(20,30,24)); c.paste(im.crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); dd=ImageDraw.Draw(c); dd.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill='white',outline='black')
        d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(c.resize((412,274),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_boceto_9.png')
