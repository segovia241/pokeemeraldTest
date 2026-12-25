"""Route 104: six flower shops and six cottages for Mr. Briney, each in its place on the map."""
from route104_sketch_2 import *
def ap(k): ED[k+'_s']=p.apaga(ED[k],.72,.95); return k+'_s'
FL=[('m_inv',40,'Invernadero de cristal',30),('h38',24,'Tejado rosa con maceta',73),('h22',26,'Tejas verdes y porche',65),(ap('l_verde'),30,'Madera y tejado verde',92),('l_tarta',40,'Tienda de madera con toldo',46),('h44',40,'Tejado verde curvo',72)]
AR=[('i_azul',22,'Madera azul de costa',130),('h50',22,'Tejado turquesa inclinado',82),('h33',20,'Teja azul con jardineras',63),('h32',20,'Cabaña de troncos',77),(ap('l_azul'),30,'Madera y tejado azul',93),('h15',27,'Tejado rojo de dos aguas',49)]
PE=dict(Girl1=('school_kid_f',0),Woman=('pokefan_f',0),Briney=('gentleman',3),Florist=('waitress',0),Boy2=('backpacker_m',0),Rival=('rival',0)); D='/home/claude/pokeemeraldTest/graphics/object_events/pics/people/kuronia/'
def cara(n,k):
    q=Image.open(D+n+'.png'); a=np.array(q); c=np.array(q.convert('RGBA')); c[a==0]=0; f=[0,1,2,2][k]; b=Image.fromarray(c[:32,f*32:f*32+32]); return b.transpose(0) if k==3 else b
if __name__=='__main__':
    fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); w,h=15*32,12*32
    o=Image.new('RGB',(3*(w+12)+12,2*(56+2*(h+44))+4),'#14161c'); d=ImageDraw.Draw(o)
    for t,y in(('Floristería: elige un número',0),('Casa del Sr. Arenque: elige una letra',56+2*(h+44))): d.text((12,y+10),t,font=fo(30),fill='#ffd24a')
    for i in range(6):
        a,b=AR[i],FL[i]; m=ruta104([en(a[0],a[1],17,50),en(b[0],b[1],5,18)]); im=m.im.copy()
        for k,(n,q) in sorted(PE.items(),key=lambda t:GENTE[t[0]][1]): im.alpha_composite(cara(n,q),(GENTE[k][0]*16-8,GENTE[k][1]*16-16))
        v=alcanza(m,(39,62)),alcanza(m,(16,0)); print(i,'casa',(17,51) in v[0],'tienda',(5,19) in v[1],'muelle',(12,52) in v[0],[k for k in PE if not m.pasa(*GENTE[k])],'escena',[q for q in((17,51),(17,52),(16,52),(17,53),(18,52),(16,51),(18,51)) if not m.pasa(*q)])
        for (n,_,t,num),y0,cx,cy,l in((b,0,0,9,'123456'[i]),(a,56+2*(h+44),11,42,'ABCDEF'[i])):
            X,Y=12+i%3*(w+12),y0+56+i//3*(h+44); d.text((X,Y+4),f'{l}  {t} ({num})',font=fo(20),fill='#7fe3b0'); o.paste(im.convert('RGB').crop((cx*16,cy*16,cx*16+240,cy*16+192)).resize((w,h),0),(X,Y+34))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/ruta104_casas_opciones.png'); print(o.size)
