"""The Pokémon Center with the shop inside (center_mart_one_colour_sketch.final): tilesets, layout and the events of Oldale's and Petalburg's. Last step of todo.sh; it can be run alone and again.
No stairs: the second floors stay in the ROM, but nothing leads to them. Run from the root of the repository."""
import sys,json,os; sys.path[:0]=['tools/kuronia/tilesets','/tmp/kt']
import oldale_interiors_rom as Q, center_mart_one_colour_sketch as S
z,g=S.final(); 
def sala():
    z=S.final()[0]; z.solid|={(x,2) for x in range(12,20)}; return z      # nobody walks behind the shop's counter
Q.d.S_['centro']=(sala,g,[(6,8),(7,8)]); f=Q.fila
Q.MB['centro']={**dict.fromkeys(f(3,*range(4,11),*range(12,17)),'MB_COUNTER'),**dict.fromkeys(f(2,0,1),'MB_POKEMON_CENTER_BOOKSHELF'),**dict.fromkeys(f(3,17,18,19)+f(6,14,15,17,18)+f(8,14,15,19),'MB_SHOP_SHELF')}
w,h=Q.cocina('centro')
def cambia(p,fn):
    s=open(p).read(); j=json.loads(s); fn(j); n=json.dumps(j,indent=2,ensure_ascii=False)+'\n'
    if n!=s: open(p,'w').write(n)
def lay(j):
    for l in j['layouts']:
        if l.get('id')=='LAYOUT_KURONIA_POKEMON_CENTER_1F': l.update(width=w,height=h)
cambia('data/layouts/layouts.json',lay)
for m,tienda,yo in(('OldaleTown','OldaleTown_Mart_EventScript_Clerk','OLDALE'),('PetalburgCity','PetalburgCity_Mart_EventScript_Clerk','PETALBURG')):
    def ev(j):
        j['warp_events']=[e for e in j['warp_events'] if not e['dest_map'].endswith('_2F')]; o=[e for e in j['object_events'] if e['script']!=tienda]; n=o[0]; assert 'Nurse' in n['script']
        for x,gfx,k in((13,'OBJ_EVENT_GFX_MART_EMPLOYEE',''),(15,'OBJ_EVENT_GFX_KURONIA_CLERK_F','_2')): o.append(dict(n,local_id=f'LOCALID_{yo}_CENTER_CLERK{k}',graphics_id=gfx,x=x,y=2,script=tienda))
        for e in o:                                          # out from behind the plant beside the sofa
            if (e['x'],e['y'])==(11,7): e.update(x=12,y=6)
        j['object_events']=o
    cambia(f'data/maps/{m}_PokemonCenter_1F/map.json',ev)
    cambia(f'data/maps/{m}_PokemonCenter_2F/map.json',lambda j:[e.update(dest_warp_id='0') for e in j['warp_events'] if e['dest_map'].endswith('CENTER_1F')])
