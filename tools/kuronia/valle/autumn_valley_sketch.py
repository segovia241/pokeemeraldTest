from painter import *
OT=dict(suelo=[(196,150,70),(207,162,80),(217,174,94)],tierra=[(204,160,82),(226,190,112),(234,202,128),(190,142,66)],mancha=(190,138,62),
 agua=[(76,134,122),(94,155,138),(105,167,149),(132,189,168),(226,242,222)],orilla=[(60,66,52),(92,92,66),(128,116,78),(232,204,132)])
ROCA=[(52,44,42),(88,76,68),(128,112,96),(170,152,128),(212,196,166)]
AR=dict(n=[(96,50,28),(152,82,36),(202,122,48),(228,160,74),(246,202,120)],r=[(98,38,40),(150,54,50),(198,80,66),(226,118,90),(244,166,128)],a=[(104,72,30),(160,116,44),(206,160,64),(232,196,98),(248,222,144)],p=[(50,62,60),(76,98,90),(104,130,116),(138,162,140),(176,194,164)])
W,H=54,52; m=Mapa(W,H,OT); m.suelo()
filas=lambda d:{(x,y) for (y0,y1),l in d.items() for y in range(y0,y1+1) for a,b in l for x in range(a,b+1)}
# --- water: three falls, two pools and the way out
AG=filas({(-2,3):[(31,36)],(4,6):[(30,36)],(7,8):[(30,35)],(9,10):[(28,37)],(11,11):[(26,38)],(12,13):[(24,39)],(14,15):[(23,40)],(16,17):[(22,38)],(18,19):[(22,27),(31,36)],(20,21):[(20,38)],(22,27):[(18,37)],(28,29):[(17,36)],(30,31):[(16,37)],(32,33):[(15,38)],(34,35):[(13,39)],(36,37):[(12,37)],(38,39):[(13,35)],(40,40):[(12,32)],(41,42):[(11,28)],(43,44):[(11,21)],(45,46):[(11,16)],(47,48):[(10,17)],(49,50):[(9,16)],(51,53):[(8,15)]})
IS=filas({(32,32):[(25,28)],(33,34):[(23,29)],(35,36):[(22,30)],(37,37):[(24,28)]})|filas({(13,13):[(33,35)],(14,14):[(34,36)]}); AG-=IS
# --- the heights, each by its last row
def corte(l): return {(x,y) for a,b,q in l for x in range(a,b+1) for y in range(-6,q+1)}
A2=corte([(-2,2,5),(3,5,6),(6,8,8),(9,14,9),(15,17,8),(18,20,7),(21,23,6),(24,26,7),(27,38,8),(39,41,7),(42,44,5),(45,47,3),(48,50,0),(51,55,-3)])
A1=corte([(-2,2,13),(3,5,15),(6,7,17),(8,13,18),(14,15,17),(16,18,18),(19,39,19),(40,41,18),(42,46,17),(47,48,15),(49,50,12),(51,55,10)])
A0=corte([(-2,1,41),(2,4,43),(5,6,44),(7,20,46),(21,23,44),(24,27,45),(28,31,46),(32,34,45),(35,37,46),(38,43,47),(44,46,46),(47,48,44),(49,50,42),(51,55,39)])
# --- trodden ground, in patches
TI={(23,24):[(38,43)],(25,25):[(39,44)],(26,26):[(43,44)],(21,22):[(42,45)],(20,20):[(43,46)],(19,19):[(44,45)],(28,28):[(43,45)],(29,30):[(42,45)],(31,31):[(41,44)],(32,32):[(41,42)],(35,35):[(44,46)],(36,37):[(42,46)],(38,38):[(42,44)],(41,41):[(41,43)],(42,43):[(39,43)],(44,44):[(40,41)],(48,48):[(40,42)],(49,50):[(40,44)],(51,51):[(41,45)],(52,53):[(43,45)]}
TI2={(22,23):[(13,16)],(24,24):[(11,16)],(25,25):[(9,14)],(26,26):[(9,11)],(20,20):[(9,12)],(21,21):[(10,14)],(28,28):[(7,9)],(29,30):[(6,9)],(31,31):[(5,7)],(34,34):[(7,9)],(35,36):[(5,9)],(37,37):[(6,7)],(15,16):[(9,12)],(14,14):[(8,11)],(12,13):[(7,10)],(11,11):[(9,12)],(10,10):[(11,13)]}
TI3={(14,15):[(43,46)],(13,13):[(44,46)],(11,12):[(43,45)],(6,6):[(8,17)],(7,7):[(9,15)],(8,8):[(11,13)],(48,49):[(22,24)],(50,50):[(23,26)],(4,4):[(25,27)],(5,5):[(26,27)]}
PISO=filas(TI)|filas(TI2)|filas(TI3)
m.sombras(filas({(19,20):[(3,7)],(21,24):[(2,8)],(25,27):[(3,7)],(28,29):[(3,5)]})|filas({(11,12):[(13,18)],(13,15):[(12,19)],(16,17):[(14,17)],(22,23):[(44,48)],(24,28):[(46,50)],(29,33):[(45,51)],(36,38):[(43,47)],(39,42):[(41,48)]})|filas({(36,39):[(3,10)],(40,42):[(5,10)],(1,2):[(38,42)],(3,6):[(37,43)]}),.3)
m.tierra(PISO)
m.agua(AG)
for c in ((30,7,6,2),(22,18,6,2),(31,18,6,2),(11,45,6,2)): m.cascada(*c)
# --- walls; two courses beside the falls
def alto(L,a,b): return L|{(x,y+1) for x,y in L if a<=x<=b}
SEC=set()
for L in (A2,A1,A0):
    for (x,y),b in m.muro(L,AG,ROCA).items(): m.pega(b,x*16,y*16,pie=y*16+15); SEC.add((x,y))
# --- stairs of old stone let into the walls
ESC=rampa(pz(1616,627,1664,670),[(70,60,54),(120,106,92),(168,152,130),(206,192,166),(234,222,196)],30,240)
esc=lambda x,y:m.pega(ESC,x*16,(y+1)*16-32,pie=(y+1)*16+1)
PASO=set()
for x,y in ((10,9),(9,18),(43,17),(40,47)):
    esc(x,y); PASO|={(x+a,y+b) for a in (0,1,2) for b in (-1,0)}
PIED=lambda b:rampa(b,[(64,56,52),(112,100,88),(160,146,126),(200,186,162),(232,222,198)],30,240)
# --- the bridge
b=pz(736,870,848,1000); b=b.crop((0,11,112,126)); n=5; w=112+64*(n-1); o=Image.new('RGBA',(w,115)); o.paste(b.crop((0,0,80,115)),(0,0))
for k in range(1,n): o.paste(b.crop((16,0,80,115)),(16+64*k,0))
o.paste(b.crop((80,0,112,115)),(16+64*n,0)); PU=PIED(o); PX,PY=27*16+8-w//2+8,22*16+6; m.pega(PU,PX,PY,pie=22*16)
ho=np.array(PU)[...,3]<128
for yy_ in range(66,92):
    for xx_ in range(16,w-16):
        if ho[yy_,xx_]: m.im[PY+yy_,PX+xx_]*=.74 if yy_<78 else .88
# --- the temple on the height
tc=rampa(pz(620,782,684,830),[(90,80,72),(140,126,108),(178,164,140),(210,198,172)],40,235)
PAV=filas({(1,2):[(8,17)],(3,6):[(6,19)],(7,7):[(9,16)],(8,8):[(11,13)]})|filas({(22,22):[(15,17),(38,39)],(23,24):[(14,17),(38,41)],(25,25):[(16,17),(38,40)]}); pm=m.forma(PAV,5); ta=np.array(PIED(pz(880,704,928,752)).convert('RGB')).astype(float); hh,ww=pm.shape; yy,xx=np.mgrid[0:hh,0:ww]; rr=m.rng.random((H,W))[yy//16,xx//16]>.16; q=pm&rr; m.im[q]=ta[yy%32+8,xx%32+8][q]*.9+20
COL=[rampa(pz(*c),[(66,56,48),(118,102,84),(166,148,122),(206,190,160),(232,220,192)],30,220) for c in ((860,895,896,960),(860,960,896,1024),(908,960,942,1008))]
OCU=set()
def col(k,x,y): b=COL[k]; m.pega(b,x*16+8-b.width//2,(y+1)*16-b.height); OCU.update({(x,y),(x-1,y),(x+1,y)})
for k,x,y in ((1,6,4),(0,6,7),(1,19,4),(2,19,7),(0,9,3),(1,16,3),(2,3,6),(2,25,35),(0,31,15),(2,14,36),(2,34,31)): col(k,x,y)
AC=PIED(pz(1138,704,1186,758)); m.pega(AC.resize((AC.width,AC.height)),12*16+8-24,2*16-22)
FU=pz(1009,1005,1026,1058)
for x,y in ((9,8),(15,8),(39,21),(15,21)): m.pega(FU,x*16,(y+1)*16-50)
# --- the great tree of the island
GR=pz(880,798,958,882); a_=np.array(GR); q_=a_[...,:3].astype(int); y_=np.mgrid[0:84,0:78][0]; a_[(y_>=70)&(q_[...,1]>q_[...,0]+25)&((np.abs(np.mgrid[0:84,0:78][1]-39)>13)|(y_>=79))]=0; m.pega(Image.fromarray(np.dstack([np.full((18,60),v,np.uint8) for v in (108,68,34)]+[((((np.mgrid[0:18,0:60][1]-29.5)/30)**2+((np.mgrid[0:18,0:60][0]-8.5)/9)**2<=1)*100).astype(np.uint8)])),26*16+8-31,37*16-16,pie=36*16); GR=Image.fromarray(a_); GR=rampa(GR,[(104,58,30),(164,92,38),(210,136,54),(234,176,84),(250,214,134)],50,205,m=lambda q:q[...,1]>q[...,0]); m.pega(GR,26*16+8-41,37*16-80); OCU|=filas({(34,36):[(24,29)]})
# --- tall grass, dry
G=rampa(plant(),[(136,98,46),(162,120,58),(184,142,72),(200,162,90)],40,190); HI=filas({(21,22):[(3,8)],(23,25):[(2,7)],(26,28):[(3,5)],(37,40):[(3,8)],(41,42):[(6,9)],(11,14):[(13,17)],(15,16):[(15,18)],(12,13):[(3,5)],(26,29):[(47,50)],(30,33):[(46,50)],(21,23):[(47,49)],(39,42):[(44,47)],(34,37):[(39,41)],(11,14):[(13,17)],(12,15):[(47,48)],(13,16):[(41,42)],(48,50):[(33,38)],(2,5):[(39,41)]})
# --- the wood
def libre(x,y): return all((x+a,y+b) not in NO for a in (0,1) for b in (0,1))
CLARO=filas({(-3,1):[(6,19),(28,41)],(2,3):[(5,22),(27,42)],(4,5):[(5,42)],(6,7):[(5,45)],(8,9):[(4,45)],(10,11):[(2,47)],(12,14):[(2,49)],(15,17):[(3,49)],(18,20):[(3,49)],(21,24):[(2,50)],(25,29):[(2,51)],(30,33):[(3,51)],(34,38):[(3,49)],(39,42):[(3,48)],(43,45):[(5,46)],(46,47):[(9,46)],(48,49):[(9,45)],(50,53):[(9,17),(24,28),(40,47)]})
DENTRO=filas({(24,28):[(39,39)]})
NO=AG|CLARO|PASO|{(x,y) for x,y in SEC if y<16}
RAW=V.TONE['tree'](OR.raw[0]).crop((8,0,56,48)); a_=np.array(RAW); q_=a_[...,:3].astype(int); y_=np.mgrid[0:48,0:48][0]; a_[(y_>=39)&(q_[...,1]>q_[...,0]+18)]=0; RAW=Image.fromarray(a_); RED=pz(596,0,640,50)
def arbol(k): return rampa(RAW,AR[k],28,170,m=follaje)
AT={k:arbol(k) for k in 'nra'}; RT={k:rampa(RED,AR[k],50,215,m=follaje) for k in 'nra'}; PI=rampa(pz(148,64,204,128),AR['p'],40,205,m=follaje)
som=lambda w,h:Image.fromarray(np.dstack([np.full((h,w),v,np.uint8) for v in (108,68,34)]+[((((np.mgrid[0:h,0:w][1]-w/2+.5)/(w/2))**2+((np.mgrid[0:h,0:w][0]-h/2+.5)/(h/2))**2<=1)*90).astype(np.uint8)]))
S1=som(38,12)
def planta(x,y,t):
    px,py=x*16+16,(y+2)*16; b=PI if t=='p' else (RT if t[0]=='R' else AT)[t[-1]]
    m.pega(S1,px-19,py-10,pie=py-2); m.pega(b,px-b.width//2,py-b.height-(0 if t!='p' else 2),pie=py)
on=lambda x,y,k:np.sin(x*.5+k)+np.sin(y*.7+k*2.1)+np.sin((x+y)*.33+k*.7)
def tipo(x,y):
    r=m.rng.random(); pino=(x>40 and on(x,y,2.2)>.7) or (x<12 and y<9 and on(x,y,.4)>.9)
    if pino and r<.75: return 'p'
    v=on(x,y,1.1)+m.rng.normal(0,1.0); return ('Rr' if r<.5 else 'r') if v>.55 else 'a' if v<-1.2 else 'n' if r<.8 else 'Rn'
AB=[]
for y in range(-3,H+1,1):
    if y%2: continue
    for x in range(-2+(y//2)%2,W+1,2):
        if libre(x,y): AB.append((x,y,tipo(x,y)))
# groves inside: they hide corners, hug the rock and stand on the shore
AB+=[(3,10,'p'),(19,9,'n'),(21,11,'Rr'),(20,13,'n'),(41,9,'p'),(48,17,'Rn'),(38,11,'r'),(14,19,'Rr'),(16,20,'n'),(39,20,'p'),(47,19,'n'),(49,24,'p'),(48,34,'r'),(47,36,'Rn'),(38,30,'n'),(39,28,'Rr'),(39,38,'a'),(37,40,'Rr'),(35,41,'n'),(33,42,'r'),(30,43,'n'),(28,42,'Rr'),(9,32,'r'),(10,38,'n'),(9,40,'Rr'),(22,43,'a'),(4,33,'n'),(14,27,'n'),(13,29,'Rr'),(12,31,'n'),(20,2,'n'),(22,4,'Rr'),(37,2,'n'),(6,-1,'p'),(26,4,'n'),(24,3,'r'),(18,49,'Rr'),(20,48,'n'),(30,48,'n'),(39,49,'r'),(46,49,'n'),(43,8,'n'),(46,9,'Rr'),(34,48,'r')]
TT=set()
for x,y,t in AB: TT|={(x+a,y+b) for a in (0,1) for b in (0,1)}
for x,y,t in AB: planta(x,y,t)
HI-=TT|SEC|PASO|OCU|PISO|PAV
HI={(x+a,y+b) for x,y in HI for a in(0,1) for b in(0,1) if all((x+c,y+d) in HI for c in(0,1) for d in(0,1))}
HI={(x,y) for x,y in HI if 1 or sum((x+a,y+b) in HI for a,b in((1,0),(-1,0),(0,1),(0,-1)))>=(2 if (x*7+y*13)%5 else 4)}
for x,y in HI: m.im[y*16:y*16+16,x*16:x*16+16]=m.im[y*16:y*16+16,x*16:x*16+16]*.35+np.array((150,110,54))*.65
for x,y in HI: m.pega(G,x*16,(y+1)*16-G.height+1)
# --- small things, where they would fall or grow
RO=[rampa(pz(352,656,384,690),ROCA,30,200),rampa(pz(448,656,480,690),ROCA,30,200),rampa(pz(352,592,368,608),ROCA,30,210)]
def roca(k,x,y): b=RO[k]; m.pega(b,x*16+8-b.width//2,(y+1)*16-b.height+2); OCU.add((x,y))
for k,x,y in ((0,29,19),(1,28,20),(2,30,20),(0,17,41),(2,19,42),(1,39,16),(2,41,19),(0,6,19),(2,8,20),(2,46,18),(1,50,15),(2,49,43),(0,21,31),(2,17,33),(0,29,12),(2,27,14),(0,38,46),(2,47,46),(2,4,16),(1,24,9)): roca(k,x,y)
SL=rampa(V.TONE['tree'](pz(239,194,257,226)),AR['p'],50,200); SR=rampa(pz(239,194,257,226),AR['r'],50,200)
for i,(x,y) in enumerate([(19,17),(6,10),(38,18),(46,16),(47,25),(41,26),(3,35),(11,35),(23,46),(44,40),(17,10),(29,34),(45,33),(8,26),(4,8)]): b=SL if i%3 else SR; m.pega(b,x*16-1,(y+1)*16-30)
LI=[rampa(V.lily(k),[(60,92,60),(98,128,70),(146,160,88),(196,196,130)],60,200) for k in (39,41,40)]
for k,x,y in ((0,25,14),(1,37,15),(2,15,39),(0,16,38),(1,20,41),(0,33,36),(1,36,34),(2,24,16),(0,20,30),(1,35,30),(0,12,42)): m.pega(LI[k],x*16+3,y*16,pie=1)
HE=rampa(pz(193,194,209,224),AR['a'],50,200); SE=pz(64,196,81,224); SE=rampa(SE,[(110,60,48),(176,110,84),(222,170,130),(246,222,186)],50,210); SEn=set(); rr=np.random.default_rng(12)
for _ in range(900):
    x,y=int(rr.integers(2,W-2)),int(rr.integers(2,H-2)); c=(x,y)
    if len(SEn)>=46: break
    if c in AG or c in HI or c in TT or c in OCU or c in SEC or c in PISO or c in PAV or c in PASO or any((x+a,y+b) in SEn for a in(-2,-1,0,1,2) for b in(-2,-1,0,1,2)): continue
    if not any((x+a,y+b) in TT|SEC|AG for a in(-1,0,1) for b in(-1,0,1)): 
        if rr.random()<.5: continue
    b=SE if rr.random()<.22 else HE; b=b if rr.random()<.5 else b.transpose(0); m.pega(b,x*16,(y+1)*16-b.height); SEn.add(c)
r=np.random.default_rng(6)                                      # fallen leaves under the wood's edge
for _ in range(900):
    x,y=int(r.integers(8,W*16-8)),int(r.integers(8,H*16-8)); c=(x//16,y//16)
    if c in AG or c in HI or c in PAV: continue
    if any((c[0]+a,c[1]+b) in TT for a in (-1,0,1) for b in (-1,0,1)): m.im[y,x:x+2]=(AR['r'][3],AR['n'][3],AR['a'][3],AR['n'][2])[r.integers(0,4)]; m.im[y+1,x]=AR['n'][1]
for q,x,y in (('nate',42,24),('veteran_m',12,5),('lass',8,30),('fisherman',39,33),('school_kid_f',44,12)): b=who(q); m.pega(b,x*16+8-b.width//2,(y+1)*16-b.height)
for q,d,x,y in (('surskit','D',30,30),('lotad','R',20,35),('wingull','R',17,38),('zigzagoon','R',44,29),('taillow','L',13,23),('stantler','L',7,35)):
    try: b=mon(q)[d][0]; m.pega(b,x*16+8-b.width//2,(y+1)*16-b.height)
    except Exception as e: print(q,repr(e)[:40])
PU_={(x,y) for x in range(15,40) for y in (23,24)}
def llega(a,agua=False):
    malo=(set() if agua else AG-PU_)|(SEC-PASO)|TT|OCU; v={a}; q=[a]
    while q:
        x,y=q.pop()
        for n in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if n in v or n in malo or not(0<=n[0]<W and 0<=n[1]<H): continue
            if (n in PU_ and n in AG)!=((x,y) in PU_ and (x,y) in AG) and n[1]!=y: continue
            v.add(n); q.append(n)
    return v
if __name__=='__main__':
    L=llega((43,50)); print('santuario',(12,5) in L,'| oeste',(8,30) in L,'| terraza este',(44,12) in L,'| norte',(40,0) in L,'| suelo',len(L),'| isla a pie',(24,34) in L,'surf',(24,34) in llega((43,50),True))
    im=m.fin(); A=np.array(im); t=set()
    for y in range(0,A.shape[0],8):
        for x in range(0,A.shape[1],8):
            q=A[y:y+8,x:x+8]; k=min(z.tobytes() for z in (q,q[::-1],q[:,::-1],q[::-1,::-1])); t.add(k)
    print('tiles distintos sin capas',len(t),'contraste %.2f'%(np.array(im.convert('L'))/255).std()); im.save('/tmp/ref/valle.png'); im.resize((im.width*2,im.height*2),0).save('/tmp/ref/z.png'); print(im.size)
    s=llega((43,50),True); print('isla surfeando',(22,35) in s,(30,35) in s)
    F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); big=im.resize((im.width*2,im.height*2),0)
    def scr(x,y): X=min(max(x*16-112,0),im.width-240); Y=min(max(y*16-72,0),im.height-160); return im.crop((X,Y,X+240,Y+160)).resize((720,480),0)
    V_=[('El puente y las cascadas',28,21),('El santuario',12,5),('El árbol de la isla',26,34),('El bosque del este',45,15)]; o=Image.new('RGB',(big.width+24,big.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Mapa nuevo, boceto 1: valle de otoño',font=F(34),fill='#ffd24a'); o.paste(big,(12,64)); cw=big.width//2
    for k,(t,x,y) in enumerate(V_): X=12+k%2*cw+(cw-720)//2; Y=big.height+76+k//2*536; d.text((X,Y+8),t,font=F(24),fill='#7fe3b0'); o.paste(scr(x,y),(X,Y+44))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/valle_otono_boceto.png')
    r=Image.open('/tmp/ref/refmap.png'); o=Image.new('RGB',(2*864+36,900),'#14161c'); d=ImageDraw.Draw(o); d.text((14,8),'La referencia',font=F(28),fill='#ffd24a'); d.text((890,8),'El nuestro',font=F(28),fill='#7fe3b0'); o.paste(r,(12,48)); o.paste(im,(888,48)); o.save('/tmp/out/valle_vs_referencia.png')
