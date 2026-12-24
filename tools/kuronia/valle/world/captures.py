import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=['x']
import probar as P; from juego import *
from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
L=[('Villa Raíz, la plaza','LittlerootTown',17,13),('El laboratorio','LittlerootTown',11,21),('La salida al norte','LittlerootTown',13,5),('Cruzando a la Ruta 101','Route101',15,27),('El claro de Abedul','Route101',15,19),('La charca','Route101',21,16),('El salto y la escalera','Route101',19,12),('Arriba de la ruta','Route101',18,4),('Cruzando a Pueblo Escaso','Route101',17,0),('Salida sur de Pueblo Escaso','OldaleTown',18,30),('Pueblo Escaso','OldaleTown',19,22),('Ruta 102','Route102',30,14)]
o=Image.new('RGB',(3*492+12,4*362+12),'#14161c'); d=ImageDraw.Draw(o)
for i,(t,m,x,y) in enumerate(L):
    M=P.Mapa(m); 
    if (x,y) not in M.libre: x,y=min(M.libre,key=lambda q:abs(q[0]-x)+abs(q[1]-y)); print(t,x,y)
    P.pon(m,x,y,vs={P.REPEL:250},fs={0x4000:0}); G.run(300); X,Y=12+i%3*492,8+i//3*362; d.text((X,Y),t,font=f,fill='#7fe3b0'); o.paste(G.foto().convert('RGB').resize((480,320),0),(X,Y+30))
o.save('/home/claude/pokeemeraldTest/previews/mapa/mundo_dos_tonos_en_rom.png')
