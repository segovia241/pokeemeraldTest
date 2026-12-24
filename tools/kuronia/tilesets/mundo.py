# mundo.py : Littleroot, Route 101 and Oldale as tilesets that agree along their seams.
import sys,pickle; sys.path[:0]=['/tmp/kt']
import a_rom3 as A3, a_rom2 as A, numpy as np
from PIL import Image
D={k:pickle.load(open(f'/tmp/kt/c_{k}.pkl','rb')) for k in 'LRO'}
SEAM=dict(L=[(-4,1)],R=[(-4,1),(18,23)],O=[(20,25)]); NC=4
def arrs(k): return {q:np.array(D[k][q]) for q in('U','OV','F','F0')}
AR={k:arrs(k) for k in D}
def cell(k,x,y,b=0):
    at=lambda q:AR[k][q][(y+13)*16:(y+13)*16+16,(x+17)*16:(x+17)*16+16]
    if (x,y) in D[k]['walk'] and (at('OV')[:14,:,3]>127).any():
        o=at('OV'); return A.v555(at('U')[...,:3]),np.where(o[...,3]>127,A.v555(o[...,:3]),A.T),b
    f,g=A.v555(at('F')[...,:3]),A.v555(at('F0')[...,:3]); d=f!=g
    for q in(np.s_[:8,:8],np.s_[:8,8:],np.s_[8:,:8],np.s_[8:,8:]):
        if d[q].mean()>.97: g[q]=f[q]; d[q]=False
    if not d.any(): return f,np.full((16,16),A.T),b
    return g,np.where(d,f,A.T),(A.MB[b] if b else 0)|1<<12
def cells(k): bx,by,bw,bh=D[k]['box']; return [(x,y) for y in range(by,by+bh) for x in range(bx,bx+bw)]
en=lambda k,y:any(a<=y<=b for a,b in SEAM[k])
if __name__=='__main__':
    ce=[cell(k,x,y) for k in 'LRO' for x,y in cells(k) if en(k,y)]; print('franja',len(ce)); C=A3.cocina(ce,NC); clave=lambda c:(c[0].tobytes(),c[1].tobytes(),c[2]); pickle.dump((*C[:3],{clave(c):i for c,i in zip(ce,C[3])}),open('/tmp/kt/m_C.pkl','wb'))
