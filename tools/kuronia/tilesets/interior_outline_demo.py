import sys; sys.path.insert(0,'tools/kuronia/tilesets'); from interior_outline import *
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
def shapes(a,rects):
    h,w=a.shape[:2]; lab=np.zeros((h,w),int)
    for k,q in enumerate(rects):
        x0,y0,x1,y1=q[:4]; cut_=q[4] if len(q)>4 else 0; top=len(q)>5; m=np.ones((y1-y0+1,x1-x0+1),bool)
        ring={tuple(a[y,x]) for x in range(max(0,x0-1),min(w,x1+2)) for y in(y0-1,y1+1) if 0<=y<h}|{tuple(a[y,x]) for y in range(max(0,y0-1),min(h,y1+2)) for x in(x0-1,x1+1) if 0<=x<w}
        for cx,cy in((x0,y0),(x1,y0),(x0,y1),(x1,y1)):
            if top and cy==y1: continue
            todo=[(cx,cy)]; seen=set()
            while todo:
                x,y=todo.pop()
                if (x,y) in seen or not(x0<=x<=x1 and y0<=y<=y1) or abs(x-cx)+abs(y-cy)>cut_ or tuple(a[y,x]) not in ring: continue
                seen.add((x,y)); m[y-y0,x-x0]=0; todo+=[(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
        s=lab[y0:y1+1,x0:x1+1]; s[m]=k+1
    return lab
def poly(lab,pts,k):
    im=Image.new('L',(lab.shape[1],lab.shape[0])); ImageDraw.Draw(im).polygon(pts,fill=1); lab[np.array(im)>0]=k
ch=lambda x,y:(x,y,x+13,y+13,2)
a=load('PalletTown_PlayersHouse_1F'); la=shapes(a,[(1,17,14,47),(17,25,46,47),(49,17,62,47),(65,16,94,47,4,1),(49,76,78,110,2),ch(33,81),ch(33,97),ch(81,81),ch(81,97),(58,152,85,163)]); poly(la,[(144,30),(175,16),(175,62),(146,62),(144,58)],50)
b=load('PalletTown_PlayersHouse_2F'); lb=shapes(b,[(17,5,46,20,0),(113,5,142,20,0),(2,17,30,47),(33,17,46,47),(49,17,62,47),(65,36,78,47),(81,27,110,47),(84,19,96,34),(81,49,94,62,3),(144,25,175,62,0),(8,115,39,min(b.shape[0]-1,161),9)])
c=load('House1'); lc=shapes(c,[(16,5,31,18,0),(58,5,93,18,0),(1,17,14,47),(17,25,46,47),(97,16,126,47,4,1),(81,60,110,94,3),ch(65,65),ch(65,81),(113,64,126,78,3),(113,80,126,94,3),(42,120,69,131,0)])
_,p=furniture(c,[(128,12,144,48)],pal(c,[(3,0),(7,0),(2,1),(5,2),(4,2)])); lc[p>0]=60
if __name__=='__main__':
    W=1092; o=Image.new('RGB',(W,1700),'#15171c'); d=ImageDraw.Draw(o); y=10
    for j,t in enumerate(('Como viene','Con contorno')): d.text((12+j*540,y),t,font=F,fill=('#ff9c8a','#7fe3b0')[j])
    y+=36
    for a_,l in((a,la),(b,lb),(c,lc)):
        r=outline(a_,l,'dentro'); n=a_.shape[0]-(12 if a_.shape[0]>144 else 10)
        for j,q in enumerate((a_,r)): i=Image.fromarray(q[:n].astype('uint8')).resize((a_.shape[1]*3,n*3),0); o.paste(i,(12+j*540,y))
        y+=n*3+14
    o.crop((0,0,W,y)).save('/tmp/out/interiores_3_contorno.png'); print(y)
