import subprocess,os
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); o=[]
for v,t in(('','Ahora'),('A','A  Tierra del camino'),('B','B  Tronco caído'),('C','C  Repisa y lago de la Ruta 102, suavizado'),('D','D  Roca de la caleta')):
    r=subprocess.run(['python3','ruta2.py'],cwd='/tmp/kt/mg',env={**os.environ,'VERDE':'3','SALTO':'7','PIEDRA':v},capture_output=True,text=True); print(v,r.stderr[-300:],[l for l in r.stdout.split('\n') if 'MAL' in l or 'sube' in l or 'puesto' in l]); assert r.returncode==0
    i=Image.open('/tmp/m/n2x1.png').crop((6*16,8*16,29*16,19*16)); I=Image.new('RGB',(1116,580),'#14161c'); ImageDraw.Draw(I).text((8,8),t,font=f,fill='#ffd24a'); I.paste(i.resize((i.width*3,i.height*3),0),(6,46)); o.append(I)
S=Image.new('RGB',(2232,1740),'#14161c'); [S.paste(p,(k%2*1116,k//2*580)) for k,p in enumerate(o)]; S.save('/home/claude/pokeemeraldTest/previews/mapa/ruta101_piedra_tonos.png')
