from skins import *
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
NN=[('K1','árbol redondo'),('K2','árbol cónico'),('K3','árbol vivo')]; FF=[('KA','casas roja y azul'),('KB','casas verde y azul'),('KC','casas de madera'),('KD','casas naranja y rosa')]
C=[(town(n,f),a,b) for f,b in FF for n,a in NN]; pickle.dump(C,open('skins3.pkl','wb'))
o=Image.new('RGB',(1210,4*446),'#14161c'); d=ImageDraw.Draw(o)
for i,(m,a,b) in enumerate(C): x,y=i%3*405,i//3*446; o.paste(m,(x,y+38)); d.text((x+6,y+6),str(i+1),font=F(24),fill='#ffd24a'); d.text((x+42,y+12),f'{b} · {a}',font=F(14),fill='#fff')
o.save('/tmp/ref/h3.png')
o=Image.new('RGB',(1610,1700),'#14161c'); d=ImageDraw.Draw(o)
for k,i in enumerate((2,5,8,11)): x,y=k%2*810,k//2*850; o.paste(C[i][0].resize((800,800),0),(x,y+44)); d.text((x+8,y+7),str(i+1),font=F(26),fill='#ffd24a'); d.text((x+56,y+10),f'{C[i][2]} · {C[i][1]}',font=F(22),fill='#fff')
o.save('/tmp/ref/h3_fav.png')
cs=lambda im:{tuple(v//8 for v in c[:3]) for c in np.array(rgba(im)).reshape(-1,4) if c[3]>200}
for f in ('KA','KB','KC','KD'): print(f,[len(cs(b)) for b,_ in family(f)],'juntos',len(set().union(*[cs(b) for b,_ in family(f)])))
for n in ('K1','K2','K3'): N=nature(n); print(n,'arbol',len(cs(N[1])),'fino',len(cs(N[2])),'suelo',len(cs(N[0])))
