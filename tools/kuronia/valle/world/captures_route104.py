import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=sys.argv[:1]
import probar as P; from juego import *; from PIL import Image,ImageDraw
P.G=G=Juego(); F=[]; HORA=int(sys.argv0) if 0 else 720
def f(t): F.append((t,G.foto().convert('RGB')))
for t,m,x,y in (('salida a Ferrica','Route104',15,7),('puente norte','Route104',24,18),('cascada','Route104',30,14),('isla','Route104',24,22),('floristeria','Route104',5,27),('campo de flores','Route104',9,33),('bosque norte','Route104',10,37),
  ('bosque sur','Route104',10,46),('casa y muelle','Route104',15,60),('playa','Route104',18,70),('mirador','Route104',22,73),('playa sur','Route104',24,80),('borde sur','Route104',22,83),('prado','Route104',26,65),('hacia Petalia','Route104',39,70),('claro','Route104',32,46),
  ('Ferrica sur','RustboroCity',15,59),('Ferrica salida','RustboroCity',16,60)):
    G.e.emu_minute(300+HORA); P.pon(m,x,y,vs=P.V4,fs={0x4000:0}); G.run(330); f(t)
for n in ('barco_0','barco_330','barco_420','barco_fin','mar_104','mar_105','mar_105b','mar_104b','rival104_0'): 
    try: F.append((n,Image.open(f'/tmp/ref/{n}.png').convert('RGB')))
    except Exception as e: print(e)
o=Image.new('RGB',(5*244,-(-len(F)//5)*178)); d=ImageDraw.Draw(o)
for i,(t,m) in enumerate(F): o.paste(m,(i%5*244,i//5*178+16)); d.text((i%5*244+2,i//5*178+2),t,fill='yellow')
o.resize((o.width*3//2,o.height*3//2),0).save('/tmp/m/cap8.png')
