import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=['x']
import probar as P; from juego import *
from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
L=[('Arriba del salto','Route101',16,13,None),('Saltando el tramo izquierdo','Route101',16,13,'J'),('Abajo del salto','Route101',18,16,None),('El tramo de la charca','Route101',20,14,None),('Saltando el tramo derecho','Route101',20,14,'J'),('La charca','Route101',26,22,None),('La escalera','Route101',19,8,None),('El muro junto al bosque','Route101',28,8,None),('Villa Raíz, la plaza','LittlerootTown',17,13,None),('La salida al norte','LittlerootTown',13,5,None),('De Villa Raíz a la Ruta 101','Route101',15,27,None),('Salida sur de Pueblo Escaso','OldaleTown',17,31,None)]
o=Image.new('RGB',(3*492+12,4*362+12),'#14161c'); d=ImageDraw.Draw(o)
for i,(t,m,x,y,k) in enumerate(L):
    M=P.Mapa(m)
    if (x,y) not in M.libre: x,y=min(M.libre,key=lambda q:abs(q[0]-x)+abs(q[1]-y)); print(t,x,y)
    P.pon(m,x,y,vs={P.REPEL:250},fs={0x4000:0}); G.run(200)
    if k=='J':
        G.run(2,K['D']); G.run(6); G.run(14,K['D']); G.run(3)
    X,Y=12+i%3*492,8+i//3*362; d.text((X,Y),t,font=f,fill='#7fe3b0'); o.paste(G.foto().convert('RGB').resize((480,320),0),(X,Y+30))
o.save('/home/claude/pokeemeraldTest/previews/mapa/ruta101_salto_en_rom.png')

for x,y,fin in((14,13,(14,15)),(17,13,(17,15)),(19,14,(19,16)),(21,14,(21,16))):
    P.pon('Route101',x,y,vs={P.REPEL:250},fs={0x4000:0}); G.run(200); G.run(12,K['D']); G.run(60); print((x,y),'->',[getattr(G,n)() if callable(getattr(G,n)) else getattr(G,n) for n in dir(G) if n in('pos','donde','xy')],fin)
