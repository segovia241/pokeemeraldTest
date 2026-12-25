from kanto_maps import *
from PIL import ImageDraw
import glob,os
def tira(B,ids,fn=None):
    o=Image.new('RGB',(128,(len(ids)+7)//8*16),'#f0f')
    for k,i in enumerate(ids):
        if i in B: o.paste(B[i],(k%8*16,k//8*16))
    return o
out=[]
for n in (0,1,2,3,4,5,6,7,8,9,10,11,58,61):
    B=ik.build(n if n else 1); ids=list(range(0,640)) if n==0 else [i for i in range(640,1024) if i in B]; t=tira(B,ids); t.save(f'/tmp/kt/mg/edif/ik{n:02d}.png'); out.append((f'ik{n}',t))
G='/tmp/dl/pack/GBA-Tileset-Patches/GS Chronicles Tilesets/blocks/'
gs=[(k,Image.open(G+k+'.png').convert('RGB')) for k in('General','PalletTown','ViridianCity','PewterCity','CeruleanCity','LavenderTown','VermilionCity','CeladonCity','FuchsiaCity','CinnabarIsland','IndigoPlateau','SaffronCity','SeviiIslands123','SeviiIslands45','SeviiIslands67','IslandHarbor')]
def hoja(L,fn,H=1000):
    cols=[]
    for n,t in L:
        for y in range(0,t.height,H//2): cols.append((n,y,t.crop((0,y,128,min(y+H//2,t.height)))))
    o=Image.new('RGB',(len(cols)*266,H+16),'#222'); d=ImageDraw.Draw(o)
    for i,(n,y,t) in enumerate(cols): o.paste(t.resize((256,t.height*2),0),(i*266,16)); d.text((i*266,2),f'{n} fila {y//16}',fill='yellow')
    m=8; f=-(-len(cols)//m); r=Image.new('RGB',(m*266,f*(H+20)),'#222')
    for k in range(f): r.paste(o.crop((k*m*266,0,(k+1)*m*266,H+16)),(0,k*(H+20)))
    r.save(fn); print(fn,r.size,len(cols))
hoja([(n,t) for n,t in out if n=='ik0' or n in('ik1','ik2','ik3')],'/tmp/m/k_a.png'); hoja([q for q in out if q[0] in('ik4','ik5','ik6','ik7')],'/tmp/m/k_b.png'); hoja([q for q in out if q[0] in('ik8','ik9','ik10','ik11','ik58','ik61')],'/tmp/m/k_c.png'); hoja(gs[:7],'/tmp/m/k_d.png'); hoja(gs[7:],'/tmp/m/k_e.png')
