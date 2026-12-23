import sys,pickle; sys.path.insert(0,'/tmp/kt')
from PIL import Image,ImageDraw,ImageFont; import numpy as np
from vida_m import mon
sys.argv=['x','/tmp/kt/o2']; src=open('/tmp/kt/remaster.py').read().split('ts = Tileset()')[0]; exec(src.replace('__file__',"'/tmp/kt/remaster.py'"))
O=pickle.load(open('/tmp/kt/o5.pkl','rb')); G=O['talls']; OX,OY=8,5
base=Image.open('/tmp/kt/o5/town.png').convert('RGBA'); top=np.array(base); top[O['over']==-1]=0; top=Image.fromarray(top)
K=np.array(Image.open('/tmp/ref/k_tall.png').convert('RGBA')); d='/home/claude/segovia241/NoomEngine/_templates/project_base/graphics/'
cell=lambda a,x,y:a[y*16:y*16+16,x*16:x*16+16]
Q=[np.s_[:8,:8],np.s_[:8,8:],np.s_[8:,:8],np.s_[8:,8:]]; OUT=[(0,0),(0,7),(7,0),(7,7)]
def auto(x0,y0,extra):
    b=[[cell(K,x0+i,y0+j) for i in range(3)] for j in range(3)]; inner=[]
    for q in range(4):
        best=None
        for x,y in extra:
            c=cell(K,x,y)[Q[q]]; a=c[...,3]<128
            if a[OUT[q]] and 0<a.sum()<20 and (best is None or a.sum()<best[0]): best=(a.sum(),c)
        inner.append(best[1] if best else b[1][1][Q[q]])
    def f(o,x,y):
        g=lambda a,e:(x+a,y+e) in G; c=np.zeros((16,16,4),np.uint8)
        for q,(sx,sy) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
            h,v=g(sx,0),g(0,sy)
            if h and v and not g(sx,sy): c[Q[q]]=inner[q]; continue
            i=1 if h else (0 if sx<0 else 2); j=1 if v else (0 if sy<0 else 2); c[Q[q]]=b[j][i][Q[q]]
        blit(o,c,x,y)
    return f
def blit(o,c,x,y,dy=0): i=Image.fromarray(c); o.alpha_composite(i,((x+OX)*16,(y+OY)*16+dy))
def flat(c,dy=0): return lambda o,x,y: blit(o,c,x,y,dy)
def gsa(b,g=1):
    a=np.zeros((16,16,4),np.uint8); a[...,:3]=rgb(np.maximum(b,0)); a[...,3]=255
    if g: a[(b==GRASS)]=0
    return a
def gsf(o,x,y):
    g=lambda a,e:(x+a,y+e) in G; blit(o,gsa(gs(54),0),x,y)
    if not g(1,0): blit(o,gsa(gs(55)),x+1,y)
    if not g(-1,0): blit(o,gsa(gs(53)),x-1,y)
    if not g(0,1): blit(o,gsa(gs(62)),x,y+1)
im=lambda p:np.array(Image.open(d+p).convert('RGBA'))
E=im('tilesets/emerald/Outside.png'); U=im('tilesets/unova/outside.png'); bw='bw2_campo/mapas/texturas/aspertia_city/'
def solid(p): return Image.open(d+bw+p).convert('RGBA')
def bw2(o,x,y):
    for p in('kusa_ec3.png','kusa_ec2.png','kusa_ec1.png'):
        i=solid(p); o.alpha_composite(i,((x+OX)*16+(16-i.width)//2,(y+OY)*16+(16-i.height)//2-(2 if p=='kusa_ec1.png' else 0)))
lg=np.vstack([cell(E,3,1),cell(E,3,2)])
def tall2(o,x,y): blit(o,cell(E,3,2),x,y); blit(o,cell(E,3,1),x,y,-10)
row=lambda y,xs:[(x,y) for x in xs]
OPT=[('Actual: Ikarus',flat(gsa(ikb(25)))),('1. GS Chronicles',gsf),
 ('2. Tessera Kuronia: prado',auto(0,1,row(4,range(5))+[(3,1),(4,1),(3,3),(4,3),(2,0),(4,0)])),
 ('3. Tessera Kuronia: espigas',auto(0,11,row(14,range(5))+[(3,11),(4,11),(3,13),(4,13),(4,10)])),
 ('4. Tessera Kuronia: menta',auto(0,41,row(44,range(5))+[(3,41),(4,41),(3,43),(4,43),(2,40),(4,40)])),
 ('5. Tessera Kuronia: setos',auto(5,41,row(44,range(5,8))+[(7,40),(1,45),(0,46),(1,46),(0,48),(1,48),(0,49),(1,49)])),
 ('6. Tessera Kuronia: claro bajo',auto(2,46,row(49,range(2,8))+[(4,45),(5,46),(7,46),(5,48),(7,48)])),
 ('7. NoomEngine: Esmeralda',flat(cell(E,0,1))),('8. NoomEngine: muy alta',tall2),('9. NoomEngine: Blanco y Negro 2',bw2)]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); Z=mon('zigzagoon')['R'][0]
def scene(f,mons=1):
    o=base.copy()
    for x,y in sorted(G,key=lambda p:(p[1],p[0])): f(o,x,y)
    if mons: o.alpha_composite(Z,((6+OX)*16-8,(12+OY)*16-17))
    o.alpha_composite(top); return o
box=((2+OX)*16,(9+OY)*16,(13+OX)*16,(20+OY)*16); s=3; w,h=(box[2]-box[0])*s,(box[3]-box[1])*s
def sheet(l,p):
    o=Image.new('RGB',(2*w+36,((len(l)+1)//2)*(h+44)+8),'#15171c'); D=ImageDraw.Draw(o)
    for i,(n,f) in enumerate(l):
        x,y=12+i%2*(w+12),8+i//2*(h+44); D.text((x,y+4),n,font=F,fill='#fff'); o.paste(scene(f).convert('RGB').crop(box).resize((w,h),0),(x,y+34))
    o.save(p); print(o.size)
if __name__=='__main__': sheet(OPT[:6],'/tmp/out/hierba_alta_1.png'); sheet(OPT[6:],'/tmp/out/hierba_alta_2.png')
