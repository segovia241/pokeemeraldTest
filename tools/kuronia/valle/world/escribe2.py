# escribe.py : the six tilesets and five maps of compila.py into the repository, with their events. Starts from the committed files every time.
import numpy as np,pickle,json,os,re,struct,subprocess,sys
sys.path[:0]=['/tmp/rz']
from pals import *; from PIL import Image
R='/home/claude/pokeemeraldTest/'; J=lambda *p:os.path.join(R,*p); BASE=sys.argv[1] if len(sys.argv)>1 else 'HEAD'
# only the files the maps write go back to BASE (map_files.txt): restoring whole folders erased the other agent's work
_g=lambda *c: subprocess.run(['git',*c],cwd=R,capture_output=True,text=True,check=True).stdout.split('\n')
_l=[l for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'map_files.txt')).read().split('\n') if l]; _b=set(_g('ls-tree','-r','--name-only',BASE))
subprocess.run(['git','restore','-q','--worktree','--source='+BASE,'--',*[l for l in _l if l in _b]],cwd=R,check=True)
for l in _l:
    if l not in _b and os.path.exists(os.path.join(R,l)): os.remove(os.path.join(R,l))
def sub(p,a,b,n=1):
    s=open(J(p)).read(); assert s.count(a)==n,(p,s.count(a),a[:90]); open(J(p),'w').write(s.replace(a,b))
dump=lambda p,j:open(J(p),'w').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
D=pickle.load(open('/tmp/rz/compilado.pk','rb')); ID,COL,dim=D['ID'],D['COL'],D['dim']
NOM=dict(P=('KuroniaPetalburg','kuronia_petalburg'),M=('KuroniaOldaleNorth','kuronia_oldale_north'),N=('KuroniaOldale','kuronia_oldale'),S=('KuroniaOldaleSouth','kuronia_oldale_south'),Z=('KuroniaOldaleGate','kuronia_oldale_gate'),R=('KuroniaRoute101','kuronia_route101'),L=('KuroniaLittleroot','kuronia_littleroot'),A=('KuroniaRoute102','kuronia_route102'),B=('KuroniaRoute103','kuronia_route103'))
rgb=lambda c:tuple(int(v) for v in v8(np.array(c)))
for k,(N,d) in NOM.items():
    T,M=D['J'][k]; P=D['PAL'][k]
    for q,(part,ps) in enumerate((('primary',range(6)),('secondary',range(6,13)))):
        g=J('data/tilesets',part,d); os.makedirs(g+'/palettes',exist_ok=True); a=np.zeros((256,128),np.uint8)
        for i in range(512):
            t=T.get(q*512+i)
            if t is not None: a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
        im=Image.fromarray(a,'P'); im.putpalette(sum(([i*17]*3 for i in range(16)),[])); im.save(g+'/tiles.png',bits=4)
        for i in range(16):
            c=[(0,0,0)]+([rgb(v) for v in P[i]] if i in ps else []); c+=[(0,0,0)]*(16-len(c)); open(f'{g}/palettes/{i:02d}.pal','w',newline='').write('\r\n'.join(['JASC-PAL','0100','16']+[' '.join(map(str,v)) for v in c])+'\r\n')
        me=[M.get(q*512+i,((0,)*8,0)) for i in range(512)]
        open(g+'/metatiles.bin','wb').write(b''.join(struct.pack('<8H',*m) for m,_ in me)); open(g+'/metatile_attributes.bin','wb').write(b''.join(struct.pack('<H',a) for _,a in me))
# --- maps
MAPA=dict(P='PetalburgCity',L='LittlerootTown',R='Route101',O='OldaleTown',A='Route102',B='Route103'); lay=json.load(open(J('data/layouts/layouts.json')))
for k,n in MAPA.items():
    W,H=dim[k]; g=np.array([[ID[k,x,y]|COL[k,x,y] for x in range(W)] for y in range(H)],'<u2'); g.tofile(J(f'data/layouts/{n}/map.bin'))
    if k in 'LR' or True:                                 # beyond the map: the wood goes on, on the same grid
        z=None; mejor=0
        for y0 in range(2,H-4,2):
            for x0 in range(2,W-3,2):
                q=[ID[k,x0+a,y0+b] for b in(0,1) for a in(0,1)]
                if len(set(q))<4 or not all(COL[k,x0+a,y0+b]==1<<10 for a in range(-2,4) for b in range(-2,4)): continue
                p=sum(ID[k,x0+a,y0+b]==q[(b%2)*2+a%2] for a in range(-2,4) for b in range(-2,4))
                if p>mejor: mejor,z=p,q
        if z: open(J(f'data/layouts/{n}/border.bin'),'wb').write(struct.pack('<4H',*[v|1<<10 for v in z]))
        print(n,'borde',z,mejor)
    for l in lay['layouts']:
        if l.get('name')==n+'_Layout': l.update(width=W,height=H)
base=next(l for l in lay['layouts'] if l.get('name')=='OldaleTown_Layout')
for suf,N in(('North','KuroniaOldaleNorth'),('South','KuroniaOldaleSouth'),('Gate','KuroniaOldaleGate')): lay['layouts'].append(dict(base,id='LAYOUT_OLDALE_TOWN_'+suf.upper(),name=f'OldaleTown_{suf}_Layout',primary_tileset='gTileset_'+N,secondary_tileset='gTileset_'+N+'Secondary'))
dump('data/layouts/layouts.json',lay)
# --- the three new tilesets of Oldale
def copia(p,patron,junta):
    s=open(J(p)).read(); m=re.search(patron,s,re.S|re.M); assert m,(p,patron); extra=''
    for k in 'MSZ':
        N,d=NOM[k]; t=m[0].replace('KuroniaOldale',N).replace('kuronia_oldale/',d+'/').replace('InitTilesetAnim_'+N,'InitTilesetAnim_KuroniaOldale'); extra+=junta+t
    open(J(p),'w').write(s[:m.end()]+extra+s[m.end():])
copia('src/data/tilesets/graphics.h',r'^const u32 gTilesetTiles_KuroniaOldale\[\].*?gTilesetPalettes_KuroniaOldaleSecondary\[\]\[16\] =\n\{.*?\n\};\n','\n')
copia('src/data/tilesets/metatiles.h',r'^const u16 gMetatiles_KuroniaOldale\[\].*?gMetatileAttributes_KuroniaOldaleSecondary\[\][^\n]*\n','\n')
copia('src/data/tilesets/headers.h',r'^const struct Tileset gTileset_KuroniaOldale =\n.*?gTileset_KuroniaOldaleSecondary =\n\{.*?\n\};\n','\n')
sub('include/tilesets.h','extern const struct Tileset gTileset_KuroniaOldaleSecondary;\n','extern const struct Tileset gTileset_KuroniaOldaleSecondary;\n'+''.join(f'extern const struct Tileset gTileset_{NOM[k][0]};\nextern const struct Tileset gTileset_{NOM[k][0]}Secondary;\n' for k in 'MSZ'))
# --- what moves
def png(f,ts):
    I=Image.fromarray(np.concatenate(ts,1).astype(np.uint8),'P'); I.putpalette(sum(([w*17]*3 for w in range(16)),[])); os.makedirs(os.path.dirname(J(f)),exist_ok=True); I.save(J(f),bits=4)
AG,PZ,liso=D['AG']
for k in 'RLABP':
    N,d=NOM[k]; P=D['PAL'][k]; fr=[]
    todo=np.concatenate([a.reshape(-1,3) for a in liso]); u,n=np.unique(todo,axis=0,return_counts=True); plano=u[n.argmax()]
    F16=np.zeros((16,16,3),int); [F16.__setitem__(np.s_[j//2*8:j//2*8+8,j%2*8:j%2*8+8],liso[j]) for j in range(4)]
    Y,X=np.mgrid[0:16,0:16]
    for f in range(4):                                     # a gap runs along the ripples
        o=F16.copy(); rip=(F16!=plano).any(-1); o[rip&((X+2*f)%8<3)&(f>0)]=plano; ts=[]
        for j in range(4):
            a=o[j//2*8:j//2*8+8,j%2*8:j%2*8+8]; pal=np.array(P[PZ[k][j][0]]); ts.append(((lab(v8(a))[:,:,None]-lab(v8(pal))[None,None])**2).sum(-1).argmin(-1)+1)
        if f==0: assert all((t==PZ[k][j][1]).all() for j,t in enumerate(ts))
        fr.append(ts)
    dr=f'data/tilesets/primary/{d}/anim/water'; subprocess.run(['rm','-rf',J(f'data/tilesets/primary/{d}/anim')])
    for f in range(4): png(f'{dr}/{f}.png',fr[f])
    h=[f'// Generated by tools/kuronia/valle/world/escribe.py. The tiles of gTileset_{N} that move.','']+[f'static const u16 s{N}_Water{f}[] = INCGFX_U16("{dr}/{f}.png", ".4bpp");' for f in range(4)]+[f'static const u16 *const s{N}_Water[] = {{'+', '.join(f's{N}_Water{f}' for f in range(4))+'};','',f'static const struct RemasterAnim s{N}Anims[] =','{',f'    {{s{N}_Water, ARRAY_COUNT(s{N}_Water), 4, {AG}}},','};','']
    open(J(f'src/data/tilesets/{d}_anims.h'),'w').write('\n'.join(h))
def leepal(d,i): return np.array([[int(v) for v in l.split()] for l in subprocess.run(['git','show',f"{BASE}:data/tilesets/{'primary' if i<6 else 'secondary'}/{d}/palettes/{i:02d}.pal"],cwd=R,capture_output=True,text=True).stdout.replace('\r','').split('\n')[3:19]])
# --- doors
def recodifica(f,pals,k,quita):
    I=np.array(Image.open(J(f))); I=I if I.max()<16 else I//17; pals=list(pals)
    for t in range(8):
        if pals[t] not in quita: continue
        a=leepal('kuronia_oldale',pals[t]); z=[np.s_[i*32+t//2*8:i*32+t//2*8+8,t%2*8:t%2*8+8] for i in range(3)]; c=a[np.concatenate([I[s] for s in z])].reshape(-1,3); best=None
        for i,p in D['PAL'][k].items():
            d=((lab(c)[:,None]-lab(np.array([rgb(v) for v in p]))[None])**2).sum(-1); e=d.min(1).sum(); best=(e,i,d.argmin(1)+1) if best is None or e<best[0] else best
        pals[t]=best[1]; [I.__setitem__(s,best[2].reshape(3,8,8)[i]) for i,s in enumerate(z)]
    png(f,[I]); return pals
s=open(J('src/data/oldale_doors.h')).read()
for n in('HouseBlue','Center','HouseRed','Mart'):
    m=re.search(rf'(sDoorAnimPalettes_Oldale{n}\[\] = \{{)([\d, ]+)',s); p=recodifica(f'graphics/door_anims/oldale_{n.lower()}.png',map(int,m[2].split(',')),'S',range(16)); s=s[:m.start(2)]+', '.join(map(str,p))+s[m.end(2):]
for n,(x,y) in dict(HouseRed=(25,13),HouseBlue=(12,24),Center=(25,22),Mart=(15,13)).items(): s=re.sub(rf'(METATILE_KuroniaOldale_Door_{n} )0x\w+',lambda m:m[1]+'0x%03X'%ID['O',x,y],s); assert ID['O',x,y]<512
open(J('src/data/oldale_doors.h'),'w').write(s)
s=open(J('src/field_door.c')).read()
for n,N in dict(HouseRed='KuroniaOldaleNorth',Mart='KuroniaOldaleNorth',HouseBlue='KuroniaOldaleSouth',Center='KuroniaOldaleSouth').items():
    a=f'.metatileNum = METATILE_KuroniaOldale_Door_{n},\n        .tileset = &gTileset_KuroniaOldale,'; assert s.count(a)==1; s=s.replace(a,a.replace('&gTileset_KuroniaOldale,',f'&gTileset_{N},'))
open(J('src/field_door.c'),'w').write(s)
img=np.array(Image.open('/tmp/rz/c_L.png')); out=['// Generated by tools/kuronia/valle/world/escribe.py. Doors of gTileset_KuroniaLittleroot.','']
for n,(x,y),(x0,y0,x1,y1) in zip(('HouseBlue','HouseRed','Lab'),D['LD'],((0,16,16,30),(0,16,16,30),(0,21,13,29))):
    a=img[y*16-16:y*16+16,x*16:x*16+16]; fr=[]
    for i in(1,2,3): f=a.copy(); f[y0:y1,x0:x0+(x1-x0)*i//3]=(24,32,48); fr.append(f)
    pals=[]; im=np.zeros((96,16),np.uint8)
    for t in range(8):
        yy,xx=t//2*8,t%2*8; c=np.concatenate([f[yy:yy+8,xx:xx+8].reshape(-1,3) for f in fr]); best=None
        for i,p in D['PAL']['L'].items():
            d=((lab(c)[:,None]-lab(np.array([rgb(v) for v in p]))[None])**2).sum(-1); e=d.min(1).sum(); best=(e,i,d.argmin(1)+1) if best is None or e<best[0] else best
        pals.append(best[1])
        for i in range(3): im[i*32+yy:i*32+yy+8,xx:xx+8]=best[2].reshape(3,8,8)[i]
    png(f'graphics/door_anims/littleroot_{n.lower()}.png',[im]); assert ID['L',x,y]<512
    out+=[f'#define METATILE_KuroniaLittleroot_Door_{n} 0x{ID["L",x,y]:03X}',f'static const u8 sDoorAnimTiles_Littleroot{n}[] = INCGFX_U8("graphics/door_anims/littleroot_{n.lower()}.png", ".4bpp");',f'static const u8 sDoorAnimPalettes_Littleroot{n}[] = {{'+', '.join(map(str,pals))+'};','']
open(J('src/data/littleroot_doors.h'),'w').write('\n'.join(out))
s=open(J('include/constants/metatile_labels.h')).read()
for n,i in zip(('Top','Bottom'),D['CU']): s,q=re.subn(rf'(#define METATILE_KuroniaRoute103_Cave_{n}\s+)0x\w+',lambda m:m[1]+'0x%03X'%i,s); assert q==1
open(J('include/constants/metatile_labels.h'),'w').write(s)
# --- Oldale in four parts
sub('include/overworld.h','void LoadMapFromCameraTransition(u8 mapGroup, u8 mapNum);','void LoadMapFromCameraTransition(u8 mapGroup, u8 mapNum);\nvoid UpdateMapLayoutPart(void);')
sub('src/overworld.c','static void LoadCurrentMapData(void)\n{','''// Oldale is drawn with four pairs of tilesets, from north to south: the town and the seams with three routes do not fit
// in one. Each part has every metatile that is on screen while the player is in its rows, and a few rows more, and what
// two neighbouring parts share has the same tiles and palettes, so the change does not show. Metatile ids and behaviors
// are the same in all four.
static const struct { u16 layoutId; s8 firstRow; s8 lastRow; } sOldaleParts[] =
{
    {LAYOUT_OLDALE_TOWN_NORTH,  0, 15},
    {LAYOUT_OLDALE_TOWN,       15, 20},
    {LAYOUT_OLDALE_TOWN_SOUTH, 20, 27},
    {LAYOUT_OLDALE_TOWN_GATE,  27, 99},
};

// Returns TRUE if the player's row asks for other tilesets. A part is kept as long as its rows allow.
static bool32 ChooseMapLayoutPart(void)
{
    u32 i;
    s32 y = gSaveBlock1Ptr->pos.y;

    if (gMapHeader.mapLayoutId != LAYOUT_OLDALE_TOWN)
        return FALSE;
    for (i = 0; i < ARRAY_COUNT(sOldaleParts); i++)
    {
        if (gSaveBlock1Ptr->mapLayoutId == sOldaleParts[i].layoutId && y >= sOldaleParts[i].firstRow && y <= sOldaleParts[i].lastRow)
        {
            gMapHeader.mapLayout = GetMapLayout(sOldaleParts[i].layoutId);
            return FALSE;
        }
    }
    for (i = 0; i < ARRAY_COUNT(sOldaleParts) - 1 && y > sOldaleParts[i].lastRow; i++)
        ;
    SetCurrentMapLayout(sOldaleParts[i].layoutId);
    return TRUE;
}

static void LoadTilesetsOnTheMove(void)
{
    CopyPrimaryTilesetToVramUsingHeap(gMapHeader.mapLayout);
    LoadPrimaryTilesetPaletteSkipFaded(gMapHeader.mapLayout);
    ApplyWeatherColorMapToPals(0, GetNumPalsInPrimary(gMapHeader.mapLayout));
    InitTilesetAnimations();
}

// The player took a step inside the map
void UpdateMapLayoutPart(void)
{
    if (!ChooseMapLayoutPart())
        return;
    LoadTilesetsOnTheMove();
    CopySecondaryTilesetToVramUsingHeap(gMapHeader.mapLayout);
    LoadSecondaryTilesetPalette(gMapHeader.mapLayout, TRUE);
    ApplyWeatherColorMapToPals(GetNumPalsInPrimary(gMapHeader.mapLayout), NUM_PALS_TOTAL - GetNumPalsInPrimary(gMapHeader.mapLayout));
    InitSecondaryTilesetAnimation();
}

static void LoadCurrentMapData(void)
{''')
sub('src/overworld.c','''    gMapHeader.mapLayout = GetMapLayout(gMapHeader.mapLayoutId);
}

static void LoadSaveblockMapHeader(void)''','''    gMapHeader.mapLayout = GetMapLayout(gMapHeader.mapLayoutId);
    ChooseMapLayoutPart();
}

static void LoadSaveblockMapHeader(void)''')
sub('src/overworld.c','''    gMapHeader.mapLayout = GetMapLayout(gSaveBlock1Ptr->mapLayoutId);
}''','''    gMapHeader.mapLayout = GetMapLayout(gSaveBlock1Ptr->mapLayoutId);
    ChooseMapLayoutPart();
}''')
sub('src/overworld.c','    LoadCurrentMapData();\n    SetPlayerCoordsFromWarp();\n','    LoadCurrentMapData();\n    SetPlayerCoordsFromWarp();\n    ChooseMapLayoutPart();\n')
sub('src/overworld.c','''        CopyPrimaryTilesetToVramUsingHeap(gMapHeader.mapLayout);
        LoadPrimaryTilesetPaletteSkipFaded(gMapHeader.mapLayout);
        ApplyWeatherColorMapToPals(0, GetNumPalsInPrimary(gMapHeader.mapLayout));
        InitTilesetAnimations();
    }''','''        LoadTilesetsOnTheMove();
    }''')
sub('src/fieldmap.c','''        gSaveBlock1Ptr->pos.x += x;
        gSaveBlock1Ptr->pos.y += y;
    }
    else''','''        gSaveBlock1Ptr->pos.x += x;
        gSaveBlock1Ptr->pos.y += y;
        UpdateMapLayoutPart();
    }
    else''')
# --- events
def mapa(n): p=f'data/maps/{n}/map.json'; return p,json.load(open(J(p)))
con=lambda m,o,d:dict(map='MAP_'+m,offset=o,direction=d)
p,j=mapa('LittlerootTown'); j['connections']=[con('ROUTE101',-2,'up')]; c=j['coord_events']; m0=lambda t,v,s:dict(t,var_value=str(v),script='LittlerootTown_EventScript_'+s)
t0=c[0]; pasos=[t for t in c if 'RunningShoes' in t['script']]
j['coord_events']=[c[0],c[1],m0(t0,0,'NeedPokemonTriggerFarLeft'),m0(t0,0,'NeedPokemonTriggerFarRight'),c[2],m0(t0,1,'GoSaveBirchTriggerFarLeft'),m0(t0,1,'GoSaveBirchTriggerFarRight')]+pasos; dump(p,j)
p,j=mapa('Route101'); j['connections']=[con('LITTLEROOT_TOWN',2,'down'),con('OLDALE_TOWN',0,'up')]; t=j['coord_events'][0]; e=lambda v,s:dict(t,var_value=str(v),script='Route101_EventScript_'+s)
j['coord_events']=[e(1,'StartBirchRescue')]*3+[e(1,'StartBirchRescueFromLeft'),e(1,'StartBirchRescueFromRight'),e(1,'StartBirchRescueFromFarRight')]+[e(2,'PreventExitSouth')]*6+[e(2,'PreventExitNorth')]*10
j['coord_events']=[dict(v) for v in j['coord_events']]; [o.update(elevation=1 if 'LOTAD' in o['graphics_id'] else o['elevation']) for o in j['object_events']]; dump(p,j)
E_='tools/kuronia/eventos/'
def guarda(f,o): s=json.dumps(o,indent=1,ensure_ascii=False); open(J(f),'w').write(re.sub(r'\[\s+(-?\d+),\s+(-?\d+)\s+\]',r'[\1, \2]',s)+'\n')
l=json.load(open(J(E_+'LittlerootTown.json')))
l['objetos']={'gemela':[22,16],'gordo':[25,19],'chico':[20,25],'mama':[8,10],'camion Bruno':[5,13],'camion Aura':[17,15],'rival':[19,15],'Abedul':[20,15],'cientifico de prueba':[11,23],'Lotad 1':[16,19],'Lotad 2':[15,17],'Surskit':[17,21],'Taillow 1':[9,25],'Taillow 2':[16,25],'Skitty':[28,15],'Zigzagoon':[13,25],'Beautifly':[24,16]}
l['puertas']={'casa de Aura':[20,12],'casa de Bruno':[8,10],'laboratorio':[9,20]}
l['disparadores']={'gemela izq':[13,5],'gemela der':[14,5],'gemela lejos izq':[12,5],'gemela lejos der':[15,5],'gemela pide ayuda':[14,5],'gemela pide ayuda izq':[12,5],'gemela pide ayuda der':[15,5],**{k:'ver zapatillas' for k in l['disparadores'] if k.startswith('zapatillas')}}
l['letreros']={'pueblo':[12,15],'laboratorio':[6,21],'buzon Bruno':[6,14],'buzon Aura':[24,14]}
CAM={(26,12):[20,12],(17,5):[13,5],(19,7):[15,7],(12,11):[8,11],(26,13):[20,13],(13,13):[9,13],(12,13):[8,13],(25,15):[19,15],(26,15):[20,15],(17,13):[13,12],(18,13):[14,12],(27,15):[20,13]}
for g in l['guion']: g['en']=CAM[tuple(g['en'])]
l['zapatillas']=dict(casillas={'2':[13,8],'3':[14,8],'5':[15,8]},mama_norte={'0':[13,12],'1':[14,12]},mama_chico=[8,11],mama_chica=[20,13],desde=[9,21],hasta=[13,5])
l['camion']['jugador sale en']=dict(Bruno=[6,13],Aura=[18,15]); l['fuera del mapa'].update({'new_game.c':[14,13],'heal_locations.json':[[8,11],[20,13]]}); l['union norte']=[[13,0],[14,0]]; guarda(E_+'LittlerootTown.json',l)
r=json.load(open(J(E_+'Route101.json')))
r['objetos'].update({'Abedul de paseo':[17,7],'Taillow 2':[21,5],'Wurmple':[21,12],'Lotad':[25,15],'Zigzagoon':[10,14],'Poochyena':[22,20]}); r['letreros']={'ruta':[16,6],'consejos':[12,16]}
di={f'rescate {i}':[x,24] for i,x in enumerate((15,16,14,13,17,21))}; di.update({f'no salir al sur {6+i}':[x,25] for i,x in enumerate((13,14,15,16,17,21))}); di.update({f'no salir al norte {12+i}':[10+i,18] for i in range(10)}); r['disparadores']=di
r['repisa']=[17,14]; r['union norte']=[[17,0],[18,0]]; guarda(E_+'Route101.json',r)
o=json.load(open(J(E_+'OldaleTown.json'))); o['union sur']=[[17,33],[18,33]]; guarda(E_+'OldaleTown.json',o)
a=json.load(open(J(E_+'Route102.json'))); a['objetos']['Lotad']=[31,15]; a.pop('repisa',None); a['escaleras']={'oeste':[21,11],'norte':[28,7]}; guarda(E_+'Route102.json',a)
sub('src/new_game.c','WARP_ID_NONE, 18, 14)','WARP_ID_NONE, 14, 13)')
for a,b in(((12,11),(8,11)),((26,13),(20,13))): sub('src/data/heal_locations.json','"map": "MAP_LITTLEROOT_TOWN",\n      "x": %d,\n      "y": %d,'%a,'"map": "MAP_LITTLEROOT_TOWN",\n      "x": %d,\n      "y": %d,'%b)
for a,b in((('10, 13'),('6, 13')),(('24, 15'),('18, 15'))): sub('data/maps/InsideOfTruck/scripts.inc','MAP_LITTLEROOT_TOWN, '+a,'MAP_LITTLEROOT_TOWN, '+b)
s=open(J('data/maps/LittlerootTown/scripts.inc')).read()
for (x,y),(X,Y) in(((12,10),(8,10)),((26,12),(20,12))):
    for q,t in(('0x8004','0x8005'),('0x8009','0x800A')): k=f'setvar VAR_{q}, {x}\n	setvar VAR_{t}, {y}\n'; assert s.count(k)==1,k; s=s.replace(k,f'setvar VAR_{q}, {X}\n	setvar VAR_{t}, {Y}\n')
a='LittlerootTown_EventScript_NeedPokemonTriggerLeft::\n'; assert s.count(a)==1
s=s.replace(a,'''@ The way out is four cells wide: from the outer ones the player is first drawn to the middle
LittlerootTown_EventScript_NeedPokemonTriggerFarLeft::
	lockall
	applymovement LOCALID_PLAYER, LittlerootTown_Movement_StepRight
	waitmovement 0
	goto LittlerootTown_EventScript_NeedPokemonTriggerLeft
	end

LittlerootTown_EventScript_NeedPokemonTriggerFarRight::
	lockall
	applymovement LOCALID_PLAYER, LittlerootTown_Movement_StepLeft
	waitmovement 0
	goto LittlerootTown_EventScript_NeedPokemonTriggerRight
	end

LittlerootTown_Movement_StepRight:
	walk_right
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_StepLeft:
	walk_left
	walk_in_place_faster_up
	step_end

'''+a)
a='LittlerootTown_EventScript_GoSaveBirchTrigger::\n'; assert s.count(a)==1
s=s.replace(a,'''LittlerootTown_EventScript_GoSaveBirchTriggerFarRight::
	lockall
	applymovement LOCALID_PLAYER, LittlerootTown_Movement_StepLeft
	waitmovement 0
	goto LittlerootTown_EventScript_GoSaveBirchTrigger
	end

LittlerootTown_EventScript_GoSaveBirchTriggerFarLeft::
	lockall
	applymovement LOCALID_LITTLEROOT_TWIN, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	goto LittlerootTown_EventScript_AskToSaveBirch
	end

'''+a)
a='''	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	special GetPlayerBigGuyGirlString
'''; assert s.count(a)==1
s=s.replace(a,a.replace('	special','	goto LittlerootTown_EventScript_AskToSaveBirch\n	end\n\nLittlerootTown_EventScript_AskToSaveBirch::\n	special'))
open(J('data/maps/LittlerootTown/scripts.inc'),'w').write(s)
sub('data/maps/Route101/scripts.inc','Route101_EventScript_StartBirchRescue::\n','''@ The entrance is wider than the scene: from its other cells the player is first drawn to the way that leads up
Route101_EventScript_StartBirchRescueFromLeft::
	lockall
	applymovement LOCALID_PLAYER, Route101_Movement_StepRight
	waitmovement 0
	goto Route101_EventScript_StartBirchRescue
	end

Route101_EventScript_StartBirchRescueFromRight::
	lockall
	applymovement LOCALID_PLAYER, Route101_Movement_StepLeft
	waitmovement 0
	goto Route101_EventScript_StartBirchRescue
	end

Route101_EventScript_StartBirchRescueFromFarRight::
	lockall
	applymovement LOCALID_PLAYER, Route101_Movement_RoundTheTrees
	waitmovement 0
	goto Route101_EventScript_StartBirchRescue
	end

Route101_Movement_StepRight:
	walk_right
	walk_in_place_faster_up
	step_end

Route101_Movement_StepLeft:
	walk_left
	walk_in_place_faster_up
	step_end

Route101_Movement_RoundTheTrees:
	walk_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	step_end

Route101_EventScript_StartBirchRescue::
''')
print('escrito')
