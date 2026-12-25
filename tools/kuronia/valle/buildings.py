"""The buildings, named: hNN from the big sheet Noom sent, m from Magiscarf, l from Luna Maddalena, p from Pablus94."""
from buildings_cut import *
from PIL import ImageEnhance
A3=np.array(Image.open(R+'tilesets/magiscarf/tileset_ver3.png').convert('RGBA'))
def limpio(x,y,w,h):
    import sys; sys.path[:0]=['/tmp/kt/mg']
    from hoja import RGBA
    a=RGBA[y*16:(y+h)*16,x*16:(x+w)*16].copy(); a[(a[...,:3]==(177,191,195)).all(-1),3]=0
    m=a[...,3]>0; l,n=nd.label(m); k=np.argmax(nd.sum(m,l,range(1,n+1)))+1; a[(l!=k)]=0; ys,xs=np.where(l==k); return Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1])
def luna(x0,y0,x1,y1):
    a=np.array(Image.open(R+'tilesets/lunamaddalena/random_tiles_reveangence.png').convert('RGBA')); a[a[...,3]<128]=0; a[a[...,3]>=128,3]=255; q=a[y0:y1,x0:x1]; m=q[...,3]>0; l,n=nd.label(m); k=np.argmax(nd.sum(m,l,range(1,n+1)))+1; q=q.copy(); q[l!=k]=0; ys,xs=np.where(l==k); return Image.fromarray(q[ys.min():ys.max()+1,xs.min():xs.max()+1])
E={f'h{i:02d}':Image.open(f'/tmp/kt/mg/edif/h{i:02d}.png') for i in range(81) if i not in(1,3,5,7,9,11)}
E|=dict(m_domo_v=limpio(0,126,9,13),m_domo_v2=limpio(10,130,7,9),m_domo_a=limpio(28,126,9,13),m_domo_a2=limpio(38,130,7,9),m_inv=limpio(16,140,5,9),m_inv2=limpio(22,140,5,9),
 m_mad9=limpio(31,140,9,9),m_mad7=limpio(41,140,7,9),m_mad7b=limpio(49,140,7,9),m_mad5=limpio(57,140,5,9),m_roj9=limpio(31,186,9,9),m_roj7=limpio(41,186,7,9),m_roj7b=limpio(49,186,7,9),m_roj5=limpio(57,186,5,9))
E|=dict(l_centro=luna(40,60,129,142),l_centro2=luna(128,56,212,142),l_tienda=luna(40,170,112,242),l_lab=luna(226,48,364,154),l_verde=luna(0,240,96,356),l_tarta=luna(106,262,192,390),l_azul=luna(230,188,328,301),l_alta=luna(329,170,398,301),l_verdech=luna(198,328,274,412),l_azulch=luna(368,322,444,406),l_mansion=luna(400,5,764,186))
C=lambda n:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/{n}.png').convert('RGBA')
E|={'p_'+n:C(n) for n in('casa1','casa2','casa3','centro','labc')}|{'v_lab':C('lab')}
import glob
E|={'i_'+f.split('/i_')[1][:-4]:Image.open(f) for f in sorted(glob.glob('/tmp/kt/mg/edif/i_*.png'))}      # i_*: Ikarus and GS Chronicles, from k5.py
if __name__=='__main__':
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16); 
    for j,L in enumerate((['h00','h04','h06','h08','h12','h13','h14','h15','h16','h18','h19','h21','h32','h38','h39','h40','h41','h47','h48','h49','h50','h51','h25','h26','h43','h52'],['h55','h56','h57','h59','h62','h63','h64','h79','h77','h46','h45','h27','h29','h37','h61','m_domo_v2','m_domo_a2','m_inv','m_mad9','m_mad7','m_mad5','m_roj9','m_roj7','m_roj5','l_centro','l_centro2','l_tienda','l_tarta','m_domo_v'])):
        o=Image.new('RGB',(1900,2400),(110,160,90)); d=ImageDraw.Draw(o); X=Y=h=0
        for k in L:
            b=E[k]; s=b.resize((b.width*2,b.height*2),0)
            if X+s.width+20>1900: X=0; Y+=h+44; h=0
            d.text((X,Y),f'{k} {b.width}x{b.height}',font=f,fill='yellow'); o.paste(s,(X,Y+20),s)
            for t in range(0,b.width,10): d.line((X+t*2,Y+20+s.height,X+t*2,Y+20+s.height+(12 if t%50==0 else 5)),fill='red' if t%50 else 'white')
            X+=max(s.width,150)+20; h=max(h,s.height)
        o.crop((0,0,1900,Y+h+44)).save(f'/tmp/m/ed{j}.png')
