"""interior_oldale.py : Oldale Town's four rooms, from the two sheets already used in Littleroot's (ChaoticCherryCake's compilation and Pablus94's set)."""
import sys; sys.path.insert(0,'/tmp/kt')
from boceto7 import *
def pared(x,L=72,Ch=17,k=.62,t=.35): q=nivel(SB[112:144,x:x+16],k=k,tinte=t,L=L,Ch=Ch); q[:,-1]=q[:,-2]; return q
def mezcla(q,a,b): return tinta(q,a,b)
WR,WA=pared(80),pared(96)
WC=nivel(tinta(SB[112:144,32:48],14,12),k=.7,tinte=.5,L=76,Ch=17); WC[-7:]=nivel(tinta(SB[137:144,32:48],16,10),k=1.,L=54,Ch=30)
WM=nivel(tinta(SB[112:144,32:48],-4,-14),k=.7,tinte=.5,L=75,Ch=17); WM[-7:]=WA[-7:]
def baldosa(a,b,L=78,Ch=8):
    q=nivel(tinta(SB[256:272,112:128,:3],a,b),k=.2,tinte=.7,L=L,Ch=Ch); return lambda x,y:q*(1 if x else .92)
def ajedrez(a,b):
    f1,f2=nivel(tinta(SB[304:320,64:80,:3],a,b),k=.35,tinte=.8,L=76,Ch=6),nivel(tinta(SB[312:320,72:80,:3],a,b),k=.3,tinte=.8,L=72,Ch=13)
    def f(x,y): q=np.concatenate([np.concatenate([f1[8:,:8],f2],1),np.concatenate([f2,f1[8:,:8]],1)]) ; return q*(1 if x else .92)
    return f
bl=dict(gL=.9,gC=1.1,dL=2); J=lambda *b,**k:juego(A(*b),**(k or bl))
Y=dict(rojo=G_(208,280,240,306,gL=.9,gC=1.05,dL=3),estanteV=J(592,340,623,368),estanteO=J(624,340,655,368),surtido=J(704,336,735,368),frio=J(656,344,687,368),vende=J(688,349,704,384),cura=J(800,246,831,288),pantalla=J(800,295,831,312),mostrador=J(800,320,864,342),
 frente=J(818,338,846,354),cabina=J(736,248,768,282),blanco=juego(A(672,121,703,142),.86,.5,2),caja=J(754,290,768,310),mantel=C['alfroja'],tabla=B(0,224,48,272),mapa=X['mapa'],vit=G_(192,16,224,48,**mad),trofeo=G_(208,48,0,0,**mad) if 0 else None,
 sofaAz=SF['azul'],rojo_i=G_(144,310,160,354,gL=.9,gC=1.05,dL=3),rojo_d=G_(160,310,176,354,gL=.9,gC=1.05,dL=3),azul_d=juego(B(192,312,208,352),.9,1.1,3),pc=L_['pc'],anuncio=J(912,100,928,119))
Y['pizarra']=nine(Y['tabla'],46,27,5)
esc=tinta(A(487,107,521,159),6,6)[:,::-1]; Y['sube']=juego(A(413,160,457,222),.86,.8,4)
_c=SA[192:240,48:112].astype(float); _v=(_c[...,1]>_c[...,0]+8); _g=_c.copy(); LOGO=np.zeros((48,64,4)); LOGO[...,3]=0        # the ball alone, in the Center's red
_dark=lab_(_c[...,:3])[...,0]; from scipy.ndimage import binary_fill_holes
_m=(_dark<62)&(_c[...,3]==255); _m[:, :2]=0; _m[:,-2:]=0; _yy,_xx=np.mgrid[0:48,0:64]; _m&=((_xx-31.5)/30.5)**2+((_yy-23.5)/23.5)**2<=1; LOGO[_m]=[206,122,112,255]
def roja():
    z=Sala([0]*7+[1]*5,[9]*8+[8]*4,WR,claro,TIN)
    z.cuelga(C['ventana'],1.1,.1); z.cuelga(X['mapita'],5,.15); z.cuelga(X['rep2'],7.1,1.5); z.cuelga(X['marco'],11,1.45)
    z.pon(E_['nevera'],0,1+1-1); z.pon(E_['cocina'],1,1,2); z.pon(E_['alac'],3,1,2); z.pon(E_['bote'],5,1)
    z.pon(E_['lib1'],8,2); z.pon(Y['vit'],9,2,2)
    z.alf(X['flecos'],8,4,4,3); z.pon(Y['rojo'],9,4,2); z.pon(X['baja'],9,6,2); z.encima(C['ball'],9*16+4,5*16+11); z.encima(C['ball'],10*16+3,5*16+11)
    for x,y in((1,4),(1,5),(4,4),(4,5)): z.pon(E_['banco'],x,y,choca=False)
    z.pon(E_['mesa'],2,5,2,2); z.pon(X['flor'],3,5,dy=-18,choca=False)
    z.pon(C['felpudo'],5,8,2,choca=False); z.pon(C['planta'],0,8); z.pon(C['planta'],11,7); return z
def azul():
    z=Sala([1]*4+[0]*7,[9]*7+[8]*4,WA,claro,TIN)
    z.cuelga(Y['pizarra'],4.55,.15); z.cuelga(C['reloj'],.6,1.35); z.cuelga(X['repb'],2.5,1.4)
    z.pon(D['libros'],0,2,2); z.pon(D['lib1'],2,2); z.pon(D['tele'],8,1,2); z.pon(D['lib1'],10,1)
    z.alf(C['alfazul'],3,3,5,3)
    z.pon(D['mesa'],5,4,2,2); z.pon(X['libro'],5,4,dy=-17,choca=False); z.encima(HOJA,6*16+1,3*16+1)
    z.pon(SF['azul'],8,4,2) if 0 else None
    z.pon(SF['rosa'] if 0 else SF['azul_i'],0,6,1,2); z.pon(X['bajab'],1,5,2); z.pon(X['flor'],1,5,dy=-14,choca=False)
    z.pon(D['pc'],9,5,2); z.pon(D['banco'],9,6,choca=False)
    z.pon(C['felpudo'],3,8,2,choca=False); z.pon(C['planta'],0,8); z.pon(C['planta'],10,7); z.pon(D['bote'],6,8); return z
def larga(n): return nine(Y['blanco'],n*16,Y['blanco'].shape[0],10)
def centro():
    z=Sala([0]*14,[9]*14,WC,baldosa(8,12),TIN); o=z.o
    put(o,LOGO,5*16,5*16-4)
    z.cuelga(X['mapita'],3.1,.2); z.cuelga(Y['pantalla'],7,.35)
    z.pon(Y['sube'],0,2,3); z.pon(Y['cura'],5,2,2,1,dy=-3); z.pon(L_['cajon'],4,2); z.pon(L_['cajon'],10,2); z.pon(Y['cabina'],8,1,2) if 0 else None
    z.pon(larga(7),4,3,7); z.pon(X['flor'],4,3,dy=-11,choca=False); z.pon(Y['caja'],9,3,dy=-9,choca=False)
    z.pon(L_['lib1'],12,2); z.pon(L_['lib2'],13,2); z.pon(C['planta'],3,2)
    z.alf(C['alfroja'],10,5,4,3); z.pon(Y['rojo_i'],10,7,1,2); z.pon(Y['rojo_d'],13,7,1,2); z.pon(D['mesita'],11,5,2); z.pon(X['libro'],11,5,2,dy=-9,choca=False)
    z.pon(L_['lib1'],0,6); z.pon(L_['lib2'],1,6); z.pon(C['felpudo'],6,8,2,choca=False); z.pon(C['planta'],0,8); z.pon(C['planta'],13,8); return z
def tienda():
    z=Sala([0]*12,[8]*12,WM,ajedrez(-4,-12),TIN)
    z.cuelga(Y['anuncio'],.6,.35); z.cuelga(X['mapa'],2.1,.45)
    z.pon(L_['cajon'],4,2); z.pon(larga(5),0,3,5); z.pon(Y['caja'],3,3,dy=-9,choca=False); z.pon(X['flor'],0,3,dy=-11,choca=False)
    for x,n in((5,'frio'),(7,'frio'),(9,'surtido')): z.pon(Y[n],x,1,2)
    z.pon(Y['vende'],11,1)
    z.pon(Y['estanteV'],6,4,2); z.pon(Y['estanteO'],8,4,2); z.pon(Y['estanteO'],6,6,2); z.pon(Y['estanteV'],8,6,2)
    z.pon(C['planta'],0,7); z.pon(C['planta'],11,7); z.pon(C['felpudo'],3,7,2,choca=False); return z
S_={'roja':(roja,[('kuronia/lass',6,6,0)],[(5,8),(6,8)]),'azul':(azul,[('kuronia/mom',4,4,2,True),('kuronia/youngster',7,4,2)],[(3,8),(4,8)]),
 'centro':(centro,[('kuronia/nurse',7,2),('kuronia/gentleman',3,5),('kuronia/youngster',11,7,2),('kuronia/lass',3,7,2,True),('kuronia/nate',7,4,1)],[(6,8),(7,8)]),'tienda':(tienda,[('kuronia/clerk_m',1,2),('kuronia/lass',5,5,2,True),('kuronia/youngster',10,3),('kuronia/nate',1,4,1)],[(3,7),(4,7)])}
def mira(k):
    f,g,s=S_[k]; z=f(); libre={(x,y) for x in range(z.w) for y in range(z.h)}-z.solid; v=set(); t=[s[0]]
    while t:
        p=t.pop()
        if p in v or p not in libre: continue
        v.add(p); t+=[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
    print(k,z.w,'x',z.h,'aislado',sorted(libre-v),'libre',len(libre),'gente en mueble',[q[1:3] for q in g if tuple(q[1:3]) in z.solid]); return z,g
if __name__=='__main__':
    G=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); o=Image.new('RGB',(1370,1090),'#15171c'); d=ImageDraw.Draw(o); pos=dict(roja=(20,50),azul=(760,50),centro=(20,540),tienda=(760,540)); tt=dict(roja='Casa roja',azul='Casa azul',centro='Centro Pokémon',tienda='Tienda')
    pass
    for k in S_:
        z,g=mira(k); q=z.imagen(g).astype('uint8'); s=3; i=Image.fromarray(q); i=i.resize((i.width*s,i.height*s),0); x,y=pos[k]; o.paste(i,(x,y)); d.text((x,y-36),tt[k],font=G,fill='#7fe3b0')
    o=o.crop((0,0,1370,1000)); o.save('/home/claude/pokeemeraldTest/previews/mapa/pueblo_escaso_interiores_boceto.png')
