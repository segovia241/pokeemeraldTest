import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=['x']
import probar as P; from juego import *
from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
L=[('Ruta 102, la escalera del oeste','Route102',21,11,None),('Bajando','Route102',21,13,None),('Al pie de la ladera','Route102',21,16,None),('La escalera del norte','Route102',28,7,None),('Bajando','Route102',28,9,None),('Entre la ladera y la charca','Route102',27,12,None),('Las bayas','Route102',31,9,None),('El paso del sur','Route102',33,18,None),('La hierba del paso','Route102',37,18,None),('Hierba de arriba','Route102',14,8,None),('El camino a Petalia','Route102',9,12,None),('El este','Route102',46,17,None)]
o=Image.new('RGB',(3*492+12,4*362+12),'#14161c'); d=ImageDraw.Draw(o)
for i,(t,m,x,y,k) in enumerate(L):
    M=P.Mapa(m)
    if (x,y) not in M.libre: x,y=min(M.libre,key=lambda q:abs(q[0]-x)+abs(q[1]-y)); print(t,x,y)
    P.pon(m,x,y,vs={P.REPEL:250},fs={0x4000:0}); G.run(200)
    if k=='J':
        G.run(2,K['D']); G.run(6); G.run(14,K['D']); G.run(3)
    elif k: G.paso(k)
    X,Y=12+i%3*492,8+i//3*362; d.text((X,Y),t,font=f,fill='#7fe3b0'); o.paste(G.foto().convert('RGB').resize((480,320),0),(X,Y+30))
o.save('/home/claude/pokeemeraldTest/previews/mapa/ruta102_alturas_en_rom.png')
