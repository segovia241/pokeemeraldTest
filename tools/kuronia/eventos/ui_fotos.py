"""ui_fotos.py [tienda inicial reloj] : opens the remade screens in the real ROM without a window, plays through them and keeps photos,
previews/menu/<name>_real.png. The shop is reached by its clerk; the other two are called from the map, as their scripts do."""
import os, subprocess, sys
from juego import *
from PIL import Image, ImageDraw, ImageFont
BASE = open(AQUI + '/base.sav', 'rb').read(); NM = {p[2]: int(p[0], 16) for p in (l.split() for l in subprocess.check_output(['arm-none-eabi-nm', RAIZ + '/pokeemerald.elf'], text=True).splitlines()) if len(p) == 3}
HIST = {0x92: 7, 0x50: 4, 0x60: 3, 0x82: 2, 0x8C: 2, 0x8D: 2}; FL = {0x51: 1, 0x2F0: 1, 0x2F2: 1, 0x2F3: 1, 0x2F9: 1, 0x2FA: 1, 0x52: 1, 0x74: 1}
def w32(a, v): [G.e.emu_w8(a + i, v >> 8 * i & 255) for i in range(4)]
def pon(m, x, y, idioma=2): G.carga(partida(BASE, *mapa(m), x, y, 0, HIST, FL)); G.idioma(idioma)
def toca(k, n=24): G.run(3, K[k]); G.run(n)
def dinero(v=None):
    a = G.e.emu_r32(NM['gSaveBlock1Ptr']) + 0x490; k = G.e.emu_r32(G.e.emu_r32(NM['gSaveBlock2Ptr']) + 172)
    if v is None: return G.e.emu_r32(a) ^ k
    w32(a, v ^ k)
def llama(f):
    """as a script's special does: the screen, then back to the map"""
    w32(NM['gMain'], 0); w32(NM['gMain'] + 8, NM['CB2_ReturnToField'] | 1); w32(NM['gMain'] + 4, NM[f] | 1); G.e.emu_w8(NM['gMain'] + 0x438, 0); G.run(90)
def hoja(n, L, cols=2):
    F = ImageFont.load_default(20); o = Image.new('RGB', (cols * 728 - 8, -(-len(L) // cols) * 520), '#14161c'); d = ImageDraw.Draw(o)
    for i, (t, im) in enumerate(L): x, y = i % cols * 728, i // cols * 520; d.text((x + 8, y + 8), t, font=F, fill='#7fe3b0'); o.paste(im.resize((720, 480), 0), (x, y + 38))
    o.save(f'{RAIZ}/previews/menu/{n}_real.png'); print(n, len(L), 'fotos')
def tienda():
    pon('OldaleTown_Mart', 1, 4); L = []; dinero(3000); f = lambda t: L.append((t, G.foto()))
    G.run(4, K['U']); G.run(20); toca('A', 60); [toca('A', 60) for _ in range(2)]; G.run(60); f('menu sobre el mapa'); toca('A', 120); f('lista'); toca('D'); f('siguiente'); a = dinero(); toca('A'); [toca('U', 10) for _ in range(4)]; f('cuantos'); toca('A'); f('confirmar'); toca('A', 40); f('comprado'); print('dinero', a, '->', dinero()); toca('A'); f('de vuelta'); dinero(50); toca('A'); f('sin dinero'); toca('B'); toca('D', 14); toca('D', 14); toca('D', 14); toca('D', 14); toca('D', 14); toca('D', 14); f('final'); toca('B', 200); f('al salir'); hoja('tienda', L)
def inicial():
    pon('LittlerootTown', 10, 10); L = []; f = lambda t: L.append((t, G.foto())); llama('CB2_ChooseStarter'); f('al abrir'); toca('L', 3); f('a mitad del cambio'); G.run(20); f('izquierda'); toca('R'); toca('R'); f('derecha'); toca('A', 40); f('confirmar'); toca('B'); f('cancelado'); toca('L'); toca('A', 40); f('confirmar en el centro'); toca('A', 120); print('elegido', G.e.emu_r16(NM['gSpecialVar_Result'])); f('vuelve al mapa'); hoja('inicial', L)
def reloj():
    pon('LittlerootTown', 10, 10); L = []; f = lambda t: L.append((t, G.foto())); llama('CB2_StartWallClock'); f('ponerlo en hora'); toca('R'); toca('R'); f('dos minutos mas'); G.run(200, K['R']); G.run(5); f('mantenido'); G.run(60, K['L']); G.run(5); toca('A', 40); f('confirmar'); toca('U'); toca('A', 120); llama('CB2_ViewWallClock'); f('ver la hora'); toca('B', 120); f('vuelve al mapa'); hoja('reloj', L)
def tienda_mas():
    """what the first sheet does not reach: the gift, a long list with TMs, decorations, the English"""
    L = []; f = lambda t: L.append((t, G.foto()))
    def abre(m, x, y, d='U', idioma=2): pon(m, x, y, idioma); dinero(90000); G.run(4, K[d]); G.run(20); [toca('A', 60) for _ in range(3)]; G.run(90); toca('A', 120)
    abre('OldaleTown_Mart', 1, 4); toca('A'); toca('R', 10); toca('A'); f('11 Poke Balls'); toca('A', 40); toca('A'); f('regalo'); toca('A'); f('despues')
    abre('LilycoveCity_DepartmentStore_4F', *TIENDAS['mt']); f('lista de MT'); [toca('D', 8) for _ in range(3)]; f('una MT'); toca('A', 30); f('MT: cuantas')
    abre('LilycoveCity_DepartmentStore_5F', *TIENDAS['decoracion']); f('decoracion'); [toca('D', 8) for _ in range(9)]; f('decoracion, mas abajo'); toca('A', 30); f('confirmar'); toca('A', 40); f('comprada')
    abre('OldaleTown_Mart', 1, 4, idioma=1); toca('A'); f('en ingles'); hoja('tienda_mas', L)
TIENDAS = {'mt': (7, 4, 'D'), 'decoracion': (7, 4, 'U')}
if __name__ == '__main__':
    G = Juego()
    for n in sys.argv[1:] or ('tienda', 'inicial', 'reloj'): globals()[n]()
