from skins import *
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
NN=[('TE','Teselia'),('TP','Teselia + piedra'),('HG','HGSS'),('MM','PokeMMO')]
FF=[('BO','Negro2 Ocre'),('BE','Negro2 Engobe'),('HP','HGSS tejado rojo'),('HF','HGSS rosa y crema'),('HC','HGSS celeste'),('HW','HGSS pizarra'),('HL','HGSS morada'),('HV','HGSS verde'),('HG','HGSS naranja')]
C=[(town(n,f),a,b) for n,a in NN for f,b in FF]; pickle.dump(C,open('skins2.pkl','wb'))
for k in range(4):
    o=Image.new('RGB',(1210,52+3*446),'#14161c'); d=ImageDraw.Draw(o); d.text((8,10),'Naturaleza: '+NN[k][1],font=F(28),fill='#8fe08f')
    for i in range(9): m,a,b=C[k*9+i]; x,y=i%3*405,52+i//3*446; o.paste(m,(x,y+38)); d.text((x+6,y+6),f'{k*9+i+1}',font=F(24),fill='#ffd24a'); d.text((x+46,y+11),b,font=F(17),fill='#fff')
    o.save(f'/tmp/ref/h2_{k+1}_{NN[k][0]}.png')

o=Image.new('RGB',(1610,1700),'#14161c'); d=ImageDraw.Draw(o)
for i,n in enumerate((1,2,4,21)): m,a,b=C[n-1]; x,y=i%2*810,i//2*850; o.paste(m.resize((800,800),0),(x,y+44)); d.text((x+8,y+7),str(n),font=F(26),fill='#ffd24a'); d.text((x+56,y+9),f'{a} + {b}',font=F(24),fill='#fff')
o.save('/tmp/ref/h2_fav.png')
