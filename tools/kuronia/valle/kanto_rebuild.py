from kanto_maps import *
from PIL import ImageDraw
import glob
F=sorted(glob.glob('/tmp/dl/ikarus/*/Screenshots/*')); SE=[11,7,6,4,3,2,1]
def rehace(f,n):
    im=np.array(Image.open(f).convert('RGB')).astype(int); B=ik.build(n); ids=sorted(B); X=np.stack([np.array(B[i]) for i in ids]).astype(int)
    S=X[:,::2,::2].reshape(len(ids),-1)
    best=None
    for oy in range(16):
        for ox in range(16):
            r=np.random.default_rng(1); e=0
            H=(im.shape[0]-oy)//16; W=(im.shape[1]-ox)//16
            for _ in range(24):
                y,x=int(r.integers(H)),int(r.integers(W)); c=im[oy+y*16:oy+y*16+16,ox+x*16:ox+x*16+16][::2,::2].reshape(-1); e+=np.abs(S-c).mean(1).min()
            if best is None or e<best[0]: best=(e,oy,ox)
    e,oy,ox=best; H=(im.shape[0]-oy)//16; W=(im.shape[1]-ox)//16; o=np.zeros((H*16,W*16,3),np.uint8); mx=np.zeros((H,W)); idm=np.zeros((H,W),int)
    for y in range(H):
        for x in range(W):
            c=im[oy+y*16:oy+y*16+16,ox+x*16:ox+x*16+16]; d=np.abs(X-c).mean((1,2,3)); k=int(d.argmin()); o[y*16:y*16+16,x*16:x*16+16]=X[k]; mx[y,x]=d[k]; idm[y,x]=ids[k]
    return Image.fromarray(o),mx,(oy,ox,e/24)
if __name__=='__main__':
    for f,n in zip(F,SE):
        o,mx,b=rehace(f,n); o.save(f'/tmp/m/re{n:02d}.png'); print(f[-6:],n,b,o.size,'error medio %.1f'%mx.mean(),'celdas malas',int((mx>25).sum()))
        t=o.resize((o.width*2,o.height*2),0); d=ImageDraw.Draw(t)
        for x in range(0,o.width//16,4): d.text((x*32,0),str(x),fill='red'); d.line((x*32,0,x*32,t.height),fill='#803030')
        for y in range(0,o.height//16,4): d.text((0,y*32),str(y),fill='red'); d.line((0,y*32,t.width,y*32),fill='#803030')
        t.save(f'/tmp/m/reg{n:02d}.png')
