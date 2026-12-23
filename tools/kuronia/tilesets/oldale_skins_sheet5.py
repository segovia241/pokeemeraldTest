import skins; from skins import *
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
skins.LAWN=('tes','no',None); FF=[('KA','casas roja y azul'),('KC','casas de madera'),('KB','casas verde y azul'),('KD','casas naranja y rosa')]
o=Image.new('RGB',(1610,1700),'#14161c'); d=ImageDraw.Draw(o)
for k,(f,b) in enumerate(FF): x,y=k%2*810,k//2*850; o.paste(town('KV',f).resize((800,800),0),(x,y+44)); d.text((x+8,y+7),str(k+1),font=F(26),fill='#ffd24a'); d.text((x+48,y+10),b,font=F(22),fill='#fff')
o.save('/tmp/ref/h5.png')
