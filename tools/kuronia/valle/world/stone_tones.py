import subprocess,os
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); o=[]
for v,t in(('C','C  La que elegiste'),('C1','C1  Con menos naranja'),('C2','C2  Luz cálida y sombra fría'),('C3','C3  Más oscura, arcilla')):
    r=subprocess.run(['python3','ruta2.py'],cwd='/tmp/kt/mg',env={**os.environ,'VERDE':'3','SALTO':'7','PIEDRA':v},capture_output=True,text=True); print(v,r.stderr[-300:],[l for l in r.stdout.split('\n') if 'MAL' in l or 'sube' in l or 'puesto' in l]); assert r.returncode==0
    i=Image.open('/tmp/m/n2x1.png').crop((6*16,8*16,29*16,19*16)); I=Image.new('RGB',(1116,580),'#14161c'); ImageDraw.Draw(I).text((8,8),t,font=f,fill='#ffd24a'); I.paste(i.resize((i.width*3,i.height*3),0),(6,46)); o.append(I)
S=Image.new('RGB',(2232,1984),'#14161c'); [S.paste(p,(k%2*1116,k//2*580)) for k,p in enumerate(o)]; D=ImageDraw.Draw(S)
R=Image.open('/tmp/m/n2x1.png') if 0 else None
for k,(n,x0,y0,t) in enumerate((('ruta2',0,0,'Ruta 101 con el C2'),('raiz9',0,0,'Villa Raíz con el C2'))):
    r=subprocess.run(['python3',n+'.py'],cwd='/tmp/kt/mg',env={**os.environ,'VERDE':'3','SALTO':'7','PIEDRA':'C2'},capture_output=True,text=True); assert r.returncode==0,r.stderr
    p=Image.open('/tmp/m/n2x1.png') if k==0 else Image.open('/tmp/m/r9.png').resize((512,464),0)
    z=min(1104/p.width,770/p.height); p=p.resize((p.width*2,p.height*2),0).resize((int(p.width*z),int(p.height*z)),Image.LANCZOS)
    D.text((k*1116+8,1168),t,font=f,fill='#ffd24a'); S.paste(p.convert('RGB'),(k*1116+6,1206))
S.save('/home/claude/pokeemeraldTest/previews/mapa/ruta101_piedra_natural.png')
