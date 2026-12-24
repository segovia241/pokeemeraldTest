"""Oldale's four rooms into the game, from the drawings of oldale_interiors.py: one tileset pair and one layout each. Run from the root of the repository.
Metatiles 4 to 7 of the Center are its computer, off and lit, as in Littleroot's houses (METATILE_KuroniaHouse_PC_*). `--declara` adds the C and JSON entries (once)."""
import sys,os,json,re,struct; sys.path[:0]=['tools/kuronia/tilesets','/tmp/kt']
sys.modules['boceto7']=__import__('littleroot_interiors_v7')
import oldale_interiors as d, littleroot_interiors_rom as R, numpy as np
J=R.J; v7=R.b
CUARTOS=dict(roja=('KuroniaOldaleRed','kuronia_oldale_red','OldaleTown_House1','LAYOUT_OLDALE_TOWN_HOUSE1'),azul=('KuroniaOldaleBlue','kuronia_oldale_blue','OldaleTown_House2','LAYOUT_OLDALE_TOWN_HOUSE2'),
 centro=('KuroniaPokemonCenter','kuronia_pokemon_center','KuroniaPokemonCenter_1F','LAYOUT_KURONIA_POKEMON_CENTER_1F'),tienda=('KuroniaMart','kuronia_mart','KuroniaMart','LAYOUT_KURONIA_MART'))
fila=lambda y,*xs:[(x,y) for x in xs]
MB=dict(roja={**dict.fromkeys(fila(2,8),'MB_BOOKSHELF'),(5,1):'MB_TRASH_CAN'},
 azul={**dict.fromkeys(fila(2,0,1,2)+[(10,1)],'MB_BOOKSHELF'),(6,8):'MB_TRASH_CAN'},
 centro={**dict.fromkeys(fila(3,*range(4,11)),'MB_COUNTER'),**dict.fromkeys(fila(6,0,1),'MB_POKEMON_CENTER_BOOKSHELF'),**dict.fromkeys(fila(2,1,2),'MB_NON_ANIMATED_DOOR')},
 tienda={**dict.fromkeys(fila(3,*range(5)),'MB_COUNTER'),**dict.fromkeys(fila(1,*range(5,11))+fila(4,*range(6,10))+fila(6,*range(6,10)),'MB_SHOP_SHELF')})
def cocina(k):
    f,_,sal=d.S_[k]; z=f(); c=z.capas(); e=R.Edificio(); fijo={}; B={**MB[k],**dict.fromkeys(sal,'MB_SOUTH_ARROW_WARP')}
    F=[(np.zeros((16,16),int),np.full((16,16),R.T),0)]; e.fijos=1
    if k=='tienda': e.npal=12
    if k=='centro':
        o=d.Y['pc']; d.Y['pc']=v7.encender(o); cn=f().capas(); d.Y['pc']=o; F+=F*3
        for on in (c,cn):
            for y in (0,1): F.append(e.cell(*on,12,y)+('MB_PC' if y else 0,))
        e.fijos=8; fijo={(12,0):4,(12,1):5}
    e.cel=F[:]; ref={}
    for y in range(z.h):
        for x in range(z.w):
            if (x,y) in fijo: ref[x,y]=fijo[x,y]; continue
            ref[x,y]=len(e.cel); e.cel.append(e.cell(*c,x,y)+(B.get((x,y),0),))
    e.cocina(); N,n,lay,_=CUARTOS[k]; e.escribe(n); pasa=set(sal)|{p for p,b in B.items() if b=='MB_NON_ANIMATED_DOOR'}; g=np.zeros((z.h,z.w),'<u2')
    for (x,y),i in ref.items():
        col=(x,y) in z.solid and (x,y) not in pasa; g[y,x]=e.id[i]|col<<10|(0 if col or (x,y) in pasa else 3)<<12
    os.makedirs(J('data/layouts',lay),exist_ok=True); g.tofile(J('data/layouts',lay,'map.bin')); open(J('data/layouts',lay,'border.bin'),'wb').write(struct.pack('<4H',*[1<<10]*4)); print(k,z.w,z.h); return z.w,z.h
def declara(tam):
    p='data/layouts/layouts.json'; j=json.load(open(J(p)))
    for k,(N,n,lay,ID) in CUARTOS.items():
        j['layouts'].append(dict(id=ID,name=lay+'_Layout',width=tam[k][0],height=tam[k][1],primary_tileset='gTileset_'+N,secondary_tileset=f'gTileset_{N}Secondary',border_filepath=f'data/layouts/{lay}/border.bin',blockdata_filepath=f'data/layouts/{lay}/map.bin',layout_version='emerald'))
    open(J(p),'w').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
    for f in ('graphics','metatiles','headers'):                         # the lab's entries are the model
        p=J(f'src/data/tilesets/{f}.h'); s=open(p).read(); i=min(m.start() for m in re.finditer(r'^const [^\n]*_KuroniaLab\b',s,re.M)); q=s.index({'graphics':'};','metatiles':'\n\n','headers':'};'}[f],s.index('_KuroniaLabSecondary',i)); 
        if f=='metatiles': q=s.index('metatile_attributes.bin");',s.index('KuroniaLabSecondary',i))+len('metatile_attributes.bin");')
        else: q+=2
        s=s[:q]+''.join('\n\n'+s[i:q].replace('KuroniaLab',N).replace('kuronia_lab',n) for N,n,*_ in CUARTOS.values())+s[q:]; open(p,'w').write(s)
    p=J('include/tilesets.h'); s=open(p).read(); a='extern const struct Tileset gTileset_KuroniaLabSecondary;\n'; assert a in s
    open(p,'w').write(s.replace(a,a+''.join(f'extern const struct Tileset gTileset_{N};\nextern const struct Tileset gTileset_{N}Secondary;\n' for N,*_ in CUARTOS.values())))
if __name__=='__main__':
    tam={k:cocina(k) for k in CUARTOS}
    if '--declara' in sys.argv: declara(tam)
