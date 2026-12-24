import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']
import probar as P; from juego import *
P.G=G=Juego(); G.e.emu_hour(17); G.idioma(2)
W,H=82,28; im=np.zeros((H*16,W*16,3),np.uint8); ok=np.zeros((H*16,W*16),bool)
def foto(x,y,m='Route103',fs={},n=260):
    P.pon(m,x,y,vs={0x4021:250},fs={0x4000:0,**fs}); G.e.emu_hour(17); G.run(n); return np.asarray(G.foto().convert('RGB'))
try:
    for y in (3,12,21,24,8,17):
        for x in list(range(7,W-6,13))+[W-8]:
            a=foto(x,y); X,Y=(x-7)*16,(y*16-72)
            for r in range(160):
                if not 0<=Y+r<H*16: continue
                m=np.ones(240,bool)
                if 40<=r<=104: m[100:140]=False
                x1=min(240,W*16-X); q=m[:x1]&~ok[Y+r,X:X+x1]; im[Y+r,X:X+x1][q]=a[r,:x1][q]; ok[Y+r,X:X+x1]|=m[:x1]
except Fallo as e: print(e)
Image.fromarray(im).save('/tmp/ref/cap/mapa.png'); print(ok.mean())
V=[('Route103',24,14,{0x2D3:0}),('Route103',18,18,{}),('Route103',33,15,{}),('Route103',42,12,{0x864:1}),('Route103',58,17,{}),('OldaleTown',22,1,{}),('Route103',70,15,{}),('Route110',8,69,{})]
S=Image.new('RGB',(4*480,2*320))
for i,(m,x,y,fs) in enumerate(V): S.paste(Image.fromarray(foto(x,y,m,fs)).resize((480,320),0),(i%4*480,i//4*320))
S.save('/tmp/ref/cap/vistas.png')
