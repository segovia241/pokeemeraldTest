import sys; from PIL import Image,ImageDraw,ImageFont; import numpy as np
src=open('/home/claude/pokeemeraldTest/tools/kuronia/valle/route104_sketch_2_before_beach.py').read().split("if __name__=='__main__'")[0]
from beach_umbrellas import *
pp=Image.open('/home/claude/pokeemeraldTest/tools/kuronia/tilesets/pablus94/playa.png').convert('RGBA'); palma=pp.crop((14,0,102,122))
def escena(mar,somb,poza):
    s=src
    s=s.replace("('poza',23,72),","" if poza!='no' else "('rocon3',25,71),('roca',23,72),('cangrejo',21,73),").replace("('caracol',28,74)","('caracol',24,76)").replace("('sombrilla2',20,61)","('sombrilla2',19,61)").replace("('sombrilla',26,75)","('sombrilla',26,75)")
    s=s.replace("('cangrejo',23,75),","") if poza=='no' else s
    if poza=='si': s=s.replace("\nCASAS=","\nfor _y,_a,_b in ((71,22,23),(72,22,24)): PLA[_y,_a:_b+1]=0\nCASAS=")
    g={'__name__':'esc'}; exec(compile(s,'r104b','exec'),g); g['Ruta'].MAR=mar
    a,b=somb; g['PIEZAS'].update(sombrilla=b,sombrilla2=a); return g['ruta104']()
if __name__=='__main__':
    U=lambda **k:(sombrilla(AZ,**k),sombrilla(RO,**k)); F=[]
    for t,mar,so,po in (('1  sombrilla con palo, poza de mar, orilla clara','claro',U(),'si'),('2  sombrilla inclinada, rocas sin poza, orilla clara','claro',U(giro=18),'no'),('3  sombrilla con palo, poza de mar, mar liso','liso',U(),'si')):
        m=escena(mar,so,po); im=m.im.convert('RGB'); im.save(f'/tmp/m/po_{t[0]}.png'); F.append((t,im.crop((7*16,57*16,34*16,80*16))))
    w,h=F[0][1].size; ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20); o=Image.new('RGB',(3*(w*2+12),h*2+34),(24,26,34)); d=ImageDraw.Draw(o)
    for i,(t,f) in enumerate(F): o.paste(f.resize((w*2,h*2),0),(i*(w*2+12),34)); d.text((i*(w*2+12)+6,5),t,fill='white',font=ft)
    o.save('/tmp/m/playa_op.png'); print(o.size)
