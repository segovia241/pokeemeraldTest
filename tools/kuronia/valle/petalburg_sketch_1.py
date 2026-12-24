"""Petalburg City with the standard: doors, scenes and exits of the game's own plan; the golden gym, two ponds and a park on the shore."""
from nature_three_maps import *
from PIL import ImageDraw,ImageFont
import colorsys
L_=Image.open('/home/claude/pokeemeraldTest/tools/kuronia/tilesets/lunamaddalena/random_tiles_reveangence.png').convert('RGBA'); L_=Image.fromarray(np.where(np.array(L_)[...,3:]>127,np.array(L_)|np.array([0,0,0,255],np.uint8),0).astype(np.uint8))
def apaga(b,s=.72,v=.95,h=None):
    a=np.array(b).astype(float)/255; o=a.copy()
    for c in np.unique(a[a[...,3]>0][:,:3],axis=0):
        H_,S_,V_=colorsys.rgb_to_hsv(*c)
        if S_>.5: o[(a[...,:3]==c).all(-1)&(a[...,3]>0),:3]=colorsys.hsv_to_rgb(H_ if h is None else h,S_*s,V_*v)
    return Image.fromarray((o*255).round().astype(np.uint8))
def gimnasio():
    """the middle of Luna Maddalena's mansion with a bay on each side; the doors of the bays become windows and the arch gets the double door"""
    o=Image.new('RGBA',(144,144)); ven=L_.crop((468,108,490,122)); pu=L_.crop((471,136,487,152)); cre=(228,229,212,255); mad=(92,60,42,255)
    for x0,px,vx in((511,0,515),(615,104,628)):
        b=L_.crop((x0,57,x0+40,152)); d=ImageDraw.Draw(b); X=vx-x0; d.rectangle((X-3,74,X+22,89),fill=cre); d.rectangle((X-3,90,X+22,94),fill=(150,118,70,255)); b.alpha_composite(ven,(X-1,74)); o.paste(b,(px,49))
    d=ImageDraw.Draw(o)
    for x in(0,143): d.line((x,50,x,143),fill=(104,66,38,255))
    for x in(0,104): d.line((x,49,x+39,49),fill=(150,98,30,255))
    d.rectangle((44,58,99,115),fill=mad); d.polygon([(72,46),(52,68),(92,68)],fill=mad); d.rectangle((44,116,99,143),fill=cre); d.rectangle((44,116,99,121),fill=(176,166,146,255)); d.rectangle((44,139,99,143),fill=(150,118,70,255))
    d.rectangle((52,123,91,143),fill=(150,146,122,255)); d.rectangle((55,126,88,143),fill=(70,44,30,255)); o.alpha_composite(pu.resize((16,17),0),(56,127)); o.alpha_composite(pu.transpose(0).resize((16,17),0),(72,127))
    o.alpha_composite(L_.crop((551,9,615,152)),(40,1))
    x,y=72,93; d.ellipse((x-9,y-9,x+8,y+8),fill=(60,36,24,255)); d.ellipse((x-8,y-8,x+7,y+7),fill=(238,232,214,255)); d.pieslice((x-8,y-8,x+7,y+7),180,360,fill=(196,72,56,255)); d.rectangle((x-8,y-1,x+7,y),fill=(60,36,24,255)); d.ellipse((x-3,y-3,x+2,y+2),fill=(238,232,214,255),outline=(60,36,24,255))
    return apaga(o,.86,.97)
ab=lambda n:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{n}.png').convert('RGBA')
def valla(n,c0=False,c1=False):
    o=Image.new('RGBA',(n*16,16))
    for i in range(n): o.paste(T(94 if i==0 else 96 if i==n-1 else 95,96),(i*16,0))
    return o
PIEZAS.update(jardin=T(99,69,3,2),jardin_a=T(99,71,3,2),jardin_v=T(99,67,3,2),maceta=T(102,69,1,2),maceta_a=T(102,71,1,2),banca=T(112,67,2,2),lena=T(106,95,2,2),barril=Image.fromarray(P_[93*16-3:95*16-3,110*16+4:111*16+8]),flores_c=T(104,69,2,2),valla2=valla(2),valla3=valla(3),valla4=valla(4),amarilla=T(109,71,1,2),amarillas=T(106,71,3,2))
W,H=30,30; F=lambda d:F_(d,W,H)
WA=F([((16,17),[(2,5)]),((18,20),[(2,6)]),((21,22),[(2,6)]),((23,24),[(2,8)]),((25,27),[(3,11)]),((4,5),[(23,26)]),((6,8),[(22,26)])])
CAM=F([((6,8),[(6,7)]),((9,9),[(6,7),(14,16)]),((10,10),[(5,9),(13,16)]),((11,11),[(0,3),(5,17)]),((12,12),[(0,18)]),((13,13),[(3,9),(12,16),(24,25)]),((14,15),[(12,15),(24,26)]),((16,16),[(14,16),(24,27)]),((17,17),[(15,29)]),((18,18),[(15,20),(23,29)]),((19,19),[(14,17)]),((20,20),[(14,16)]),((21,21),[(9,16)]),((22,22),[(9,15)]),((23,23),[(13,16)]),((24,24),[(15,17)]),((25,25),[(16,18)]),((26,26),[(16,21)]),((27,27),[(17,20)])])
BOS=F([((0,1),[(0,11),(18,29)]),((2,9),[(0,3)]),((2,15),[(28,29)]),((14,15),[(0,1)]),((14,15),[(6,7)]),((16,29),[(0,1)]),((28,29),[(0,29)]),((20,27),[(28,29)]),((20,21),[(26,27)]),((26,27),[(26,27)])])
gente=dict(Mama=(19,18),Gimnasio=(12,13),Caballero=(20,10),Chico=(13,26),Ball1=(27,6),Ball2=(2,26))
def petalia(gim=None,casas=None):
    casas=casas or [(apaga(L_.crop((201,331,271,410)),.72,.9),97,96),(gim or gimnasio(),176,144),(apaga(ab('l_azul_s'),.8,1.),138,336),(ab('escaso_centro'),288,273),(apaga(ab('l_verde_roja'),.8,.95),298,416),(ab('escaso_tienda'),386,208)]
    G=[(x,y) for y in range(1,H+1,2) for x in range(1,W+1,2) if all(BOS[d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H)]
    dep={(x-a,y-d) for x,y in G for a in(0,1) for d in(0,1)}
    I=[(8,15),(8,14),(20,3),(21,4),(8,19),(27,14),(25,19),(19,20),(4,3),(11,3)]
    C=[('cartel',17,10),('cartel',18,19),('cartel',8,9),('valla2',9,9),('valla2',4,9),('barril',9,6),('lena',4,6),('violetas',11,10),('banca',21,10),('amarilla',23,11),('jardin',21,19),('banca',13,24),('rosas',11,15) if 0 else ('rosas',16,14),('rocon3',12,23),('roca',21,8),('valla3',25,25),('maceta',18,17),('violeta',17,22),('rosa',17,21),('amarilla',12,24),('roca2',9,23),('rosa',24,26),('violeta',7,20),('jardin_a',11,23) if 0 else ('roca',14,27),('amarilla',10,8),('mata',5,10),('mata_r',17,20)]
    m=Mundo(W,H,tierra=~WA,camino=CAM,huerto=[(x,y) for x in(25,26,27) for y in(23,24)],casas=casas,arboles=G,pinos=I,cosas=C,tono=TONO,libre=set(gente.values()),mar=[('mar_r',3,24),('mar2',5,27),('mar_a',9,27),('nenufar',3,19),('nenufar',4,19),('nenufar',5,22),('nenufar',10,26),('nenufar',7,26),('nenufar',24,6),('nenufar',25,8),('mar_r2',23,8),('nenufar',4,17)],firme={(x,9) for x in range(24,27)}).hazlo(); return m
TONO=lambda x,y:fresco(x-30+MUNDO['A'][0],y-5+MUNDO['A'][1])
def llega(m,a,cierra=()):
    v={a}; pl=[a]
    while pl:
        x,y=pl.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q not in v and q not in cierra and m.pasa(*q): v.add(q); pl.append(q)
    return v
if __name__=='__main__':
    m=petalia(); print('mal puesto',m.mal); v=llega(m,(0,11))
    P_u=dict(blasco=(7,6),gimnasio=(15,9),casa1=(10,21),centro=(20,17),casa2=(20,26),tienda=(25,13),ruta102=(29,17),ruta104=(0,12)); print({k:q in v for k,q in (P_u|gente).items()})
    print('cierran: Scott',(6,11) not in llega(m,(0,11),{(4,y) for y in range(10,14)}),'gimnasio',(12,12) not in llega(m,(0,11),{(8,y) for y in range(10,14)}))
    esc=[(x,y) for y in range(10,14) for x in range(0,15)]+[(15,y) for y in range(9,18)]+[(16,10),(16,11)]+[(x,17) for x in range(15,28)]+[(26,16),(26,15),(27,15),(7,6),(7,7),(7,8),(7,9)]; print('escena tapada',[q for q in esc if not m.pasa(*q)])
    medidas(m,pueblo=True); im=m.im.convert('RGB'); im.save('/tmp/m/pet.png')
    from route102_heights import ruta102h
    r2,_=ruta102h(1); r2=r2.im.convert('RGB'); u=Image.new('RGB',(480+160,480),'#14161c'); u.paste(im,(0,0)); u.paste(r2.crop((0,0,160,400)),(480,80)); u.save('/tmp/m/pet_union.png')
    fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    o=Image.new('RGB',(1464,60+1440+2*(320+44)+20),'#14161c'); d=ImageDraw.Draw(o); d.text((12,12),'Ciudad Petalia, boceto 1',font=fo(34),fill='#ffd24a'); o.paste(im.resize((1440,1440),0),(12,60))
    V=[('Gimnasio de Norman',im,8,2),('Casa de Blasco y entrada oeste',im,0,3),('Centro y Tienda',im,15,8),('El banco del lago',im,5,18),('La casa del huerto',im,15,19),('Salida: sigue la Ruta 102',u,24,12)]
    for i,(t,b,x,y) in enumerate(V): X=12+i%3*484; Y=1508+i//3*364; d.text((X,Y),t,font=fo(20),fill='#7fe3b0'); o.paste(b.crop((x*16,y*16,x*16+240,y*16+160)).resize((472,315),0),(X,Y+28))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/petalia_boceto.png'); o.resize((1098,o.height*3//4)).save('/tmp/m/pb.png')
