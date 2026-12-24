# ruta7.py : Route 101, three clean ways to join the two stretches of path (whole pieces, no worn pixels).
import sys; sys.path[:0]=['/tmp/kt']
import ruta6 as Z6; from ruta6 import *; import ruta as Q, villa as V
GAP={(5,9),(6,9),(5,10),(6,10),(5,11),(6,11)}; S0,G0_=set(Q.sandR)|{(5,8),(6,8),(5,12),(6,12)},set(Q.GRASS)-GAP
OPT={1:('1  Camino entero, sin hierba',S0|GAP,G0_-{(4,10)}),
     2:('2  Hierba entera, dos filas',(S0|{(5,11),(6,11)})-{(4,12),(8,12)},G0_|{(5,9),(6,9),(5,10),(6,10)}),
     3:('3  Camino entero con hierba encima',S0|GAP,G0_|{(5,10),(6,10),(5,9),(6,9)})}
def usa(k,people=()):
    _,Q.sandR,Q.GRASS=OPT[k]; W=setup3(people); keep=W['props']; p=plant()
    if k==3: W['props']=keep+[(p,x,y) for x,y in ((5,9),(6,9),(5,10),(6,10)) if not any(b.size==p.size and (x,y)==(u,v) for b,u,v in keep)]
    return W
if __name__=='__main__':
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); o=Image.new('RGB',(1500,770),'#14161c'); d=ImageDraw.Draw(o); P='/home/claude/pokeemeraldTest/previews/mapa/'
    for k in OPT:
        usa(k); sur,nor=(7,18),(10,0); print(k,'pasos',pasos(sur,nor),pasos(nor,sur),'obliga a hierba',nor not in reach(sur,Q.GRASS),'sobra',sorted(Q.GRASS-reach(sur)))
        usa(k,GENTE+[(mon(p)[q][0],x,y) for p,q,x,y in MONS]); m=shots(*M.town('KV','x'),0,2,15,15); i=(k-1)*500; o.paste(m.crop((0,0,164,240)).resize((492,720),0),(i+4,46)); d.text((i+8,12),OPT[k][0],font=F_(21),fill='#ffd24a')
        m=shots(*M.town('KV','x'),-6,-4,31,27); m.resize((m.width*3,m.height*3),0).save(f'/tmp/ref/r7_{k}.png')
    o.save(P+'ruta101_cruce_opciones.png')
