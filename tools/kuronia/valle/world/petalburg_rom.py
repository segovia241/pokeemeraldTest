"""Petalburg City, layout B, as the game has it: eight columns more to the west, so that the road goes on beyond the way out to Route 104."""
from estandar import *
import petalia as p, petalia3 as q
DX=8; DOORS=[(10,20),(7,5),(15,8),(23,7),(20,25)]                    # House1, Wally's, Gym, Center, House2
def petalia_rom():
    M_=p.Mundo; cap={}
    class Falso:
        def __init__(s,W,H,**k): cap.update(k)
        def hazlo(s): return s
    p.Mundo=Falso; q.B(); p.Mundo=M_
    m=Mundo(30,30,**{k:(list(v) if isinstance(v,list) else v) for k,v in cap.items()}).hazlo()
    pad=lambda a,mode='constant':np.pad(a,((0,0),(DX,0)),**({'mode':'edge'} if mode=='edge' else {'mode':'constant'})); xy=lambda l:[(x+DX,y,*r) for x,y,*r in l]; k=dict(cap); tn=cap['tono']
    k.update(tierra=pad(cap['tierra'],'edge'),camino=pad(cap['camino'],'edge'),alturas=[pad(a) for a in cap['alturas']],casas=[(b,x+DX*16,y) for b,x,y in cap['casas']],pinos=xy(cap['pinos']),cosas=[(n,x+DX,y) for n,x,y in cap['cosas']],mar=[(n,x+DX,y) for n,x,y in cap['mar']],
        escaleras=xy(cap['escaleras']),libre=set(xy(cap['libre'])),firme=set(xy(cap['firme'])),huerto=xy(cap['huerto']),tono=lambda x,y:tn(x-DX,y),arboles=xy(cap['arboles'])+[(x,y) for x in(1,3,5,7) for y in range(1,31,2) if y not in(11,13)])
    e=Mundo(30+DX,30,**k).hazlo()
    e.base=Image.fromarray(np.concatenate([np.array(e.base)[:,:DX*16],np.array(m.base)],1))
    e.hojas=[(pie,i,b,x,y) for pie,i,b,x,y in e.hojas if x+2<DX and b.shape[1]==64]+[(pie,i+100000,b,x+DX,y) for pie,i,b,x,y in m.hojas]
    # the wood does not end with the map: the first trees of Route 102, and a row more to the south, lean over its edge
    import alturas102; r=alturas102.ruta102h(1)[0]; e.ruta=r; ps=np.array(ARBOL['p']); cl=np.array(ARBOL['c'])
    e.hojas+=[(y+6,10**6+y,ps if r.tono(x,y) else cl,36+x,y+3) for x,y in r.arboles if x in(0,1) and y+5<=33]+[(32,2*10**6+x,cl,x-2,29) for x in range(1,38,2)]
    im=e.base.copy(); g=Image.new('RGBA',(im.width+256,im.height+256)); g.paste(im,(128,128))
    for pie,i,b,x,y in sorted(e.hojas,key=lambda t:t[:2]): g.alpha_composite(Image.fromarray(b),(int(x*16)+128,int(y*16)+128))
    e.im=g.crop((128,128,128+im.width,128+im.height)); e.PUERTA={(x+DX,y) for x,y in DOORS}; e.CASAS_=[(x,y,np.array(b)) for b,x,y in k['casas']]; e.m30=m; return e
if __name__=='__main__':
    e=petalia_rom(); e.im.convert('RGB').save('/tmp/m/p38.png'); a=np.array(e.im.convert('RGB'))[:,128:].astype(int); b=np.array(e.m30.im.convert('RGB')).astype(int); d=abs(a-b).max(-1)>8; print('difiere del boceto',round(d.mean(),4),'columnas',np.where(d.reshape(30,16,30,16).any((0,1,3)))[0])
