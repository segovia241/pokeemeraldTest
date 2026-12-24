# ruta103_write.py : Route 103 into the repository, with Oldale's new north side, joined by a connection. Run once on a clean tree.
import re
fuente=open('/home/claude/pokeemeraldTest/tools/kuronia/tilesets/mundo_write.py').read()
s=fuente[:fuente.index("# --- connections in place of warps")]
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r(re.search(r"^CFG=.*$",s,re.M)[0],"CFG=dict(O=('OldaleTown','KuroniaOldale','kuronia_oldale'),N=('Route103','KuroniaRoute103','kuronia_route103'))")
r("/tmp/kt/t_{k}.pkl","/tmp/kt/t_{dict(O='O2').get(k,k)}.pkl"); r("lake=set(D.get('lake',()))","lake=set(D.get('agua',()))")
r("q=dict(L=((-3,-2),(-6,-5)),R=((21,22),(-6,-5)),O=((23,24),(-6,-5)))[k]","q=dict(N=((-5,-4),(-4,-3)),O=((23,24),(-6,-5)))[k]"); r("ids[y,x]|(3<<12 if p in walk else 1<<12 if p in lake else","ids[y,x]|(1<<12 if p in lake else 3<<12 if p in walk else"); r("    g.tofile(","    os.makedirs(J(f'data/layouts/{mapa}'),exist_ok=True); g.tofile(")
r("l.update(width=bw,height=bh)","l.update(width=bw,height=bh); k=='N' and l.update(primary_tileset='gTileset_KuroniaRoute103',secondary_tileset='gTileset_KuroniaRoute103Secondary')")
s=s.replace('mundo_write.py','ruta103_write.py'); exec(s)
# --- the new tileset, declared like the one of Route 101
for f in ('src/data/tilesets/graphics.h','src/data/tilesets/metatiles.h','src/data/tilesets/headers.h'):
    t=open(J(f)).read(); a=t.index({'graphics.h':'const u32 gTilesetTiles_KuroniaRoute101[]','metatiles.h':'const u16 gMetatiles_KuroniaRoute101[]','headers.h':'const struct Tileset gTileset_KuroniaRoute101 ='}[f.split('/')[-1]])
    m=[x for x in re.finditer(r'.*[Rr]oute101(Secondary|/).*\n(?:\s*\n?)?(?:\};?\n)?',t[a:])]; b=a+m[-1].end()
    if f.endswith('headers.h'): b=t.index('};\n',b)+3
    q=t[a:b].rstrip('\n')+'\n'; t=t.rstrip('\n')+'\n\n'+q.replace('Route101','Route103').replace('route101','route103') if not t.rstrip().endswith('#endif') else None; assert t; open(J(f),'w').write(t)
sub('include/tilesets.h','extern const struct Tileset gTileset_KuroniaRoute101Secondary;\n','extern const struct Tileset gTileset_KuroniaRoute101Secondary;\nextern const struct Tileset gTileset_KuroniaRoute103;\nextern const struct Tileset gTileset_KuroniaRoute103Secondary;\n')
t=open(J('src/tileset_anims.c')).read(); a=t.index('static void TilesetAnim_KuroniaRoute101'); b=t.index('static void TilesetAnim_KuroniaOldale'); t=t[:b]+t[a:b].replace('Route101','Route103')+t[b:]; t=t.replace('#include "data/tilesets/kuronia_route101_anims.h"\n','#include "data/tilesets/kuronia_route101_anims.h"\n#include "data/tilesets/kuronia_route103_anims.h"\n'); open(J('src/tileset_anims.c'),'w').write(t)
import subprocess; f=subprocess.run(['grep','-rl','InitTilesetAnim_KuroniaRoute101','include'],cwd=R_,capture_output=True,text=True).stdout.split(); assert len(f)==1; sub(f[0],'void InitTilesetAnim_KuroniaRoute101(void);\n','void InitTilesetAnim_KuroniaRoute101(void);\nvoid InitTilesetAnim_KuroniaRoute103(void);\n')
sub('src/field_effect_helpers.c','|| gMapHeader.mapLayout->primaryTileset == &gTileset_KuroniaRoute101)','|| gMapHeader.mapLayout->primaryTileset == &gTileset_KuroniaRoute101\n     || gMapHeader.mapLayout->primaryTileset == &gTileset_KuroniaRoute103)')
top,bot=pickle.load(open('/tmp/kt/t_N.pkl','rb'))[3][-2:]
t=open(J('include/constants/metatile_labels.h')).read(); i=t.index('// gTileset_Mauville\n'); t=t[:i]+f'// gTileset_KuroniaRoute103\n#define METATILE_KuroniaRoute103_Cave_Top    0x{top:03X}\n#define METATILE_KuroniaRoute103_Cave_Bottom 0x{bot:03X}\n\n'+t[i:]; open(J('include/constants/metatile_labels.h'),'w').write(t)
# --- maps: Oldale by a seam, Route 110 by a fade
con=lambda m,o,d:dict(map='MAP_'+m,offset=o,direction=d)
def mapa(n): p=f'data/maps/{n}/map.json'; return p,json.load(open(J(p)))
W=lambda x,y,m,i:dict(x=x,y=y,elevation=0,dest_map='MAP_'+m,dest_warp_id=str(i))
p,j=mapa('OldaleTown'); assert [w['dest_map'] for w in j['warp_events'][4:6]]==['MAP_ROUTE103']*2; del j['warp_events'][4:6]; j['connections'].append(con('ROUTE103',6,'up')); dump(p,j)
p,j=mapa('Route102')
for w in j['warp_events']:
    if w['dest_map']=='MAP_OLDALE_TOWN': w['dest_warp_id']=str(int(w['dest_warp_id'])-2)
dump(p,j)
p,j=mapa('Route110'); n=len(j['warp_events']); j['connections']=[c for c in j['connections'] if c['map']!='MAP_ROUTE103']; j['warp_events']+=[W(7,y,'ROUTE103',max(1,y-67)) for y in range(67,72)]; dump(p,j)
G=np.fromfile(J('data/tilesets/primary/general/metatiles.bin'),'<u2').reshape(-1,8); GA=np.fromfile(J('data/tilesets/primary/general/metatile_attributes.bin'),'<u2'); d='data/tilesets/secondary/mauville/'
M=np.fromfile(J(d+'metatiles.bin'),'<u2').reshape(-1,8); MA=np.fromfile(J(d+'metatile_attributes.bin'),'<u2'); M=np.concatenate([M,np.zeros((2,8),'<u2')]); MA=np.concatenate([MA,np.zeros(2,'<u2')])
g=np.fromfile(J('data/layouts/Route110/map.bin'),'<u2').reshape(100,40)
# seven cells in, so that the sea of the border is never on screen; nobody passes to its left
for y,o,i in((67,1,0x395),(68,1,0x395),(69,0x119,0x3FE),(70,0x129,0x3FF),(71,1,0x395)): assert g[y,7]&1023==o; M[i-512]=G[o]; MA[i-512]=GA[o]&0xFF00|0x63; g[y,7]=int(g[y,7])&0xFC00|i; g[y,6]=int(g[y,6])&0x3FF|1<<10      # 0x63: MB_WEST_ARROW_WARP
g[72,6]=g[72,7]=0xE|1<<10; M.tofile(J(d+'metatiles.bin')); MA.tofile(J(d+'metatile_attributes.bin')); g.tofile(J('data/layouts/Route110/map.bin'))
# --- people and things of Route 103, in cells of the sketch
p,j=mapa('Route103'); O=j['object_events']; del O[14]
S=[(44,10),(20,7),(60,11),(57,12),(56,12),(41,10),(49,6),(50,6),(51,6),(15,16),(16,7),(48,13),(29,2),(60,8),(63,6),(58,9),(30,9),(36,14),(62,4)]; assert len(O)==len(S)
for o,(x,y) in zip(O,S): o['x'],o['y']=x+4,y+6
NOM=['hombre del atajo','rival','Daisy','Liv','Amy','Andrew','baya 1','baya 2','baya 3','chico','Abedul','Miguel','Especial X','arbol de corte','Rhett','Marcos','Isabelle','Pete','Mas PP']
for i,m in((2,'FACE_UP'),(3,'FACE_UP'),(4,'FACE_UP'),(11,'FACE_UP'),(14,'FACE_LEFT'),(15,'FACE_DOWN')): O[i]['movement_type']='MOVEMENT_TYPE_'+m
O[9]['movement_range_x']=1; O[9]['movement_range_y']=1; O[11]['trainer_sight_or_berry_tree_id']='3'; O[14]['trainer_sight_or_berry_tree_id']='3'
BI=[('Taillow',13,12),('Zigzagoon',17,13),('Wingull',22,10),('Poochyena',7,12),('Tentacool',34,11)]; molde=[o for o in json.load(open(J('data/maps/Route101/map.json')))['object_events'] if 'SPECIES' in o['graphics_id']][0]
for n_,x,y in BI: o=dict(molde); o.update(graphics_id=f'OBJ_EVENT_GFX_SPECIES({n_.upper()})',x=x+4,y=y+6,script=f'Route103_EventScript_{n_}',elevation=1 if n_=='Tentacool' else 3); O.append(o); NOM.append(n_)
w0=j['warp_events'][0]; w0.update(x=42,y=11); j['warp_events']=[w0]+[W(74,y,'ROUTE110',n+y-13) for y in range(14,18)]
b=j['bg_events'][0]; b.update(x=14,y=22); j['bg_events']=[b,dict(b,x=47,y=16)]
j['connections']=[con('OLDALE_TOWN',-6,'down')]; dump(p,j)
f='data/maps/Route103/scripts.inc'; sub(f,'	setmetatile 45, 5, METATILE_General_CaveEntrance_Top, TRUE\n	setmetatile 45, 6, METATILE_General_CaveEntrance_Bottom, FALSE\n','	setmetatile 42, 10, METATILE_KuroniaRoute103_Cave_Top, TRUE\n	setmetatile 42, 11, METATILE_KuroniaRoute103_Cave_Bottom, FALSE\n')
t=open(J(f)).read(); D3='	walk_down\n'
def mov(et,c):
    global t; m=re.search(rf'^{et}:\n(?:\t.*\n)+',t,re.M); t=t[:m.start()]+f'{et}:\n{c}	step_end\n'+t[m.end():]
mov('Route103_Movement_RivalExitFacingNorth1','	walk_left\n'+D3*3); mov('Route103_Movement_RivalExitFacingNorth2','	jump_2_down\n	delay_16\n'+D3*2); mov('Route103_Movement_RivalExit1',D3*3); mov('Route103_Movement_RivalExit2','	jump_2_down\n	delay_16\n'+D3*2)
i=t.index('Route103_EventScript_Boy::'); t=t[:i]+''.join(f'Route103_EventScript_{n_}::\n	lock\n	faceplayer\n	waitse\n	playmoncry SPECIES_{n_.upper()}, CRY_MODE_NORMAL\n	msgbox Route103_Text_{n_}, MSGBOX_DEFAULT\n	waitmoncry\n	release\n	end\n\n' for n_,_,_ in BI)+t[i:]
i=t.index('Route103_Text_ShouldHaveBroughtPotion:'); t=t[:i]+''.join(f'Route103_Text_{n_}:\n	.string "{n_}: {q}$"\n\n' for (n_,_,_),q in zip(BI,('Taii, taillow!','Zigzaag!','Wiin-gull!','Grrr… Pooch!','Tenta… cool.')))+t[i:]
open(J(f),'w').write(t)
E_='tools/kuronia/eventos/'
def guarda(f,o): s=json.dumps(o,indent=1,ensure_ascii=False); open(f,'w').write(re.sub(r'\[\s+(-?\d+),\s+(-?\d+)\s+\]',r'[\1, \2]',s)+'\n')
guarda(J(E_+'Route103.json'),dict(objetos={k:[o['x'],o['y']] for k,o in zip(NOM,O)},puertas={('cueva' if i==0 else f'ruta 110 {i}'):[w['x'],w['y']] for i,w in enumerate(j['warp_events'])},disparadores={},letreros={'oeste':[14,22],'este':[47,16]},guion=[],repisa=[23,17],**{'union sur':[[x+4,27] for x in(11,12)]}))
o=json.load(open(J(E_+'OldaleTown.json'))); o['puertas']={a:q for a,q in o['puertas'].items() if not a.startswith('ROUTE103')}; o['union norte']=[[x+10,0] for x in(11,12)]; guarda(J(E_+'OldaleTown.json'),o)
print('escrito')
