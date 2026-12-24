# r102n_puentes.py : five bridges for Route 102's stream, on the same spot
import sys; sys.argv=['r102n.py','4']; sys.path[:0]=['/tmp/kt']
exec(open('/tmp/kt/r102n.py').read().split("if __name__=='__main__'")[0])
import skins
IK=OR.ikset(1) if hasattr(OR,'ikset') else skins.ikset(1)
C=lambda *b:KZ_.crop(b).convert('RGBA')
def tinte(b,ramp,lo=60,hi=200):
    a=np.array(b.convert('RGBA')); q=a[...,:3].astype(float); l=q.mean(-1); m=a[...,3]>128; r=np.array(ramp,float); t=np.clip((l-lo)/(hi-lo),0,1)*(len(r)-1); i=np.clip(t.astype(int),0,len(r)-2); f=(t-i)[...,None]; c=r[i]*(1-f)+r[i+1]*f; a[m,:3]=c[m]; a[~m]=0; return Image.fromarray(a)
MAD=[[58,34,28],[104,62,44],[152,100,66],[190,138,92],[222,178,124]]
def limpia(b): a=np.array(b); q=a.astype(int); a[(q[...,1]>q[...,0]+6)&(q[...,1]>q[...,2]+6)]=0; return Image.fromarray(a)
def b1():
    o=Image.new('RGBA',(96,40)); d=ImageDraw.Draw(o); d.rectangle((0,32,95,37),fill=(92,54,40,255)); d.rectangle((0,38,95,38),fill=(52,30,28,255))
    for y in (0,1):
        for i in range(6): o.paste(skins.Image.fromarray(np.array(IK(453 if i in(0,) else 455 if i==5 else 454).convert('RGBA'))),(i*16,y*16))
    return o,(26*16,10*16)
def b2():
    s=tinte(C(561,896,608,944),MAD,40,190); o=Image.new('RGBA',(96,50)); d=ImageDraw.Draw(o)
    for x in (0,48): o.alpha_composite(s,(x,0))
    return o,(26*16,9*16+2)
def b3():
    m=np.array(C(512,880,560,942)); m[:17]=0; m=tinte(Image.fromarray(m),MAD,50,185); l=tinte(C(496,904,512,943),MAD,40,190); o=Image.new('RGBA',(112,64))
    o.alpha_composite(m.crop((0,0,32,62)),(16,0)); o.alpha_composite(m.crop((16,0,32,62)),(48,0)); o.alpha_composite(m.crop((16,0,48,62)),(64,0)); o.alpha_composite(l,(0,24)); o.alpha_composite(l,(96,24)); return o,(29*16-56,8*16+7)
def b4(): return limpia(C(744,881,840,950)),(26*16,12*16-4-47)
def b5():
    o=tinte(puente(),MAD,60,190); n=Image.new('RGBA',(96,59+14)); n.paste(o.crop((0,0,96,25)),(0,0)); [n.paste(o.crop((0,25,96,26)),(0,25+k)) for k in range(14)]; n.paste(o.crop((0,25,96,59)),(0,39)); return n,(26*16,12*16-4-41)
FRENTE={3:47,4:41}                                              # from this line down the front rail covers whoever crosses
PZ=[(b1,'1  Tablones de Ikarus'),(b2,'2  Pasarela de listones'),(b3,'3  Troncos y cuerda'),(b4,'4  Piedra con baranda'),(b5,'5  El mismo, más ancho y marrón')]
if __name__=='__main__':
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
    mz=[(mon(q)[d_][0],x,y) for q,d_,x,y in MONS]; P0=PUENTE; hoja=Image.new('RGB',(2*732+12,3*532+12),'#14161c'); d=ImageDraw.Draw(hoja); vieja=puente
    for k,(f,t) in enumerate(PZ):
        b,(px,py)=f(); monta([(who('nate'),28,11)]+GENTE[1:]+mz)
        W=M.OVR; h=Image.new('RGBA',(b.width,b.height)); h.paste(b); i=next(i for i,z in enumerate(W['props']) if z[0].size==(P0[2]*16,59) and z[1:]==(P0[0],P0[1]+1))
        W['props'][i]=(Image.new('RGBA',(16,16)),P0[0],P0[1]+1); Q_=M.EXTRA[:]; M.EXTRA[:]=[]; U,OV,F=M.town('KV','x'); im=F.convert('RGBA')
        im.alpha_composite(h,(px+17*16,py+13*16)); yo=who('nate'); im.alpha_composite(yo.convert('RGBA'),((28+17)*16+8-yo.width//2,(12+13)*16-yo.height))
        if k in FRENTE: v=h.crop((0,FRENTE[k],h.width,h.height)); im.alpha_composite(v,(px+17*16,py+13*16+FRENTE[k]))
        c=im.convert('RGB').crop(((29+17)*16-120,(9+13)*16-76,(29+17)*16+120,(9+13)*16+84)).resize((720,480),0); X,Y=12+k%2*732,12+k//2*532; d.text((X+4,Y+6),t,font=F_(26),fill='#ffd24a'); hoja.paste(c,(X,Y+40)); im.convert('RGB').save(f'/tmp/ref/pz{k+1}.png')
    hoja.save('/home/claude/pokeemeraldTest/previews/mapa/ruta102_puentes.png')
