"""Painter for maps made with Magiscarf's "Tileset ver.3" (16x16 grid, autotiled)."""
from magiscarf_sheet import *
import os
OTONO=os.environ.get('ESTACION','otono')=='otono'      # autumn recolours water, path rim and dry grass; the other seasons keep the sheet's own
CM={(59,159,198):(97,153,136),(86,175,209):(118,168,149),(35,134,177):(74,126,113),(64,109,129):(80,110,84),(74,117,134):(90,118,88),(95,139,150):(116,144,116),
 (209,232,249):(214,236,208),(245,247,246):(246,252,226),(135,198,225):(134,180,158),(154,206,239):(176,214,190),(114,203,237):(166,208,184),
 (137,136,82):(194,143,76),(194,192,135):(212,171,100),(173,169,111):(205,157,87)}
if not OTONO: CM={}
P_=RGBA.copy()
for a,b in CM.items(): P_[(RGBA[...,:3]==a).all(-1)&(RGBA[...,3]>0),:3]=b
SOM=(RGBA[...,:3]==(177,191,195)).all(-1)&(RGBA[...,3]>0); P_[SOM]=(40,30,24,70) if OTONO else (70,96,128,90)          # cast shadows become translucent
def gris(x0,y0,x1,y1,f):
    r=P_[y0*16:y1*16,x0*16:x1*16]; r[...,:3]=np.clip(r[...,:3]*np.array(f),0,255)
gris(40,49,46,54,(.95,.875,.69))
q=P_[88*16:90*16,81*16:82*16]; l=q[...,:3].sum(-1); u=np.unique(l); q[...,:3]=np.where((l>=u[len(u)//2])[...,None],(226,190,114),(219,182,109))
AG=(RGBA[...,:3]==(59,159,198)).all(-1)|(RGBA[...,:3]==(86,175,209)).all(-1)
def T(x,y,w=1,h=1,agua=True):
    a=P_[y*16:(y+h)*16,x*16:(x+w)*16].copy()
    if not agua: a[AG[y*16:(y+h)*16,x*16:(x+w)*16],3]=0
    return Image.fromarray(a)
class Mapa:
    def __init__(s,w,h,sem=5):
        s.W,s.H=w,h; s.im=Image.new('RGBA',(w*16,h*16)); s.r=np.random.default_rng(sem); s.sp=[]
    def p(s,b,x,y): s.im.alpha_composite(b,(int(x*16),int(y*16))) if x>=0 and y>=0 else s.im.paste(Image.alpha_composite(s.im.crop((int(x*16),int(y*16),int(x*16)+b.width,int(y*16)+b.height)),b),(int(x*16),int(y*16)))
    def dentro(s,M,x,y): return M[min(max(y,0),s.H-1),min(max(x,0),s.W-1)]
    def nivel(s,M,agua=False,bx=46,suelo=73,base=None):
        """M: cells at this height, rock face included. 3x3 blob + concave corners of the sheet."""
        Y0=84 if agua else 76; I=lambda x,y:s.dentro(M,x,y); tipo={}
        for y in range(s.H):
            for x in range(s.W):
                if not M[y,x]: continue
                n,o,e,w=I(x,y-1),I(x,y+1),I(x+1,y),I(x-1,y); o2=I(x,y+2) and o
                Y=base(x,y) if base else Y0; c=None; k=0 if not w else 2 if not e else 1
                if not o: c=(bx+k,Y+3); t='pie'
                elif not o2: c=(bx+k,Y+2); t='alto'
                elif not n: c=(bx+k,Y); t='canto'
                elif k!=1: c=(bx+k,Y+1); t='lado'
                else:
                    t='suelo'; f=lambda a:I(x+a,y) and (0 if not I(x+a,y+1) else 1 if not I(x+a,y+2) else 2)
                    if f(1)==0: c=(bx+5,Y+2)
                    elif f(-1)==0: c=(bx+6,Y+2)
                    elif f(1)==1: c=(bx+5,Y+1)
                    elif f(-1)==1: c=(bx+6,Y+1)
                    elif not I(x+1,y-1): c=(bx+5,Y+3)
                    elif not I(x-1,y-1): c=(bx+6,Y+3)
                    if c is not None: t='esq'
                tipo[x,y]=t
                if c is None or t in('suelo','esq'): s.p(T(suelo,88+(s.r.random()<.55)),x,y)
                if c is not None: s.p(T(*c,agua=Y==88),x,y)
        return tipo
    def anillo(s,M,rel,bx,by,sx,sy,tapa):
        """3x3 blob at (bx,by) and the star of concave corners at (sx,sy); tapa: the pieces cover the fill (path) or are the shape itself (paving)."""
        I=lambda x,y:s.dentro(M,x,y)
        for y in range(s.H):
            for x in range(s.W):
                if not M[y,x]: continue
                n,o,e,w=I(x,y-1),I(x,y+1),I(x+1,y),I(x-1,y); k=0 if not w else 2 if not e else 1; j=0 if not n else 2 if not o else 1; borde=(k,j)!=(1,1)
                di=[(a,b) for a in(-1,1) for b in(-1,1) if not I(x+a,y+b) and I(x+a,y) and I(x,y+b)]
                b=np.array(rel(x,y))
                if borde: t=np.array(T(bx+k,by+j)); b=np.array(Image.alpha_composite(Image.fromarray(b),Image.fromarray(t))) if tapa else t
                for a,c in di:
                    t=np.array(T(sx+(2 if a>0 else 0),sy+(2 if c>0 else 0)))
                    if tapa: b=np.array(Image.alpha_composite(Image.fromarray(b),Image.fromarray(t)))
                    elif not borde: b=t
                s.p(Image.fromarray(b),x,y)
    def camino(s,M): s.anillo(M,lambda x,y:T(81,88+(x+y)%2),64,50,67,50,True)
    def bloque(s,M,x0,y0):
        I=lambda x,y:s.dentro(M,x,y)
        for y in range(s.H):
            for x in range(s.W):
                if M[y,x]:
                    k=1 if I(x-1,y) and I(x+1,y) else 0 if not I(x-1,y) else 2; j=1 if I(x,y-1) and I(x,y+1) else 0 if not I(x,y-1) else 2; s.p(T(x0+k,y0+j),x,y)
    def empedrado(s,M): s.anillo(M,lambda x,y:T(78,88+((x*3+y)%2)),46,120,49,120,False)
    def cosa(s,b,x,y,pie=None): s.sp.append((y+b.height/16 if pie is None else pie,len(s.sp),b,x,y))
    def pinta(s):
        W,H=s.W*16,s.H*16; g=Image.new('RGBA',(W+256,H+256)); g.paste(s.im,(128,128))
        for _,_,b,x,y in sorted(s.sp,key=lambda t:t[:2]): g.alpha_composite(b,(int(x*16)+128,int(y*16)+128))
        s.im=g.crop((128,128,W+128,H+128)); s.sp=[]
def filas(d,W,H):
    M=np.zeros((H,W),bool)
    for k,l in (d.items() if isinstance(d,dict) else d):
        a,b=(k if isinstance(k,tuple) else (k,k))
        for x0,x1 in l: M[max(a,0):b+1,max(x0,0):x1+1]=1
    return M

# the tones of the rock: light, middle, dark, darkest, soft line, top of a boulder, and the three greys of the steps
PIEDRAS={'A':[(236,216,172),(214,184,136),(172,138,98),(136,102,74),(190,158,114),(246,234,204)],      # the path's own earth
 'B':[(207,184,138),(183,157,109),(146,116,78),(107,84,58),(165,137,88),(226,210,170)],              # the fallen trunks
 'C':[(226,178,132),(204,146,100),(164,108,72),(126,76,56),(184,126,84),(242,208,168)],              # the ledge and lake rim of Route 102, softened
 'D':[(216,206,184),(186,172,150),(146,130,114),(118,102,92),(158,142,124),(232,226,208)],           # the rock of the sandy cove
 'C1':[(214,180,142),(188,148,112),(148,110,84),(112,80,66),(168,130,98),(230,206,172)],             # C with less orange
 'C2':[(222,190,146),(192,150,112),(146,106,86),(104,76,72),(170,130,100),(238,216,176)],            # and with warm light and cool shade
 'C3':[(204,166,128),(176,134,100),(136,98,76),(100,72,60),(156,118,88),(222,194,158)]}              # and darker, wet clay
def piedra():
    p=PIEDRAS.get(os.environ.get('PIEDRA',''))
    if not p: return
    o=P_.copy(); q=lambda a,b,f:tuple(int(a[i]*(1-f)+b[i]*f) for i in range(3)); esc=[(p[5],(178,173,159)),(q(p[5],p[0],.35),(190,185,171)),(q(p[5],p[0],.8),(168,163,149)),(q(p[5],p[0],.9),(165,160,146))] if len(os.environ['PIEDRA'])>1 else []
    for b,a in list(zip(p,[(153,148,134),(125,119,106),(96,90,77),(80,74,61),(106,100,87),(195,190,176)]))+esc: P_[(o[...,:3]==a).all(-1)&(o[...,3]>0),:3]=b
