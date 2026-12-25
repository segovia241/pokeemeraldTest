"""Petalburg City with every set of buildings we have, on the same plan; and the numbered catalogue."""
from petalburg_sketch_1 import *
from buildings import E as ED,R as RU
P_=lambda k:ED[k]
PU={'casa':(7,5),'gim':(15,8),'uno':(10,20),'cen':(20,16),'dos':(20,25),'tie':(25,12)}
def pon_(k,xp,donde,dy=0,espejo=False):
    b=P_(k) if isinstance(k,str) else k; x,y=PU[donde]
    if espejo: b=b.transpose(0); xp=b.width-xp
    return (b,x*16+8-xp,(y+1+dy)*16)
PUERTA=dict(h00=39,h04=20,h06=39,h08=23,h12=27,h13=27,h14=23,h15=27,h16=30,h18=25,h19=24,h21=22,h32=20,h38=23,h39=40,h40=40,h47=15,h48=54,h49=24,h50=24,h51=29,h25=23,h26=40,h33=20,h43=23,h02=40,h10=22,h55=64,h56=53,h57=46,h59=59,h62=59,h64=43,h79=48,h46=66,h45=31,h29=40,h37=39,m_domo_v2=72,m_domo_a2=72,m_mad9=72,m_mad7=72,m_mad5=40,m_roj9=72,m_roj7=72,m_roj5=40,l_centro=41,l_centro2=40,l_tienda=24,p_casa1=36,p_casa2=36,p_casa3=36,i_gim=56,i_cen=40,i_tie=40,i_turq=40,i_turq2=41,i_turq3=43,i_gris=22,i_verde_f=24,i_negra=24,i_verde=24,i_verde_s=24,i_rosa_g=52,i_rosa=52,i_rosa_c=52,i_gs_centro=39,i_lad_g=88,i_lad_l=40,i_lad_m=45,i_lad_c=40,i_lad_s=40,i_azul=23,i_mansion=56,i_cupulas=56,i_lab_a=56,i_beis=20)
def juego(gim,casa,uno,dos,cen,tie):
    L=[]
    for d,k in zip(('casa','gim','uno','cen','dos','tie'),(casa,gim,uno,cen,dos,tie)):
        k,dy,es=(k if isinstance(k,tuple) else (k,0,False)); L.append(pon_(k,PUERTA[k],d,dy,es))
    return L
V=[('2','Clásica: tejados naranjas y gimnasio de cúpula',juego('h62','h15','h12','h13','h06','h08')),
 ('3','Dojo: madera y paja',juego('h64','h47','h46',('h48',0,True),'h02','h10')),
 ('4','Pueblo de tejas',juego('m_roj9','h49',('m_roj5',1,False),('m_roj7',1,True),'l_centro2','h10')),
 ('5','Bosque: madera y domos con flores',juego('m_mad9','h43',('m_domo_a2',1,True),('m_domo_v2',1,True),'h02','h10')),
 ('6','Ciudad blanca y moderna',juego('h56','h37','h29','p_casa2','h00','h04')),
 ('7','Templo rojo y casas azules',juego('h79','h51','h50','h26','h00','h04')),
 ('8','Turquesa, junto al agua',juego('h57','h25','h33','h16','l_centro','l_tienda'))]
W2=[('9','Ikarus: gimnasio azul y casas turquesa',juego('i_gim','i_turq3','i_turq2','i_turq','i_cen','i_tie')),
 ('10','Celadon: casas rosas',juego('i_gim','i_rosa_c','i_rosa','i_rosa_g','i_gs_centro','i_tie')),
 ('11','Azafrán: piedra y madera',juego('i_lad_l','i_lad_s','i_lad_m','i_lad_c','i_gs_centro','i_tie')),
 ('12','Verde y mansión',juego('i_mansion','i_azul','i_verde','i_negra','i_gs_centro','i_tie'))]
import sys; EXTRA='extra' in sys.argv
if EXTRA: V=W2
if __name__=='__main__':
    fo=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); im={'1':petalia().im.convert('RGB')}
    for n,t,c in V:
        m=petalia(casas=c); v=llega(m,(0,11)); pies={d:(PU[d][0],PU[d][1]+1+dy) for d,dy in zip(PU,[0,0]+[0]*4)}
        for d,(b,px,py) in zip(('casa','gim','uno','cen','dos','tie'),c): pies[d]=(PU[d][0],py//16)
        esc=[(x,y) for y in range(10,14) for x in range(0,15)]+[(15,y) for y in range(9,18)]+[(16,10),(16,11)]+[(x,17) for x in range(15,28)]
        print(n,t,'| puertas cerradas:',[d for d,q in pies.items() if q not in v],'| escena:',[q for q in esc if not m.pasa(*q)],'| rodeos:',(6,11) in llega(m,(0,11),{(4,y) for y in range(10,14)}),(12,12) in llega(m,(0,11),{(8,y) for y in range(10,14)}),'| salida',(29,17) in v); im[n]=m.im.convert('RGB')
    ad=Image.open('/tmp/m/ha_pet.png').convert('RGB').crop((128,0,608,480))
    cel=[('Hoenn Adventures (para comparar)',ad),('1  Alpina dorada (el boceto de antes)',im['1'])]+[(f'{n}  {t}',im[n]) for n,t,_ in V]
    for fn,cs in ((('/tmp/out/petalia_alternativas_ikarus_gs.png',cel),('/home/claude/pokeemeraldTest/previews/mapa/petalia_alternativas_2.png',cel[1:])) if EXTRA else (('/tmp/out/petalia_alternativas_con_adventures.png',cel),('/home/claude/pokeemeraldTest/previews/mapa/petalia_alternativas.png',cel[1:]))):
        co=3 if len(cs) in(5,6,9) else 2; fi=-(-len(cs)//co); o=Image.new('RGB',(12+co*972,fi*1012+8),'#14161c'); d=ImageDraw.Draw(o)
        for i,(t,b) in enumerate(cs): X,Y=12+i%co*972,8+i//co*1012; d.text((X,Y+4),t,font=fo(30),fill='#ffd24a' if i or 'mapa/' in fn else '#7fe3b0'); o.paste(b.resize((960,960),0),(X,Y+46))
        o.save(fn)
    # the catalogue
    G=[('Gimnasios y edificios grandes',['gim_dorado','h62','h64','h79','h57','h63','h59','h56','h60','h58','h61','h78','h55','h77','h69','h70','h75','h68','h71','h65','h66','h72','h73','h74','h76','l_mansion','l_lab','v_lab','p_labc','m_inv','m_inv2','m_domo_v','m_domo_a','m_mad9','m_roj9']),
       ('Centros y Tiendas',['h00','h02','h06','l_centro','l_centro2','p_centro','h04','h08','h10','l_tienda','l_tarta']),
       ('Casas',['h12','h13','h15','h16','h17','h45','h14','h18','h19','h21','h28','h30','h31','h36','h20','h24','h33','h42','h22','h23','h34','h35','h25','h26','h43','h44','h38','h39','h40','h41','h32','h46','h47','h48','h49','h50','h51','h27','h29','h37','h52','h53','h54','h67','h80','l_verde','l_azul','l_alta','l_verdech','l_azulch','p_casa1','p_casa2','p_casa3','m_domo_v2','m_domo_a2','m_mad7','m_mad7b','m_mad5','m_roj7','m_roj7b','m_roj5'])]
    if EXTRA: G.append(('Ikarus y GS Chronicles',['i_'+k for k in 'gim liga museo mansion cupulas silph mart reloj hotel lad_l lad_g safari guarda lab_a juegos bici cen gs_centro tie turq turq2 turq3 azul verde verde_s verde_f negra gris anexo beis rosa rosa_c rosa_m rosa_g rosa_g2 rosa_t lad_m lad_c lad_2 lad_s fuente'.split()]))
    ED['gim_dorado']=gimnasio(); falta=set(ED)-{k for _,l in G for k in l}; print('fuera del catalogo',falta); W_=1240; o=Image.new('RGB',(W_,6000),(126,176,104)); d=ImageDraw.Draw(o); Y=8; n=0; num={}
    for t,l in G:
        d.rectangle((0,Y,W_,Y+38),fill='#14161c'); d.text((12,Y+4),t,font=fo(24),fill='#ffd24a'); Y+=48; X=12; fila=[]
        def suelta():
            global Y
            h=max(b.height for _,b,_ in fila)
            for k,b,x in fila: o.paste(b,(x,Y+24+h-b.height),b); d.text((x,Y),str(k),font=fo(20),fill='white',stroke_width=3,stroke_fill='#14161c')
            Y+=h+38
        for k in l:
            b=ED[k]; n+=1; num[n]=k; w=max(b.width,34)
            if X+w>W_-8: suelta(); fila=[]; X=12
            fila.append((n,b,X)); X+=w+14
        suelta()
    o.crop((0,0,W_,Y)).save('/home/claude/pokeemeraldTest/previews/mapa/edificios_catalogo.png'); json.dump(num,open('/tmp/kt/mg/edif/numeros.json','w'),indent=0); print(n,Y)
