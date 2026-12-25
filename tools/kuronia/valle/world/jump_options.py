import subprocess,os
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); o=[]
for v,t in((3,'3  Repisa con labio de césped (hoja de Magiscarf), en terraza'),(4,'4  Repisa gruesa de Ikarus, en dos tramos'),(5,'5  Repisa gruesa de Ikarus, en terraza'),(6,'6  Troncos caídos y una roca'),(7,'7  La roca del muro, en terraza'),(1,'1  La de antes, para comparar')):
    r=subprocess.run(['python3','ruta2.py'],cwd='/tmp/kt/mg',env={**os.environ,'VERDE':'3','SALTO':str(v)},capture_output=True,text=True); print(v,r.stderr[-300:],[l for l in r.stdout.split('\n') if 'MAL' in l or 'sube' in l or 'puesto' in l]); assert r.returncode==0
    i=Image.open('/tmp/m/n2x1.png').crop((6*16,8*16,29*16,19*16)); I=Image.new('RGB',(1116,580),'#14161c'); ImageDraw.Draw(I).text((8,8),t,font=f,fill='#ffd24a'); I.paste(i.resize((i.width*3,i.height*3),0),(6,46)); o.append(I)
S=Image.new('RGB',(2232,1740),'#14161c'); [S.paste(p,(k%2*1116,k//2*580)) for k,p in enumerate(o)]; S.save('/home/claude/pokeemeraldTest/previews/mapa/ruta101_salto_estilos.png')
