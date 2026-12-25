import sys,os,pickle; os.environ['TONO']='1'
n=sys.argv[1]; m_=__import__(n); import numpy as np
X0,W1,H1=(4,32,29) if n=='raiz8' else (0,35,28)
g=lambda a:(a//8*8).astype(np.uint8); nor=lambda q:min(q.tobytes(),q[:,::-1].copy().tobytes(),q[::-1].copy().tobytes(),q[::-1,::-1].copy().tobytes())
full=g(np.array(m_.m.im.convert('RGB')))[:H1*16,X0*16:(X0+W1)*16]; base=g(m_.BASE)[:H1*16,X0*16:(X0+W1)*16]; dif=(full!=base).any(-1); ov=np.dstack([full*dif[...,None],dif.astype(np.uint8)*255])
T=lambda a:{nor(a[y:y+8,x:x+8]) for y in range(0,a.shape[0],8) for x in range(0,a.shape[1],8)}
A,B=T(base),T(ov); pickle.dump((A,B),open(f'/tmp/m/{n}.pk','wb')); print(n,len(A),len(B))
