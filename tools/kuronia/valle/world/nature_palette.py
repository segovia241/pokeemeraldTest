"""nature_palette.py : the greens Noom chose (28 Dec 2026: palette 13's, the rest as it was) over the palettes of the remade maps, colour by colour
(nature_palette.json). Only .pal files change, not one tile. todo.sh runs it after the maps are written; a file already done is left alone."""
import json,glob,os,sys; R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../../..')+'/'
D=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/nature_palette.json')); M=['littleroot','route101','route102','route103','route104_lake','route104_beach','petalburg','oldale','oldale_north','oldale_south','oldale_gate']
def junto(c):
    """a green the compiler rounded one step away from a known one goes the way of that one (the compiler's palettes move a little with every change of a map)"""
    if c in D or not c: return D.get(c,c)
    v=lambda q:tuple(map(int,q.split())); a=v(c); k=min(D,key=lambda q:sum(abs(x-y) for x,y in zip(v(q),a)))
    if a[1]<=a[0]+8 or a[1]<=a[2]+8 or c in D.values() or max(abs(x-y) for x,y in zip(v(k),a))>9: return c
    print('  verde vecino',c,'como',k); return ' '.join(str(max(0,min(255,x+z-y))) for x,y,z in zip(a,v(k),v(D[k])))
def pasa(f):
    s=open(f,newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; L=s.split(nl); C=[' '.join(l.split()) for l in L[3:]]
    if L[-1].endswith('# nature') or not any(c in D for c in C) or sum(c in D.values() for c in C)>sum(c in D for c in C): return 0
    n=[junto(c) for c in C]; open(f,'w',newline='').write(nl.join(L[:3]+n)); return sum(a!=b for a,b in zip(C,n))
def hierba(f):
    """the tall grass that moves when stepped on is a sprite, with tones of its own: each goes as the nearest of the map's"""
    s=open(f,newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; L=s.split(nl); v=lambda c:tuple(map(int,c.split())); n=0
    if L[4].strip()!='79 170 136': return 0
    for i in range(4,len(L)):
        if L[i].strip() and v(L[i])!=(0,0,0): k=min(D,key=lambda q:sum((a-b)**2 for a,b in zip(v(q),v(L[i])))); print('  hierba',L[i].strip(),'como',k,'->',D[k]); q=D[k]; q=' '.join(str(min(248,x+9)) for x in v(q)) if any(l==q for l in L[4:i]) else q; L[i]=q; n+=1
    open(f,'w',newline='').write(nl.join(L)); return n
if __name__=='__main__':
    t=0
    for m in M:
        for q in('primary','secondary'): t+=sum(pasa(f) for f in sorted(glob.glob(R+f'data/tilesets/{q}/kuronia_{m}/palettes/*.pal')))
    t+=hierba(R+'graphics/field_effects/palettes/tall_grass_light.pal'); print('verdes cambiados',t)
