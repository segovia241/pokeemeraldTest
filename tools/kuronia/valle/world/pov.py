"""pov.py [map...] : what the player sees (Noom, 28 Dec 2026: "si bien de lejos el mapa puede parecer bien, lo que importa mas es lo que ve
el player ... viendo el pov del player y detectando que lugares se sienten vacios"). Stands on every cell reached on foot and looks at the
screen from there (15 x 10 cells, the player in the eighth column and sixth row), and counts how much of it is bare: ground one walks on with
nothing drawn on it (the kinds of ground that cover most of the map) and nobody standing there. Writes previews/mapa/pov_<map>.png: the map
with each cell colored by how bare its view is (green full, red bare), and the barest views as the screen shows them, each with its place
and its share of bare ground. Fix those first; a view over LIMITE is a fault."""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import numpy as np; from PIL import Image,ImageDraw; from collections import Counter
import collisions as c
LIMITE=45      # per cent of the screen that may be bare ground
def mira(m):
    co,el,be,im,j=c.lee(m); H,W=co.shape; ini=c.entradas(m,co,j); pie=c.anda(co,el,be,j,[p for p in ini if be[p[1],p[0]] not in c.AGUA],False)
    q=np.zeros((H,W),int)
    for lay,t,a,b in c.MAPAS[m]:
        l=c.L[lay]; d=np.fromfile(c.R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']); q[a:min(b+1,H)]=(d[a:min(b+1,H)]&1023)+1024*c.MAPAS[m].index((lay,t,a,b))
    n=Counter(int(q[y,x]) for x,y in pie); suelo={k for k,v in n.items() if v>=.03*len(pie)}
    gente={(o['x'],o['y']) for o in j['object_events']}|{(o['x'],o['y']) for o in j['bg_events']}
    pelado=np.zeros((H,W),bool)
    for y in range(H):
        for x in range(W): pelado[y,x]=not co[y,x] and int(q[y,x]) in suelo and (x,y) not in gente
    v={}
    for x,y in pie:
        x0,y0=x-7,y-5; a=pelado[max(0,y0):y0+10,max(0,x0):x0+15]; v[(x,y)]=100*a.sum()//150
    return im,pie,v,pelado,W,H
def vista(im,p,pelado):
    x,y=p; o=Image.new('RGB',(240,160),(0,0,0)); o.paste(Image.fromarray(im).crop(((x-7)*16,(y-5)*16,(x+8)*16,(y+5)*16)),(0,0)); d=ImageDraw.Draw(o,'RGBA')
    for yy in range(10):
        for xx in range(15):
            X,Y=x-7+xx,y-5+yy
            if 0<=Y<pelado.shape[0] and 0<=X<pelado.shape[1] and pelado[Y,X]: d.rectangle((xx*16,yy*16,xx*16+15,yy*16+15),fill=(255,40,40,70))
    d.rectangle((7*16+3,5*16-6,7*16+12,5*16+13),fill=(255,255,255,255),outline=(0,0,0,255)); return o
def hoja(m):
    im,pie,v,pelado,W,H=mira(m); mapa=Image.fromarray(im).convert('RGB'); d=ImageDraw.Draw(mapa,'RGBA')
    for (x,y),s in v.items():
        t=min(1,s/60); d.rectangle((x*16+4,y*16+4,x*16+11,y*16+11),fill=(int(255*t),int(255*(1-t)),40,200))
    peores=[]
    for p,s in sorted(v.items(),key=lambda k:-k[1]):
        if all(abs(p[0]-a[0])>=7 or abs(p[1]-a[1])>=5 for a,_ in peores): peores.append((p,s))
        if len(peores)==6: break
    k=min(1,720/mapa.width); mapa=mapa.resize((int(mapa.width*k),int(mapa.height*k)))
    o=Image.new('RGB',(max(mapa.width,3*244),mapa.height+2*180+8),(18,20,26)); o.paste(mapa,(0,0)); d=ImageDraw.Draw(o)
    for i,(p,s) in enumerate(peores):
        X,Y=i%3*244,mapa.height+8+i//3*180; o.paste(vista(im,p,pelado),(X,Y+14)); d.text((X+2,Y+1),f'{i+1}. {p}: {s} % pelado'+(' (falla)' if s>LIMITE else ''),fill=(240,200,90) if s>LIMITE else (160,220,170))
    os.makedirs(c.R+'previews/mapa',exist_ok=True); o.save(c.R+f'previews/mapa/pov_{m}.png')
    n=sum(1 for s in v.values() if s>LIMITE); print(f'{m}: {len(v)} casillas a pie; vista mas pelada {peores[0][1]} % en {peores[0][0]}; por encima de {LIMITE} %: {n}'); return peores
if __name__=='__main__':
    for m in sys.argv[1:] or [k for k in c.MAPAS if 'Center' not in k]: hoja(m)
