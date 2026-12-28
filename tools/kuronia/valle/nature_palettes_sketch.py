"""The maps as they are, in other palettes: only the colours of nature change (lawn, tall grass, trees, rock, path, water). Not one tile more."""
import sys,io,contextlib; sys.path[:0]=['/tmp/kt/mg','/tmp/rz']; import numpy as np; from PIL import Image,ImageDraw,ImageFont
from nature_standard import *; import colorsys
R_='/home/claude/pokeemeraldTest/'
cols=lambda *I:{tuple(int(v) for v in p[:3]) for i in I for p in np.array(i.convert('RGBA')).reshape(-1,4) if p[3]>0}
C5=lambda c:tuple(v>>3 for v in c)
ARB={C5(c) for c in cols(*ARBOL.values(),*DEBAJO.values(),*PINO.values())}; CLA={C5(c) for c in cols(ARBOL['c'],DEBAJO['c'],PINO['c'])}; CE={C5(c) for c in cols(CESPED)}
OSC={C5(c) for c in cols(ARBOL['p'],DEBAJO['p'],PINO['p'])}
album=lambda n,c=None:np.array(Image.open(R_+f'previews/mapa/album/{n}.png').convert('RGB').crop(c) if c else Image.open(R_+f'previews/mapa/album/{n}.png').convert('RGB'))
NAT={tuple(int(v) for v in p) for a in (album('ruta102'),album('ruta103'),album('ruta101'),album('ruta104',(0,62*16,768,1408))) for p in np.unique(a.reshape(-1,3),axis=0)}      # the colours of the wild maps: a building's own ones are left alone
def familia(c):
    h,s,v=colorsys.rgb_to_hsv(*[x/255 for x in c]); h*=360; q=C5(c)
    if c not in NAT or v<.16 or s<.10: return None                                # buildings, outlines, white foam
    if 40<=h<78 and v>.66 and s<.42: return 'camino'                              # sand, though one of its tones leans to green
    if 60<=h<190:
        d=lambda S:min(sum(abs(a-b) for a,b in zip(q,k)) for k in S); L=sorted((d(S),n) for n,S in enumerate((CE,CLA,OSC)))
        if L[0][0]<=3: return ('cesped','claro','oscuro')[L[0][1]]
    if 178<=h<=235: return 'agua'
    if 60<=h<178: return 'alta' if h>138 else 'cesped'
    if h<60: return 'camino' if v>.86 and s<.45 and h>32 else 'roca'
    return None                                                                   # flowers keep theirs
# family: (hue shift, saturation x, value x, tint, how much of it)
P={
'1  Ahora':{},
'2  Teselia: césped oliva suave, bosque azulado':dict(cesped=(-13,.84,.98),alta=(-16,.85,.92),claro=(6,.86,.90),oscuro=(20,1.,.86),roca=(4,.72,.93),camino=(2,.80,.98),agua=(4,.88,.95)),
'3  Cálida: césped amarillento, roca naranja':dict(cesped=(-22,1.10,1.04),alta=(-34,1.08,.96),claro=(-14,1.08,1.),oscuro=(-10,1.05,.95),roca=(-3,1.25,1.),camino=(-3,1.12,1.01),agua=(-6,.95,1.05)),
'4  Fresca: verdes azulados, roca gris, arena pálida':dict(cesped=(16,.88,.98),alta=(10,.95,.93),claro=(18,.95,.96),oscuro=(18,1.,.92),roca=(6,.38,.90),camino=(3,.62,.98),agua=(3,1.05,.97)),
'5  Pastel: todo más claro y suave':dict(cesped=(-4,.68,1.05),alta=(-4,.70,1.02),claro=(-2,.74,1.06),oscuro=(2,.74,1.12),roca=(2,.70,1.05),camino=(0,.72,1.01),agua=(-3,.70,1.07)),
'6  Contraste: césped claro, bosque muy oscuro':dict(cesped=(-8,.92,1.06),alta=(2,1.12,.88),claro=(6,1.08,.80),oscuro=(14,1.12,.72),roca=(0,.95,.86),camino=(0,.85,1.02),agua=(6,1.15,.90)),
'7  Esmeralda: verde joya, agua turquesa':dict(cesped=(12,1.12,.96),alta=(16,1.10,.90),claro=(16,1.12,.92),oscuro=(16,1.12,.86),roca=(-2,.85,.95),camino=(0,.90,1.),agua=(-14,1.02,.98)),
'8  Atardecer suave: verdes dorados, sombras violeta':dict(cesped=(-26,.95,1.),alta=(-30,.90,.90),claro=(-22,.98,.95),oscuro=(20,.72,.86),roca=(-8,1.05,.94),camino=(-6,1.10,1.),agua=(10,.85,.92)),
}
def cambia(im,d):
    a=np.array(im.convert('RGB')); k=a.reshape(-1,3); u,i=np.unique(k,axis=0,return_inverse=True); o=u.copy()
    for n,c in enumerate(u):
        f=familia(tuple(int(v) for v in c)); q=d.get(f)
        if q is None: continue
        h,s,v=colorsys.rgb_to_hsv(*[x/255 for x in c]); r=colorsys.hsv_to_rgb((h+q[0]/360)%1,min(1,s*q[1]),min(1,v*q[2])); o[n]=[min(248,int(round(x*31))*8+int(round(x*31))//4) for x in r]
    return Image.fromarray(o[i.reshape(-1)].reshape(a.shape))
def gente(im,L):
    im=im.convert('RGBA')
    for n,f,x,y in L:
        b=Image.open(R_+'graphics/object_events/pics/people/kuronia/'+n+'.png'); a=np.array(b); p=np.array(b.getpalette()[:48]).reshape(16,3); q=a[:32,abs(f)*32:abs(f)*32+32]; q=q[:,::-1] if f<0 else q
        im.alpha_composite(Image.fromarray(np.dstack([p[q%16],(q>0)*255]).astype(np.uint8)),(x*16-8,y*16-16))
    return im.convert('RGB')
def hoja(png,caja,quien,sale,cols_=2,s=2):
    B=Image.open(R_+f'previews/mapa/album/{png}.png').convert('RGB'); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); w,h=[(caja[i+2]-caja[i])*16*s for i in(0,1)]; n=len(P); o=Image.new('RGB',(cols_*(w+10)-10,-(-n//cols_)*(h+42)),(22,26,36)); d=ImageDraw.Draw(o)
    for i,(t,q) in enumerate(P.items()):
        im=gente(cambia(B,q),quien).crop([v*16 for v in caja]).resize((w,h),0); x,y=i%cols_*(w+10),i//cols_*(h+42); d.text((x+8,y+8),t,font=ft,fill=(250,240,200)); o.paste(im,(x,y+42))
    o.save(sale); print(sale,o.size)
if __name__=='__main__':
    hoja('ruta102',(15,5,41,21),[('nate',0,24,12),('youngster',-2,33,10),('bug_catcher',0,18,10)],R_+'previews/mapa/paletas_ruta102.png')
    hoja('ruta104',(10,58,36,74),[('nate',0,23,61),('boy_1',0,27,73)],R_+'previews/mapa/paletas_ruta104.png')
    hoja('petalia',(12,1,38,17),[('nate',0,22,13),('woman_4',0,27,14)],R_+'previews/mapa/paletas_petalia.png')
