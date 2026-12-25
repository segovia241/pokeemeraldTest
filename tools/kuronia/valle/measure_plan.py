"""Reads any picture painted with Magiscarf's sheet back into a plan: one letter per cell, then measures it."""
import numpy as np,sys
from PIL import Image
from scipy import ndimage as nd
def plano(im,c):
    a=np.array(im.convert('RGB')).astype(int); H,W=a.shape[0]//c,a.shape[1]//c; P=np.empty((H,W),'<U1')
    K=dict(o=[(204,161,89),(216,179,97),(195,144,78),(164,126,63)],C=[(219,182,109),(226,190,114)],h=[(188,154,95),(204,170,106),(153,125,71),(144,120,74),(135,116,80),(122,97,57)],
      A=[(97,153,136),(118,168,149),(74,126,113),(80,110,84),(90,118,88)],R=[(153,148,134),(125,119,106),(96,90,77),(80,74,61)],S=[(195,190,176),(178,173,159)],
      T=[(230,168,88),(220,156,58),(189,122,51),(132,91,36),(236,120,110),(220,94,82),(201,66,56),(160,60,52),(240,183,114),(115,127,100),(144,152,124),(74,95,65),(178,170,144),(118,103,47)])
    n=[k for k in K for _ in K[k]]; q=np.array([v for k in K for v in K[k]])
    L=np.array(n)[((a[:,:,None]-q)**2).sum(-1).argmin(-1)]
    for y in range(H):
        for x in range(W):
            z=L[y*c:y*c+c,x*c:x*c+c]; f={k:(z==k).mean() for k in K}
            P[y,x]='A' if f['A']>.4 else 'T' if f['T']>.42 else 'C' if f['C']>.4 else 'h' if f['h']>.45 else 'R' if f['R']>.4 else 'S' if f['S']+f['R']>.6 else '.'
    return P
def tramo(M):
    """longest straight border of a mask, and the mean one"""
    r=[]
    for A in (M,M.T):
        for y in range(1,A.shape[0]):
            for s in (1,-1):
                d=(A[y].astype(int)-A[y-1]==s); n=0
                for v in list(d)+[False]:
                    if v: n+=1
                    elif n: r.append(n); n=0
    return max(r or [0]),np.mean(r or [0])
def informe(n,P):
    print('==',n,P.shape[::-1])
    for k,t in dict(T='árboles',A='agua',h='hierba',C='camino',R='roca').items():
        M=P==k; l,c=nd.label(M); s=nd.sum(M,l,range(1,c+1)) if c else []; s=sorted([int(v) for v in s if v>3],reverse=True); print(f'{t:8} {M.mean()*100:5.1f}%  manchas {len(s)} {s[:12]}  borde recto max {tramo(M)[0]} medio {tramo(M)[1]:.1f}')
if __name__=='__main__':
    for n,f,c,box in (('referencia','/tmp/ref/full.png',20,None),('boceto 3','/tmp/m/v.png',32,None)):
        im=Image.open(f); P=plano(im,c); informe(n,P)
        if n=='referencia': print('\n'.join(f'{y:2} '+''.join(r) for y,r in enumerate(P)))
