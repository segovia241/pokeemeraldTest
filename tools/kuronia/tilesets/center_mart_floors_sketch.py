"""The Center with the shop on two floors: A, the shop upstairs (two rooms); B, the shop on a raised level of the same room. The way down, the open steps and the railing are drawn here."""
import sys; sys.path[:0]=['tools/kuronia/tilesets','/tmp/kt']
from center_mart_sketch import *
from center_mart_sketch import larga
BL=np.array((214,216,212.)); GR=np.array((150,152,158.)); OS=np.array((96,94,112.)); MD=np.array((176,120,92.)); MO=np.array((132,84,70.))
def baranda(z,x0,x1,y,alto=13):
    """railing along the lower edge of row y; the people behind it are covered by it"""
    w=(x1-x0)*16; q=np.zeros((alto,w,4)); q[:3,:]=[*MD,255]; q[0,:]=[*TIN,255]; q[3,:]=[*TIN,255]; q[1,:]=[*(MD*1.18).clip(0,255),255]
    for x in range(2,w-2,8): q[4:,x:x+3]=[*BL,255]; q[4:,x+2]=[*GR,255]; q[4:,x+3]=[*TIN,255]
    q[-1,:]=[*TIN,255]; z.items.append((q,x0*16,(y+1)*16-alto,True)); z.solid|={(x,y) for x in range(x0,x1)}
def baja(z,x,y,w=2,h=2):
    """opening in the floor with the steps going down"""
    q=np.zeros((h*16,w*16,4)); q[...,3]=255; q[...,:3]=TIN; n=h*16-6
    for i in range(n//5+1):
        k=1-i/(n//5+1)*.78; a=3+i*5; q[a:a+4,3:-3,:3]=GR*k; q[a:a+1,3:-3,:3]=BL*k
    q[-2:,:,:3]=TIN; q[:,:2,:3]=MD; q[:,-2:,:3]=MD; q[:,2,:3]=TIN; q[:,-3,:3]=TIN; put(z.o,q,x*16,(y-h+1)*16)
def escalones(z,x,y0,y1,w=2):
    """open steps from the raised level (row y0) to the lower floor (row y1)"""
    H=(y1-y0+1)*16; q=np.zeros((H,w*16,4)); q[...,3]=255
    for i in range(H):
        s=i%6; q[i,:,:3]=(BL if s<3 else GR*1.08 if s<5 else OS)*(1-.12*(1-i/H))
    for c in (slice(0,4),slice(-4,None)): q[:,c,:3]=MD; q[:,c.start if c.start==0 else -4,:3]=TIN
    q[:,3,:3]=TIN; q[:,-1,:3]=TIN; q[-1,:,:3]=TIN; put(z.o,q,x*16,y0*16)
def vende2(z,x):
    z.pon(larga(6),x,3,6); z.pon(Y['caja'],x+1,3,dy=-9,choca=False); z.pon(Y['caja'],x+4,3,dy=-9,choca=False)
    return [('kuronia/clerk_m',x+2,2),('kuronia/clerk_f',x+5,2)]
def a1():
    z=Sala([0]*15,[9]*15,WC,baldosa(8,12),TIN); comun(z); z.pon(larga(7),4,3,7); z.pon(X['flor'],4,3,dy=-11,choca=False); z.pon(Y['caja'],9,3,dy=-9,choca=False)
    z.pon(L_['lib1'],12,2); z.pon(L_['lib2'],13,2); z.pon(C['planta'],14,2); sofa(z,11,5); z.pon(L_['lib1'],0,5); z.pon(L_['lib2'],1,5); z.pon(C['planta'],14,8) if 0 else None
    return z,[('kuronia/nurse',7,2),('kuronia/gentleman',3,5),('kuronia/youngster',12,7,2),('kuronia/nate',7,4,1)]
def a2():
    z=Sala([0]*15,[9]*15,WM,ajedrez(-4,-12),TIN); baja(z,1,3); z.solid|={(0,3)} if 0 else set(); z.cuelga(Y['anuncio'],7.1,.3)
    g=vende2(z,5); z.pon(L_['cajon'],4,2); z.pon(N['vitrina'],12,2,3); z.pon(C['planta'],3,2); z.solid.add((3,3))
    z.pon(Y['estanteV'],5,6,2); z.pon(Y['estanteO'],8,6,2); z.pon(Y['estanteO'],5,8,2); z.pon(Y['estanteV'],8,8,2)
    z.pon(EXP,12,5,2); balls(z,12,5); z.pon(Y['frio'],0,6,2); z.pon(Y['vende'],2,6); z.pon(SF['azul'],12,8,2); z.pon(C['planta'],14,8); z.pon(C['planta'],0,8)
    return z,g+[('kuronia/lass',7,4,1),('kuronia/youngster',11,5,2,True),('kuronia/nate',2,4)]
def b():
    """20 x 11: the right side is two rows higher; six open steps join both levels"""
    z=Sala([0]*20,[11]*20,WC,baldosa(8,12),TIN); zona(z,12,20,WM,ajedrez(-4,-12),6); o=z.o
    o[96:128,12*16:]=np.tile(nivel(WC[:,:16,:3],k=.8,L=66,Ch=17),(1,8,1)); o[96:98,12*16:]=TIN; o[126:128,12*16:]=TIN; sombra(o,12*16,128,320,136,.78); o[32:128,12*16-1:12*16+1]=TIN; o[96:128,-1]=TIN
    z.solid|={(x,y) for x in range(12,20) for y in (6,7)}; put(o,LOGO,5*16,5*16-4)
    z.cuelga(X['mapita'],3.1,.2); z.cuelga(Y['pantalla'],7,.35); z.pon(Y['sube'],0,2,3); z.pon(Y['cura'],5,2,2,1,dy=-3); z.pon(C['planta'],3,2); z.pon(L_['cajon'],4,2); z.pon(L_['cajon'],10,2)
    z.pon(larga(7),4,3,7); z.pon(X['flor'],4,3,dy=-11,choca=False); z.pon(Y['caja'],9,3,dy=-9,choca=False); z.pon(C['felpudo'],6,10,2,choca=False)
    z.cuelga(Y['anuncio'],14.0,.3); z.pon(larga(5),12,3,5); z.pon(Y['caja'],12,3,dy=-9,choca=False); z.pon(Y['caja'],14,3,dy=-9,choca=False); z.pon(Y['frio'],17,2,2); z.pon(Y['vende'],19,2)
    escalones(z,13,6,7); z.solid-={(13,6),(14,6),(13,7),(14,7)}
    baranda(z,15,20,5); baranda(z,12,13,5); z.pon(EXP,18,4,2); balls(z,18,4)
    z.pon(L_['lib1'],16,8); z.pon(L_['lib2'],17,8); z.pon(Y['rojo'],16,10,2) if 0 else None; z.pon(D['mesita'],18,8,2) if 0 else None; z.pon(C['planta'],19,8); z.pon(Y['rojo'],17,10,2); z.pon(C['planta'],19,10)
    z.pon(L_['lib1'],0,6); z.pon(L_['lib2'],1,6); z.pon(Y['rojo'],1,10,2); z.pon(C['planta'],0,10); z.pon(C['planta'],11,10)
    return z,[('kuronia/nurse',7,2),('kuronia/clerk_m',13,2),('kuronia/clerk_f',15,2),('kuronia/lass',13,4,1),('kuronia/youngster',14,7,1),('kuronia/gentleman',3,6),('kuronia/nate',7,4,1)]
if __name__=='__main__':
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); s=3; T=[(a1,'A  Planta baja: el Centro (15 x 9)'),(a2,'A  Segundo piso: la tienda (15 x 9)'),(b,'B  Entreplanta: la tienda, en alto en la misma sala (20 x 11)')]
    o=Image.new('RGB',(1000,1800),'#15171c'); d=ImageDraw.Draw(o); y=14
    for f,t in T:
        z,g=f(); libre(f.__name__,z,g); i=Image.fromarray(z.imagen(g).clip(0,255).astype('uint8')); i=i.resize((i.width*s,i.height*s),0); d.text((20,y),t,font=F,fill='#7fe3b0'); o.paste(i,(20,y+38)); y+=i.height+62
    o.crop((0,0,1000,y)).save('previews/mapa/centro_dos_pisos_boceto.png')
