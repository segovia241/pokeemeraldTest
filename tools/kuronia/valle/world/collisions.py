"""collisions.py : walks every finished map as the player would (on foot, over ledges, with Surf) and compares each cell with its picture.
Sheets in /tmp/m/col_<map>.png: green reached on foot, blue with Surf, yellow a ledge, magenta free but never reached, red solid."""
import sys,os,json; R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../../..')+'/'
import numpy as np; from PIL import Image,ImageDraw,ImageFont; from collections import deque
sys.path[:0]=[R+'tools/kuronia/valle/world']; import render as r; r.R=R
L={x['id']:x for x in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if x.get('id')}
O='LAYOUT_OLDALE_TOWN'
MAPAS={'LittlerootTown':[('LAYOUT_LITTLEROOT_TOWN','littleroot',0,99)],'Route101':[('LAYOUT_ROUTE101','route101',0,99)],'OldaleTown':[(O+'_NORTH','oldale_north',0,15),(O,'oldale',16,20),(O+'_SOUTH','oldale_south',21,27),(O+'_GATE','oldale_gate',28,99)],
 'Route103':[('LAYOUT_ROUTE103','route103',0,99)],'Route102':[('LAYOUT_ROUTE102','route102',0,99)],'PetalburgCity':[('LAYOUT_PETALBURG_CITY','petalburg',0,99)],'Route104':[('LAYOUT_ROUTE104_NORTH','route104_lake',0,41),('LAYOUT_ROUTE104','route104_beach',42,99)],
 'OldaleTown_PokemonCenter_1F':[('LAYOUT_KURONIA_POKEMON_CENTER_1F','pokemon_center',0,99)]}
AGUA={16,17,18,20,21}; D=((1,0,56),(-1,0,57),(0,-1,58),(0,1,59))
def lee(m):
    g=im=at=None
    for lay,t,a,b in MAPAS[m]:
        l=L[lay]; q=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']); T=r.ts(t); c={}
        if g is None: g=np.zeros_like(q); at=np.zeros_like(q); im=np.zeros((*[k*16 for k in q.shape],3),np.uint8)
        for y in range(a,min(b+1,l['height'])):
            for x in range(l['width']):
                i=int(q[y,x]&1023); c.setdefault(i,None); c[i]=r.meta(T,i) if c[i] is None else c[i]; im[y*16:y*16+16,x*16:x*16+16]=c[i]; g[y,x]=q[y,x]; at[y,x]=T[2][i]
    j=json.load(open(R+f'data/maps/{m}/map.json')); return g>>10&3,g>>12,at&255,im,j
def anda(co,el,be,j,ini,surf):
    H,W=co.shape; fijo={(o['x'],o['y']) for o in j['object_events'] if o['movement_type'].startswith('MOVEMENT_TYPE_FACE') and 0}; vis={}; q=deque()
    for p in ini:
        e=int(el[p[1],p[0]]) or 3; vis[(*p,e)]=1; q.append((*p,e))
    while q:
        x,y,e=q.popleft()
        for dx,dy,salto in D:
            X,Y=x+dx,y+dy
            if not(0<=X<W and 0<=Y<H): continue
            b=int(be[Y,X]); E=int(el[Y,X])
            if b==salto:                                 # a ledge, jumped only its own way
                X+=dx; Y+=dy
                if not(0<=X<W and 0<=Y<H) or co[Y,X]: continue
                E=int(el[Y,X])
            elif co[Y,X]: continue
            elif E not in(0,15) and e not in(0,15) and E!=e:
                if not(surf and {E,e}=={1,3} and (b in AGUA or int(be[y,x]) in AGUA)): continue
            n=(X,Y,e if E in(0,15) else E)
            if n not in vis: vis[n]=1; q.append(n)
    return {k[:2] for k in vis}
def fallos(m):
    """what is wrong, as a list; empty when the map is right"""
    co,el,be,im,j=lee(m); H,W=co.shape; ini=entradas(m,co,j); r=[]; W_={(w['x'],w['y']) for w in j['warp_events']}; dirs={c['direction'] for c in j.get('connections') or []}
    c2=co.copy()
    for x,y in W_:                                       # an exit takes one away: nobody walks past it, unless it is beside the way
        if 98<=be[y,x]<=101: c2[y,x]=1
    ini2=[p for p in ini if not c2[p[1],p[0]] and p not in W_]
    dentro=[]
    for x,y in W_:                                       # and one comes in on the side away from where the arrow points
        d={98:(-1,0),99:(1,0),100:(0,1),101:(0,-1)}.get(int(be[y,x]))
        if d and not c2[y+d[1],x+d[0]]: dentro.append((x+d[0],y+d[1]))
        elif not d and y+1<H and not c2[y+1,x]: dentro.append((x,y+1))
    for c in j.get('connections') or []: dentro+=[p for p in ini2 if (p[1]==0 and c['direction']=='up') or (p[1]==H-1 and c['direction']=='down') or (p[0]==0 and c['direction']=='left') or (p[0]==W-1 and c['direction']=='right')]
    pie=anda(c2,el,be,j,[p for p in dentro if be[p[1],p[0]] not in AGUA],False); sf=anda(c2,el,be,j,dentro,True)
    if 'Center' not in m:
        for d,k in(('left',0),('right',W-1)):
            q=sorted(p for p in pie if p[0]==k)
            if q and d not in dirs: r.append(f'{m}: se llega al borde {d} {q[:4]}')
    for o in j['object_events']:
        x,y=o['x'],o['y']; v=[(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1),(0,2))]+[(x,y)]
        if not any(p in sf for p in v) and 'SPECIES' not in o['graphics_id'] and o.get('flag') in('0',0,None): r.append(f"{m}: nadie llega a {o['graphics_id']} {x,y}")
    for o in j['bg_events']:
        x,y=o['x'],o['y']
        if not any(p in sf for p in((x,y+1),(x,y-1),(x+1,y),(x-1,y),(x,y))): r.append(f'{m}: nadie llega al letrero u objeto {x,y}')
    return r
def entradas(m,co,j):
    H,W=co.shape; s=[]
    for w in j['warp_events']:
        x,y=w['x'],w['y']; s+=[(x,y)] if not co[y,x] else [(x,y+1)] if y+1<H and not co[y+1,x] else []
    for c in j.get('connections') or []:
        d=c['direction']; s+=[(x,0) for x in range(W) if not co[0,x]] if d=='up' else [(x,H-1) for x in range(W) if not co[H-1,x]] if d=='down' else [(0,y) for y in range(H) if not co[y,0]] if d=='left' else [(W-1,y) for y in range(H) if not co[y,W-1]] if d=='right' else []
    return s
if __name__=='__main__':
    for m in sys.argv[1:] or MAPAS:
        co,el,be,im,j=lee(m); H,W=co.shape; ini=entradas(m,co,j); pie=anda(co,el,be,j,[p for p in ini if be[p[1],p[0]] not in AGUA],False); sf=anda(co,el,be,j,ini,True)
        libre={(x,y) for y in range(H) for x in range(W) if not co[y,x]}; nunca=libre-sf
        print('==',m,f'{W}x{H}','a pie',len(pie),'con Surf',len(sf-pie),'libres sin llegar',len(nunca),sorted(nunca)[:40])
        borde={(x,y) for x,y in sf if x in(0,W-1) or y in(0,H-1)}; dirs={c['direction'] for c in j.get('connections') or []}
        print('   borde pisable',{d:[p for p in sorted(borde) if f(p)] for d,f in(('up',lambda p:p[1]==0),('down',lambda p:p[1]==H-1),('left',lambda p:p[0]==0),('right',lambda p:p[0]==W-1)) if any(f(p) for p in borde)},'conexiones',dirs)
        for o in j['object_events']:
            x,y=o['x'],o['y']; c=[(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
            if not any(p in pie for p in c+[(x,y)]): print('   objeto lejos',(x,y),o['graphics_id'],o.get('script'),'surf' if any(p in sf for p in c) else 'INALCANZABLE')
            if 0<=x<W and 0<=y<H and co[y,x]: print('   objeto en casilla sólida',(x,y),o['graphics_id'],o['movement_type'],o.get('flag'))
            if 0<=x<W and 0<=y<H and o['elevation'] not in(0,int(el[y,x])) and not co[y,x]: print('   altura distinta',(x,y),o['graphics_id'],o['elevation'],int(el[y,x]))
        for o in j['bg_events']:
            x,y=o['x'],o['y']; c=[(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
            if o['type']!='hidden_item' and not co[y,x]: print('   letrero pisable',(x,y),o.get('script'))
            if not any(p in sf for p in c+[(x,y)]): print('   letrero INALCANZABLE',(x,y),o.get('script') or o.get('item'))
        for w in j['warp_events']:
            x,y=w['x'],w['y']
            if be[y,x]==0: print('   puerta sin comportamiento',(x,y),w['dest_map'])
        # each cell against its picture: colours that belong to the ground are those seen mostly on cells that are free and reached
        k=im.astype(int)@(65536,256,1); lb=np.kron(np.array([[ (x,y) in pie for x in range(W)] for y in range(H)]),np.ones((16,16),bool)); a,n=np.unique(k[lb],return_counts=True); b,t=np.unique(k,return_counts=True); tot=dict(zip(b,t)); suelo=np.array([c for c,q in zip(a,n) if q/tot[c]>.5 and q>60]); f=np.isin(k,suelo).reshape(H,16,W,16).mean((1,3)); 
        print('   sólidas que parecen suelo',[(x,y,round(f[y,x],2)) for y in range(H) for x in range(W) if co[y,x] and be[y,x] not in(59,) and f[y,x]>.8 and any(p in pie for p in((x+1,y),(x-1,y),(x,y+1),(x,y-1)))])
        print('   pisables que no parecen suelo',[(x,y,round(f[y,x],2)) for x,y in sorted(pie) if f[y,x]<.45])
        z=2; o=Image.fromarray(im).resize((W*16*z,H*16*z),0).convert('RGBA'); v=Image.new('RGBA',o.size); d=ImageDraw.Draw(v); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
        for y in range(H):
            for x in range(W):
                p=(x,y); c=(255,220,0,150) if 56<=be[y,x]<=63 else (230,20,20,95) if co[y,x] else (40,255,60,70) if p in pie else (0,120,255,90) if p in sf else (255,0,255,150); d.rectangle((x*32,y*32,x*32+30,y*32+30),fill=c)
        for x in range(0,W,5): d.text((x*32+3,1),str(x),fill='white',font=ft)
        for y in range(0,H,5): d.text((1,y*32+12),str(y),fill='white',font=ft)
        o.alpha_composite(v); o.convert('RGB').save(f'/tmp/m/col_{m}.png')
