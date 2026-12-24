# saca.py : what each sketch puts in every cell: ground, sprites with their foot row, walkable cells
import sys,os,pickle; os.environ['ESTACION']='verano'; sys.path[:0]=['/tmp/kt/mg']; os.chdir('/tmp/kt/mg')
import numpy as np, motor
from PIL import Image
G={}
def pinta(s,_o=motor.Mapa.pinta): G['base']=s.im.copy(); G['sp']=[(pie,i,np.array(b),x,y) for pie,i,b,x,y in s.sp]; _o(s)
motor.Mapa.pinta=pinta
n=sys.argv[1]; m_=__import__(n)
keep={k:getattr(m_,k) for k in 'TI P2 HI WA W H TR OCU esc REP PUERTA PARED CASAS ARB'.split()}
keep['pas']={(x,y) for y in range(m_.H) for x in range(m_.W) if m_.pas((x,y))}
pickle.dump(dict(G,**keep,im=np.array(m_.m.im.convert('RGB'))),open(f'/tmp/rz/{n}.pk','wb')); print(n,len(G['sp']),len(keep['pas']))
