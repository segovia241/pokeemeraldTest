from skins import *
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
NN=[('HG','HGSS'),('MM','PokeMMO'),('TE','Teselia'),('FR','Rojo Fuego'),('EM','Esmeralda')]
FF=[('HG','HGSS naranja'),('HV','HGSS verde'),('FR','Rojo Fuego'),('EM','Esmeralda roja'),('EV','Esmeralda verde')]
import sys
C=[]; 
for n,a in NN:
    for f,b in FF: C.append((town(n,f),a,b))
C.append((town('B8','B8'),'Game Boy (8 bits)','todo del mismo paquete'))
pickle.dump(C,open('/tmp/kt/skins.pkl','wb')); print(C[0][0].size)
S0=400; o=Image.new('RGB',(5*410,2*0+6*446),'#14161c'); d=ImageDraw.Draw(o)
for i,(m,a,b) in enumerate(C): x,y=i%5*410,i//5*446; o.paste(m,(x,y+34)); d.text((x+6,y+4),f'{i+1}',font=F,fill='#ffd24a'); d.text((x+42,y+8),f'{a} + {b}',font=ImageFont.truetype(F.path,16),fill='#fff')
o.save('/tmp/ref/hoja.png')
