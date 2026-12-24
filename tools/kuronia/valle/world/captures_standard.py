import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=['x']
import probar as P; from juego import *
from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
L=[('Pueblo Escaso, la plaza','OldaleTown',18,15,None),('Entrada sur','OldaleTown',18,25,None),('Entrada sur desde abajo','OldaleTown',18,30,None),('Del pueblo a la Ruta 101','Route101',17,1,None),('Salida norte','OldaleTown',21,6,None),('Junto al Centro','OldaleTown',25,23,None),('De la Ruta 102 al pueblo','Route102',58,15,None),('Ruta 102, el cartel','Route102',46,16,None),('Ruta 102, la charca','Route102',30,19,None),('Ruta 102, el salto','Route102',18,14,'J'),('Ruta 102, hierba alta','Route102',24,9,'R'),('Ruta 102, hacia Petalia','Route102',9,12,None),('Del pueblo a la Ruta 103','Route103',16,24,None),('Ruta 103, el salto','Route103',23,16,'J'),('Ruta 103, la orilla','Route103',26,18,None),('Ruta 103, al otro lado','Route103',46,17,None),('Ruta 103, bayas','Route103',54,14,None),('Ruta 103, al final','Route103',70,15,None)]
o=Image.new('RGB',(3*492+12,6*362+12),'#14161c'); d=ImageDraw.Draw(o)
for i,(t,m,x,y,k) in enumerate(L):
    M=P.Mapa(m)
    if (x,y) not in M.libre: x,y=min(M.libre,key=lambda q:abs(q[0]-x)+abs(q[1]-y)); print(t,x,y)
    P.pon(m,x,y,vs={P.REPEL:250},fs={0x4000:0}); G.run(200)
    if k=='J':
        G.run(2,K['D']); G.run(6); G.run(14,K['D']); G.run(3)
    elif k: G.paso(k)
    X,Y=12+i%3*492,8+i//3*362; d.text((X,Y),t,font=f,fill='#7fe3b0'); o.paste(G.foto().convert('RGB').resize((480,320),0),(X,Y+30))
o.save('/home/claude/pokeemeraldTest/previews/mapa/estandar_en_rom.png')
