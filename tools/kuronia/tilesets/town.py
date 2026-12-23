import sys,itertools; sys.path.insert(0,'/tmp/kt')
from ik import *
def near(a,b): return sum(abs(x-y) for x,y in zip(a,b))
def auto(B,cand,g,l):
    gc,lc=B[g].getpixel((0,0)),B[l].getpixel((1,1)); ok=set(B[g].getdata())|set(B[l].getdata()); T={}
    for i in cand:
        px=B[i]; 
        m=[]
        for x0,y0 in((0,0),(13,0),(0,13),(13,13)):
            c=[px.getpixel((x0+a,y0+b)) for a in range(3) for b in range(3)]
            m.append(sum(near(q,lc)<near(q,gc) for q in c)>4)
        extra=sum(q not in ok for q in px.getdata()); k=tuple(m)
        if k not in T or extra<T[k][0]: T[k]=(extra,i)
    return {k:v[1] for k,v in T.items()}
def town(B,A,rects,grass,tree,stamps):
    L=set()
    for x0,y0,x1,y1 in rects: L|={(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)}
    M={}
    for y in range(20):
        for x in range(20):
            k=tuple((x+a,y+b) in L for a,b in((0,0),(1,0),(0,1),(1,1)))
            M[x,y]=A.get(k,A[(True,)*4]) if any(k) else grass[(x*7+y*13)%11%len(grass)]
    t=tree
    for x in list(range(2,10))+list(range(12,18)):
        M[x,0]=t[0][x%2]; M[x,1]=t[2][x%2]
    for x in(0,1,18,19):
        for y in range(20): M[x,y]=(t[0] if y%2==0 else t[1])[x%2]
    for x,y,rows in stamps:
        for j,r in enumerate(rows):
            for i,c in enumerate(r):
                if c is not None: M[x+i,y+j]=c
    o=Image.new('RGB',(320,320))
    for (x,y),c in M.items(): o.paste(B[c],(x*16,y*16))
    return o
B=build(1); r=lambda a,n=5:list(range(a,a+n))
A=auto(B,[i for i in range(641,784) if i not in(642,)],0,662); print('ik',A,len(A))
H=[[None,729,730,731,None],r(736),r(744),r(752),r(760),r(768)]
lab=[r(784)+[None]*2,r(792,7),r(800,7),r(808,7),r(816,7)]
rects=[(11,0,11,18),(2,4,18,5),(11,4,12,18),(3,10,17,11),(4,10,10,13),(7,18,12,18)]
ik=town(B,A,rects,[0,0,1,0,10,0,0],((28,29),(20,21),(36,37)),[(2,3,H),(13,3,H),(4,12,lab),(7,7,[[724],[732]]),(12,7,[[856],[864]]),(13,14,[[827,828,828,829]]),(14,15,[[742],[750]])])
G=Image.open('/tmp/dl/pack/GBA-Tileset-Patches/GS Chronicles Tilesets/blocks/General.png').convert('RGB')
g={i:G.crop((i%8*16,i//8*16,i%8*16+16,i//8*16+16)) for i in range(640)}
A=auto(g,[76,77,86,87,92,93,94,95,100,101,102,103,109,110,111,75,130],1,100); print('gs',A,len(A))
h=[r(240,3),r(248,3),r(256,3),[264,265,266]]
mart=[r(139,4),r(147,4),r(155,4)]
rects=[(11,0,11,18),(10,4,12,18),(3,10,16,11),(6,18,12,18)]
gs=town(g,A,rects,[1,1,2,1,1,3,1],((27,28),(52,44),(35,36)),[(3,5,h),(14,5,h),(5,14,mart),(13,14,[[4,4,26,4],[4,46,4,4]]),(8,8,[[15]]),(3,12,[[229,230,231],[237,238,239],[245,246,247]]) if 0 else (12,8,[[15]])])
from PIL import ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
o=Image.new('RGB',(1000,2130),'#15171c'); d=ImageDraw.Draw(o)
for n,(im,s) in enumerate(((ik,'Ikarus V3.2'),(gs,'GS Chronicles'))):
    d.text((20,18+n*1065),s,font=F,fill='#fff'); o.paste(im.resize((960,960),0),(20,70+n*1065))
o.save('/tmp/kt/villa.png')
