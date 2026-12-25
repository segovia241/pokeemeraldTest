import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=sys.argv[:1]
import probar as P, json; from juego import *; from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); F=[]; import os; os.chdir('/home/claude/pokeemeraldTest'); LA={x['id']:x for x in json.load(open('data/layouts/layouts.json'))['layouts'] if x.get('id')}
def pisa(m,x,y):
    j=json.load(open(f'data/maps/{m}/map.json')); l=LA[j['layout']]; g=np.fromfile(l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']); fr=((g>>10&3)==0)&(g>>12==3); oc={(o['x']+a,o['y']+b) for o in j['object_events'] for a,b in((0,0),(0,1))}
    ok=[(abs(X-x)+abs(Y-y),X,Y) for Y in range(1,l['height']-1) for X in range(1,l['width']-1) if fr[Y-1:Y+2,X-1:X+2].all() and (X,Y) not in oc]; return min(ok)[1:] if ok else (x,y)
for t,m,x,y in (('Villa Raíz','LittlerootTown',15,14),('Villa Raíz','LittlerootTown',20,22),('Ruta 101','Route101',17,14),('Ruta 101','Route101',17,22),('Pueblo Escaso','OldaleTown',18,15),('Pueblo Escaso','OldaleTown',21,24),('Ruta 103','Route103',20,18),('Ruta 103','Route103',50,14),('Ruta 102','Route102',31,9),('Ruta 102','Route102',12,16),('Ciudad Petalia','PetalburgCity',23,11),('Ciudad Petalia','PetalburgCity',31,10),('Ruta 104','Route104',24,22),('Ruta 104','Route104',5,27),('Centro Pokémon','OldaleTown_PokemonCenter_1F',7,6)):
    try: G.e.emu_minute(1020); P.pon(m,*((x,y) if m in('Route104','OldaleTown_PokemonCenter_1F') else pisa(m,x,y)),vs=P.V4,fs={0x4000:0}); G.run(330); F.append((t,G.foto().convert('RGB')))
    except Exception as e: print(m,x,y,e)
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); n=3; o=Image.new('RGB',(n*368,-(-len(F)//n)*264),(22,26,36)); d=ImageDraw.Draw(o)
for i,(t,m) in enumerate(F): o.paste(m.resize((360,240),0),(i%n*368+4,i//n*264+22)); d.text((i%n*368+6,i//n*264+3),t,fill=(250,240,200),font=ft)
o.save('/home/claude/pokeemeraldTest/previews/mapa/album/capturas.png'); print(o.size)
