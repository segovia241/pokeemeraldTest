"""previews/menu/npc_bw_*.png : every person now and with the sheet, and our maps before and after"""
import sys,os,re,json,glob; R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; os.chdir(R); sys.path[:0]=[R+'tools/kuronia/bw_people']
import numpy as np; from PIL import Image,ImageDraw,ImageFont; import bw_people as B
PT=open('src/data/object_events/object_event_graphics_info_pointers.h').read(); GI=open('src/data/object_events/object_event_graphics_info.h').read()+open('src/data/object_events/kuronia_people.h').read(); PC=open('src/data/object_events/object_event_pic_tables.h').read()+open('src/data/object_events/kuronia_people.h').read(); GR=open('src/data/object_events/object_event_graphics.h').read()+open('src/data/object_events/kuronia_people.h').read()
M={}
def ahora(k):
    if k in M: return M[k]
    n=re.search(r'\[OBJ_EVENT_GFX_%s\]\s*=\s*&(gObjectEventGraphicsInfo_\w+)'%k,PT).group(1); b=GI[GI.index(n+' ='):]; w,h=[int(re.search(r'\.%s = (\d+)'%q,b).group(1)) for q in('width','height')]; t=re.search(r'\.images = (\w+)',b).group(1); t=PC[PC.index(t+'['):]; g=re.search(r'\((g\w+|s\w+)',t[t.index('{'):]).group(1); f=re.search(re.escape(g)+r'\[\][^"]*"([^"]+)"',GR).group(1)
    im=Image.open(re.sub(r'\.4bpp.*','.png',f)); a=np.array(im) if im.mode=='P' else np.array(im.convert('L'))//17; p=np.array((im.getpalette() or [i//3*17 for i in range(48)])[:48]+[0]*48)[:48].reshape(16,3); fr=[a[:h,i*w:i*w+w] for i in range(a.shape[1]//w)]
    M[k]=([np.dstack([p[q%16],(q>0)*255]).astype(np.uint8) for q in fr],n); return M[k]
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def hoja():
    K=list(B.SITIO); n=5; cw,ch=330,104; o=Image.new('RGB',(n*cw+10,-(-len(K)//n)*ch+50),(28,32,42)); d=ImageDraw.Draw(o); d.text((14,12),'NPC: ahora  →  con la hoja de Blanco y Negro (frente, espalda, lado, paso)',font=F(20),fill=(250,240,200))
    for i,k in enumerate(K):
        x,y=i%n*cw+10,i//n*ch+50; d.rectangle((x,y,x+cw-10,y+ch-10),fill=(118,176,104)); d.rectangle((x,y,x+cw-10,y+19),fill=(44,50,64)); d.text((x+6,y+2),B.SITIO[k][3],font=F(14),fill='white')
        a=Image.fromarray(ahora(k)[0][0]); a=a.resize((a.width*2,a.height*2),0); o.paste(a,(x+36-a.width//2,y+90-a.height),a); d.text((x+70,y+44),'→',font=F(22),fill=(30,40,30))
        for j,q in enumerate((0,1,2,3)): e=Image.fromarray(B.cuadros(k)[q]).resize((64,64),0); o.paste(e,(x+94+j*56,y+26),e)
    o.save('previews/menu/npc_bw_equivalencias.png'); print(o.size)
def mapa(m,png,caja,nuevo):
    im=Image.open(f'previews/mapa/album/{png}.png').convert('RGBA'); L=[]
    for o in json.load(open(f'data/maps/{m}/map.json'))['object_events']:
        k=o['graphics_id'].replace('OBJ_EVENT_GFX_','')
        if any(q in k for q in('SPECIES','VAR_','BERRY','ITEM_BALL','TREE','TRUCK','BOAT')) or o.get('flag') not in('0',0) and k in('MOM','PROF_BIRCH'): continue
        t=o['movement_type']; q=1 if t.endswith('UP') else 2 if t.endswith('LEFT') else 3 if t.endswith('RIGHT') else 0; fr=B.cuadros(k) if nuevo and k in B.SITIO else ahora(k)[0]; f=fr[min(q,2)]; f=f[:,::-1] if q==3 else f; L.append((o['y'],o['x'],f))
    for y,x,f in sorted(L,key=lambda t:t[:2]): e=Image.fromarray(f); im.alpha_composite(e,(max(0,x*16+8-e.width//2),max(0,y*16+16-e.height)))
    return im.crop([v*16 for v in caja]).convert('RGB')
def antes():
    V=[('Pueblo Escaso','OldaleTown','pueblo_escaso',(10,8,30,26)),('Ciudad Petalia','PetalburgCity','petalia',(16,6,36,24)),('Ruta 104','Route104','ruta104',(12,64,32,86)),('Ruta 103','Route103','ruta103',(46,8,72,24))]; r=[]
    for t,m,p,c in V: r.append((t,mapa(m,p,c,0),mapa(m,p,c,1)))
    s=2; W=max(a.width for _,a,_ in r)*s*2+30; o=Image.new('RGB',(W,sum(a.height*s+34 for _,a,_ in r)),(28,32,42)); d=ImageDraw.Draw(o); y=0
    for t,a,b in r:
        d.text((8,y+5),t+' · ahora',font=F(18),fill='white'); d.text((a.width*s+28,y+5),t+' · con la hoja',font=F(18),fill=(250,240,200)); o.paste(a.resize((a.width*s,a.height*s),0),(0,y+30)); o.paste(b.resize((b.width*s,b.height*s),0),(a.width*s+20,y+30)); y+=a.height*s+34
    o.save('previews/menu/npc_bw_en_mapas.png'); print(o.size)
def paletas():
    r=[]
    for f in glob.glob('data/maps/*/map.json'):
        if '_Frlg' in f: continue
        O=[(o['x'],o['y'],o['graphics_id'].replace('OBJ_EVENT_GFX_','')) for o in json.load(open(f)).get('object_events') or [] if 'graphics_id' in o]
        for x,y,_ in O:
            v={k for a,b,k in O if x<=a<x+17 and abs(b-y)<=8 and k in B.SITIO}; w={ahora(k)[1] for k in v}; r.append((len(v),len(w),f.split('/')[2],sorted(v)))
    r.sort(key=lambda t:(-t[0],t[2])); vis=set()
    for q in r:
        if q[2] not in vis and len(vis)<12: vis.add(q[2]); print(q[:3])
hoja(); antes(); paletas()
