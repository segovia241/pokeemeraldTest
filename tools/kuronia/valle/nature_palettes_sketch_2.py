"""Eight palettes more (9 to 16), farther from one another; a fourth number softens the lawn's own texture (0 as it is, 1 flat)."""
import nature_palettes_sketch as N, numpy as np, colorsys
from PIL import Image
R_=N.R_; ME=np.array(N.CESPED.convert('RGB')).reshape(-1,3).mean(0)
P={
'9  Teselia viva: la 2 con más color y césped liso':dict(cesped=(-12,.98,1.02,.45),alta=(-10,1.02,.90),claro=(4,1.,.88),oscuro=(18,1.12,.82),roca=(3,.80,.92),camino=(1,.86,1.),agua=(2,1.,.96)),
'10  Teselia y mar: la 2 con agua turquesa':dict(cesped=(-13,.84,.98,.3),alta=(-16,.85,.92),claro=(6,.86,.90),oscuro=(20,1.,.86),roca=(4,.72,.93),camino=(2,.80,.98),agua=(-12,.98,1.)),
'11  Johto: verde limpio, roca chocolate, tierra beige':dict(cesped=(-4,.98,1.05,.55),alta=(-6,1.10,.86),claro=(4,1.10,.88),oscuro=(4,1.10,.84),roca=(-4,1.12,.78),camino=(-6,.74,1.01),agua=(6,.95,1.02)),
'12  Bosque profundo: todo un punto más oscuro':dict(cesped=(2,1.06,.84,.3),alta=(8,1.10,.76),claro=(12,1.05,.76),oscuro=(20,1.10,.72),roca=(-2,.90,.78),camino=(-3,1.05,.88),agua=(6,1.12,.80)),
'13  Musgo: verde oliva intenso, piedra gris':dict(cesped=(-24,1.12,.86,.3),alta=(-10,1.08,.80),claro=(-10,1.08,.80),oscuro=(4,.95,.80),roca=(6,.30,.86),camino=(2,.70,.92),agua=(0,.75,.86)),
'14  Primavera: lima claro, agua celeste':dict(cesped=(-16,1.02,1.09,.5),alta=(-14,1.06,1.),claro=(-6,1.04,1.02),oscuro=(-4,1.05,1.02),roca=(2,.80,1.04),camino=(4,.72,1.04),agua=(-4,.78,1.10)),
'15  Hoenn volcánica: tierra rojiza, verde tropical':dict(cesped=(-6,1.12,.98,.4),alta=(6,1.15,.86),claro=(2,1.15,.90),oscuro=(10,1.15,.84),roca=(-9,1.18,.82),camino=(-15,1.42,.91),agua=(-13,1.05,.97)),
'16  Menta: césped mentolado, bosque petróleo, roca malva':dict(cesped=(26,.78,1.01,.4),alta=(28,.95,.92),claro=(26,.95,.86),oscuro=(34,1.05,.80),roca=(-14,.55,.94),camino=(-4,.62,1.02),agua=(8,.90,1.)),
}
_c=N.cambia
def cambia(im,d):
    """the lawn's few tones drawn towards their mean, then the palette"""
    k=d.get('cesped',(0,1,1))
    if len(k)>3:
        a=np.array(im.convert('RGB')); u,i=np.unique(a.reshape(-1,3),axis=0,return_inverse=True); o=u.astype(float); m=[N.C5(tuple(int(v) for v in c)) in N.CE or (tuple(int(v) for v in c) in N.NAT and min(sum(abs(x-y) for x,y in zip(N.C5(tuple(int(v) for v in c)),q)) for q in N.CE)<=1) for c in u]
        w=np.unique(o[m],axis=0).mean(0) if any(m) else ME; o[m]=o[m]*(1-k[3])+w*k[3]; suave={tuple(int(v) for v in x) for x in o[m].astype(int)}
        im=Image.fromarray(o.astype(np.uint8)[i.reshape(-1)].reshape(a.shape)); N.NAT|=suave; N.CE|={N.C5(c) for c in suave}
    return _c(im,{f:q[:3] for f,q in d.items()})
if __name__=='__main__':
    N.P=P; CE0,NAT0=set(N.CE),set(N.NAT)
    def c(im,d): N.CE=set(CE0); N.NAT=set(NAT0); return cambia(im,d)
    N.cambia=c
    N.hoja('ruta102',(15,5,41,21),[('nate',0,24,12),('youngster',-2,33,10),('bug_catcher',0,18,10)],R_+'previews/mapa/paletas2_ruta102.png')
    N.hoja('petalia',(12,1,38,17),[('nate',0,22,13),('woman_4',0,27,14)],R_+'previews/mapa/paletas2_petalia.png')
    N.hoja('ruta104',(10,58,36,74),[('nate',0,23,61),('boy_1',0,27,73)],R_+'previews/mapa/paletas2_ruta104.png')
