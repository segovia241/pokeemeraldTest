from PIL import Image,ImageDraw,ImageFont
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); P='/home/claude/pokeemeraldTest/previews/mapa/'
i=Image.open('/tmp/m/n1x1.png'); G=i.resize((i.width*3,i.height*3),0); w=G.width+24
o=Image.new('RGB',(w,64+G.height+2*(560+44)+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Ruta 101 en el estilo nuevo, boceto 1 (35 x 28)',font=f(34),fill='#ffd24a'); o.paste(G,(12,64))
for k,(t,x,y) in enumerate((('Al salir de Villa Raíz',15,24),('El claro donde rescatas a Abedul',13,19),('Subir por la hierba o bajar de un salto',16,13),('Arriba, camino a Pueblo Escaso',19,5))):
    a=min(max(x*16-112,0),i.width-240); b=min(max(y*16-72,0),i.height-160); X=12+k%2*846; Y=64+G.height+k//2*604; d.text((X,Y+8),t,font=f(24),fill='#7fe3b0'); o.paste(i.crop((a,b,a+240,b+160)).resize((834,556),0),(X,Y+42))
o.save(P+'ruta101_v7_boceto.png')
u=Image.open('/tmp/m/union.png'); u.resize((u.width*3,u.height*3),0).save(P+'ruta101_villa_raiz_unidas.png')
