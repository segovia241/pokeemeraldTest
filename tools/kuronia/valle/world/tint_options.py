exec(open('/home/claude/pokeemeraldTest/tools/kuronia/valle/world/captures_hours.py').read().split("if __name__")[0]); DES=300
import numpy as np,re,shutil
A=0x087985d4-0x08000000; rom=open(RAIZ+'/pokeemerald.gba','rb').read()
q=lambda r,g,b:int(r*256)|int(g*256)<<8|int(b*256)<<16|1<<24
O=[('1  Como está',None,0),
   ('2  Suave',((.97,.86,.80),(.99,.76,.62),(.40,.47,.68)),1),
   ('3  Más marcado',((.93,.86,.90),(.99,.66,.52),(.32,.40,.66)),1)]
ES=[('Mañana 8:00',8,0),('Atardecer 19:59',19,59),('Noche 23:00',23,0)]
SP=[('OldaleTown',21,16,[(168,0,236,38),(42,26,58,38)]),('Route101',19,13,[])]
f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
o=Image.new('RGB',(3*486+6,40+3*(2*326+44)),'#14161c'); d=ImageDraw.Draw(o)
for j,(n,_,_) in enumerate(ES): d.text((12+j*486,8),n,font=f2,fill='#ffd24a')
import struct
def caja(im,dia,bs):
    a=np.asarray(im).astype(float).copy(); D=np.asarray(dia).astype(int)
    for x0,y0,x1,y1 in bs:
        s=D[y0:y1,x0:x1]; r,g,b=s[...,0],s[...,1],s[...,2]; m=(b>r+45)&(b>g+25) if x0>100 else (b>r+45)&(np.abs(g-b)<45)
        l=(s.sum(-1)/3/255)[m]; a[y0:y1,x0:x1][m]=np.stack([np.clip(200+l*110,0,255),np.clip(130+l*150,0,240),50+l*90],-1)
    return Image.fromarray(a.astype('uint8'))
for i,(t,c,v) in enumerate(O):
    F=RAIZ+'/src/overworld.c'; src=open(F).read(); n=src; fn=f'/tmp/m/t{i}.gba'
    if c:
        h=lambda x:'0x%02X%02X%02X'%tuple(int(v*256) for v in x[::-1])
        for k,x in zip(('MORNING] =','EVENING] =','NIGHT]   ='),c): n,z=re.subn(r'(\[TIME_'+re.escape(k)+r' \{\.coeff = \d+, +\.blendColor = )\w+',lambda m:m[1]+h(x),n); assert z==1,k
    open(F,'w').write(n)
    try: subprocess.run(['make','-j3'],cwd=RAIZ,check=True,capture_output=True); shutil.copy(RAIZ+'/pokeemerald.gba',fn)
    finally: open(F,'w').write(src)
    y=40+i*(2*326+44); d.text((12,y+6),t,font=f2,fill='#7fe3b0'); P.G=G=Juego(fn)
    for s,(m,mx,my,bs) in enumerate(SP):
        im=lambda h,mm:(G.e.emu_minute(DES+h*60+mm),P.pon(m,mx,my,vs={P.REPEL:250},fs={0x4000:0}),G.run(300),G.foto().convert('RGB'))[-1]
        dia=im(12,0)
        for j,(n,h,mm) in enumerate(ES):
            p=im(h,mm)
            if v and h==23: p=caja(p,dia,bs)
            o.paste(p.resize((480,320),0),(6+j*486,y+40+s*326))
o.save('/tmp/m/tintes.png')
