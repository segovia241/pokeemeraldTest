"""Layout 1 of center_mart_sketch.py with one wall and one floor for the whole room, in three tones. Run from the root of the repository."""
import sys; sys.path[:0]=['tools/kuronia/tilesets','/tmp/kt']
from center_mart_sketch import *
def muro(a,b,L,Ch):
    q=nivel(tinta(SB[112:144,32:48],a,b),k=.7,tinte=.5,L=L,Ch=Ch); q[-7:]=WC[-7:]; return q
T=[('1  Cálido, como el Centro de ahora',WC,baldosa(8,12)),('2  Crema, más claro',muro(3,14,84,11),baldosa(3,12,L=82,Ch=7)),('3  Gris azulado, más moderno',muro(-1,-9,80,8),baldosa(-1,-9,L=79,Ch=6))]
def final():
    """the one in the game: tone 3, without the stairs"""
    return v1(T[2][1],T[2][2],escalera=False)
if __name__=='__main__':
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); s=3; o=Image.new('RGB',(1000,1600),'#15171c'); d=ImageDraw.Draw(o); y=14
    for t,p,q in T:
        z,g=v1(p,q); libre(t,z,g); i=Image.fromarray(z.imagen(g).clip(0,255).astype('uint8')); i=i.resize((i.width*s,i.height*s),0); d.text((20,y),t,font=F,fill='#7fe3b0'); o.paste(i,(20,y+38)); y+=i.height+62
    o.crop((0,0,1000,y)).save('previews/mapa/centro_un_color_boceto.png')
