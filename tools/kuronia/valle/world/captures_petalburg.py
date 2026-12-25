# Petalburg City in the game
import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=['x']
import probar as P; from juego import *
from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
L=[('Entrada oeste','PetalburgCity',9,11,12),('Casa de Blasco','PetalburgCity',15,7,12),('Gimnasio de Norman','PetalburgCity',23,10,12),('Centro en la terraza','PetalburgCity',31,9,12),('La escalera','PetalburgCity',31,14,12),('Casa naranja y lago','PetalburgCity',18,21,12),('Orilla del lago','PetalburgCity',21,24,12),('Casa verde','PetalburgCity',28,26,12),('Hacia la Ruta 102','PetalburgCity',36,17,12),('Desde la Ruta 102','Route102',2,12,12),('Atardecer','PetalburgCity',23,12,19),('Noche','PetalburgCity',31,9,23),('Ruta 104','Route104',38,62,12),('Dentro del Centro','PetalburgCity_PokemonCenter_1F',9,4,12),('Casa verde, desde abajo','PetalburgCity',24,26,12)]
o=Image.new('RGB',(3*492+12,5*362+12),'#14161c'); d=ImageDraw.Draw(o)
for i,(t,m,x,y,h) in enumerate(L):
    G.e.emu_minute(300+h*60+(45 if h==19 else 0)); P.pon(m,x,y,vs={P.REPEL:250,0x4057:1,0x40C9:1},fs={0x4000:0}); G.run(260)
    X,Y=12+i%3*492,8+i//3*362; d.text((X,Y),t,font=f,fill='#7fe3b0'); o.paste(G.foto().convert('RGB').resize((480,320),0),(X,Y+30))
o.save('/home/claude/pokeemeraldTest/previews/mapa/petalia_en_rom.png')
