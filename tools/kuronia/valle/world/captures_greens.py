import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=sys.argv[:1]
import probar as P; from juego import *; from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); F=[]
def va(t,m,x,y,h=12,paso=''):
    G.e.emu_minute(int(300+h*60)%1440); P.pon(m,x,y,vs=P.V4,fs={0x4000:0}); G.run(330); [G.paso(d) for d in paso]; paso and G.run(1); F.append((t,G.foto().convert('RGB')))
for q in (('Villa Raíz','LittlerootTown',15,13),('Ruta 101','Route101',17,18),('Pueblo Escaso','OldaleTown',18,15),('Ruta 103','Route103',53,16),('Ruta 102','Route102',26,12),('Ciudad Petalia','PetalburgCity',22,12),('Ruta 104, lago','Route104',24,22),('Ruta 104, flores','Route104',9,32),('Ruta 104, playa','Route104',18,70),('Pisando hierba','Route102',25,14,12,'DD'),('Tarde, 19:30','Route102',26,12,19.5),('Noche, 23:00','Route102',26,12,23),('Noche en Petalia','PetalburgCity',22,12,23),('Entrada del bosque','Route104',10,46),('Mar hacia la 105','Route104',14,82)): va(*q)
n=3; ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16); o=Image.new('RGB',(n*488,-(-len(F)//n)*346),(22,26,36)); d=ImageDraw.Draw(o)
for i,(t,m) in enumerate(F): o.paste(m.resize((480,320),0),(i%n*488+4,i//n*346+24)); d.text((i%n*488+6,i//n*346+4),t,fill=(250,240,200),font=ft)
o.save('/home/claude/pokeemeraldTest/previews/mapa/verdes_13_en_rom.png'); print(o.size)
