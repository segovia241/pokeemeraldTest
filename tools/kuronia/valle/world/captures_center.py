"""Real captures of the Center with the shop -> previews/mapa/centro_con_tienda_real.png. Run from the root of the repository."""
import sys; sys.path[:0]=['tools/kuronia/eventos']; sys.argv=sys.argv[:1]
import probar as P; from juego import *; from PIL import Image
P.G=G=Juego(); F=[]; f=lambda:F.append(G.foto().convert('RGB')); O,C='OldaleTown_PokemonCenter_1F','PetalburgCity_PokemonCenter_1F'
for m,x,y in((O,7,4),(O,13,4),(C,7,7),(C,15,4)): P.pon(m,x,y,vs=P.VP if m==C else {}); G.run(4,K['U'] if y==4 else 0); G.run(60); f()
G.run(3,K['A']); G.run(120); G.run(3,K['A']); G.run(120); f(); G.run(3,K['A']); G.run(120); f()
o=Image.new('RGB',(3*723,2*483),'#15171c')
for i,m in enumerate(F): o.paste(m.resize((720,480),0),(i%3*723,i//3*483))
o.save('previews/mapa/centro_con_tienda_real.png')
