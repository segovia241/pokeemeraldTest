"""Route 102 with heights: three plans over the same route. 1 the western slope; 2 the slope and a lookout on it; 3 the slope and the eastern bluff: a valley with the pond."""
from nature_three_maps import *
def ruta102h(v):
    b=base('A'); W,H=b['W'],b['H']; p=b['p']; F=lambda d:F_(d,W,H)
    WA=F([((13,14),[(33,37)]),((15,16),[(29,39)]),((17,17),[(29,35)])]); T_=~WA
    # last row of the high ground, column by column; its two last rows are the face of the rock
    L=lambda x:16 if x<=18 else 14 if x<=23 else 10 if x<=30 else 4 if x<=42 or v not in(3,4) else 12 if x<=49 else 10
    M=np.array([[y<=L(x) for x in range(W)] for y in range(H)]); alt=[M]; esc=[(20,12,3),(27,8,3)]
    if v in(2,4): M2=F([((0,4),[(10,27)]),((0,8),[(10,22)])]); alt.append(M2); esc.append((17,6,3))
    if v in(3,4): M2=None
    cara=np.zeros((H,W),bool)
    for A in alt: cara|=A&~np.roll(np.pad(A,((0,2),(0,0)),mode='edge'),-2,0)[:H]; cara|=A&~np.pad(A,((0,0),(0,1)),mode='edge')[:,1:]
    for x,y,w in esc: cara[y:y+3,x:x+w]=1
    cam=((p['arena']>.2)&(p['col']==0)); cam[7:12,24:36]=0; cam|=F([((12,13),[(0,15)]),((11,12),[(14,22)]),((15,16),[(20,22)]),((16,18),[(21,24)]),((17,18),[(23,27)]),((11,12),[(27,31)]),((9,10),[(31,34)]),((10,11),[(30,32)])])
    cam=dos(cam); hi=mata_(p,cam); hi[:,14:28]=0; hi|=F([((8,10),[(23,26)]),((6,9),[(14,16)]) if v not in(2,4) else ((9,10),[(23,26)]),((15,16),[(24,27)]),((16,17),[(15,20)]),((17,19),[(19,20)]),((13,15),[(25,27)])])|F([((17,19),[(36,40)]),((19,20),[(34,37)]),((9,10),[(36,39)])]); hi&=~cam
    if v in(3,4): hi[9:14,42:50]=0; hi|=F([((13,14),[(49,53)]),((9,10),[(36,40)])])
    lib=T_&~nd.binary_dilation(WA,np.ones((3,3)))&~np.roll(WA,-2,0)&~cara
    cos=[('cartel',*q) for q in b['cart']]; hu=[(31,7),(32,7)]; b['I']=[q for q in b['I'] if lib[q[1],q[0]] and not hi[q[1],q[0]] and not cam[q[1],q[0]] and q!=(28,7)]
    fuera=set(hu)|{(28,7)}|{(x,14) for x in range(6)}|{(x,y) for y in range(H) for x in range(W) if cara[y,x] or cam[y,x] or hi[y,x]}
    G=[(x,y) for x,y in b['G'] if not any((cara|cam)[d,a] and b['ande'][d,a] for a in(x-1,x) for d in(y-1,y) if 0<=a<W and 0<=d<H)]; b['G']=G
    G,I,C=rellena(b,lib,cos,fuera)
    m=Mundo(W,H,tierra=T_,alturas=alt,camino=cam,hierba=hi,escaleras=esc,arboles=G,pinos=I,cosas=C,huerto=hu,tono=b['tono'],libre=b['gente'],firme={(x,17) for x in range(36,41)},mar=[('mar1',37,16),('mar_r',36,14),('mar_a',30,16),('nenufar',33,14),('nenufar',33,17),('nenufar',34,17),('nenufar',38,15)]).hazlo(); informe('102 '+str(v),m,b); return m,b
if __name__=='__main__':
    from PIL import ImageDraw,ImageFont
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30); T={1:'1  Ladera al oeste: dos alturas, dos escaleras',2:'2  Ladera con mirador: tres alturas',3:'3  Valle: ladera al oeste y barranco al este',4:'4  Valle con mirador: la 2 y la 3 juntas'}
    S=Image.new('RGB',(61*32+16,4*(20*32+52)+8),'#14161c'); d=ImageDraw.Draw(S)
    for i,v in enumerate((1,2,3,4)):
        m,b=ruta102h(v); Y=8+i*(20*32+52); d.text((8,Y),T[v],font=f,fill='#ffd24a'); S.paste(m.im.convert('RGB').crop((0,48,976,368)).resize((61*32,20*32),0),(8,Y+44))
        def al(h):
            w={(60,16)}; pl=[(60,16)]
            while pl:
                x,y=pl.pop()
                for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if q not in w and m.pasa(*q) and (h or not m.HI[q[1],q[0]]): w.add(q); pl.append(q)
            return w
        a=al(1); print(v,'cruza con hierba',(8,12) in a,'sin',(8,12) in al(0),'hierba',int(m.HI.sum()),'gente sola',[q for q in b['gente'] if not any((q[0]+i_,q[1]+j) in a for i_,j in((0,1),(0,-1),(1,0),(-1,0))) and not m.WA[q[1],q[0]]])
    S.save('/home/claude/pokeemeraldTest/previews/mapa/ruta102_alturas.png')
