"""The pause menu's "level up" with four Pokemon that evolve, three of them twice (Torchic, Ralts, Mudkip, Zigzagoon; cap 50): every frame is watched.
Slow (four minutes), so it is not part of probar.py. Run from the project's root: python3 tools/kuronia/eventos/nivelar_varios.py"""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv=['x']
import probar as P
from probar import *
import numpy as np, random, struct
from PIL import Image
P.G = G = Juego(); G.t = 0
P.pon('LittlerootTown', 10, 10, vs={0x40F7: 50}); G.idioma(2)
ORD=['GAEM','GAME','GEAM','GEMA','GMAE','GMEA','AGEM','AGME','AEGM','AEMG','AMGE','AMEG','EGAM','EGMA','EAGM','EAMG','EMGA','EMAG','MGAE','MGEA','MAGE','MAEG','MEGA','MEAG']
base=lambda i: G.S['gParties']+100*i
def words(i): b=base(i); key=G.e.emu_r32(b)^G.e.emu_r32(b+4); return b,key,[G.e.emu_r32(b+32+4*k)^key for k in range(12)], ORD[G.e.emu_r32(b)%24].index('G')*3
def species(i): b,key,w,g=words(i); return w[g]&0x7ff
def setmon(i, sp, name):
    b,key,w,g=words(i); w[g]=(w[g]&~0x7ff)|sp; w[g+1]=w[g+1]&~0x1fffff
    for k in range(12): v=w[k]^key; G.e.emu_w16(b+32+4*k, v&0xffff); G.e.emu_w16(b+34+4*k, v>>16)
    cs=sum((x+(x>>16)) for x in w)&0xffff; G.e.emu_w16(b+28, cs); G.e.emu_w8(b+84, 1)
    enc=[(0xBB+ord(c)-65) if c.isupper() else (0xD5+ord(c)-97) for c in name]+[0xFF]*10
    for k in range(10): G.e.emu_w8(b+8+k, enc[k])
NAMES={255:'Torchic',256:'Combusken',257:'Blaziken',280:'Ralts',281:'Kirlia',282:'Gardevoir',258:'Mudkip',259:'Marshtomp',260:'Swampert',263:'Zigzagoon',264:'Linoone'}
print('antes', [species(i) for i in range(6)])
if len(sys.argv)>1 or True:
    setmon(0,255,'Torchic'); setmon(1,280,'Ralts'); setmon(5,263,'Zigzagoon')
lv=lambda: [G.e.emu_r8(base(i)+84) for i in range(6)]
print('puesto', [species(i) for i in range(6)], lv())
shot=lambda: G.foto().convert('RGB').resize((240,160),0)
P.pausa(); G.run(70); first=shot(); G.run(3,256); G.run(45); gains=shot(); G.run(240)
import subprocess
EVO={int(l.split()[0],16)&~1 for l in subprocess.run(['arm-none-eabi-nm','pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines() if l.split()[-1] in ('CB2_EvolutionSceneUpdate','CB2_BeginEvolutionScene','CB2_EvolutionSceneLoadGraphics')}
PARTY={int(l.split()[0],16)&~1 for l in subprocess.run(['arm-none-eabi-nm','pokeemerald.elf'],capture_output=True,text=True).stdout.splitlines() if l.split()[-1]=='CB2_UpdatePartyMenu'}
rnd=random.Random(9); scenes=[]; inevo=False; bad=0; stills=[first,gains]; log=[]
for i in range(200000):
    key=0
    if i%30<3: key = K['A'] if (inevo or rnd.random()<.85) else K['B']
    G.run(1,key); im=shot(); a=np.asarray(im).astype(int)
    cb = G.e.emu_r32(G.S['gMain']+4) & ~1; evo = cb in EVO
    if evo and not inevo: scenes.append([species(k) for k in range(6)]); log.append(i)
    if evo and not inevo: cap=i
    if evo and i-cap in (200, 900) and len(stills)<24: stills.append(im)
    inevo=evo
    if cb in PARTY:
        g=((a[...,1]>110)&(a[...,0]<60)&(a[...,2]<120))[30:110].sum()
        if g>300: bad+=1; im.save('/tmp/raya_%d.png' % bad)
    if i>600 and i%30==0 and G.en_mapa() and G.e.emu_r32(G.S['sPause']) and min(lv()[k] for k in (0,1,3,5))>=48: break
G.run(120); stills.append(shot())
print('escenas de evolucion', len(scenes), 'en', log)
print('final', [NAMES.get(species(k), species(k)) for k in range(6)], lv(), 'cuadros con rayas', bad, 'cuadros', i)
o=Image.new('RGB',(5*244,((len(stills)+4)//5)*164))
for k,im in enumerate(stills): o.paste(im,(k%5*244,k//5*164))
o.save('previews/menu/nivelar_varios_real.png')
