import skins; from skins import *
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
viv=(np.array([.80,.97,.62]),np.array([0,0,0])); osc=(np.array([.66,.82,.60]),np.array([0,0,0]))
V=[('A','liso (el de antes)',('liso','no',None)),('B','liso con matitas',('liso','mata',None)),('C','liso con tréboles',('liso','trebol',None)),('D','borde irregular',('roto','mata',None)),('E','oliva',('oliva','no',None)),('F','oliva con matas',('oliva','oliva',None)),('G','verde vivo',('liso','mata',viv)),('H','verde bosque',('roto','mata',osc)),('I','Teselia (NoomEngine)',('tes','no',None))]
C=[]
for k,t,v in V: skins.LAWN=v; C.append(town('K3','KA'))
o=Image.new('RGB',(1210,3*446),'#14161c'); d=ImageDraw.Draw(o)
for i,m in enumerate(C): x,y=i%3*405,i//3*446; o.paste(m,(x,y+38)); d.text((x+6,y+6),V[i][0],font=F(24),fill='#ffd24a'); d.text((x+36,y+11),V[i][1],font=F(16),fill='#fff')
o.save('/tmp/ref/h4.png')
o=Image.new('RGB',(1610,1700),'#14161c'); d=ImageDraw.Draw(o)
for k,i in enumerate((1,3,6,8)): x,y=k%2*810,k//2*850; o.paste(C[i].resize((800,800),0),(x,y+44)); d.text((x+8,y+7),V[i][0],font=F(26),fill='#ffd24a'); d.text((x+48,y+10),V[i][1],font=F(22),fill='#fff')
o.save('/tmp/ref/h4_fav.png')
