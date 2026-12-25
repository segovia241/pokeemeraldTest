"""Route 104 as the game has it: the sketch, eight rows lower (the way to Rustboro goes on beyond the exit) and eight columns wider (the way to Petalburg)."""
from route104_sketch_2 import *
import route104_sketch_2 as r
DY,DX=8,8; W2,H2=W+DX,H+DY
def ruta():
    m=ruta104()                                                                  # exactly what was approved
    def pad(a):
        o=np.zeros((H2,W2),bool); o[DY:,:W]=a; o[:DY,:W]=a[0]; o[:,W:]=o[:,W-1:W]; return o
    B=np.zeros((H2,W2),bool); B[DY:,:W]=BOS; B[:DY,:14]=1; B[:DY,18:30]=1; B[:DY,36:]=1; B[:,W:]=B[:,W-2:W-1]; B[:DY,18:20]=B[:DY,18:20]
    G=[(x,y) for y in range(1,H2+1,2) for x in range(1,W2+1,2) if all(B[d,a] for a in(x-1,x) for d in(y-1,y) if a<W2 and d<H2)]
    cam=pad(CAM); cam[:DY,:]=0; cam[:DY,15:18]=1; cap={}
    M=p.Mundo; ini=M.__init__
    def espia(s,*a,**k): cap.update(k); ini(s,*a,**k)
    M.__init__=espia; ruta104(); M.__init__=ini
    sh=lambda l:[(x,y+DY,*q) for x,y,*q in l]
    tn=lambda x,y:TONO(x,y-DY)
    class E(p.Mundo):
        MAR='claro'
        def pinta(s): pass
    e=E(W2,H2,tierra=pad(TI_),alturas=[pad(a) for a in(A1,A2,A3)],camino=cam,hierba=pad(HIE)&np.r_[np.zeros(DY),np.ones(H)].astype(bool)[:,None],casas=[(b,x,y+DY*16) for b,x,y in cap['casas']],arboles=G,pinos=sh(cap['pinos']),cosas=[(n,x,y+DY) for n,x,y in cap['cosas']],mar=[(n,x,y+DY) for n,x,y in cap['mar']],
        escaleras=sh(cap['escaleras']),saltos=[(y+DY,a,b) for y,a,b in cap['saltos']],huerto=sh(cap['huerto']),tono=tn,libre={(x,y+DY) for x,y in GENTE.values()},playa=pad(PLA),fondo=pad(cap['fondo']),llano=pad(LAGO),puentes=[(x,a+DY,b+DY) for x,a,b in cap['puentes']],flores=.2).hazlo()
    e.PU=e.PU|{(x,y+DY) for x,y in m.PU}; e.esc|=e.PU
    base=np.array(e.base); base[DY*16:,:W*16]=np.array(m.base); base[:DY*16,31*16:34*16]=np.array(T(89,51))[None].repeat(DY,0).transpose(0,1,2,3).reshape(-1,16,4)[:DY*16].repeat(1,1).reshape(DY*16,16,4)[:, np.arange(48)%16] if 1 else 0
    e.base=Image.fromarray(base)
    e.hojas=[(pie+DY,i,b,x,y+DY) for pie,i,b,x,y in m.hojas if not(b.shape[1]==48 and b.shape[0]<48 and 54<=y<56 and x==11)]
    for n,(x,y) in enumerate(G):                                                 # the trees of what was added
        if y<DY or x>W: e.hojas.append((y+1,10**6+n,np.array((DEBAJO if (x-1,y+2) in e.p2 or (x+1,y+2) in e.p2 or (x,y+2) in e.p2 else ARBOL)['p' if tn(x,y) else 'c']),x-2,y-2))
    im=e.base.copy(); g=Image.new('RGBA',(im.width+256,im.height+256)); g.paste(im,(128,128))
    for pie,i,b,x,y in sorted(e.hojas,key=lambda t:t[:2]): g.alpha_composite(Image.fromarray(b),(int(x*16)+128,int(y*16)+128))
    e.im=g.crop((128,128,128+im.width,128+im.height)); e.m=m; return e
if __name__=='__main__':
    import pickle
    e=ruta(); im=e.im.convert('RGB'); im.save('/tmp/m/r88.png'); a=np.array(im).astype(int)[DY*16:,:W*16]; b=np.array(e.m.im.convert('RGB')).astype(int); d=(abs(a-b).max(-1)>8).reshape(80,16,40,16).any((1,3)); print('difiere del boceto en',[(int(x),int(y)) for y,x in zip(*np.where(d))][:60])
    q=lambda x,y:e.m.pasa(x,y-DY) if y>=DY and x<W else e.pasa(x,y)
    pas={(x,y) for y in range(H2) for x in range(W2) if q(x,y)}
    m=e.m; z=lambda M:np.array([[M[y-DY,x] if y>=DY and x<W else getattr(e,'_z')[y,x] for x in range(W2)] for y in range(H2)])
    def une(n): e._z=getattr(e,n); return z(getattr(m,n))
    OCU={(x,y+DY) for x,y in m.OCU}|{q for q in e.OCU if q[1]<DY or q[0]>=W}; REP={(x,y+DY) for x,y in m.REP}
    pickle.dump(dict(W=W2,H=H2,base=e.base,sp=e.hojas,im=np.array(im),HI=une('HI'),WA=une('WA'),ARENA=une('ARENA'),P2=une('P2'),OCU=OCU,REP=REP,PU={(x,y+DY) for x,y in m.PU},pas=pas|REP,PARED={(x,y+DY) for x,y in m.PARED},PUERTA={(17,58),(5,26)},CASAS=[(x,y+DY*16,np.array(b)) for b,x,y in CASAS],esc={(x,y+DY) for x,y in m.esc}),open('/tmp/rz/std_104.pk','wb'))
