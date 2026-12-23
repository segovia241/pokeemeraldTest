"""Sketches of Littleroot's interiors with the HGSS-style pieces and our outline, on Emerald's own grid."""
import sys,pickle; sys.path.insert(0,'tools/kuronia/tilesets')
from interior_outline_demo import *
A,B,C,L=load('PalletTown_PlayersHouse_1F'),load('PalletTown_PlayersHouse_2F'),load('House1'),load('PalletTown_ProfessorOaksLab')
P='/home/claude/pokeemeraldTest/graphics/object_events/pics/people/'
def cut(a,rect,lab=None,top=False,cutc=0):
    x0,y0,x1,y1=rect; m=(shapes(a,[(x0,y0,x1,y1,cutc)+((1,) if top else ())]) if lab is None else lab)>0
    r=outline(a,m.astype(int),'dentro'); return r[y0:y1+1,x0:x1+1],m[y0:y1+1,x0:x1+1]
fl=lambda p:(p[0][:,::-1],p[1][:,::-1])
def put(o,p,x,y):
    a,m=p; h,w=m.shape; H_,W_=o.shape[:2]; y0,x0=max(0,-y),max(0,-x); h=min(h,H_-y); w=min(w,W_-x)
    o[y+y0:y+h,x+x0:x+w][m[y0:h,x0:w]]=a[y0:h,x0:w][m[y0:h,x0:w]]
cel=lambda a,x,y:a[y*16:y*16+16,x*16:x*16+16]
def flood(a,box,room_,keep=lambda m:m):
    m,_=furniture(a,[box],room_); return keep(m).astype(int)
def solo(a,box,cols):
    x0,y0,x1,y1=box; m=np.zeros(a.shape[:2],bool); s=a[y0:y1,x0:x1]; b=np.ones(s.shape[:2],bool)
    for c in cols: b&=np.abs(s-np.array(c)).sum(-1)>6
    m[y0:y1,x0:x1]=b; return m.astype(int)
rugc=pal(B,[(4,5),(5,5),(5,6)])|{tuple(B[90,35])}
bed=cut(B,(8,115,39,159),lab=solo(B,(8,115,40,160),rugc))
S=dict(nevera=cut(A,(1,17,14,47)),cocina=cut(A,(17,25,46,47)),verde=cut(A,(49,17,62,47)),tele=cut(A,(65,16,94,47),top=1,cutc=4),
 libros=cut(B,(2,17,30,47)),consola=cut(B,(64,34,79,47),lab=flood(B,(64,33,80,48),pal(B,[(7,2),(1,3),(3,3)]))),vent=cut(B,(113,5,142,20)),cama=bed,cort=(A[0:24,10:54],None),
 ventv=cut(C,(58,5,93,18)),espejo=cut(C,(16,5,31,18)),planta=cut(C,(128,12,143,47),lab=(lc==60).astype(int)),mesa=cut(C,(81,60,110,94),cutc=2),silla=cut(A,(33,81,46,94),cutc=2),banco=cut(C,(113,64,126,78),cutc=3),mat=cut(A,(58,152,85,163)))
# curtains: whatever is not the striped wall
S['libros'][0][0,1:-1]=S['libros'][0][0,3]; t_=S['tele']; S['telebaja']=tuple(np.delete(q,[14,15,16,17,18],0) for q in t_)
w0=A[0:24,100:101]; S['cort']=(S['cort'][0],np.abs(S['cort'][0]-w0).sum(-1)>0)
lbk=np.zeros(B.shape[:2],int); lbk[27:48,81:111]=1; lbk[19:35,84:97]=1; S['escr']=cut(B,(81,19,110,47),lab=lbk)
mon=np.zeros(B.shape[:2],int); mon[19:35,84:97]=1; S['pc']=cut(B,(84,19,96,34),lab=mon)
RED,RED2,DARK,ST,ST2=[np.array(c) for c in((214,74,66),(239,99,74),(66,66,86),(214,222,231),(140,140,165))]
def door(o,cx,bot,h,up):
    x0,x1=cx-12,cx+11; t=bot-h; o[t:bot,x0:x1+1]=INK; o[t+1:bot,x0+1:x1]=RED; o[t+1,x0+1:x1]=RED2; o[t+1:bot,x0+1]=RED2; o[t+4:bot,x0+4:x1-3]=INK; o[t+5:bot,x0+5:x1-4]=DARK
    n=6 if up else 4
    for i in range(n):                                             # each step: lit tread, shaded riser; higher ones are narrower
        y=bot-4*(i+1); k=i/6 if up else i/3.4; g=i//2; a_,b_=x0+5+g,x1-4-g
        if y<t+6: break
        o[y:y+2,a_:b_]=ST*(1-k*.75)+DARK*k*.75; o[y+2:y+4,a_:b_]=ST2*(1-k*.8)+DARK*k*.8*.8
def wall(kind,x,h=32):
    """one 16 px column of wall, 32 px tall, skirting included"""
    if kind=='raya': return np.repeat(A[0:32,100:101],16,1)
    if kind=='papel':
        r=np.zeros((32,16,3),int); r[:16]=cel(C,0,0); q=C[16:32,48:56]; r[16:]=np.concatenate([q,q[:,::-1]],1); return r
    q=L[0:32,144:160]; return q if x%2 else q[:,::-1]
def floor(kind,x,y):
    if kind=='madera':
        if y==2 and x: return cel(A,6+x%2,2)
        return cel(A,0,3 if y%2 else 8) if x==0 else (cel(A,6+x%2,9) if y%2 else cel(A,6+x%2,8))
    if kind=='losa': return cel(C,3+(x+y)%2,2) if y==2 else cel(C,0,3+(y%2)) if x==0 else cel(C,5+(x+y)%2,7)
    return cel(L,0,11) if x==0 else cel(L,5,9)
def room(w,h,f,p):
    o=np.zeros((h*16,w*16,3),int)
    for y in range(2,h):
        for x in range(w): o[y*16:y*16+16,x*16:x*16+16]=floor(f,x,y)
    for x in range(w): o[:32,x*16:x*16+16]=wall(p,x)
    return o
def nook(o,x0,x1,p):
    """the stairs' wall comes one cell forward, as in Emerald"""
    o[:16,x0*16:x1*16]=0
    for x in range(x0,x1): o[16:48,x*16:x*16+16]=wall(p,x)
    o[14:16,x0*16:x1*16]=INK; e=x0*16 if x0 else x1*16-1; o[0:48,e]=INK
def rug(o,a,src,x0,y0,x1,y1,edge):
    h,w=y1-y0,x1-x0; t=cel(a,*src)
    for y in range(h):
        for x in range(w):
            d=min(x,w-1-x)+min(y,h-1-y)
            if d<4: continue
            o[y0+y,x0+x]=edge if min(x,w-1-x,y,h-1-y)<3 or d<7 else t[y%16,x%16]
def who(o,n,x,y,fr=0,flip=False):
    i=Image.open(P+n+'.png'); q=np.array(i); h=i.height; pal_=np.array(i.getpalette()[:48]).reshape(-1,3); s=q[:,fr*16:fr*16+16]; s=s[:,::-1] if flip else s
    put(o,(pal_[np.minimum(s,15)],s>0),x*16,y*16+16-h)
def b1():
    o=room(11,9,'madera','raya'); nook(o,7,11,'raya'); door(o,136,48,31,1)
    put(o,S['cort'],10,0); put(o,S['vent'],81,5)
    for n,x,y in(('nevera',1,17),('cocina',17,25),('libros',50,17)): put(o,S[n],x,y)
    ar=outline(A,la,'dentro'); o[80:144,16:112]=ar[64:128,16:112]; fix(o,16,80,112,144,A,'madera')
    put(o,S['mat'],130,131); T=(('verde',33,49),('telebaja',49,53))
    who(o,'mom',2,6,2,True); who(o,'brendan/walking',8,6)
    for n,x,y in T: put(o,S[n],x,y)
    put(o,(o0:=ar[76:82,49:79],np.ones(o0.shape[:2],bool)),49,92)
    return o
def fix(o,x0,y0,x1,y1,a,f): pass
def m1():
    o=room(11,9,'losa','papel'); nook(o,0,4,'papel'); door(o,40,48,31,1)
    put(o,S['ventv'],126,5); put(o,S['espejo'],72,8)
    for n,x,y in(('nevera',161,17),('cocina',129,25),('libros',97,17)): put(o,S[n],x,y)
    cr=outline(C,lc,'dentro')
    for i,s in enumerate((1,3,4,5,6,7,8)): o[80:144,48+i*16:64+i*16]=cr[48:112,s*16:s*16+16]
    put(o,S['mat'],18,131); who(o,'mom',8,6,2); who(o,'may/walking',2,6)
    for n,x,y in(('verde',129,49),('telebaja',97,53)): put(o,S[n],x,y)
    return o
clk=np.array(pickle.load(open('/tmp/ref/interiores.pkl','rb'))['em2'].convert('RGB')).astype(int)[6:24,80:96]
def clock(o,x,y):
    m=np.ones(clk.shape[:2],bool); yy,xx=np.mgrid[:18,:16]; put(o,(clk,((xx-8)**2+(yy-8.5)**2)<=41),x,y)
def b2():
    o=room(9,8,'madera','raya'); door(o,120,32,28,0); clock(o,80,5)
    for n,x,y in(('escr',1,4),('consola',33,20),('tele',49,0)): put(o,S[n],x,y)
    rug(o,B,(4,5),66,50,126,110,B[90,35]); put(o,S['cama'],8,64); who(o,'brendan/walking',5,3); return o
def m2():
    o=room(9,8,'losa','papel'); door(o,24,32,28,0); clock(o,48,5); put(o,fl(S['escr']),113,4); put(o,S['consola'],65,20); put(o,S['tele'],81,0)
    cr=C
    for i,s in enumerate((1,2,3,8)): o[48:112,16+i*16:32+i*16]=C[48:112,s*16:s*16+16]
    put(o,S['cama'],104,64); who(o,'may/walking',3,3); return o
def lab():
    o=room(13,13,'lab','lab')
    q=lambda r,c=0,t=False:cut(L,r,cutc=c,top=t)
    ld=np.zeros(L.shape[:2],int); ld[27:48,65:95]=1; ld[19:35,68:81]=1
    glass=q((0,129,30,175)); mach=cut(L,(0,52,46,111),lab=flood(L,(0,50,47,112),pal(L,[(0,11),(0,12),(5,9),(6,9)])))
    put(o,S['libros'],2,1); put(o,cut(L,(65,19,94,47),lab=ld),49,4); put(o,q((97,28,142,46)),97,13); put(o,S['silla'],65,33)
    put(o,q((32,17,46,47)),161,1); put(o,q((49,17,62,47)),177,1); 
    rug(o,L,(6,4),66,50,144,94,L[126,150]); put(o,S['silla'],65,33)
    put(o,S['planta'],32,12)
    put(o,glass,1,81); put(o,glass,33,81); put(o,mach,152,69)
    for x,sx in((1,34),(177,162)): put(o,S['mesa'],x,157); put(o,S['silla'],sx,161); put(o,S['pc'],x+8,152)
    put(o,S['planta'],48,172); put(o,S['planta'],192,118); put(o,S['mat'],98,195)
    who(o,'prof_birch',6,4); who(o,'scientist_1',9,8); who(o,'brendan/walking',6,6,1); return o
if __name__=='__main__':
    R={'b1':b1(),'b2':b2(),'m1':m1(),'m2':m2(),'lab':lab()}; em=pickle.load(open('/tmp/ref/interiores.pkl','rb')); G=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
    big=lambda v,s:(lambda i:i.resize((i.width*s,i.height*s),0))(v.convert('RGB') if hasattr(v,'convert') else Image.fromarray(v.astype('uint8')))
    def sheet(rows,out,s=3):
        W=max(sum(big(v,s).width+14 for v,_ in r) for r in rows)+14; Y=14; ims=[]
        for r in rows:
            x=14
            for v,t in r: i=big(v,s); ims.append((i,x,Y,t)); x+=i.width+14
            Y+=36+max(big(v,s).height for v,_ in r)+16
        o=Image.new('RGB',(W,Y),'#15171c'); d=ImageDraw.Draw(o)
        for i,x,y,t in ims: d.text((x,y),t,font=G,fill='#ff9c8a' if t=='Antes' else '#7fe3b0'); o.paste(i,(x,y+36))
        o.save(out); print(out,o.size)
    sheet([[(R['b1'],'Casa de Brendan, sala')],[(R['b2'],'Casa de Brendan, cuarto')]],'/tmp/out/interior_1_casa_brendan.png',6)
    sheet([[(R['m1'],'Casa de May, sala')],[(R['m2'],'Casa de May, cuarto')]],'/tmp/out/interior_2_casa_may.png',6)
    sheet([[(R['lab'],'Laboratorio')]],'/tmp/out/interior_3_laboratorio.png',5)
    sheet([[(em[a],'Antes'),(R[b],'Ahora')] for a,b in(('em1','b1'),('em2','b2'),('eml','lab'))],'/tmp/out/interior_4_antes_ahora.png',3)
