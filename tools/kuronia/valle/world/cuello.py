# cuello.py : the southern way out of Oldale (rows 28 to 33) drawn with the ground of the new Route 101
import sys,os; os.environ.update(ESTACION='verano',VERDE='3'); sys.path[:0]=['/tmp/kt/mg','/tmp/rz']; os.chdir('/tmp/kt/mg')
import ruta2 as r, motor, numpy as np, pickle
from PIL import Image
from pals import v8
G={}; O_=motor.Mapa.pinta
def pinta(s): G['base']=s.im.copy(); G['sp']=[(pie,i,np.array(b),x,y) for pie,i,b,x,y in s.sp]; O_(s)
N0=28; W,H=38,8
F=lambda d:motor.filas(d,W,H); T=r.T; O=pickle.load(open('/tmp/rz/v_O.pk','rb')); old=Image.open('/tmp/rz/nuevo_O.png').convert('RGBA')
m=motor.Mapa(W,H,sem=9); tip=m.nivel(np.ones((H,W),bool),False,39,72,lambda x,y:76)
P=F([((0,1),[(18,20)]),((2,3),[(17,20)]),((3,4),[(17,19)]),((5,7),[(17,18)])]); m.anillo(P,lambda x,y:T(74,88+(x+y)%2),56,50,59,50,True)
FO=F([((0,7),[(0,14),(23,37)])])
AR=set(); OCU=set(); ARB=[]; gr=[(x,y-N0) for n,x,y in O['ARB'] if n=='grande']
def arbol(x,y): AR.update({(x-1,y),(x,y),(x-1,y-1),(x,y-1)}); ARB.append((x,y))
for x,y in gr:                                              # the town's own trees whose foot is in the first two rows
    if y in(0,1) and (x<=11 or x>=25): arbol(x,y)
VIEJOS=set(ARB)
from viejos import fresco as tono_viejo
for x in range(1,39,2):
    if x<=13 or x>=25: arbol(x,3 if (x*5)%7<4 and x!=13 else 4)
arbol(13,2)
for x,y,_ in r.ARB:
    if y<=2: arbol(x,y+6)
def fino(x,y): m.cosa((r.ROMF if r.fresco(x,y-6) else r.ROMT)['fino'],x,y+1-3,pie=y+1); OCU.add((x,y))
PIES=set(ARB)|{(x,y+6) for x,y,_ in r.ARB}
for x,y in PIES:
    for lado in(-1,1):
        if all(q in PIES or not 0<=q[0]<=W for q in((x+2*lado,y),(x,y+2),(x+2*lado,y+2))): m.im.paste((38,98,62,255),(int(x*16-(16 if lado<0 else 0)),int(y*16+2),int(x*16+(0 if lado<0 else 16)),int(y*16+16)))
for x,y in ARB:
    b=(r.ROMF if (tono_viejo(x,y-6) if (x,y) in VIEJOS else r.fresco(x,y-6)) else r.ROMT)['grande']; m.cosa(b,x-2,y+1-3,pie=y+1)
for x,y in r.FIN:
    if y<=1: fino(x,y+6)
fino(16,2); fino(22,1); fino(22,5) if (22,5) not in AR else None
for b,x,y in((T(87,67),21,3),): m.cosa(b,x,y+1-b.height/16,pie=y+1); OCU.add((x,y))
for t,x,y in((T(106,83),21,1),(T(105,84),17,1),(T(104,83),16,4),(T(103,83),20,5),(T(105,84),21,5),(T(106,84),15,3)):
    if (x,y) not in AR: m.p(t,x,y)
motor.Mapa.pinta=pinta; m.pinta(); motor.Mapa.pinta=O_
im=np.array(m.im.convert('RGB')); pas={(x,y) for y in range(6) for x in range(14,23) if tip.get((x,y))=='suelo' and (x,y) not in AR|OCU}
if __name__=='__main__':
    pickle.dump(dict(G,im=im,W=W,H=H,pas=pas),open('/tmp/rz/cuello.pk','wb')); o=np.array(old.convert('RGB')); ru=np.array(r.m.im.convert('RGB'))
    u=np.concatenate([o[14*16:N0*16],im[:96],np.pad(ru,((0,0),(0,48),(0,0)))[:14*16]]); Image.fromarray(u).resize((u.shape[1]*2,u.shape[0]*2),0).save('/tmp/rz/cu.png')
    for y in range(6): print(''.join('.' if (x,y) in pas else '#' for x in range(W)))
    print('ruta fila 0',''.join('.' if r.pas((x,0)) else '#' for x in range(35)))
