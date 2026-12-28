"""all_maps.py [map ...] : visits every map of Hoenn in the ROM and checks that each person on screen has the picture and the palette of his graphics id.
A palette that did not fit (the hardware has 16) shows up here."""
import sys,os,json,glob,re,subprocess; from multiprocessing import Pool
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..'); sys.path[:0]=[R+'/tools/kuronia/eventos']; A=[a for a in sys.argv[1:]]; sys.argv=sys.argv[:1]; os.chdir(R)
import probar as P; from juego import *
S={p[2]:int(p[0],16) for p in (l.split() for l in subprocess.check_output(['arm-none-eabi-nm','pokeemerald.elf'],text=True).splitlines()) if len(p)==3 and p[2] in('gSprites','sSpritePaletteTags','gObjectEvents','gObjectEventGraphicsInfoPointers')}
G=None
def sitios(m):
    O=[(o['x'],o['y']) for o in json.load(open(f'data/maps/{m}/map.json')).get('object_events') or [] if o.get('type')!='clone' and not any(k in o['graphics_id'] for k in('BERRY','ITEM_BALL','BOULDER','ROCK','TREE'))]; r=[]
    while O:                                              # the cell that has most of those still to be seen
        p=max(O,key=lambda q:sum(abs(q[0]-a)<=7 and abs(q[1]-b)<=5 for a,b in O)); r.append(p); O=[(a,b) for a,b in O if not(abs(p[0]-a)<=7 and abs(p[1]-b)<=5)]
    return r
def ve(m):
    global G
    r=[]; vistos=set(); pal=0; n=0
    try: G=P.G=P.G or Juego()
    except Exception as e: return m,[str(e)],0,0,set()
    for x,y in sitios(m):
        try: P.pon(m,x,y+1,vs=P.V4,fs={0x4000:0})
        except Exception as e:
            if not G.en_mapa(): r.append(f'? {x,y} {e}'); G=P.G=Juego(); continue
        G.run(20); e=G.e; T=[e.emu_r16(S['sSpritePaletteTags']+2*i) for i in range(16)]; pal=max(pal,sum(t!=0xffff for t in T))
        for k in range(16):
            a=S['gObjectEvents']+0x24*k
            if not e.emu_r8(a)&1 or e.emu_r8(a+2)&1: continue
            g=e.emu_r16(a+4); s=S['gSprites']+0x48*e.emu_r8(a+0x23)
            if g>=330 or g==62 or e.emu_r8(a+1)&0x20: continue            # 62: berry plants change theirs as they grow
            i=e.emu_r32(S['gObjectEventGraphicsInfoPointers']+4*g); q=e.emu_r8(s+5)>>4; n+=1; vistos.add(g)
            if T[q]!=e.emu_r16(i+2): r.append(f'{x,y} persona {e.emu_r8(a+8)} grafico {g}: paleta {T[q]:#x}, la suya {e.emu_r16(i+2):#x}')
    return m,r,pal,n,vistos
if __name__=='__main__':
    M=A or sorted(m for m in (f.split('/')[2] for f in glob.glob('data/maps/*/map.json')) if not m.endswith('_Frlg') and sitios(m)); print(len(M),'mapas'); V=set(); N=0; mal=0; L=[]
    with Pool(2) as p:
        for m,r,pal,n,v in p.imap_unordered(ve,M,chunksize=4):
            V|=v; N+=n; L.append((pal,m))
            for q in r: print('MAL' if q[0]!='?' else '  ?',m,q,flush=True); mal+=q[0]!='?'
    print(N,'personas vistas;',mal,'con paleta ajena;',len(V),'dibujos distintos; mas paletas a la vez:',sorted(L)[-8:])
