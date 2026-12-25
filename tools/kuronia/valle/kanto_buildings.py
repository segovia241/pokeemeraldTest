"""Buildings of Ikarus and GS Chronicles, whole and without their ground."""
from kanto_maps import *
from scipy import ndimage as nd
from PIL import ImageDraw,ImageFont
RE=lambda n:Image.open(f'/tmp/m/re{n:02d}.png').convert('RGB'); MA=lambda n:Image.open(f'/tmp/m/ik_{n}.png').convert('RGB'); TI=lambda n:Image.open(f'/tmp/kt/mg/edif/ik{n:02d}.png').convert('RGB')
G='/tmp/dl/pack/GBA-Tileset-Patches/GS Chronicles Tilesets/blocks/General.png'
col=lambda im,cs:{tuple(c) for x0,y0,x1,y1 in cs for c in np.unique(np.array(im)[y0:y1,x0:x1].reshape(-1,3),axis=0).tolist()}
SU=dict(g=col(RE(4),[(280,128,300,140),(144,80,200,96),(272,336,400,352)][:2])|col(RE(6),[(330,100,360,120)])); SU['s']=SU['g']|col(RE(4),[(170,185,300,205),(272,336,400,352)]); SU['r']=col(RE(11),[(40,140,60,220),(270,380,360,410),(60,60,63,100)]); SU['p']=SU['g']|col(RE(1),[(60,120,90,140),(30,30,60,60)]); SU['v']=SU['g']|col(RE(3),[(72,150,130,180)]); SU['c']=SU['g']|{c for c in col(RE(7),[(100,130,130,160),(400,200,470,212)]) if sum(c)<640}
SU['t']=SU['g']|{c for c in col(TI(1),[(0,185,80,272)]) if c[1]>190 and c[1]>c[0]+12 and c[1]>c[2]}; SU['w']=SU['s']|col(RE(6),[(20,300,40,330),(330,340,350,380)])
def recorta(im,x0,y0,x1,y1,k='g'):
    a=np.array(im.crop((x0,y0,x1,y1)))
    if k=='0': return Image.fromarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]))
    g=np.array([[tuple(p) in SU[k] for p in f] for f in a.tolist()]); b=np.pad(g,1,constant_values=True); l,n=nd.label(b); m=~(l==l[0,0])[1:-1,1:-1]; l,n=nd.label(m); q=np.argmax(nd.sum(m,l,range(1,n+1)))+1; m=l==q
    ys,xs=np.where(m); o=np.dstack([a,np.where(m,255,0).astype(np.uint8)]); return Image.fromarray(o[ys.min():ys.max()+1,xs.min():xs.max()+1])
IK=dict(gim=(RE(4),448,252,560,335),cen=(RE(4),320,232,400,307),tie=(RE(3),416,247,480,305),
 turq=(RE(4),240,114,336,177),turq2=(RE(4),608,98,704,161),turq3=(RE(4),496,386,576,449),bici=(RE(4),193,361,257,450),gris=(RE(6),432,308,496,385,'w'),verde_f=(RE(6),176,203,240,273),negra=(RE(3),128,432,208,499),verde=(RE(2),384,240,464,314),verde_s=(RE(2),384,128,464,193),
 reloj=(RE(7),67,28,141,181,'c'),mart=(RE(7),149,69,283,228,'0'),rosa_g=(RE(7),435,53,541,179,'0'),rosa_g2=(RE(7),291,53,397,179,'0'),rosa=(RE(7),740,389,828,469,'0'),rosa_c=(RE(7),244,389,316,469,'0'),rosa_m=(RE(7),724,261,828,341,'0'),rosa_t=(RE(7),324,405,380,549,'0'),hotel=(RE(7),500,261,652,341,'g'),fuente=(RE(7),186,270,246,330),
 museo=(RE(3),193,8,368,128,'v'),anexo=(RE(3),367,16,448,80,'v'),lad_g=(RE(11),64,35,176,112,'r'),lad_m=(RE(11),176,35,257,112,'r'),lad_c=(RE(11),80,147,144,224,'r'),lad_s=(RE(11),144,163,208,224,'r'),lad_l=(RE(11),448,419,593,496,'r'),lad_2=(RE(11),288,419,352,496,'r'),silph=(RE(11),256,129,401,369,'r'),
 azul=(TI(1),0,185,80,272,'t'),lab_a=(MA('PalletTown'),208,152,321,225,'p'),mansion=(MA('CinnabarIsland'),80,0,193,73),cupulas=(MA('CinnabarIsland'),79,94,193,164),liga=(MA('IndigoPlateau_Exterior'),96,0,272,96,'0'),juegos=(MA('SevenIsland'),160,96,240,161),safari=(MA('FuchsiaCity'),353,0,447,96,'0'),guarda=(MA('FuchsiaCity'),417,200,511,272,'0'),beis=(TI(2),16,511,81,576))
def retoca(k,b):
    a=np.array(b)
    if k=='reloj': t=recorta(RE(7),67,28,141,110,'g'); o=Image.new('RGBA',(74,152)); o.paste(t,((74-t.width)//2,0)); q=RE(7).crop((67,110,141,180)).convert('RGBA'); o.paste(q,(0,t.height)); a=np.array(o); a[t.height+40:,:1]=0; a[t.height+40:,73:]=0; a=a[:t.height+69]
    if k=='museo': a[105:,:63]=0; a[105:,111:]=0
    if k=='mansion': a[65:,:40]=0; a[65:,73:]=0; a[:,112:]=0
    if k=='cupulas': H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; f=np.maximum(np.abs(xx-56.5)-34,0)**2/23.5**2+np.maximum(np.abs(yy-33)-12,0)**2/23**2>1; f&=~((yy>54)&(xx>66)&(xx<95)); a[f]=0
    if k=='azul': a[:9,:28]=0; a[:9,54:]=0
    if k=='gs': a[60:,48:]=a[60:,:31][:,::-1]
    ys,xs=np.where(a[...,3]>0); return Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1])
if __name__=='__main__':
    L=[]
    for k,(im,*c) in IK.items():
        b=recorta(im,*c); b=retoca(k,b); b.save(f'/tmp/kt/mg/edif/i_{k}.png'); L.append((k,b))
    g=Image.open(G).convert('RGB'); 
    c=g.crop((0,288,80,368)); 
    for i,q in enumerate((0,1,1,1,2)): c.paste(g.crop((q*16,288,q*16+16,320)),(i*16,0))
    SU['G']=col(g,[(32,0,96,16),(0,368,40,384)])|SU['g']; b=retoca('gs',recorta(c,0,0,80,80,'G')); b.save('/tmp/kt/mg/edif/i_gs_centro.png'); L.append(('gs',b))
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14); o=Image.new('RGB',(1900,3000),(126,176,104)); d=ImageDraw.Draw(o); X=Y=h=0
    for k,b in L:
        s=b.resize((b.width*2,b.height*2),0)
        if X+s.width>1900: X=0;Y+=h+34;h=0
        d.text((X,Y),f'{k} {b.width}x{b.height}',font=f,fill='yellow'); o.paste(s,(X,Y+16),s)
        for t in range(0,b.width,10): d.line((X+t*2,Y+16+s.height,X+t*2,Y+16+s.height+(12 if t%50==0 else 5)),fill='red' if t%50 else 'white')
        X+=max(s.width,130)+14; h=max(h,s.height)
    o.crop((0,0,1900,Y+h+34)).save('/tmp/m/ikc.png')
