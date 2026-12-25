import subprocess,os
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); o=[]
for v,t in(('D','1  Las cuatro puntas redondas'),('E','2  Las cuatro puntas levantadas'),('F','3  La roca dobla por detrás de los pinos'),('V','Ahora en la ROM')):
    r=subprocess.run(['python3','ruta2.py'],cwd='/tmp/kt/mg',env={**os.environ,'VERDE':'3','SALTO':'17','PIEDRA':'C2','PUNTA':v},capture_output=True,text=True); assert r.returncode==0,r.stderr; print(v,[l for l in r.stdout.split('\n') if 'MAL' in l or 'sube' in l])
    i=Image.open('/tmp/m/n2x1.png').crop((13*16,11*16,24*16,17*16+8)); I=Image.new('RGB',(1068,680),'#14161c'); ImageDraw.Draw(I).text((8,8),t,font=f,fill='#ffd24a'); I.paste(i.resize((i.width*6,i.height*6),0),(6,46)); o.append(I)
S=Image.new('RGB',(2136,1360),'#14161c'); [S.paste(p,(k%2*1068,k//2*680)) for k,p in enumerate(o)]; S.save('/home/claude/pokeemeraldTest/previews/mapa/ruta101_salto_puntas_2.png')
