"""Oldale Town and Routes 102 and 103 painted with the standard, on their own plan: doors, signs, people, ledges and exits stay where they are."""
import sys,json,os
sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/valle','/home/claude/pokeemeraldTest/tools/kuronia/valle/world','/tmp/rz']
from nature_standard import *
from map_plan import planta
from viejos import fresco,MUNDO
EV='/home/claude/pokeemeraldTest/tools/kuronia/eventos/'; NOM=dict(O='OldaleTown',A='Route102',B='Route103')
F_=lambda d,W,H:filas(d,W,H)
def base(k):
    p=planta(k); W,H=p['W'],p['H']; ev=json.load(open(EV+NOM[k]+'.json')); ox,oy=MUNDO[k]
    ande=(p['col']==0)&~((p['b']>=16)&(p['b']<=22)); agua=(p['b']>=16)&(p['b']<=22); G=[(x,y) for n,x,y in p['ARB'] if n=='grande']; I=[(x,y) for n,x,y in p['ARB'] if n=='fino' and 0<=x<W and 0<=y<H]
    dep={(x-a,y-b) for x,y in G for a in(0,1) for b in(0,1)}
    return dict(p=p,W=W,H=H,ev=ev,ande=ande,agua=agua,G=G,I=I,dep=dep,tono=lambda x,y:fresco(x+ox,y+oy),gente={tuple(v) for v in ev['objetos'].values()}|{tuple(v) for v in ev['disparadores'].values()},cart=[tuple(v) for v in ev['letreros'].values()])
def rellena(b,libre,cosas,fuera=set(),sem=3,arbol=True):
    """what was solid and would be open gets a tree of the wood, a thin tree or something of the country"""
    W,H=b['W'],b['H']; G=set(b['G']); I=list(b['I']); dep=set(b['dep']); puesto=set(I)|fuera|{(x+i,y) for n,x,y in cosas for i in range(PIEZAS[n].width//16)}; C=list(cosas); r=np.random.default_rng(sem); roca=set()
    hueco=lambda x,y:0<=x<W and 0<=y<H and not b['ande'][y,x] and libre[y,x] and (x,y) not in dep|puesto
    if arbol:
        for v in(0,1):
         for y in range(0,H+1):
            for x in range(1,W+1):
                cs=[(a,d) for a in(x-1,x) for d in(y-1,y)]; den=[(a,d) for a,d in cs if 0<=a<W and 0<=d<H]
                if (v and len(den)==4 or (y%2==0) and (x%2==1)) and all(hueco(a,d) for a,d in den) and any((a+i,d+j) in dep for a,d in den for i,j in((1,0),(-1,0),(0,1),(0,-1))): G.add((x,y)); dep.update(cs)
    for y in range(H):
        for x in range(W):
            if not hueco(x,y): continue
            cerca=lambda w:any((a,d) in roca for a in range(x-1,x+w+1) for d in(y-2,y-1,y,y+1)); q=int(r.integers(8))
            if hueco(x,y+1):
                puesto|={(x,y),(x,y+1)}
                if (x,y-1) in puesto and (x,y-2) in puesto:                     # a row of thin trees is broken every two
                    if q%2: C.append((('rosa','violeta')[q%4//2],x,y+1))
                    else: I.append((x,y+1))
                else: I+= [(x,y),(x,y+1)]
                continue
            if hueco(x+1,y) and hueco(x+2,y) and not cerca(3): C.append(('tronco',x,y)); w=3
            elif hueco(x+1,y) and not cerca(2): C.append((('tocon','rocon','rocon3')[q%3],x,y)); w=2
            elif q<4 or cerca(1): I.append((x,y)); puesto.add((x,y)); continue
            elif q<6: C.append(('roca' if q==4 else 'aguja2',x,y)); w=1
            else: C.append((('rosa','violeta')[q-6],x,y)); puesto.add((x,y)); continue
            puesto|={(x+i,y) for i in range(w)}; roca|={(x+i,y) for i in range(w)}
    return sorted(G),I,C
def mata_(p,cam):
    """the tall grass of before in patches of two cells or more, over open lawn only"""
    h=p['b']==2; a=(p['col']==0)&~cam; o=h.copy(); H,W=h.shape
    for y in range(H-1):
        for x in range(W-1):
            if h[y:y+2,x:x+2].sum()>=2 and (a|h)[y:y+2,x:x+2].all(): o[y:y+2,x:x+2]=1
    return o
def informe(k,m,b):
    ab=[(x,y) for y in range(m.H) for x in range(m.W) if m.pasa(x,y)]; nuevos=[q for q in ab if not b['ande'][q[1],q[0]]]; cerrados=[(x,y) for y,x in zip(*np.where(b['ande'])) if not m.pasa(x,y) and (int(x),int(y)) not in m.REP]
    print(k,'abiertas de mas',len(nuevos),nuevos[:40]); print('  cerradas de mas',len(cerrados),[(int(a),int(d)) for a,d in cerrados][:60]); print('  mal puesto',m.mal); print('  hierba antes',int((b['p']['b']==2).sum()),'ahora',int(m.HI.sum())); print('  gente tapada',[q for q in b['gente'] if not m.pasa(*q) and not m.WA[q[1],q[0]]])
def ruta102():
    b=base('A'); W,H=b['W'],b['H']; p=b['p']; WA=F_([((13,14),[(32,36)]),((14,15),[(30,38)]),((16,16),[(29,37)]),((17,17),[(31,35)])],W,H); WA=F_([((13,14),[(33,37)]),((15,16),[(29,39)]),((17,17),[(29,35)])],W,H); T_=~WA
    cam=(p['arena']>.2)&(p['col']==0); hi=mata_(p,cam); lib=T_&~nd.binary_dilation(WA,np.ones((3,3))); lib&=~np.roll(WA,-2,0)
    cos=[('cartel',*q) for q in b['cart']]; hu=[(31,7),(32,7)]
    G,I,C=rellena(b,lib,cos,set(hu)|{tuple(q) for q in b['ev'].get('repisa',())}|{(30,12),(28,17)}|{(x,14) for x in range(6)})
    m=Mundo(W,H,tierra=T_,camino=cam,hierba=hi,saltos=[(15,15,18),(16,20,23)],arboles=G,pinos=I,cosas=C,huerto=hu,tono=b['tono'],libre=b['gente'],mar=[('mar1',37,16),('mar_r',36,14),('mar_a',30,16),('nenufar',33,14),('nenufar',33,17),('nenufar',34,17),('nenufar',38,15)]).hazlo(); informe('102',m,b); return m
def ruta103(cueva=True):
    b=base('B'); W,H=b['W'],b['H']; p=b['p']; E=lambda y:23 if y<4 else 25 if y<10 else 28 if y<14 else 26 if y<21 else 28 if y<23 else 30
    R_=lambda y:37 if y<4 else 38 if 8<=y<14 else 39 if y<18 else 45
    T_=np.array([[x<=E(y) or x>=R_(y) or 31<=x<=35 and 5<=y<=10 for x in range(W)] for y in range(H)]); WA=~T_
    M=F_([((0,1),[(39,72)]),((2,3),[(39,66)]),((4,5),[(40,66)]),((6,7),[(40,50),(55,61)]),((8,8),[(40,50)]),((9,11),[(40,47)])],W,H)&T_; M2=F_([((0,4),[(43,51)])],W,H)
    cam=(p['arena']>.2)&(p['col']==0)|F_([((14,15),[(72,81)])],W,H); hi=mata_(p,cam); cara=M&~(np.roll(M,-2,0)); lib=T_&~nd.binary_dilation(WA,np.ones((3,3)))&~np.roll(WA,-2,0)&~M
    cos=[('cartel',*q) for q in b['cart']]; hu=[(53,12),(54,12),(55,12)]
    G=[(x,y) for x,y in b['G'] if all(0>a or a>=W or 0>d or d>=H or T_[d,a] for a in(x-1,x) for d in(y-1,y))]; b['G']=G; b['dep']={(x-a,y-d) for x,y in G for a in(0,1) for d in(0,1)}; b['I']=[(x,y) for x,y in b['I'] if lib[y,x]]
    G,I,C=rellena(b,lib,cos,set(hu)|{(47,9),(48,9),(49,9),(64,14),(39,12),(40,12),(39,13),(40,13),(41,13),(42,13),(40,14),(41,14),(40,15),(41,15),(39,14),(39,15)}|{(x,y) for x in range(75,82) for y in range(14,18)}|{(x,17) for x in range(21,26)})
    arr=[(53,0),(55,0),(57,0),(59,0),(61,0),(63,0),(65,0),(67,0),(69,0),(71,0),(55,2),(57,2),(61,2),(63,2),(65,2),(59,4),(45,0),(47,0),(49,0),(41,0),(45,2)]
    G=sorted(set(G)|{q for q in arr}|{(43,15)})
    C+=[('rocon3',47,2),('roca',49,2),('rocon',42,6),('roca',46,5),('aguja',48,6),('rocon2',57,5),('roca',53,3),('tocon',44,8),('rosa',46,8)]; I+=[(41,4),(49,6),(41,8),(58,3)]
    m=Mundo(W,H,tierra=T_,alturas=[M,M2],camino=cam,hierba=hi,saltos=[(17,21,25)],cuevas=[(42,11)] if cueva else [],arboles=G,pinos=I,cosas=C,huerto=hu,tono=b['tono'],libre=b['gente'],
        mar=[('mar1',26,1),('mar2',32,2),('mar_r',29,4),('mar3',27,7),('mar_r',37,7),('mar1',34,12),('mar_r',30,14),('mar_r',39,14),('mar_a',32,18),('mar_r',37,19),('mar_r2',38,20),('mar1',32,23),('mar3',36,23),('mar_r',35,23),('mar2',38,24),('mar1',42,23),('mar_r',41,23),('mar_r2',34,24),('mar1',40,26),('mar_r',34,26),('mar_a',36,27)]).hazlo(); informe('103',m,b); return m
def escaso():
    b=base('O'); W,H=b['W'],b['H']; p=b['p']; M=F_([((0,24),[(0,37)]),((25,26),[(9,28)]),((27,28),[(12,23)])],W,H)
    cam=((p['arena']>.2)&(p['col']==0)); cam|=F_([((18,19),[(9,11)]),((8,9),[(21,22)]),((22,26),[(18,19)]),((29,30),[(18,19)]),((31,31),[(17,19)]),((32,33),[(17,18)])],W,H); cam[32:,19:]=0; hi=np.zeros((H,W),bool)
    im=lambda n:Image.open(f'/home/claude/pokeemeraldTest/tools/kuronia/valle/houses/escaso_{n}.png').convert('RGBA')
    casas=[(im('tienda'),225,224),(im('rojo'),390,224),(im('centro'),369,369),(im('azul'),182,400),(im('arco'),272,432)]
    cos=[('cartel',*q) for q in b['cart'] if q not in((24,22),(26,22))]
    cu=nd.binary_dilation(np.zeros((H,W),bool)); caras=np.zeros((H,W),bool)
    for y in range(H):
        for x in range(W):
            if M[y,x] and (y+1<H and not M[y+1,x] or y+2<H and not M[y+2,x] or x and not M[y,x-1] or x<W-1 and not M[y,x+1]): caras[y,x]=1
    cs=np.zeros((H,W),bool)
    for i,px,py in casas:
        a=np.array(i)[...,3]>0; z=np.zeros((H*16,W*16),bool); z[py-i.height:py,px:px+i.width]=a; cs|=z.reshape(H,16,W,16).sum((1,3))>90
    b['I']=[(x,y) for x,y in b['I'] if not caras[y,x]]
    G,I,C=rellena(b,~caras&~cs,cos,{(x,y) for x in range(20,30) for y in(26,27,28)}|{(23,22),(17,27),(20,27),(18,18),(17,18),(19,18)})
    import pickle; r1=pickle.load(open('/tmp/rz/ruta2.pk','rb')); sur={(x,y+34) for x,y,_ in r1['ARB'] if y<=2}; ocu=lambda q:{(q[0]-a,q[1]-c) for a in(0,1) for c in(0,1)}
    b['sur']=sur; tn=b['tono']; tonoR=lambda x,y:np.sin((x//2)*1.1+(y//2)*.7+1)+np.sin((y//2)*1.3-(x//2)*.6+2)+np.sin((x//2)*2.3+(y//2)*2.9)>.1
    b['tono']=lambda x,y:tonoR(x,y-34) if (x,y) in sur or y>=32 else tn(x,y)
    tapa=set().union(*map(ocu,sur)); G=[q for q in G if q[1]<33 and not ocu(q)&tapa]; dep=tapa.union(*map(ocu,G)); I=[q for q in I if q not in tapa]+[(x,y+34) for pie,_,z,x,y0 in r1['sp'] for x,y in[(int(x),int(pie)-1)] if z.shape[:2]==(48,16) and y<=2 and (x,y+34) not in dep]
    detras={(x,y-2) for x,y in sur if all(not b['ande'][d,a] for a in(x-1,x) for d in(y-3,y-2) if 0<=a<W and d<H) and (x,y-2) not in G and not ocu((x,y-2))&set(b['I'])}; b['sur']|=detras
    G=sorted(set(G)|{(20,18)}|sur|detras|{(37,33)})
    m=Mundo(W,H,alturas=[M],camino=cam,escaleras=[(17,26,4)],casas=casas,arboles=G,pinos=I,cosas=C,tono=b['tono'],libre=b['gente'],sigue=False).hazlo(); informe('escaso',m,b); return m
if __name__=='__main__':
    for n in sys.argv[1:] or('ruta102','ruta103','escaso'):
        m=globals()[n](); im=m.im.convert('RGB'); medidas(m,**({'pueblo':True} if n=='escaso' else {'ruta':True})); im.save(f'/tmp/m/std_{n}.png')
