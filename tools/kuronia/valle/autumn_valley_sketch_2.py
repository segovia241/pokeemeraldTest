from heights import *; from relief_plan import *; from palette import OT
import re
src=open('autumn_valley_sketch.py').read(); ROCA=[(52,44,42),(88,76,68),(128,112,96),(170,152,128),(212,196,166)]
AR=dict(n=[(96,50,28),(152,82,36),(202,122,48),(228,160,74),(246,202,120)],r=[(98,38,40),(150,54,50),(198,80,66),(226,118,90),(244,166,128)],a=[(104,72,30),(160,116,44),(206,160,64),(232,196,98),(248,222,144)],p=[(50,62,60),(76,98,90),(104,130,116),(138,162,140),(176,194,164)])
filas=lambda d:{(x,y) for (y0,y1),l in d.items() for y in range(y0,y1+1) for a,b in l for x in range(a,b+1)}
m=Alto(W,H,OT); m.campo(*lee(OPS,W,H,3))
TI=filas({(50,53):[(41,44)],(49,49):[(39,44)],(51,51):[(40,45)],(45,46):[(30,34)],(47,47):[(31,35)],(48,48):[(33,36)]})|filas({(40,42):[(31,34)],(38,39):[(32,37)],(37,37):[(35,39)],(35,36):[(37,42)],(34,34):[(40,43)],(32,33):[(41,44)]})|filas({(27,29):[(40,43)],(26,26):[(39,43)],(22,23):[(42,45)],(20,21):[(43,46)],(17,19):[(45,47)],(12,13):[(44,47)],(10,11):[(42,45)]})|filas({(22,23):[(10,14)],(24,24):[(11,14)],(20,21):[(10,12)],(17,19):[(9,12)],(15,16):[(8,11)],(12,13):[(7,11)],(10,11):[(8,12)],(33,34):[(5,8)],(35,36):[(4,7)],(37,38):[(5,6)],(28,29):[(5,8)],(26,27):[(7,10)],(25,25):[(9,13)]})
PAV=filas({(1,2):[(5,13)],(3,6):[(4,14)],(7,7):[(6,12)],(8,8):[(8,10)],(23,23):[(13,15),(38,39)],(24,25):[(12,15),(38,41)],(26,26):[(14,15),(38,40)]})|filas({(47,51):[(45,48)],(48,50):[(44,49)]})
m.pinta(); base=m.im.copy(); L=m.libre; dl=nd.distance_transform_edt(L); H_,W_=L.shape; yy,xx=np.mgrid[0:H_,0:W_]
m.sombras(filas({(17,29):[(4,14)],(18,28):[(40,47)],(33,41):[(33,46)],(44,53):[(28,40)],(9,14):[(0,18)],(32,40):[(3,11)]}),.0)
m.tierra(TI); pm=m.forma(PAV,5); PIED=lambda b:rampa(b,[(64,56,52),(112,100,88),(160,146,126),(200,186,162),(232,222,198)],30,240)
ta=np.array(PIED(pz(880,704,928,752)).convert('RGB')).astype(float); rr=m.rng.random((H,W))[yy//16,xx//16]>.12; q=pm&rr; m.im[q]=ta[yy%32+8,xx%32+8][q]*.9+18
m.im=np.where((L&(dl>4))[...,None],m.im,base)                  # path and paving stop before the rock
LC=np.array([[L[y*16:y*16+16,x*16:x*16+16].mean() for x in range(W)] for y in range(H)]); suelto=lambda x,y,u=.7:0<=x<W and 0<=y<H and LC[y,x]>=u
ESC=rampa(pz(1616,627,1664,670),[(70,60,54),(120,106,92),(168,152,130),(206,192,166),(234,222,196)],30,240); PASO=set()
for x,y in ((8,8),(8,13),(45,14),(5,30),(41,29),(31,42)): m.pega(ESC,x*16,(y+1)*16-12,pie=(y+1)*16-2); PASO|={(x+a,y+b) for a in range(3) for b in (0,1,2)}
b=pz(736,870,848,1000).crop((0,11,112,126)); n=5; w=112+64*(n-1); o=Image.new('RGBA',(w,115)); o.paste(b.crop((0,0,80,115)),(0,0))
for k in range(1,n): o.paste(b.crop((16,0,80,115)),(16+64*k,0))
o.paste(b.crop((80,0,112,115)),(16+64*n,0)); PU=PIED(o); PX,PY=27*16-w//2,24*16-20; m.pega(PU,PX,PY,pie=24*16)
ho=np.array(PU)[...,3]<128
for y in range(66,92):
    for x in range(16,w-16):
        if ho[y,x]: m.im[PY+y,PX+x]*=.74 if y<78 else .88
OCU=set(); COL=[rampa(pz(*c),[(66,56,48),(118,102,84),(166,148,122),(206,190,160),(232,220,192)],30,220) for c in ((860,895,896,960),(860,960,896,1024),(908,960,942,1008))]
def pon(b,x,y,dy=0): m.pega(b,x*16+8-b.width//2,(y+1)*16-b.height+dy,pie=(y+1)*16)
def col(k,x,y): pon(COL[k],x,y); OCU.update({(x,y),(x+1,y),(x-1,y)})
for k,x,y in ((1,4,4),(0,4,6),(1,14,4),(2,14,6),(0,7,3),(1,11,3),(2,33,14),(0,28,33),(2,44,48),(1,49,48),(0,49,51),(2,44,51)): col(k,x,y)
AC=PIED(pz(1138,704,1186,758)); m.pega(AC,9*16+8-24,8)
FU=pz(1009,1005,1026,1058)
for x,y in ((7,7),(12,7),(14,22),(39,22),(30,47),(35,42)): pon(FU,x,y)
# the ancient tree in its paved ring
i=src.index("GR=pz("); j=src.index("OCU|=filas({(34,36)"); t=src[i:j].replace('GR=rampa(GR,','a_=np.array(GR); q_=a_[...,:3].astype(int); a_[(np.mgrid[0:84,0:78][0]>=71)&(q_[...,1]>q_[...,0]+6)]=0; GR=Image.fromarray(a_); GR=rampa(GR,').replace("26*16+8-31,37*16-16,pie=36*16","46*16+16-31,51*16-16,pie=50*16").replace("26*16+8-41,37*16-80","46*16+16-40,51*16-80"); exec(t); OCU|=filas({(48,50):[(45,48)]})
exec(src[src.index("G=rampa(plant()"):src.index("; HI=filas(")])
HI=filas({(9,11):[(13,17)],(12,12):[(12,15)],(18,20):[(13,15)],(24,29):[(1,4)],(25,27):[(2,6)],(19,21):[(39,42)],(17,18):[(39,41)],(23,27):[(44,47)],(28,29):[(45,49)],(36,39):[(40,44)],(37,38):[(39,46)],(39,41):[(35,39)],(41,42):[(37,39)],(33,38):[(8,10)],(39,41):[(3,8)],(47,49):[(29,33)],(50,52):[(30,37)],(12,13):[(48,51)],(8,9):[(38,41)],(14,15):[(4,7)],(21,23):[(15,16)],(34,37):[(43,45)],(44,46):[(28,29)],(45,48):[(40,42)],(16,18):[(11,14)],(30,33):[(45,48)]})
exec(src[src.index("RAW=V.TONE"):src.index("AB=[]\n")])
FO=filas({(-2,2):[(0,3),(15,24),(33,41),(43,53)],(3,8):[(0,3),(16,23),(35,41)],(3,12):[(45,53)],(9,13):[(0,5),(17,21),(35,40)],(13,19):[(0,4),(50,53)],(14,19):[(14,17)],(14,20):[(48,53)],(20,27):[(51,53)],(20,24):[(0,2)],(28,37):[(48,53)],(30,41):[(0,2)],(38,46):[(47,53)],(42,53):[(0,8)],(47,53):[(24,28),(51,53)],(43,46):[(38,43)],(52,53):[(33,38),(50,53)],(33,41):[(21,24)],(37,42):[(24,30)],(27,33):[(11,13)],(27,33):[(37,39)],(19,23):[(15,17)],(12,19):[(38,41)],(24,27):[(48,50)],(30,33):[(44,47)],(4,9):[(23,25),(33,34)]})
ocup=lambda x,y:(x,y) in TI or (x,y) in PAV or (x,y) in PASO or (x,y) in OCU or (x,y-1) in PASO
AB=[]
for y in range(-2,H+1):
    for x in range(-2+(y//2)%2,W+1,2):
        if y%2: continue
        c=[(x+a,y+b_) for a in(0,1) for b_ in(0,1)]
        if any(q_ in FO for q_ in c) and not any(ocup(*q_) for q_ in c) and all(suelto(min(max(a,0),W-1),min(max(b_,0),H-1),.55) for a,b_ in c): AB.append((x,y,tipo(x,y)))
for x,y,t in ((16,8,'n'),(6,18,'Rr'),(12,29,'n'),(13,27,'r'),(41,22,'n'),(36,31,'Rr'),(34,40,'n'),(20,34,'r'),(27,17,'n'),(25,18,'r'),(27,21,'Rr'),(7,21,'p'),(4,22,'n'),(47,20,'p'),(49,22,'r'),(28,47,'a'),(15,45,'r'),(9,37,'n'),(44,34,'p'),(42,41,'r'),(38,46,'n'),(46,26,'n')):
    c=[(x+a,y+b_) for a in(0,1) for b_ in(0,1)]
    if not any(ocup(*q_) for q_ in c): AB.append((x,y,t))
TT={(x+a,y+b_) for x,y,t in AB for a in(0,1) for b_ in(0,1)}
for x,y,t in AB: planta(x,y,t)
CH={k:rampa(RAW.resize((36,36),Image.NEAREST),AR[k],28,170,m=follaje) for k in 'nra'}   # small crowns peep out between the big ones
S_=set((x,y) for x,y,_ in AB)
for x,y in S_:
    if (x+2,y) in S_ and (x+1,y+2) in S_ and m.rng.random()<.8: b=RT['r' if m.rng.random()<.5 else 'n']; m.pega(b,x*16+32-b.width//2,(y+3)*16-b.height-4,pie=(y+2)*16+4)
HI={(x,y) for x,y in HI if suelto(x,y,.93) and not ocup(x,y) and (x,y) not in TT}
HI={(x+a,y+b_) for x,y in HI for a in(0,1) for b_ in(0,1) if all((x+c,y+d) in HI for c in(0,1) for d in(0,1))}
for x,y in HI: q_=m.im[y*16:y*16+16,x*16:x*16+16]; q_[:]=q_*.35+np.array((150,110,54))*.65
for x,y in HI: m.pega(G,x*16,(y+1)*16-G.height+1)
exec(src[src.index("RO=[rampa"):src.index("for k,x,y in ((0,29,19)")])
for k,x,y in ((0,33,21),(2,31,22),(1,22,22),(0,19,31),(2,20,32),(1,34,30),(0,12,40),(2,21,46),(0,19,49),(2,18,50),(1,24,16),(2,22,15),(1,14,34),(2,3,34),(0,43,19),(2,47,16),(1,37,40),(2,38,41),(0,33,51),(2,9,46),(2,26,39),(1,10,29),(2,7,16),(0,50,28)): roca(k,x,y)
exec(src[src.index("SL=rampa"):src.index("for i,(x,y) in enumerate")])
for i,(x,y) in enumerate([(5,11),(15,10),(12,17),(6,26),(3,32),(9,34),(40,16),(44,26),(39,33),(45,37),(36,44),(29,50),(39,51),(34,44),(42,12),(38,20),(14,28),(24,40),(28,15)]):
    if suelto(x,y,.8) and not ocup(x,y) and (x,y) not in HI: pon(SL if i%3 else SR,x,y); OCU.add((x,y))
exec(src[src.index("HE=rampa"):src.index("SEn=set()")]); SEn=set(); rr=np.random.default_rng(12)
for _ in range(2500):
    x,y=int(rr.integers(1,W-1)),int(rr.integers(1,H-1)); c=(x,y)
    if len(SEn)>=60: break
    if not suelto(x,y,.85) or ocup(x,y) or c in HI or c in TT or any((x+a,y+b_) in SEn for a in(-1,0,1) for b_ in(-1,0,1)): continue
    b=SE if rr.random()<.2 else HE; pon(b if rr.random()<.5 else b.transpose(0),x,y); SEn.add(c)
LI=[rampa(V.lily(k),[(60,92,60),(98,128,70),(146,160,88),(196,196,130)],60,200) for k in (39,41,40)]
for k,x,y in ((0,22,16),(1,36,15),(2,34,31),(0,33,32),(1,14,33),(0,18,29),(2,31,35),(0,27,37),(1,12,42),(0,20,44),(2,13,47),(1,20,51)): m.pega(LI[k],x*16+3,y*16,pie=1)
r=np.random.default_rng(6)
for _ in range(1500):
    x,y=int(r.integers(8,W*16-8)),int(r.integers(8,H*16-8)); c=(x//16,y//16)
    if c in HI or c in PAV or not L[y,x]: continue
    if any((c[0]+a,c[1]+b_) in TT for a in(-1,0,1) for b_ in(-1,0,1)): m.im[y,x:x+2]=(AR['r'][3],AR['n'][3],AR['a'][3],AR['n'][2])[r.integers(0,4)]; m.im[y+1,x]=AR['n'][1]
for q_,x,y in (('nate',40,25),('veteran_m',9,5),('lass',6,34),('school_kid_f',44,11),('fisherman',34,38)): pon(who(q_),x,y)
for q_,d,x,y in (('surskit','D',27,30),('lotad','R',26,36),('wingull','R',17,43),('zigzagoon','R',43,21),('taillow','L',11,21),('stantler','L',33,46)):
    try: pon(mon(q_)[d][0],x,y)
    except Exception as e: print(q_,repr(e)[:40])
PU_={(x,y) for x in range(15,39) for y in (24,25)}; hc=m.hc
def llega(a,surf=False):
    malo={(x,y) for x in range(W) for y in range(H) if LC[y,x]<.45 and (x,y) not in PASO and (x,y) not in PU_ and not(surf and m.ac[y,x])}|TT|{o for o in OCU if o not in PASO}; v={a}; q=[a]
    while q:
        x,y=q.pop()
        for n in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if n in v or n in malo or not(0<=n[0]<W and 0<=n[1]<H): continue
            if n not in PASO and (x,y) not in PASO and n not in PU_ and (x,y) not in PU_ and abs(hc[n[1],n[0]]-hc[y,x])>(1 if surf else 0): continue
            v.add(n); q.append(n)
    return v
if __name__=='__main__':
    L_=llega((42,53)); print({k:p in L_ for k,p in dict(arbol=(44,50),centro=(38,38),puente=(39,25),oeste=(11,21),santuario=(9,5),bajo_oeste=(6,34),noreste=(45,12)).items()},len(L_))
    im=m.fin(); im.save('/tmp/ref/valle3.png'); im.resize((im.width*2,im.height*2),0).save('/tmp/ref/z.png'); print(len(AB),'arboles',len(HI),'hierba contraste %.2f'%(np.array(im.convert('L'))/255).std())

    A=np.array(im); print('tiles',len({min(z.tobytes() for z in (q,q[::-1],q[:,::-1],q[::-1,::-1])) for y in range(0,H*16,8) for x in range(0,W*16,8) for q in [A[y:y+8,x:x+8]]}))
    F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); big=im.resize((im.width*2,im.height*2),0)
    def scr(x,y): X=min(max(x*16-112,0),im.width-240); Y=min(max(y*16-72,0),im.height-160); return im.crop((X,Y,X+240,Y+160)).resize((720,480),0)
    V_=[('Las cascadas',24,16),('El santuario',9,6),('Al salir del puente',40,28),('El árbol antiguo',46,48)]; o=Image.new('RGB',(big.width+24,big.height+64+2*536+12),'#14161c'); d=ImageDraw.Draw(o); d.text((14,14),'Valle de otoño, boceto 2: con alturas de roca',font=F(34),fill='#ffd24a'); o.paste(big,(12,64)); cw=big.width//2
    for k,(tt,x,y) in enumerate(V_): X=12+k%2*cw+(cw-720)//2; Y=big.height+76+k//2*536; d.text((X,Y+8),tt,font=F(24),fill='#7fe3b0'); o.paste(scr(x,y),(X,Y+44))
    o.save('/home/claude/pokeemeraldTest/previews/mapa/valle_otono_boceto_2.png')
    r_=Image.open('/tmp/ref/refmap.png'); o=Image.new('RGB',(2*864+36,924),'#14161c'); d=ImageDraw.Draw(o); d.text((14,8),'La referencia',font=F(28),fill='#ffd24a'); d.text((890,8),'El nuestro, boceto 2',font=F(28),fill='#7fe3b0'); o.paste(r_,(12,48)); o.paste(im,(888,48)); o.save('/tmp/out/valle_vs_referencia.png')
