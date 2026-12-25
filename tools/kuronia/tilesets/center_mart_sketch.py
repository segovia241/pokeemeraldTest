"""Pokémon Center with the shop inside, as in Black 2 / White 2: three layouts. Pieces: oldale_interiors.py's, plus Pablus94's laboratory and living-room sheets (pablus94/).
The nurse stays at (7,2), the player at (7,4) and the stairs at (1,2),(2,2): the healing scene and the warps depend on them. Run from the root of the repository."""
import sys; sys.path[:0]=['tools/kuronia/tilesets','/tmp/kt']
from oldale_interiors import *
_l=Image.open('tools/kuronia/tilesets/pablus94/laboratorio_interior.png').convert('RGBA'); SL=np.array(_l.resize((160,128),0)).astype(int)
def L(x0,y0,x1,y1,**k):
    q=SL[y0:y1,x0:x1].copy(); a=q[...,3]; q[...,3]=np.where(a<30,0,np.where(a<200,80,255)); return juego(trim(q),**(k or dict(gL=.84,gC=1.0,dL=0,ta=0,tb=3)))
N=dict(vitrina=L(48,55,96,96),mesa=L(0,65,48,96),alto=L(32,16,48,64),bote=L(50,32,62,48),taburete=L(97,85,111,96))
EXP=X['bajab']                       # the low table with a glass top
def zona(z,x0,x1,pared,suelo,y1=None):
    """the shop's own wall and floor inside the room"""
    o=z.o
    for x in range(x0,x1):
        t=z.top[x]; o[t*16:t*16+32,x*16:x*16+16]=pared[:,:16,:3]
        for y in range(t+2,y1 or z.bot[x]): o[y*16:y*16+16,x*16:x*16+16]=suelo(1,y)
        sombra(o,x*16,t*16+32,x*16+16,t*16+37)
    t=z.top[x0]; o[t*16:t*16+32,x0*16-1:x0*16+1]=TIN
    if x1==z.w: o[z.top[-1]*16:z.bot[-1]*16,-1]=TIN
    for y in range(z.h):
        if z.top[-1]<=y<z.bot[-1] and y==z.bot[-1]-1 and not y1: o[y*16+15,x0*16:]=TIN
def comun(z,logo=True,cajon=(4,10),escalera=True):
    if logo: put(z.o,LOGO,5*16,5*16-4)
    z.cuelga(X['mapita'],3.1,.2); z.cuelga(Y['pantalla'],7,.35); escalera and z.pon(Y['sube'],0,2,3); z.pon(Y['cura'],5,2,2,1,dy=-3)
    for x in cajon: z.pon(L_['cajon'],x,2)
    z.pon(C['planta'],3,2); z.pon(C['felpudo'],6,8,2,choca=False); z.pon(C['planta'],0,8)
def balls(z,x,y,n=2,s=8):
    for i in range(n): z.encima(C['ball'],x*16+3+i*(16+s-8),y*16-5)
def sofa(z,x,y):
    z.alf(C['alfroja'],x,y,4,3); z.pon(Y['rojo_i'],x,y+2,1,2); z.pon(Y['rojo_d'],x+3,y+2,1,2); z.pon(D['mesita'],x+1,y,2); z.pon(X['libro'],x+1,y,2,dy=-9,choca=False)
def v1(pared=None,suelo=None,escalera=True):
    """20 x 9: the shop on the right of the entrance, its counter in line with the nurse's"""
    z=Sala([0]*20,[9]*20,pared if pared is not None else WC,suelo or baldosa(8,12),TIN)
    if pared is None: zona(z,12,20,WM,ajedrez(-4,-12))
    comun(z,escalera=escalera); z.pon(larga(7),4,3,7); z.pon(X['flor'],4,3,dy=-11,choca=False); z.pon(Y['caja'],9,3,dy=-9,choca=False)
    z.cuelga(Y['anuncio'],14.0,.3); z.pon(larga(5),12,3,5); z.pon(Y['caja'],12,3,dy=-9,choca=False); z.pon(Y['caja'],14,3,dy=-9,choca=False); z.pon(N['vitrina'],17,3,3)
    z.pon(Y['estanteV'],14,6,2); z.pon(Y['estanteO'],17,6,2); z.pon(EXP,14,8,2); balls(z,14,8); z.pon(Y['vende'],19,8); z.pon(C['planta'],18,8)
    e=5 if escalera else 2; z.pon(L_['lib1'],0,e); z.pon(L_['lib2'],1,e); z.pon(Y['rojo'],9,7,2); z.pon(C['planta'],11,8); return z,[('kuronia/nurse',7,2),('kuronia/clerk_m',13,2),('kuronia/clerk_f',15,2),('kuronia/gentleman',3,5),('kuronia/lass',13,4,1),('kuronia/youngster',17,8,2),('kuronia/nate',7,4,1)]
def v2():
    """20 x 10: the shop in its own nook, a step lower, with an L-shaped counter and the goods along the wall"""
    z=Sala([0]*12+[1]*8,[9]*12+[10]*8,WC,baldosa(8,12),TIN); zona(z,12,20,WM,ajedrez(-4,-12)); comun(z)
    z.pon(larga(7),4,3,7); z.pon(X['flor'],4,3,dy=-11,choca=False); z.pon(Y['caja'],9,3,dy=-9,choca=False)
    z.pon(N['vitrina'],12,3,3); z.pon(Y['frio'],15,2,2); z.pon(Y['surtido'],17,2,2); z.pon(Y['vende'],19,2)
    q=nine(Y['blanco'],16,16*5+3,9); z.pon(q,17,8,1,5); z.pon(Y['caja'],17,5,dy=-1,choca=False); z.pon(Y['caja'],17,7,dy=-1,choca=False)
    z.pon(Y['estanteV'],13,6,2); z.pon(EXP,13,8,2); balls(z,13,8); z.pon(C['planta'],12,9); z.pon(C['planta'],19,9)
    z.pon(L_['lib1'],0,5); z.pon(L_['lib2'],1,5); z.pon(Y['rojo'],9,7,2); z.pon(C['planta'],11,8); return z,[('kuronia/nurse',7,2),('kuronia/clerk_m',18,5,2),('kuronia/clerk_f',18,7,2),('kuronia/gentleman',3,5),('kuronia/lass',16,5,2,True),('kuronia/youngster',14,4,1),('kuronia/nate',7,4,1)]
def v3():
    """17 x 9: almost one screen; one long counter for the nurse and the shop, and the goods below it"""
    z=Sala([0]*17,[9]*17,WC,baldosa(8,12),TIN); zona(z,11,17,WM,ajedrez(-4,-12)); comun(z,cajon=(4,10))
    z.pon(larga(13),4,3,13); z.pon(X['flor'],4,3,dy=-11,choca=False)
    for x in(9,11,14): z.pon(Y['caja'],x,3,dy=-9,choca=False)
    z.cuelga(Y['anuncio'],13.1,.3)
    z.pon(Y['estanteV'],12,6,2); z.pon(Y['estanteO'],15,6,2); z.pon(EXP,12,8,2); balls(z,12,8); z.pon(Y['vende'],15,8); z.pon(C['planta'],16,8)
    z.pon(L_['lib1'],0,5); z.pon(L_['lib2'],1,5); z.pon(Y['rojo'],2,8,2); return z,[('kuronia/nurse',7,2),('kuronia/clerk_m',12,2),('kuronia/clerk_f',15,2),('kuronia/gentleman',3,5),('kuronia/lass',12,4,1),('kuronia/youngster',10,7),('kuronia/nate',7,4,1)]
def libre(k,z,g):
    f={(x,y) for x in range(z.w) for y in range(z.h)}-z.solid; v=set(); t=[(7,8)]
    while t:
        p=t.pop()
        if p in v or p not in f: continue
        v.add(p); t+=[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
    print(k,z.w,'x',z.h,'aislado',sorted(f-v),'en mueble',[q[:3] for q in g if tuple(q[1:3]) in z.solid])
if __name__=='__main__':
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); s=3; T=[(v1,'1  Tienda a la derecha, mostrador en línea (20 x 9)'),(v2,'2  Tienda en su rincón, mostrador vertical (20 x 10)'),(v3,'3  Compacta, un solo mostrador largo (17 x 9)')]
    o=Image.new('RGB',(1000,1640),'#15171c'); d=ImageDraw.Draw(o); y=14
    for f,t in T:
        z,g=f(); libre(f.__name__,z,g); i=Image.fromarray(z.imagen(g).astype('uint8')); i=i.resize((i.width*s,i.height*s),0); d.text((20,y),t,font=F,fill='#7fe3b0'); o.paste(i,(20,y+38)); y+=i.height+62
    o.crop((0,0,1000,y)).save('previews/mapa/centro_con_tienda_boceto.png')
