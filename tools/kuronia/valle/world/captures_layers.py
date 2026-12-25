import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=['x']
import probar as P; from juego import *
from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
L=[('Los árboles junto a la casa roja','LittlerootTown',28,14,'R'),('Junto al barril','LittlerootTown',6,13,'D'),('En la puerta roja','LittlerootTown',20,13,'U'),('En la puerta azul','LittlerootTown',8,11,'U'),('En el laboratorio','LittlerootTown',9,21,'U'),('Detrás de un árbol','LittlerootTown',25,8,'D'),('Bosque de la Ruta 101','Route101',15,26,'U'),('Ruta 102','Route102',50,16,'D'),('Salida de Pueblo Escaso','OldaleTown',18,30,'U')]
o=Image.new('RGB',(3*492+12,3*362+12),'#14161c'); d=ImageDraw.Draw(o)
for i,(t,m,x,y,k) in enumerate(L):
    M=P.Mapa(m)
    if (x,y) not in M.libre: x,y=min(M.libre,key=lambda q:abs(q[0]-x)+abs(q[1]-y)); print(t,x,y)
    P.pon(m,x,y,vs={P.REPEL:250},fs={0x4000:0}); G.run(200)
    if k!='U' or t.startswith('Bosque'): G.run(2,K[k]); G.run(40)
    X,Y=12+i%3*492,8+i//3*362; d.text((X,Y),t,font=f,fill='#7fe3b0'); o.paste(G.foto().convert('RGB').resize((480,320),0),(X,Y+30))
o.save('/home/claude/pokeemeraldTest/previews/mapa/arboles_y_capas_en_rom.png')
