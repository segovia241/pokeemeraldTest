import numpy as np,os,json,sys
from PIL import Image
R='/tmp/base/'          # the repository as it was before the two tones (c4bfd5ef81)
def pal(d):
    out=[]
    for i in range(16):
        f=f'{d}/palettes/{i:02d}.pal'
        out.append([tuple(map(int,l.split())) for l in open(f).read().split('\n')[3:19]] if os.path.exists(f) else [(0,0,0)]*16)
    return np.array(out,np.uint8)
def ts(n):
    a,b=[R+f'data/tilesets/{q}/kuronia_{n}' for q in('primary','secondary')]
    T=np.zeros((1024,8,8),np.uint8)
    for d,o in((a,0),(b,512)):
        I=np.array(Image.open(d+'/tiles.png')); I=I if I.max()<16 else I//17
        h,w=I.shape; t=I.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8); T[o:o+len(t)]=t[:512]
    M=np.zeros((1024,8),'<u2'); 
    for d,o in((a,0),(b,512)): m=np.fromfile(d+'/metatiles.bin','<u2').reshape(-1,8); M[o:o+len(m)]=m
    at=np.zeros(1024,'<u2')
    for d,o in((a,0),(b,512)): m=np.fromfile(d+'/metatile_attributes.bin','<u2'); at[o:o+len(m)]=m
    p=pal(a); q=pal(b); p[6:13]=q[6:13]; return T,M,at,p
def meta(t,i):
    T,M,at,P=t; o=np.zeros((16,16,3),np.uint8); o[:]=P[0][0]
    for l in(0,1):
        for k in range(4):
            v=int(M[i,l*4+k]); a=T[v&1023]; a=a[:,::-1] if v&1024 else a; a=a[::-1] if v&2048 else a; y,x=k//2*8,k%2*8
            r=o[y:y+8,x:x+8]; m=a>0; r[m]=P[v>>12][a[m]]
    return o
def mapa(n,tn,t=None):
    l=next(l for l in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if l.get('name')==n+'_Layout'); g=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']); t=t or ts(tn); c={}
    o=np.zeros((l['height']*16,l['width']*16,3),np.uint8)
    for y in range(l['height']):
        for x in range(l['width']):
            i=int(g[y,x]&1023); c.setdefault(i,meta(t,i)) if i not in c else None; o[y*16:y*16+16,x*16:x*16+16]=c[i]
    return o,g,t
