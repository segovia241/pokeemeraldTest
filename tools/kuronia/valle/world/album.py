"""album.py : every finished map, drawn from the files the ROM is built from, one by one and all together; and a sheet of real captures. Output: previews/mapa/album/"""
import sys,os,json,re; R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../../..')+'/'
import numpy as np; from PIL import Image,ImageDraw,ImageFont
sys.path[:0]=[R+'tools/kuronia/valle/world']; import render as r; r.R=R
O=R+'previews/mapa/album/'; os.makedirs(O,exist_ok=True); L={x['id']:x for x in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if x.get('id')}
def capa(lay,tn):
    l=L[lay]; g=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']); t=r.ts(tn); c={}
    return np.concatenate([np.concatenate([c[i] if i in c else c.setdefault(i,r.meta(t,i)) for i in map(int,f&1023)],1) for f in g],0)
def partes(*p):                                          # (layout, tileset, first row, last row)
    C=[capa(q[0],q[1]) for q in p]; o=np.zeros_like(C[0])
    for c,(_,_,a,b) in zip(C,p): o[a*16:(b+1)*16]=c[a*16:(b+1)*16]
    H,W=o.shape[0]//16,o.shape[1]//16; n=0                # a cell nobody sees from this part is empty in its layout: take it from another
    for y in range(H):
        for x in range(W):
            q=np.s_[y*16:y*16+16,x*16:x*16+16]
            if o[q].max(): continue
            v=[c[q] for c in C if c[q].max()]+[o[np.s_[(y+b)*16:(y+b)*16+16,(x+a)*16:(x+a)*16+16]] for a,b in((0,2),(0,-2),(2,0),(-2,0),(4,0),(-4,0),(0,4),(0,-4)) if 0<=y+b<H and 0<=x+a<W and o[(y+b)*16:(y+b)*16+16,(x+a)*16:(x+a)*16+16].max()]
            if v: o[q]=v[0]; n+=1
    print('casillas nunca vistas',n); return o
M={'villa_raiz':capa('LAYOUT_LITTLEROOT_TOWN','littleroot'),'ruta101':capa('LAYOUT_ROUTE101','route101'),'ruta103':capa('LAYOUT_ROUTE103','route103'),'ruta102':capa('LAYOUT_ROUTE102','route102'),'petalia':capa('LAYOUT_PETALBURG_CITY','petalburg'),'ruta104':partes(('LAYOUT_ROUTE104_NORTH','route104_lake',0,41),('LAYOUT_ROUTE104','route104_beach',42,87))}
c=open(R+'src/overworld.c').read(); c=c[c.index('sOldaleParts[] ='):]; c=c[:c.index('};')]; ps=re.findall(r'\{\s*(LAYOUT_OLDALE_TOWN(\w*)),\s*(-?\w+),\s*(\w+)',c); fin=-1; p=[]
for lay,s,a,b in ps:
    b=min(int(b,0),33) if b[0].isdigit() else 33; p.append((lay,'oldale'+s.lower(),fin+1,b)); fin=b
p[-1]=(*p[-1][:3],33); print(p); M['pueblo_escaso']=partes(*p)
POS=dict(ruta101=(0,0),villa_raiz=(2,28),pueblo_escaso=(0,-34),ruta103=(6,-62),ruta102=(-61,-31),petalia=(-99,-36),ruta104=(-132,-95)); NOM=dict(villa_raiz='VILLA RAÍZ',ruta101='RUTA 101',pueblo_escaso='PUEBLO ESCASO',ruta103='RUTA 103',ruta102='RUTA 102',petalia='CIUDAD PETALIA',ruta104='RUTA 104')
X0,Y0=-134,-97; W,H=224,156; o=Image.new('RGB',(W*16,H*16),(22,26,36)); d=ImageDraw.Draw(o); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',56)
for n in ('ruta104','petalia','ruta102','pueblo_escaso','ruta103','ruta101','villa_raiz'):
    im=Image.fromarray(M[n]); im.save(O+n+'.png'); x,y=POS[n]; k=7*16 if n=='petalia' else 0; o.paste(im.crop((k,0,im.width,im.height)),((x-X0)*16+k,(y-Y0)*16))
def rot(n,x,y): d.text((x*16,y*16),NOM[n],fill=(250,240,200),font=ft,stroke_width=5,stroke_fill=(22,26,36))
rot('ruta104',52,30); rot('petalia',44,92); rot('ruta102',88,95); rot('pueblo_escaso',101,59); rot('ruta103',142,30); rot('ruta101',171,108); rot('villa_raiz',170,137)
o.save(O+'mundo.png'); print(o.size)
