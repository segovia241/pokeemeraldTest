import pickle,numpy as np
from pals import v8
from PIL import Image
D=pickle.load(open('/tmp/rz/compilado.pk','rb'))
def meta(z,i):
    T,M=D['J'][z]; P=D['PAL'][z]; o=np.zeros((16,16,3),np.uint8); e,at=M.get(i,((0,)*8,0))
    for n,v in enumerate(e):
        if not v: continue
        a=T[v&1023]; a=a[:,::-1] if v&1024 else a; a=a[::-1] if v&2048 else a; p=v8(np.array([(0,0,0)]+list(P[v>>12])+[(31,0,31)]*15))[:16]; y,x=n%4//2*8,n%2*8; r=o[y:y+8,x:x+8]; r[a>0]=p[a[a>0]]
    return o
def dibuja(k,z=None):
    """map k with its own tilesets; Oldale with the one that is loaded where each row is seen from"""
    W,H=D['dim'][k]; o=np.zeros((H*16,W*16,3),np.uint8); c={}
    for y in range(H):
        for x in range(W):
            q=z or (k if k!='O' else 'M' if y<=15 else 'N' if y<=20 else 'S' if y<=27 else 'Z'); i=D['ID'][k,x,y]
            if (q,i) not in c: c[q,i]=meta(q,i)
            o[y*16:y*16+16,x*16:x*16+16]=c[q,i]
    return o
if __name__=='__main__':
    for k in 'LROAB': Image.fromarray(dibuja(k)).save(f'/tmp/rz/c_{k}.png')
    u=np.zeros((57*16,560,3),np.uint8); u[:448]=np.array(Image.open('/tmp/rz/c_R.png')); u[448:,32:544]=np.array(Image.open('/tmp/rz/c_L.png')); Image.fromarray(u).resize((1120,1824),0).save('/tmp/rz/z.png'); s=np.array(Image.open('/tmp/m/verde3.png').convert('RGB')); d=np.abs(s.astype(int)-u).max(-1); print('dif media',d.mean(),'>24:',(d>24).mean())
    Image.open('/tmp/rz/c_O.png').resize((1216,1088),0).save('/tmp/rz/z2.png')
