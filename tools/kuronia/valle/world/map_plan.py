# planta.py : reads a map of the game as a plan of cells: path, water, tall grass, ledges, rock, trees
import pickle,numpy as np
from pals import v8
from viejos import junta
def planta(k):
    d=pickle.load(open(f'/tmp/rz/v_{k}.pk','rb')); g=d['g']; at=d['at'].astype(int); H,W=g.shape; im=v8(np.maximum(junta(d['N']),0)).astype(int)
    col=(g>>10&3); C=im.reshape(H,16,W,16,3).swapaxes(1,2)
    r,G,b=C[...,0],C[...,1],C[...,2]
    arena=((r>205)&(G>150)&(b<175)&(r>G)&(G>b+25)).mean((2,3)); roca=((r>G+20)&(G>b)&(r<215)&(r>80)).mean((2,3)); 
    return dict(d=d,W=W,H=H,im=im,at=at,b=at&255,col=col,arena=arena,roca=roca,ARB=d['ARB'])
if __name__=='__main__':
    import sys
    for k in sys.argv[1]:
        p=planta(k); T={}
        for n,x,y in p['ARB']:
            for q in ([(x-1,y),(x,y),(x-1,y-1),(x,y-1)] if n=='grande' else [(x,y)]): T[q]='T' if n=='grande' else 'i'
        print(k,p['W'],p['H'],'comportamientos',{int(v):int((p['b']==v).sum()) for v in np.unique(p['b'])})
        print('    '+''.join(str(x//10) if x%10==0 else ' ' for x in range(p['W'])));print('    '+''.join(str(x%10) for x in range(p['W'])))
        for y in range(p['H']):
            s=''
            for x in range(p['W']):
                b=p['b'][y,x]; s+=T.get((x,y)) or ('~' if b in(16,17,18,19,20,21,22) else 'J' if 56<=b<=63 else 'w' if b==2 else '=' if p['arena'][y,x]>.35 and not p['col'][y,x] else '#' if p['roca'][y,x]>.25 and p['col'][y,x] else 'o' if p['col'][y,x] else '.')
            print('%3d '%y+s)
