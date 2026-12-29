"""Storyboard of a new animation for the giant form in battle (Noom, 29 Dec 2026: "bocetea una nueva animacion para el dynamax").
An idea of our own, eight panels of 240 x 160. The creature here is a stand-in shape drawn by this script: the game puts the battler's
own sprite there. What it needs of the GBA is said under each panel: the sprite enlarged by its affine matrix (up to double), its palette
tinted, one background layer scrolled, the screen shaken. Writes previews/menu/gigante_boceto.png."""
import math
from PIL import Image,ImageDraw,ImageFont
W,H=240,160; K=2; f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); ft=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
CIELO=((22,26,48),(46,40,84)); SUELO=(58,66,92); LUZ=(255,96,170); ORO=(255,214,120); BLANCO=(255,255,255)
def fondo(oscuro=0.,tinte=None):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; c=tuple(int((CIELO[0][i]*(1-t)+CIELO[1][i]*t)*(1-oscuro)) for i in range(3)); d.line((0,y,W,y),fill=c)
    d.ellipse((96,92,236,124),fill=tuple(int(v*(1-oscuro)) for v in SUELO)); d.ellipse((-20,128,120,170),fill=tuple(int(v*(1-oscuro)) for v in SUELO))
    if tinte: im=Image.blend(im,Image.new('RGB',(W,H),tinte),.25)
    return im
def criatura(d,cx,pie,s=1.,color=(96,170,150),borde=(30,60,60),luz=None):
    """a stand-in: a round body with two ears and a tail, of this script's own"""
    c=luz or color; b=luz or borde; w,h=int(34*s),int(40*s)
    d.polygon([(cx-w//2+4*s,pie-h+6*s),(cx-w//2-2*s,pie-h-10*s),(cx-w//4,pie-h+2*s)],fill=c,outline=b); d.polygon([(cx+w//2-4*s,pie-h+6*s),(cx+w//2+2*s,pie-h-10*s),(cx+w//4,pie-h+2*s)],fill=c,outline=b)
    d.polygon([(cx+w//2-2*s,pie-8*s),(cx+w//2+16*s,pie-18*s),(cx+w//2+8*s,pie-2*s)],fill=c,outline=b)
    d.ellipse((cx-w//2,pie-h,cx+w//2,pie),fill=c,outline=b)
    if not luz: d.ellipse((cx-8*s,pie-h+12*s,cx-3*s,pie-h+18*s),fill=(250,250,250)); d.ellipse((cx+3*s,pie-h+12*s,cx+8*s,pie-h+18*s),fill=(250,250,250))
def grieta(d,cx,pie,n,ancho):
    for i in range(n):
        a=-math.pi*(.15+.7*i/(max(1,n-1))); x=cx+math.cos(a)*ancho; y=pie+4-math.sin(a)*-6
        d.line((cx,pie+2,(cx+x)/2+(-1)**i*4,pie+5,x,y+6),fill=LUZ,width=2)
def aros(d,cx,pie,n,r0,dy):
    for i in range(n): r=r0+i*8; y=pie-i*dy; d.ellipse((cx-r,y-r//4,cx+r,y+r//4),outline=LUZ if i%2 else ORO,width=2)
def nubes(d,y,des=0,c=(120,40,90)):
    for i in range(-1,6):
        x=i*52+des%52; d.ellipse((x,y-10,x+60,y+12),fill=c); d.ellipse((x+22,y-16,x+70,y+6),fill=tuple(min(255,v+18) for v in c))
PASOS=[]
def paso(titulo,nota,pinta,**kw):
    im=fondo(**kw); d=ImageDraw.Draw(im); pinta(im,d); PASOS.append((titulo,nota,im))
CX,PIE=166,112
paso('1. El suelo se abre','Dos cuadros de temblor; la plataforma se agrieta con luz magenta (sprites de 8x8 en fila).',lambda im,d:(criatura(d,CX,PIE),grieta(d,CX,PIE,5,46)))
paso('2. La luz sube','Tres aros de luz suben desde el suelo y pasan por delante y por detras; el fondo se oscurece un tercio.',lambda im,d:(aros(d,CX,PIE,3,26,14),criatura(d,CX,PIE)),oscuro=.3)
paso('3. Se vuelve luz','Su paleta se funde a blanco rosado en 16 cuadros; queda su silueta.',lambda im,d:(aros(d,CX,PIE,2,34,20),criatura(d,CX,PIE,luz=(255,214,236))),oscuro=.45)
paso('4. Primer latido','La silueta crece a 1,3 y vuelve a 1,15 (matriz afin); un aro sale hacia fuera con cada latido.',lambda im,d:(d.ellipse((CX-58,PIE-52,CX+58,PIE+8),outline=LUZ,width=2),criatura(d,CX,PIE+2,1.3,luz=(255,214,236))),oscuro=.5)
paso('5. Segundo y tercer latido','Crece a 1,6 y luego al doble; la pantalla tiembla 2 px en cada uno. La plataforma queda pequena bajo ella.',lambda im,d:(d.ellipse((CX-84,PIE-84,CX+84,PIE+14),outline=ORO,width=2),criatura(d,CX-6,PIE+6,2.0,luz=(255,214,236))),oscuro=.55)
paso('6. Se cierra el cielo','Una capa de nubes rojizas entra por arriba y se queda corriendo de lado (la capa que hoy no se usa).',lambda im,d:(nubes(d,14,18),criatura(d,CX-6,PIE+6,2.0,luz=(255,214,236))),oscuro=.5,tinte=(140,30,90))
paso('7. Recupera el color','En 24 cuadros vuelve su color, con un borde magenta que late (el brillo de la paleta sube y baja).',lambda im,d:(nubes(d,14,34),criatura(d,CX-6,PIE+6,2.0,color=(96,170,150),borde=LUZ)),oscuro=.35,tinte=(140,30,90))
def fin(im,d):
    nubes(d,14,50); criatura(d,CX-6,PIE+6,2.0,color=(96,170,150),borde=LUZ)
    d.rounded_rectangle((8,18,118,46),4,fill=(20,22,30),outline=(90,150,210)); d.text((14,20),'GIGANTE',font=f(9),fill=ORO); d.rectangle((14,36,112,40),fill=(40,44,56)); d.rectangle((14,36,112,40),fill=(110,220,130)); d.text((92,20),'3',font=f(9),fill=LUZ)
paso('8. La barra crece y cuenta','La barra de vida se alarga al nuevo maximo y un contador marca los tres turnos; las nubes siguen hasta que acaba.',fin,oscuro=.3,tinte=(140,30,90))
cols=4; cw,ch=W*K+16,H*K+86; o=Image.new('RGB',(cols*cw+16,2*ch+70),'#14161c'); d=ImageDraw.Draw(o); d.text((16,14),'Forma gigante: animacion nueva (boceto)',font=f(26),fill='#ffd24a')
d.text((16,46),'La criatura es un dibujo de relleno: en el juego va el sprite del Pokemon que este en combate.',font=ft(14),fill='#9aa4b8')
import textwrap
for i,(t,n,im) in enumerate(PASOS):
    X=16+i%cols*cw; Y=74+i//cols*ch; d.text((X,Y),t,font=f(15),fill='#7fe3b0'); o.paste(im.resize((W*K,H*K),0),(X,Y+22))
    for j,l in enumerate(textwrap.wrap(n,70)[:3]): d.text((X,Y+26+H*K+j*16),l,font=ft(12),fill='#c9d1e0')
o.save('previews/menu/gigante_boceto.png')
