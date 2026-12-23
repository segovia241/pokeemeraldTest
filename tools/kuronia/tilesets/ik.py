from PIL import Image,ImageDraw
import struct
R='/tmp/dl/ikarus/Ikarus Tileset Patch FR (V3.2)/Resources/'
def pal(p):
    b=open(p,'rb').read(); return [tuple(b[i:i+3]) for i in range(0,64,4)]
def tiles(n):
    im=Image.open(R+f'Tileset{n}/Tileset{n}.dib').convert('RGB'); p=pal(R+f'Tileset{n}/Tileset{n}.pal')
    miss=0; d={}
    for i,c in enumerate(p): d.setdefault(c,i)
    px=im.load(); out=[]
    for t in range(im.width*im.height//64):
        x0,y0=t%16*8,t//16*8; T=[]
        for y in range(8):
            for x in range(8):
                c=px[x0+x,y0+y]
                if c not in d: miss+=1; d[c]=min(range(16),key=lambda i:sum((a-b)**2 for a,b in zip(p[i],c)))
                T.append(d[c])
        out.append(T)
    print(n,im.size,'dup',16-len(set(p)),'miss',miss); return out
def bvd(n):
    b=open(R+f'Tileset{n}/Tileset{n}.bvd','rb').read()[4:-4]; k=len(b)//20
    return [struct.unpack_from('<8H',b,i*16) for i in range(k)]
def pals(n):return [pal(R+f'Tileset{n}/Pal{i}.pal') for i in range(13)]
def build(sec):
    t0,t1=tiles(0),tiles(sec); p0,p1=pals(0),pals(sec); P=p0[:7]+p1[7:]
    T=(t0+[[0]*64]*640)[:640]+t1
    def block(m):
        im=Image.new('RGB',(16,16),P[0][0]); q=im.load()
        for i,v in enumerate(m):
            t=v&1023; hf=v>>10&1; vf=v>>11&1; pl=v>>12
            if t>=len(T) or pl>=13: continue
            for y in range(8):
                for x in range(8):
                    c=T[t][(7-y if vf else y)*8+(7-x if hf else x)]
                    if c: q[i%2*8+x,i%4//2*8+y]=P[pl][c]
        return im
    B={i:block(m) for i,m in enumerate(bvd(0))}
    B.update({640+i:block(m) for i,m in enumerate(bvd(sec))}); return B
def atlas(B,lo,hi,fn,cols=20):
    ids=[i for i in range(lo,hi) if i in B]; S=48
    o=Image.new('RGB',(cols*S,((len(ids)+cols-1)//cols)*(S+10)),'#000'); d=ImageDraw.Draw(o)
    for k,i in enumerate(ids):
        x,y=k%cols*S,k//cols*(S+10); o.paste(B[i].resize((46,46),0),(x,y+10)); d.text((x+1,y-1),str(i),fill='#ff0')
    o.save(fn); print(fn,o.size)
if __name__=='__main__':
    B=build(1); atlas(B,0,320,'/tmp/kt/a0.png'); atlas(B,320,640,'/tmp/kt/a1.png'); atlas(B,640,1100,'/tmp/kt/a2.png')
    G=Image.open('/tmp/dl/pack/GBA-Tileset-Patches/GS Chronicles Tilesets/blocks/General.png').convert('RGB')
    g={i:G.crop((i%8*16,i//8*16,i%8*16+16,i//8*16+16)) for i in range(640)}
    atlas(g,0,320,'/tmp/kt/g0.png'); atlas(g,320,520,'/tmp/kt/g1.png')
