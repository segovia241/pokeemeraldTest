import sys,os; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/valle']
from nature_standard import *; from PIL import ImageDraw,ImageFont
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
f=lambda d:filas(d,12,9); L=[]
def hoja(t,sub,**k): m=Mundo(12,9,**k); m.hazlo(); L.append((t,sub,m.im.convert('RGB')))
no=dict(flores=0)
hoja('1  Césped y detalles','Flores, matas, piedritas y setas en grupitos',flores=5)
hoja('2  Tierra','Mancha gastada, dos casillas o más',camino=f([((1,2),[(5,6)]),((3,5),[(2,8)]),((5,7),[(6,10)])]),**no)
hoja('3  Hierba alta','Manchas unidas, borde escalonado',hierba=f([((1,3),[(4,9)]),((3,6),[(2,7)])]),**no)
hoja('4  Roca (C2) y escalera','Todas las alturas: dos filas de cara',alturas=[f([((0,4),[(0,11)]),((4,6),[(0,7)])])],escaleras=[(2,4,4)],**no)
hoja('5  Repisa de salto','Pieza entera, puntas redondas, 3+ casillas',saltos=[(3,1,4),(5,7,10)],pinos=[(5,4),(6,5)],**no)
hoja('6  Agua','Orilla de roca y fondo que se ve',tierra=~f([((2,3),[(4,9)]),((4,6),[(2,9)]),((6,7),[(4,7)])]),mar=[('mar1',6,5),('mar_r',4,5),('nenufar',8,3),('nenufar',5,7)],**no)
hoja('7  Bosque','Dos tonos, cuadrícula de 2, sombra entre copas',arboles=[(x,y) for x in(1,3,5,7,9,11) for y in(2,4)]+[(3,6),(5,6),(1,6),(1,8),(3,8)],pinos=[(8,6),(10,7)],tono=lambda x,y:(x//4+y//4)%2==0,**no)
hoja('8  Cosas del campo','Troncos, tocón, rocas, agujas, flor alta, cartel',cosas=[('tronco',1,2),('tocon',5,3),('rocon',8,3),('rocon3',1,6),('roca',4,6),('aguja',6,6),('aguja2',7,7),('rosa',9,6),('violeta',10,6),('cartel',4,8)],**no)
S=Image.new('RGB',(4*590+10,2*520+70),'#14161c'); d=ImageDraw.Draw(S); d.text((10,12),'Estándar de naturaleza de Hoenn',font=F(32),fill='#ffffff')
for i,(t,s_,p) in enumerate(L): X,Y=10+i%4*590,66+i//4*520; d.text((X,Y),t,font=F(22),fill='#ffd24a'); d.text((X,Y+28),s_,font=F(16),fill='#b8c0cc'); S.paste(p.resize((576,432),0),(X,Y+54))
S.save('/home/claude/pokeemeraldTest/previews/mapa/estandar_naturaleza.png')
