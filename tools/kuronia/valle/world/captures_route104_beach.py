import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=sys.argv[:1]
import probar as P; from juego import *; from PIL import Image,ImageDraw
P.G=G=Juego(); F=[]; f=lambda t:F.append((t,G.foto().convert('RGB')))
def va(t,x,y,h=720,m='Route104'): G.e.emu_minute((300+h)%1440); P.pon(m,x,y,vs=P.V4,fs={0x4000:0}); G.run(330); f(t)
va('sombrilla azul',18,69); va('orilla',16,74); a=G.foto(); G.run(33); b=G.foto(); print('pixeles que se mueven',int((np.abs(np.array(a).astype(int)-np.array(b))>0).any(-1).sum()))
va('rocas',21,78); va('sombrilla roja',24,82); va('borde sur',22,83); va('casa y muelle',15,60); va('isla del lago',24,22); va('cascada',30,14); va('noche',21,78,1380)
o=Image.new('RGB',(5*244,2*178)); d=ImageDraw.Draw(o)
for i,(t,m) in enumerate(F): o.paste(m,(i%5*244,i//5*178+16)); d.text((i%5*244+2,i//5*178+2),t,fill='yellow')
o.resize((o.width*3//2,o.height*3//2),0).save('/tmp/m/cap9.png')
