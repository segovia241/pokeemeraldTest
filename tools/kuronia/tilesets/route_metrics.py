import sys; sys.path.insert(0,'/tmp/kt')
from medir import *
from collections import deque
RP='/home/claude/pokeemeraldTest/'
LED=range(0x38,0x40); GR=(2,3)
def patches(g):
    left={tuple(p) for p in np.argwhere(g)}; o=[]
    while left:
        t=[left.pop()]; n=0; ys=[];xs=[]
        while t:
            y,x=t.pop(); n+=1; ys.append(y);xs.append(x)
            for q in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
                if q in left: left.remove(q); t.append(q)
        o.append((n,n/((max(ys)-min(ys)+1)*(max(xs)-min(xs)+1))))
    return o
def beh_adv(i):
    h=P(P(T)+4*i); l=header(h); a,b=P(l+16),P(l+20); f=lambda m:u16((P(a+16)+2*m) if m<512 else (P(b+16)+2*(m-512)))&255
    ids,col=ha_map(0,i); return ids,col,np.vectorize(f)(ids),(np.array(struct.unpack_from('<%dH'%ids.size,R,P(l+12))).reshape(ids.shape)>>12)
import re
src=open(RP+'src/data/tilesets/metatiles.h').read(); hd=open(RP+'src/data/tilesets/headers.h').read()
def attr(ts):
    m=re.search(ts+r'\b.*?metatileAttributes = (\w+)',hd,re.S).group(1); p=re.search(m+r'\[\] = INC\w*\("([^"]+)"',src).group(1); return np.fromfile(RP+p,'<u2')&255
def beh_em(nm):
    j=json.load(open(RP+f'data/maps/{nm}/map.json')); L=lay[j['layout']]; a=np.fromfile(RP+L['blockdata_filepath'],'<u2').reshape(L['height'],L['width']); A,B=attr(L['primary_tileset']),attr(L['secondary_tileset'])
    return (a&1023).astype(int),(a>>10&3)>0,np.vectorize(lambda m:A[m] if m<512 else (B[m-512] if m-512<len(B) else 0))(a&1023),a>>12
acc={}
for i in range(16,50):
    nm=G[i]; pair=[]
    for s,f in(('Adv',lambda:beh_adv(i)),('Esm',lambda:beh_em(nm))):
        try: ids,col,b,el=f()
        except Exception as e: print(s,nm,repr(e)[:70]); continue
        fr=~col; wat=np.isin(b,range(0x10,0x1b)); land=fr&~wat; g=np.isin(b,GR); L=np.isin(b,LED)
        if land.sum()<80 or g.sum()<10: continue
        pa=[p for p in patches(g) if p[0]>=3]
        v=[100*g.sum()/land.sum(),len(pa),np.median([p[0] for p in pa]),100*np.mean([p[1] for p in pa if p[0]>=6] or [np.nan]),L.sum()]
        acc.setdefault(s,{})[nm]=v
        if i<20 or nm in('Route110','Route111','Route119'): print('%-4s %-9s %s hierba %3.0f%% | manchas %2d mediana %3.0f lleno %3.0f%% | repisas %2d'%(s,nm,ids.shape,*v))
k=[n for n in acc['Adv'] if n in acc['Esm']]
for s in acc: print(s,len(k),'rutas: hierba %.0f%% manchas %.1f mediana %.0f lleno %.0f%% repisas %.1f'%tuple(np.nanmean(np.array([acc[s][n] for n in k]),0)))
