# ruta102_write.py : Route 102 into the repository, with Oldale open at its left, joined by a connection; Petalburg by a fade. Run once on a clean tree.
import re
fuente=open('/home/claude/pokeemeraldTest/tools/kuronia/tilesets/mundo_write.py').read()
s=fuente[:fuente.index("# --- connections in place of warps")]
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r(re.search(r"^CFG=.*$",s,re.M)[0],"CFG=dict(O=('OldaleTown','KuroniaOldale','kuronia_oldale'),P=('Route102','KuroniaRoute102','kuronia_route102'))")
r("/tmp/kt/t_{k}.pkl","/tmp/kt/t_{dict(O='O3').get(k,k)}.pkl"); r("lake=set(D.get('lake',()))","lake=set(D.get('agua',()))")
r("q=dict(L=((-3,-2),(-6,-5)),R=((21,22),(-6,-5)),O=((23,24),(-6,-5)))[k]","q=dict(P=((-4,-3),(47,48)),O=((23,24),(-6,-5)))[k]"); r("ids[y,x]|(3<<12 if p in walk else 1<<12 if p in lake else","ids[y,x]|(1<<12 if p in lake else 3<<12 if p in walk else")
r("max(B)<75","max(B)<140"); r("l.update(width=bw,height=bh)","l.update(width=bw,height=bh); k=='P' and l.update(primary_tileset='gTileset_KuroniaRoute102',secondary_tileset='gTileset_KuroniaRoute102Secondary')")
s=s.replace('mundo_write.py','ruta102_write.py'); exec(s)
# --- the new tileset, declared like the one of Route 101
for f in ('src/data/tilesets/graphics.h','src/data/tilesets/metatiles.h','src/data/tilesets/headers.h'):
    t=open(J(f)).read(); a=t.index({'graphics.h':'const u32 gTilesetTiles_KuroniaRoute101[]','metatiles.h':'const u16 gMetatiles_KuroniaRoute101[]','headers.h':'const struct Tileset gTileset_KuroniaRoute101 ='}[f.split('/')[-1]])
    m=[x for x in re.finditer(r'.*[Rr]oute101(Secondary|/).*\n(?:\s*\n?)?(?:\};?\n)?',t[a:])]; b=a+m[-1].end()
    if f.endswith('headers.h'): b=t.index('};\n',b)+3
    q=t[a:b].rstrip('\n')+'\n'; assert not t.rstrip().endswith('#endif'); open(J(f),'w').write(t.rstrip('\n')+'\n\n'+q.replace('Route101','Route102').replace('route101','route102'))
sub('include/tilesets.h','extern const struct Tileset gTileset_KuroniaRoute101Secondary;\n','extern const struct Tileset gTileset_KuroniaRoute101Secondary;\nextern const struct Tileset gTileset_KuroniaRoute102;\nextern const struct Tileset gTileset_KuroniaRoute102Secondary;\n')
t=open(J('src/tileset_anims.c')).read(); a=t.index('static void TilesetAnim_KuroniaRoute101'); b=t.index('static void TilesetAnim_KuroniaRoute103'); t=t[:b]+t[a:b].replace('Route101','Route102')+t[b:]; t=t.replace('#include "data/tilesets/kuronia_route101_anims.h"\n','#include "data/tilesets/kuronia_route101_anims.h"\n#include "data/tilesets/kuronia_route102_anims.h"\n'); open(J('src/tileset_anims.c'),'w').write(t)
import subprocess; f=subprocess.run(['grep','-rl','InitTilesetAnim_KuroniaRoute101','include'],cwd=R_,capture_output=True,text=True).stdout.split(); assert len(f)==1; sub(f[0],'void InitTilesetAnim_KuroniaRoute101(void);\n','void InitTilesetAnim_KuroniaRoute101(void);\nvoid InitTilesetAnim_KuroniaRoute102(void);\n')
sub('src/field_effect_helpers.c','|| gMapHeader.mapLayout->primaryTileset == &gTileset_KuroniaRoute103)','|| gMapHeader.mapLayout->primaryTileset == &gTileset_KuroniaRoute102\n     || gMapHeader.mapLayout->primaryTileset == &gTileset_KuroniaRoute103)')
# --- maps: Oldale by a seam, Petalburg by a fade
con=lambda m,o,d:dict(map='MAP_'+m,offset=o,direction=d)
def mapa(n): p=f'data/maps/{n}/map.json'; return p,json.load(open(J(p)))
W=lambda x,y,m,i:dict(x=x,y=y,elevation=0,dest_map='MAP_'+m,dest_warp_id=str(i))
p,j=mapa('OldaleTown'); assert [w['dest_map'] for w in j['warp_events'][4:]]==['MAP_ROUTE102']*2; del j['warp_events'][4:]; j['connections'].append(con('ROUTE102',3,'left')); dump(p,j)
# Petalburg, still Emerald's: eight columns more of wood and path at its right, so that its border never cuts the way out
p,j=mapa('PetalburgCity'); j['connections']=[c for c in j['connections'] if c['map']!='MAP_ROUTE102']; n=len(j['warp_events']); j['warp_events']+=[W(30,y,'ROUTE102',y-16) for y in range(16,19)]; dump(p,j)
lay=json.load(open(J('data/layouts/layouts.json'))); l=next(l for l in lay['layouts'] if l.get('id')=='LAYOUT_PETALBURG_CITY'); assert l['width']==30; g=np.fromfile(J(l['blockdata_filepath']),'<u2').reshape(30,30); g=np.concatenate([g]+[g[:,28:30]]*4,1); l['width']=38; dump('data/layouts/layouts.json',lay)
G=np.fromfile(J('data/tilesets/primary/general/metatiles.bin'),'<u2').reshape(-1,8); GA=np.fromfile(J('data/tilesets/primary/general/metatile_attributes.bin'),'<u2'); d='data/tilesets/secondary/petalburg/'
Mm=np.fromfile(J(d+'metatiles.bin'),'<u2').reshape(-1,8); MA=np.fromfile(J(d+'metatile_attributes.bin'),'<u2')
for y in range(16,19):
    o=int(g[y,30])&1023; src=(G[o],GA[o]) if o<512 else (Mm[o-512],MA[o-512]); i=512+len(Mm); Mm=np.concatenate([Mm,src[0][None]]); MA=np.append(MA,np.uint16(int(src[1])&0xFF00|0x62)).astype('<u2'); g[y,30]=int(g[y,30])&0xFC00|i       # MB_EAST_ARROW_WARP
assert len(Mm)<=512; Mm.astype('<u2').tofile(J(d+'metatiles.bin')); MA.tofile(J(d+'metatile_attributes.bin')); g.astype('<u2').tofile(J(l['blockdata_filepath'])); print('metatiles de Petalia',len(Mm),[hex(int(v)) for v in g[15:19,30]])
# Wally's lesson was given across the join, on the grass of the route: it is given inside the city now, nine steps earlier
f='data/maps/PetalburgCity/scripts.inc'; t=open(J(f)).read()
for q in ('Player','Wally'):
    m=re.search(rf'^PetalburgCity_Movement_WallyTutorial{q}:\n(?:\t.*\n)+',t,re.M); b=m[0]; assert b.count('\twalk_right\n')>=20; b=b.replace('\twalk_right\n'*9,'',1); t=t[:m.start()]+b+t[m.end():]
open(J(f),'w').write(t)
# --- people and things of Route 102, in cells of the sketch
sys.path[:0]=['/tmp/kt']; import ruta102 as B
p,j=mapa('Route102'); O=j['object_events']; assert len(O)==9; P=B.PUESTOS; S=[P['nino'],P['calvin'],P['rick'],P['tiana'],P['chico'],B.OBJ[0],B.BAYAS[0],B.BAYAS[1],P['allen']]
for o,(x,y) in zip(O,S): o['x'],o['y']=x+7,y+5
NOM=['nino','Calvin','Rick','Tiana','chico','Pocion','baya 1','baya 2','Allen']
for i,m in((1,'FACE_RIGHT'),(2,'FACE_RIGHT'),(8,'FACE_LEFT')): O[i]['movement_type']='MOVEMENT_TYPE_'+m
O[2]['trainer_sight_or_berry_tree_id']='3'; O[4]['movement_range_x']=O[4]['movement_range_y']=1
AGUA=('Surskit','Lotad'); molde=[o for o in json.load(open(J('data/maps/Route101/map.json')))['object_events'] if 'SPECIES' in o['graphics_id']][0]; BI=[(n_.capitalize(),x,y) for n_,_,x,y in B.MONS if n_!='taillow' or x>40]
for n_,x,y in BI: o=dict(molde); o.update(graphics_id=f'OBJ_EVENT_GFX_SPECIES({n_.upper()})',x=x+7,y=y+5,script=f'Route102_EventScript_{n_}',elevation=1 if n_ in AGUA else 3); O.append(o); NOM.append(n_)
j['warp_events']=[W(7,y+5,'PETALBURG_CITY',n+y-6) for y in (6,7,8)]
s0,s1=j['bg_events']; (ex,ey),(wx,wy)=B.Q.SIGNS; s0.update(x=wx+7,y=wy+5); s1.update(x=ex+7,y=ey+5); j['connections']=[con('OLDALE_TOWN',-3,'right')]; dump(p,j)
f='data/maps/Route102/scripts.inc'; t=open(J(f)).read(); i=t.index('Route102_EventScript_Boy::'); t=t[:i]+''.join(f'Route102_EventScript_{n_}::\n	lock\n	faceplayer\n	waitse\n	playmoncry SPECIES_{n_.upper()}, CRY_MODE_NORMAL\n	msgbox Route102_Text_{n_}, MSGBOX_DEFAULT\n	waitmoncry\n	release\n	end\n\n' for n_,_,_ in BI)+t[i:]
q=dict(Surskit='Surr… skit!',Lotad='Lo-lo-lotad.',Zigzagoon='Zigzaag!',Taillow='Taii, taillow!',Wurmple='Wuur… wurmple.',Poochyena='Grrr… Pooch!'); t=t.rstrip('\n')+'\n\n'+'\n'.join(f'Route102_Text_{n_}:\n	.string "{n_}: {q[n_]}$"\n' for n_,_,_ in BI); open(J(f),'w').write(t)
E_='tools/kuronia/eventos/'
def guarda(f,o): s=json.dumps(o,indent=1,ensure_ascii=False); open(f,'w').write(re.sub(r'\[\s+(-?\d+),\s+(-?\d+)\s+\]',r'[\1, \2]',s)+'\n')
guarda(J(E_+'Route102.json'),dict(objetos={k:[o['x'],o['y']] for k,o in zip(NOM,O)},puertas={f'petalia {i+1}':[w['x'],w['y']] for i,w in enumerate(j['warp_events'])},disparadores={},letreros={'petalia':[wx+7,wy+5],'escaso':[ex+7,ey+5]},guion=[],repisa=[[x+7,y+5] for x,y in B.LEDGE],**{'union este':[[60,15],[60,16]]}))
o=json.load(open(J(E_+'OldaleTown.json'))); o['puertas']={a:q for a,q in o['puertas'].items() if 'ROUTE102' not in a}; o['union oeste']=[[0,18],[0,19]]; guarda(J(E_+'OldaleTown.json'),o); print(list(o['puertas']))
print('escrito')
