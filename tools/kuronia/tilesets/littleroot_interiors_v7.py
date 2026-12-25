"""Littleroot interiors, version 2: ChaoticCherryCake's compilation (Kyle-Dove, Newtiteuf, Thegreatblaid) and Pablus94's set (Newtiteuf, Seiyouh, Pablus94), on Emerald's own grid."""
import sys,pickle; sys.path.insert(0,'/tmp/kt')
import numpy as np
from PIL import Image,ImageDraw,ImageFont
SA=np.array(Image.open('/tmp/dl/int/a.png').convert('RGBA')).astype(int); SB=np.array(Image.open('/tmp/dl/int/b1.png').convert('RGBA')).astype(int)
P='/home/claude/pokeemeraldTest/graphics/object_events/pics/people/'
SH={(120,120,120),(109,109,109),(112,112,112),(119,119,119)}
def trim(q):
    y=np.where(q[...,3].any(1))[0]; x=np.where(q[...,3].any(0))[0]; return q[y[0]:y[-1]+1,x[0]:x[-1]+1]
def A(x0,y0,x1,y1,sombra=True):
    """piece of sheet a (box in px, end excluded); the grey shadow painted on its rim becomes a see-through one"""
    q=SA[y0:y1,x0:x1].copy()
    if sombra:
        h,w=q.shape[:2]; g=np.array([[tuple(q[y,x,:3]) in SH and q[y,x,3]>0 for x in range(w)] for y in range(h)]); out=q[...,3]==0
        todo=[(y,x) for y in range(h) for x in range(w) if g[y,x] and (y in(0,h-1) or x in(0,w-1) or out[max(0,y-1):y+2,x].any() or out[y,max(0,x-1):x+2].any())]
        while todo:
            y,x=todo.pop()
            if q[y,x,3]==80: continue
            q[y,x]=(20,20,40,80); todo+=[(b,c) for b,c in((y+1,x),(y-1,x),(y,x+1),(y,x-1)) if 0<=b<h and 0<=c<w and g[b,c]]
    return trim(q)
def B(x0,y0,x1,y1):
    q=SB[y0:y1,x0:x1].copy(); a=q[...,3]; q[...,3]=np.where(a<30,0,np.where(a<200,80,255)); q[a<200,:3]=(20,20,40); return trim(q)

def lab_(c):
    c=np.asarray(c,float)/255; c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/[.9505,1,1.089]
    f=np.where(c>.008856,np.cbrt(c),7.787*c+16/116); return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def rgb_(l):
    y=(l[...,0]+16)/116; f=np.stack([y+l[...,1]/500,y,y-l[...,2]/200],-1); c=np.where(f>.2069,f**3,(f-16/116)/7.787)*[.9505,1,1.089]
    c=np.clip(c@np.linalg.inv(np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])),0,1); return np.clip(np.where(c>.0031308,1.055*c**(1/2.4)-.055,12.92*c)*255,0,255).round()
def nivel(q,L,Ch,k=1.,tinte=0.):
    """bring a surface to a lightness L and a colour strength Ch; k: how much of its inner contrast stays; tinte: share of the mean colour given to its greys"""
    q=np.array(q,float); m=q[...,3]==255 if q.shape[-1]==4 else np.ones(q.shape[:-1],bool); l=lab_(q[...,:3][m]); me=l.mean(0); c=np.hypot(l[:,1],l[:,2]).mean()
    l[:,0]=np.clip(L+(l[:,0]-me[0])*k,4,97); l[:,1:]=(l[:,1:]*(1-tinte)+me[1:]*tinte); c=np.hypot(l[:,1],l[:,2]).mean(); l[:,1:]*=Ch/max(c,1); q[...,:3][m]=rgb_(l); return q
INK=lab_(np.array([62,60,82.]))
def juego(q,gL,gC,dL=0,ta=0,tb=0):
    """same treatment for every piece of one furniture set: lightness around 60 scaled by gL and moved dL, colour strength by gC; the darkest pixels lean to one shared ink"""
    q=np.array(q,float); m=q[...,3]==255; l=lab_(q[...,:3][m]); L0=l[:,0].copy(); l[:,0]=60+(L0-60)*gL+dL; l[:,1:]=l[:,1:]*gC+[ta,tb]
    t=np.clip((46-L0)/14,0,1)[:,None]*.75; l=l*(1-t)+INK*t; q[...,:3][m]=rgb_(l); return q
def put(o,q,x,y):
    h,w=q.shape[:2]; H,W=o.shape[:2]; y0,x0=max(0,-y),max(0,-x); h=min(h,H-y); w=min(w,W-x)
    if h<=y0 or w<=x0: return
    s=q[y0:h,x0:w]; k=s[...,3:]/255; d=o[y+y0:y+h,x+x0:x+w]; d[:]=(d*(1-k)+s[...,:3]*k).round()
def base(o,q,x,y): put(o,q,x,y-q.shape[0])                                    # x of the left side, y of the floor line
def nine(q,w,h,c=14):
    """stretch a rug: corners stay, the middle repeats its central line"""
    H,W=q.shape[:2]; f=lambda n,N:np.array([i if i<c else N-(n-i) if i>=n-c else N//2 for i in range(n)]); return q[f(h,H)][:,f(w,W)]
# white furniture from the wooden one: same drawings, so the colours map one to one
M={}
for (wx,wy),(zx,zy),(w,h) in(((144,16),(144,112),(80,32)),((144,48),(144,144),(48,32)),((224,16),(224,112),(48,32)),((144,80),(144,176),(64,32)),((224,80),(224,176),(32,32))):
    p,q=SB[wy:wy+h,wx:wx+w].reshape(-1,4),SB[zy:zy+h,zx:zx+w].reshape(-1,4)
    for u,v in zip(p,q):
        if u[3]==255 and v[3]==255: M.setdefault(tuple(u[:3]),{}).setdefault(tuple(v[:3]),0); M[tuple(u[:3])][tuple(v[:3])]+=1
M={k:max(v,key=v.get) for k,v in M.items()}; wood=[k for k in M if k[0]>k[2]+18]
def blanco(q):
    q=q.copy()
    for y,x in zip(*np.where(q[...,3]==255)):
        c=tuple(q[y,x,:3])
        if c in M: q[y,x,:3]=M[c]
        elif c[0]>c[2]+40 and c[0]>c[1]+20: q[y,x,:3]=M[min(wood,key=lambda k:sum(abs(u-v) for u,v in zip(k,c)))]
    return q
def rosa(q):
    q=q.copy(); c=q[...,:3]; k=(q[...,3]==255)&(c[...,2]>c[...,0]+45); c[k]=np.clip(c[k][:,::-1]*[1.12,1.0,1.55]+[14,22,30],0,255); return q
def tono(q,f):
    q=q.copy(); q[...,:3]=np.clip(f(q[...,:3].astype(float)),0,255); return q
def door(o,cx,bot,h,up,fr,lt,ink):
    x0,x1=cx-13,cx+12; t=bot-h; D=np.array((58,58,82)); S=np.array((206,206,190)); o[t:bot,x0:x1+1]=ink; o[t+1:bot,x0+1:x1]=fr; o[t+1,x0+1:x1]=lt; o[t+1:bot,x0+1]=lt; o[t+4:bot,x0+4:x1-3]=ink; o[t+5:bot,x0+5:x1-4]=D
    for i in range(6 if up else 3):
        y=bot-4*(i+1); k=i/6 if up else i/3; g=i//2
        if y<t+6: break
        o[y:y+3,x0+5+g:x1-4-g]=S*(1-k*.75)+D*k*.75; o[y+3,x0+5+g:x1-4-g]=S*.62*(1-k*.8)+D*k*.8
def who(o,n,x,y,fr=0,flip=False):
    """the game's own Black 2 / White 2 people (32 px frames); fr: 0 down, 1 up, 2 left"""
    i=Image.open(P+n+'.png'); w=32 if i.width>=288 else 16; q=np.array(i); pl=np.array(i.getpalette()[:48]).reshape(-1,3); s=q[:,fr*w:fr*w+w]; s=s[:,::-1] if flip else s
    r=np.zeros(s.shape+(4,),int); r[...,:3]=pl[np.minimum(s,15)]; r[...,3]=(s>0)*255; put(o,r,x*16+8-w//2,y*16+16-i.height)
def room(w,h,wall,floor):
    o=np.zeros((h*16,w*16,3))
    for y in range(2,h):
        for x in range(w): o[y*16:y*16+16,x*16:x*16+16]=floor(x,y)
    for x in range(w): o[:32,x*16:x*16+16]=wall[:,:16,:3]
    sombra(o,0,32,w*16,37); return o
def sombra(o,x0,y0,x1,y1,k=.8): o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*k
def nook(o,x0,x1,wall,ink):
    o[:16,x0*16:x1*16]=0
    for x in range(x0,x1): o[16:48,x*16:x*16+16]=wall[:,:16,:3]
    o[14:16,x0*16:x1*16]=ink; e=x0*16 if x0 else x1*16-1; o[0:48,e]=ink; sombra(o,x0*16,48,x1*16,53)
W1=SA[176:208,224:240]; W2=SB[112:144,80:96].copy(); W2[:,-1]=W2[:,-2]; W3=SA[176:208,320:336]
def tablas(x,y):                                                              # Adventures-like brown planks
    t=np.zeros((16,16,3)); t[:]=(168,138,118); t[2::8]=(158,128,109); t[7::8]=(122,98,88); t[6::8]=(150,120,102); s=(5+7*(y%2))%16
    for r,k in((0,0),(8,9)): t[r:r+7,(s+k+8*(x%2))%16]=(134,108,95)
    return t if x else t*.86
def claro(x,y):
    q=np.concatenate([SB[280:288,8:24,:3],SB[280:288,16:32,:3]]); return q if x else q*.88
def menta(x,y): return SA[32:48,160:176,:3]
C=dict(nevera=A(672,306,688,336),cocina=A(688,312,720,336),vitrina=A(608,304,640,336),cajon=A(592,304,608,336),mesa=A(560,312,592,352),tele=A(832,160,864,192),banco=A(928,416,944,431),bancoz=A(928,448,944,464),
 pc=A(752,288,784,320),cama=A(722,296,751,335),planta=A(816,160,832,192),bote=A(864,332,880,352),reloj=A(880,416,896,430),mapa=A(834,296,862,309),cortina=A(864,182,896,203),consola=A(864,434,880,448),libros=A(624,336,656,368),libv=A(592,336,624,368),
 vidrio=A(656,340,688,368),felpudo=A(898,192,926,208),alf=A(896,370,944,414),alfroja=A(848,452,896,494),alfrosa=A(800,192,848,240),maq=A(806,386,858,448),hexa=A(836,360,874,380),cab=A(736,248,768,282),amar=A(864,388,879,416),gris=A(880,388,896,416),
 taburete=A(896,434,911,448),ball=A(898,34,908,44),hojas=A(804,359,828,378),cuadro=A(864,416,880,430),ventana=A(800,100,832,119))
C['maq'][:12,:9,3]=0; C['maq'][:12,-10:,3]=0
PARED=dict(L=72,Ch=17); PISO=dict(L=61,Ch=20); ALF=dict(L=61,Ch=21)
W1=nivel(W1,k=.85,**PARED); W2=nivel(W2,k=.62,tinte=.35,**PARED); W3=nivel(W3,k=.95,**PARED)
_t,_c,_m=tablas,claro,menta
def tablas(x,y): return nivel(_t(1,y),k=.9,**PISO)*(1 if x else .88)
def claro(x,y): return nivel(_c(1,y),k=.9,**PISO)*(1 if x else .88)
def menta(x,y): return nivel(_m(x,y),L=69,Ch=16,k=1.5)*(1 if x else .92)
for n in('alf','alfroja','alfrosa'): C[n]=nivel(C[n],k=.85,**(ALF if n!='alfrosa' else dict(L=68,Ch=21)))
for n in C:
    if n not in('alf','alfroja','alfrosa'): C[n]=juego(C[n],.97,1.0 if n in('ventana','ball','hexa') else 1.38,2 if n not in('ventana','hexa') else -2)
D=dict(cocina=blanco(B(336,16,368,48)),nevera=B(320,16,336,48),alac=B(192,112,224,144),tele=B(224,112,256,144),libros=B(144,112,176,144),lib1=B(144,144,160,176),mesa=B(144,176,176,208),banco=B(240,208,256,224),planta=B(208,176,224,208),
 repisa=B(256,112,272,127),cuadro=B(256,144,272,157),cama=rosa(blanco(B(320,112,352,160))),pc=blanco(B(288,160,320,192)),ropero=blanco(B(320,160,352,192)),bote=B(368,30,384,48),consola=B(224,208,240,224),mesita=B(256,128,272,144))
for n in D: D[n]=juego(D[n],.80,1.0 if n!='planta' else .72,-3 if n!='planta' else 0,1.5,9 if n not in('planta','tele','consola','bote','cama') else 5 if n in('tele','cama') else 0)
def m1():
    o=room(11,9,W2,claro); ink=(72,62,84); nook(o,0,4,W2,ink); door(o,40,48,31,1,(190,170,146),(222,204,176),ink)
    put(o,D['cuadro'],72,8); put(o,tono(C['ventana'],lambda c:c),128,1)
    for n,x in(('alac',96),('cocina',128),('nevera',160)): base(o,D[n],x,48)
    put(o,nine(C['alfrosa'],112,62),48,81); base(o,D['mesa'],96,127)
    for x in(81,130):
        for y in(110,126): base(o,D['banco'],x,y)
    base(o,C['felpudo'],19,142); base(o,C['planta'],160,143); base(o,D['bote'],1,78)
    base(o,D['lib1'],128,80); who(o,'kuronia/mom',8,6,2); who(o,'kuronia/rosa',2,6); base(o,D['tele'],96,80); return o
def m2():
    o=room(9,8,W2,claro); ink=(72,62,84); door(o,24,32,28,0,(190,170,146),(222,204,176),ink); put(o,C['reloj'],49,7)
    base(o,D['consola'],65,33); base(o,D['tele'],80,32); base(o,D['pc'][:,::-1],112,33); put(o,nine(C['alfrosa'],64,62),16,49); base(o,D['cama'],104,113); base(o,C['planta'],0,127); base(o,D['mesita'],91,95) if False else None
    who(o,'kuronia/rosa',3,3); return o
# Bruno's house: Aura's drawings in wood and blue
E_=dict(cocina=B(336,16,368,48),nevera=B(320,16,336,48),alac=B(192,16,224,48),tele=B(224,16,256,48)[:,::-1],lib1=B(144,48,160,80),cajon=B(176,16,192,48),mesa=B(144,80,176,112),banco=B(256,64,272,80),
 cuadro=B(256,48,272,62),cama=B(320,112,352,160),pc=B(288,160,320,192),bote=B(368,30,384,48),consola=B(224,208,240,224))
for n in E_: E_[n]=juego(E_[n],.86,.74 if n not in('bote','banco','cama','cuadro') else .9,3)
W4=nivel(SB[112:144,48:64],k=.62,tinte=.35,**PARED); W4[:,-1]=W4[:,-2]
_a=np.array(A(848,208,896,256),float); _l=lab_(_a[...,:3])+[0,6,-9]; _a[...,:3]=rgb_(_l); C['alfazul']=nivel(_a,k=1.1,L=65,Ch=20)
MAR,MARL=(190,140,104),(216,172,132); TIN=(72,62,84)
def b1():
    o=room(11,9,W4,claro); nook(o,7,11,W4,TIN); door(o,136,48,31,1,MAR,MARL,TIN)
    put(o,E_['cuadro'],88,8); put(o,C['ventana'],16,1)
    for n,x in(('nevera',0),('cocina',17),('alac',50),('cajon',161)): base(o,E_[n],x,48)
    put(o,nine(C['alfazul'],96,62),16,81); base(o,E_['mesa'],48,127)
    for x in(33,81):
        for y in(110,126): base(o,E_['banco'],x,y)
    base(o,C['felpudo'],131,142); base(o,C['planta'],1,143); base(o,E_['bote'],161,79); base(o,E_['lib1'],33,80)
    who(o,'kuronia/mom',2,6,2,True); who(o,'kuronia/nate',8,6); base(o,E_['tele'],48,80); return o
def b2():
    o=room(9,8,W4,claro); door(o,120,32,28,0,MAR,MARL,TIN); put(o,C['reloj'],82,7)
    base(o,E_['pc'],0,33); base(o,E_['consola'],33,33); base(o,E_['tele'],48,32); put(o,nine(C['alfazul'],64,62),64,49)
    base(o,E_['cama'],8,113); base(o,C['planta'],129,127); who(o,'kuronia/nate',5,3); return o
# the lab: the houses' drawings in cool white and mint
def tinta(q,a,b): q=np.array(q,float); q[...,:3]=rgb_(lab_(q[...,:3])+[0,a,b]); return q
L_=dict(libros=B(144,112,176,144),alac=B(192,112,224,144),lib1=B(144,144,160,176),lib2=B(160,144,176,176),vit=B(176,144,192,176),cajon=B(176,112,192,144),pc=blanco(B(288,160,320,192)),mesa=B(224,176,256,208),mesab=B(144,176,176,208),baja=B(176,176,208,208),
 banco=B(256,160,272,176),bote=B(368,30,384,48),tele=B(224,112,256,144))
for n in L_: L_[n]=juego(L_[n],.80,1.0,-2,-3 if n not in('banco','bote') else 0,1 if n not in('banco','bote') else 0)
W5=nivel(tinta(SB[112:144,32:48],-9,1),k=.8,tinte=.35,L=72,Ch=17); W5[-7:]=W4[-7:]*0+nivel(tinta(SB[137:144,32:48],-4,0),k=1.,L=52,Ch=16)
def loseta(x,y): return nivel(tinta(SB[328:344,88:104,:3],-9,2),k=.5,tinte=.6,L=69,Ch=17)*(1 if x else .92)
C['alfmenta']=nivel(A(896,208,944,256),k=1.1,L=61,Ch=20)
HOJA=tinta(nivel(C['hojas'][:12,:13],L=66,Ch=9,k=.9),0,-7)
def lab():
    o=room(13,13,W5,loseta); put(o,C['hexa'],98,3); put(o,C['cuadro'],82,9)
    base(o,L_['libros'],1,33); base(o,L_['pc'],48,33); base(o,L_['banco'],65,46); base(o,C['planta'],33,46)
    base(o,C['amar'],146,33); base(o,C['gris'],162,33); base(o,L_['alac'],177,33)
    put(o,nine(C['alfazul'],96,60),64,46)
    base(o,L_['libros'],1,128); base(o,L_['alac'],33,128); base(o,C['maq'],152,129); base(o,L_['bote'],1,63)
    for x,sx,m in((0,34,'mesab'),(176,161,'mesab')): base(o,L_[m],x,192); base(o,L_['banco'],sx,175)
    put(o,C['ball'],6,165); put(o,HOJA,16,166); put(o,C['ball'],194,165); put(o,HOJA,180,166)
    base(o,C['planta'],49,207); base(o,C['planta'],193,152); base(o,C['felpudo'],99,206)
    who(o,'prof_birch',6,4); who(o,'kuronia/scientist_m',9,8); who(o,'kuronia/nate',6,6,1); return o

# ---------------------------------------------------------------- v6: rooms with a plan (see GUIA_MAPEO_HISTORIAL.md, interiors)
class Sala:
    """top[x]: first row of the 2-row wall; bot[x]: first row under the floor"""
    def __init__(z,top,bot,wall,floor,ink):
        z.w,z.h=len(top),max(bot); z.top,z.bot,z.ink=top,bot,ink; o=z.o=np.zeros((z.h*16,z.w*16,3)); z.solid=set(); z.items=[]; z.pared=set()
        for x in range(z.w):
            t=top[x]; o[t*16:t*16+32,x*16:x*16+16]=wall[:,:16,:3]
            for y in range(t+2,bot[x]):
                q=floor(1,y); izq=x==0 or not(top[x-1]+2<=y<bot[x-1]); o[y*16:y*16+16,x*16:x*16+16]=q*(.88 if izq else 1)
            sombra(o,x*16,t*16+32,x*16+16,t*16+37)
            if t: o[t*16-2:t*16,x*16:x*16+16]=ink
        den=lambda x,y:0<=x<z.w and top[x]<=y<bot[x]
        for x in range(z.w):
            for y in range(z.h):
                if not den(x,y): continue
                if x and (not den(x-1,y) or (y<top[x]+2)!=(y<top[x-1]+2)): o[y*16:y*16+16,x*16]=ink
                if x<z.w-1 and not den(x+1,y): o[y*16:y*16+16,x*16+15]=ink
                if y<z.h-1 and not den(x,y+1): o[y*16+15,x*16:x*16+16]=ink
            for y in range(z.h):
                if not(top[x]+2<=y<bot[x]): z.solid.add((x,y))
    def pon(z,q,x,y,w=1,h=1,dy=0,dx=0,choca=True):
        """piece standing on cells x..x+w-1, its foot on the bottom of row y; h rows of it block the way"""
        z.items.append((q,x*16+(w*16-q.shape[1])//2+dx,y*16+16-1+dy-q.shape[0],choca or dy!=0))
        if choca: z.solid|={(x+a,y-b) for a in range(w) for b in range(h)}
    def cuelga(z,q,x,y): put(z.o,q,int(x*16),int(y*16))
    def encima(z,q,x,y): z.items.append((q,int(x),int(y),True))
    def capas(z):
        """-> what lies under the people (RGB) and what covers them (RGBA)"""
        u=z.o.copy(); H,W=u.shape[:2]; t=np.zeros((H,W,4))
        lib=np.zeros((H,W),bool)
        for y in range(z.h):
            for x in range(z.w): lib[y*16:y*16+16,x*16:x*16+16]=(x,y) not in z.solid
        for q,x,y,alto in z.items:
            f=np.zeros((H,W,4)); h,w=q.shape[:2]; y0,x0=max(0,-y),max(0,-x); h=min(h,H-y); w=min(w,W-x); f[y+y0:y+h,x+x0:x+w]=q[y0:h,x0:w]
            k=f[...,3:]/255; arr=lib&(f[...,3]==255) if alto else np.zeros((H,W),bool); u=np.where(arr[...,None],u,(u*(1-k)+f[...,:3]*k).round()); t[arr]=f[arr]
        return u,t
    def imagen(z,gente=()):
        u,t=z.capas()
        for g in gente: who(u,*g)
        k=t[...,3:]/255; return u*(1-k)+t[...,:3]*k
    def alf(z,q,x,y,w,h): put(z.o,nine(q,w*16,h*16-2),x*16,y*16+1)
G_=lambda *b,**k:juego(B(*b),**k)
mad=dict(gL=.86,gC=.74,dL=3); cre=dict(gL=.80,gC=1.0,dL=-3,ta=1.5,tb=9)
SF=dict(azul=juego(B(208,248,240,274),.9,1.1,3),rosa=juego(B(240,248,272,274),.8,1.25,-3,3,3),azul_i=juego(B(176,312,191,352),.9,1.1,3),rosa_i=juego(B(144,264,159,304),.8,1.25,-3,3,3))
def isla_():
    q=blanco(B(288,24,320,48)).astype(float); l=lab_(q[...,:3]); k=l[...,2]<-6; l[...,1][k]=17; l[...,2][k]=8; l[...,0][k]=60+(l[...,0][k]-60)*.8+7; q[...,:3]=rgb_(l); return juego(q,.86,1.0,-2,1,6)
X=dict(baja=G_(176,86,208,112,**mad),bajab=G_(176,182,208,208,**cre),noche=G_(352,173,368,192,**mad),nocheb=juego(blanco(B(352,173,368,192)),.80,1.0,-3,1.5,9),ropero=G_(320,160,352,192,**mad),roperob=D['ropero'],
 rep=G_(256,20,272,32,**mad),rep2=G_(256,84,272,96,**mad),repb=G_(256,116,272,128,**cre),rep2b=G_(256,180,272,192,**cre),isla=isla_(),flor=juego(A(864,272,880,288),.97,1.3,2),
 mapa=juego(A(834,296,862,309),.95,1.2,2),libro=juego(A(928,466,944,479),.97,1.3,2),marco=G_(256,96,272,112,**mad),marcob=D['cuadro'],flecos=nivel(B(144,208,192,256),k=.8,L=66,Ch=20))
mp=np.concatenate([C['mapa'][:,:8],C['mapa'][:,-8:]],1); X['mapita']=mp
def encender(q):
    """the same television or computer with its screen lit"""
    q=q.copy(); l=lab_(q[...,:3]); osc=(q[...,3]==255)&(l[...,0]<37)&(np.hypot(l[...,1],l[...,2])<16)
    h,w=osc.shape; m=np.zeros_like(osc)                       # the screen is the biggest dark patch away from the outline
    for y in range(2,h-2):
        for x in range(2,w-2): m[y,x]=osc[y-1:y+2,x-1:x+2].all()
    vis=np.zeros_like(m); best=[]
    for y,x in zip(*np.where(m)):
        if vis[y,x]: continue
        c=[]; t=[(y,x)]
        while t:
            p=t.pop()
            if not(0<=p[0]<h and 0<=p[1]<w) or vis[p] or not m[p]: continue
            vis[p]=1; c.append(p); t+=[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
        if len(c)>len(best): best=c
    ys=[p[0] for p in best]; xs=[p[1] for p in best]; y0,y1,x0,x1=min(ys)-1,max(ys)+1,min(xs)-1,max(xs)+1
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if osc[y,x]: q[y,x,:3]=(150,206,232) if (y-y0)<(y1-y0)*.55 else (126,190,128); 
    q[y0+1,x0+1:x0+4,:3]=(232,244,248); return q
def b1(on=False):
    z=Sala([2]*4+[0]*6+[1]*4,[10]*8+[9]*6,W4,claro,TIN); o=z.o; door(o,11*16+8,48,31,1,MAR,MARL,TIN)
    z.cuelga(C['ventana'],5,.1); z.cuelga(E_['cuadro'],9.2,.5); z.cuelga(X['rep'],.1,2.3); z.cuelga(X['marco'],3.1,2.25)
    z.pon(E_['nevera'],4,2); z.pon(E_['cocina'],5,2,2); z.pon(E_['alac'],7,2,2); z.pon(E_['bote'],9,2); z.pon(E_['cajon'],13,2)
    z.alf(C['alfazul'],0,5,4,4)
    z.pon(SF['azul'],1,4,2); z.pon(C['planta'],0,4); z.pon(E_['lib1'],3,4,dx=-1)
    z.pon(SF['azul_i'],0,7,1,2); z.pon(X['baja'],1,6,2)
    for x,y in((5,6),(5,7),(8,6),(8,7)): z.pon(E_['banco'],x,y,choca=False)
    z.pon(E_['mesa'],6,7,2,2); z.pon(C['felpudo'],11,8,2,choca=False); z.pon(C['planta'],13,8); z.pon(X['flor'],0,9)
    z.pon(encender(E_['tele']) if on else E_['tele'],6,4,2); return z
def m1(on=False):
    z=Sala([3]*4+[2]*2+[0]*5+[4]*3,[11]*11+[10]*3,W2,claro,TIN); o=z.o; door(o,2*16+8,80,31,1,(190,170,146),(222,204,176),TIN)
    z.cuelga(C['ventana'],8,.1); z.cuelga(X['marcob'],4.6,2.5); z.cuelga(X['rep2b'],13-.1,4.3)
    z.pon(D['alac'],6,2,2); z.pon(D['cocina'],8,2,2); z.pon(D['nevera'],10,2); z.pon(X['isla'],9,4,2); z.pon(X['flor'],9,4,dy=-15,choca=False)
    z.pon(D['lib1'],4,4); put(o,X['flecos'],11*16,7*16-2)
    z.pon(SF['rosa'],11,6,2); z.pon(D['lib1'],13,6); z.pon(X['bajab'],11,8,2)
    for x,y in((5,8),(5,9),(8,8),(8,9)): z.pon(D['banco'],x,y,choca=False)
    z.pon(D['mesa'],6,9,2,2); z.pon(C['felpudo'],1,10,2,choca=False); z.pon(X['flor'],13,9); z.pon(D['bote'],5,4); z.pon(C['planta'],0,10)
    z.pon(encender(D['tele']) if on else D['tele'],6,6,2); return z
def b2(on=False):
    z=Sala([2]*3+[0]*9,[9]*6+[8]*6,W4,claro,TIN); o=z.o; door(o,10*16+8,32,28,0,MAR,MARL,TIN); f=encender if on else (lambda q:q)
    z.cuelga(C['ventana'],0,2.1); z.cuelga(C['reloj'],8.1,.4); z.cuelga(X['mapita'],5,.12)
    z.pon(f(E_['pc']),3,1,2); z.pon(E_['consola'],5,1); z.pon(f(E_['tele']),6,1,2)
    z.alf(C['alfazul'],7,3,4,4)
    z.pon(E_['cama'],0,6,2,3,dy=2); z.pon(X['noche'],2,4); z.pon(X['libro'],2,4,dy=-10,choca=False)
    z.pon(C['planta'],11,7); z.pon(E_['lib1'],0,8); z.pon(X['noche'],1,8); z.pon(E_['bote'],5,8); return z
def m2(on=False):
    z=Sala([0]*9+[2]*2,[7]*3+[10]*6+[8]*2,W2,claro,TIN); o=z.o; door(o,24,32,28,0,(190,170,146),(222,204,176),TIN); f=encender if on else (lambda q:q)
    z.cuelga(C['reloj'],3.05,.4); z.cuelga(C['ventana'],9,2.05); z.cuelga(X['mapita'],4,.12)
    z.pon(D['consola'],4,1); z.pon(f(D['tele']),5,1,2); z.pon(f(D['pc'])[:,::-1],7,1,2)
    z.alf(C['alfrosa'],3,3,4,4)
    z.pon(SF['rosa'],9,4,2); z.pon(X['flor'],9,7); z.pon(C['planta'],10,7)
    z.pon(D['cama'],7,9,2,3); z.pon(X['nocheb'],6,7); z.pon(X['libro'],6,7,dy=-10,choca=False); z.pon(X['roperob'],3,9,2); z.pon(C['planta'],0,6); return z
def lab(mesa=False):
    z=Sala([3]*4+[0]*9+[1]*4,[12]*4+[13]*13,W5,loseta,TIN); o=z.o
    z.cuelga(C['hexa'],10.1,.25); z.cuelga(C['cuadro'],9.1,.55)
    z.pon(L_['alac'],4,1,2,dy=1); z.pon(C['planta'],6,2); z.pon(L_['pc'],7,1,2,dy=1); z.pon(L_['banco'],8,2,choca=False)
    z.pon(C['amar'],13,2); z.pon(C['gris'],14,2); z.pon(C['gris'],15,2); z.pon(L_['cajon'],16,2)
    z.pon(L_['libros'],0,4,2); z.pon(L_['libros'],2,4,2); z.alf(C['alfazul'],8,3,6,4)
    z.pon(L_['mesab'],1,8,2,2); z.pon(X['libro'],1,8,dy=-14,choca=False); z.encima(HOJA,33,7*16+6); z.pon(L_['banco'],0,7,choca=False); z.pon(L_['banco'],3,8,choca=False)
    z.pon(L_['libros'],0,11,2); z.pon(X['flor'],3,11)
    z.pon(L_['baja'],5,6,2); z.encima(C['ball'],5*16+4,6*16-4); z.encima(C['ball'],6*16+3,6*16-4)
    z.pon(C['planta'],4,10); z.pon(C['planta'],5,12); z.pon(X['flor'],4,12)
    z.pon(L_['mesa'],7,10,2,2); z.encima(X['flor'],7*16+3,9*16-3); z.pon(X['libro'],8,10,dy=-15,choca=False); z.pon(L_['banco'],6,9,choca=False)
    if mesa: z.pon(nine(L_['baja'],46,26,8),12,4,3)
    z.pon(C['maq'],14,7,3,2,dx=1); z.pon(L_['mesab'],15,11,2,2); z.encima(HOJA,15*16+4,10*16+2); z.encima(C['ball'],16*16+3,10*16+1); z.pon(L_['banco'],14,11,choca=False); z.pon(L_['bote'],16,12)
    z.pon(C['felpudo'],10,12,2,choca=False); return z
# cells the scenes walk on, in the original coordinates, with each room's offset
cas=lambda f:{(x,y) for y,r in enumerate(f) for x,c in enumerate(r) if c=='o'}
E1=['','','...........','.ooooooooo.','.....ooooo.','.ooooooooo.','.oo..ooooo.','.oo..ooooo.','.ooooooooo.']
E2=['','','ooooooooo','ooooooooo','ooooooooo','..oooooo','..oooooo']
EL=['','','...oooooo','....ooooooo','....ooooooo','....ooooo','.....oooo','.....oooo','.....oooooo','.....ooooo','.....oooooo','.....oooo','.....oooo']
ESC=dict(b1=(E1,3,0,0),m1=(E1,0,2,1),b2=(E2,3,0,0),m2=(E2,0,0,1),lab=(EL,4,0,0))
def revisa(k,z):
    f,ox,oy,esp=ESC[k]; w=11 if f is E1 else 9; c={((w-1-x if esp else x)+ox,y+oy) for x,y in cas(f)}; mal=sorted(c&z.solid)
    libre={(x,y) for x in range(z.w) for y in range(z.h)}-z.solid; vis=set(); t=[next(iter(c-z.solid))]
    while t:
        p=t.pop()
        if p in vis or p not in libre: continue
        vis.add(p); t+=[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
    print(k,z.w,'x',z.h,'| escena bloqueada:',mal,'| aislado:',sorted(libre-vis),'| suelo libre',len(libre))
if __name__=='__main__':
    R={k:f() for k,f in(('b1',b1),('b2',b2),('m1',m1),('m2',m2),('lab',lab))}
    for k,z in R.items(): revisa(k,z)
    G=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); big=lambda v,s:(lambda q:Image.fromarray(q.astype('uint8')).resize((q.shape[1]*s,q.shape[0]*s),0))(v.imagen())
    def sheet(rows,out,s):
        ims=[(big(R[k],s),t) for k,t in rows]; o=Image.new('RGB',(max(i.width for i,_ in ims)+28,sum(i.height+52 for i,_ in ims)+14),'#15171c'); d=ImageDraw.Draw(o); y=14
        for i,t in ims: d.text((14,y),t,font=G,fill='#7fe3b0'); o.paste(i,(14,y+36)); y+=i.height+52
        o.save(out)
    sheet([('b1','Casa de Bruno, sala'),('b2','Casa de Bruno, cuarto')],'/tmp/out/interior_v7_casa_bruno.png',5)
    sheet([('m1','Casa de Aura, sala'),('m2','Casa de Aura, cuarto')],'/tmp/out/interior_v7_casa_aura.png',5)
    sheet([('lab','Laboratorio')],'/tmp/out/interior_v7_laboratorio.png',4)
