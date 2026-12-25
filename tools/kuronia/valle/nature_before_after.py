from PIL import Image,ImageDraw,ImageFont
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
V='/home/claude/pokeemeraldTest/previews/mapa/'
for n,k,t in(('ruta102','A','Ruta 102'),('ruta103','B','Ruta 103'),('escaso','O','Pueblo Escaso')):
    a,b=Image.open(f'/tmp/rz/nuevo_{k}.png').convert('RGB'),Image.open(f'/tmp/m/std_{n}.png'); z=2; w,h=a.width*z,a.height*z
    lado=n=='escaso'; S=Image.new('RGB',(w*2+24,h+60) if lado else (w+16,h*2+112),'#14161c'); d=ImageDraw.Draw(S)
    for i,(q,p) in enumerate(((t+' ahora',a),(t+' con el estándar',b))):
        X,Y=(8+i*(w+8),52) if lado else (8,52+i*(h+52)); d.text((X,Y-42),q,font=F(30),fill='#ffd24a'); S.paste(p.resize((w,h),0),(X,Y))
    S.save(V+f'estandar_{n}.png')
