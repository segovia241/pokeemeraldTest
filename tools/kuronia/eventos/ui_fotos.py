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
def abre(m, x, y, d='U', idioma=2, plata=90000): pon(m, x, y, idioma); dinero(plata); G.run(4, K[d]); G.run(20); [toca('A', 60) for _ in range(3)]; G.run(90)
CENTRO = 'OldaleTown_PokemonCenter_1F', 13, 4      # the clerk stands inside since 24 Dec 2026
def tienda():
    L = []; f = lambda t: L.append((t, G.foto())); abre(*CENTRO, plata=3000); f('menu sobre el mapa'); toca('A', 120); f('al abrir'); toca('R'); f('siguiente'); a = dinero(); toca('A'); [toca('U', 10) for _ in range(4)]; f('cuantos'); toca('A'); f('confirmar'); toca('A', 40); f('comprado'); print('dinero', a, '->', dinero()); toca('A'); f('de vuelta')
    toca('A'); toca('B'); toca('R'); toca('R'); toca('R'); toca('R'); toca('U'); toca('D'); f('final'); toca('B', 200); f('al salir'); hoja('tienda', L)
def inicial():
    pon('LittlerootTown', 10, 10); L = []; f = lambda t: L.append((t, G.foto())); llama('CB2_ChooseStarter'); f('al abrir'); toca('L', 3); f('a mitad del cambio'); G.run(20); f('izquierda'); toca('R'); toca('R'); f('derecha'); toca('A', 40); f('confirmar'); toca('B'); f('cancelado'); toca('L'); toca('A', 40); f('confirmar en el centro'); toca('A', 120); print('elegido', G.e.emu_r16(NM['gSpecialVar_Result'])); f('vuelve al mapa'); hoja('inicial', L)
def reloj():
    pon('LittlerootTown', 10, 10); L = []; f = lambda t: L.append((t, G.foto())); llama('CB2_StartWallClock'); f('ponerlo en hora'); toca('R'); toca('R'); f('dos minutos mas'); G.run(200, K['R']); G.run(5); f('mantenido'); G.run(60, K['L']); G.run(5); toca('A', 40); f('confirmar'); toca('U'); toca('A', 120); llama('CB2_ViewWallClock'); f('ver la hora'); toca('B', 120); f('vuelve al mapa'); hoja('reloj', L)
def entreno():
    """the base training: a hit, a broken bag, the bags kept, another Pokémon, the English"""
    sacos = lambda L, cuelga, golpes: [G.e.emu_w8(G.e.emu_r32(NM['gSaveBlock2Ptr']) + 0x28 + i, v) for i, v in enumerate([L.count(k) for k in range(1, 24)] + [cuelga, golpes])]     # how many of each kind, the one that hangs, its hits
    pon('LittlerootTown', 10, 10); L = []; f = lambda t: L.append((t, G.foto())); sacos([17, 5, 5, 5, 12, 2, 19, 20, 8, 8], 6, 47); llama('CB2_KuroniaTraining'); f('al abrir')
    G.run(3, K['A']); G.run(4); f('a mitad del golpe'); G.run(8); f('el saco se mece'); toca('A', 12); toca('A', 12); f('saco roto: Ataque +12'); G.run(60); f('queda el saco vacio')
    toca('START'); f('sacos guardados'); toca('R'); toca('R'); toca('A'); f('uno elegido'); toca('A', 40); f('colgado'); toca('R', 40); f('otro del equipo')
    toca('B', 150); pon('LittlerootTown', 10, 10); sacos([21, 21, 21, 22, 23, 5], 23, 48); llama('CB2_KuroniaTraining'); f('saco de fichas L'); toca('A', 12); toca('A', 30); f('roto: Fichas +8'); G.run(60); toca('START'); toca('R'); f('los tres de fichas')
    toca('B'); G.run(60); fichas = lambda n: [G.e.emu_w8(G.e.emu_r32(NM['gSaveBlock2Ptr']) + 0x42 + i, n >> 8 * i & 255) for i in range(2)]; fichas(20)
    for st in (6, 6, 6, 12): sacos([], st, 49); toca('A', 110)                  # some effort to move: three large Attack bags and a Speed one
    toca('SEL'); f('SELECT: repartir'); toca('D'); [toca('L', 6) for _ in range(6)]; f('quitar de Ataque'); toca('D'); [toca('R', 6) for _ in range(6)]; f('puesto en Defensa'); toca('A', 30); f('aceptado: 6 fichas menos')
    fichas(1); toca('SEL'); toca('D'); [toca('L', 6) for _ in range(6)]; toca('U'); [toca('R', 6) for _ in range(6)]; f('no alcanzan las fichas'); toca('A'); toca('B')
    toca('B', 150); pon('LittlerootTown', 10, 10, 1); sacos([3, 19, 20], 16, 4); llama('CB2_KuroniaTraining'); f('en ingles'); toca('START'); toca('D'); toca('R'); toca('A'); f('en ingles: sacos'); hoja('entreno', L, 3)
def nivelar():
    """the pause menu's "level up" (R) with the story's level cap at 50: its key in the place's bar, the gains over the icons, the team's screen"""
    G.carga(partida(BASE, *mapa('LittlerootTown'), 10, 10, 0, {**HIST, 0xF7: 50}, FL)); G.idioma(2); L = []; f = lambda t: L.append((t, G.foto()))
    G.run(60); G.run(4, K['START']); G.run(130); f('la tecla, en la barra del lugar'); G.run(3, 256); G.run(40); f('R: lo que gana cada uno, en azul'); G.run(260); f('el equipo: el primero que sube')
    toca('A', 60); f('sus stats'); toca('A', 40); toca('A', 60); f('lo que sigue'); hoja('nivelar', L, 3)
def tienda_mas():
    """what the first sheet does not reach: the gift, a long list with TMs, decorations, the English"""
    L = []; f = lambda t: L.append((t, G.foto()))
    abre(*CENTRO); toca('A', 120); toca('A'); toca('R', 10); toca('A'); f('11 Poke Balls'); toca('A', 40); toca('A'); f('regalo'); toca('A'); f('despues')
    abre(*GRANDES['Malvalona']); toca('A', 120); f('Malvalona'); [toca('D', 12) for _ in range(3)]; f('Malvalona, abajo'); toca('R'); toca('U'); toca('U'); toca('U'); f('Malvalona, arriba otra vez')
    abre(*GRANDES['Ferrica'], plata=650); toca('A', 120); toca('R'); toca('R'); toca('A'); f('sin dinero'); toca('A'); toca('L'); toca('L'); toca('D'); f('Ferrica, la cuerda'); toca('A'); toca('A', 40); f('conseguida'); toca('A'); toca('A'); f('agotada')
    abre('LilycoveCity_DepartmentStore_4F', *TIENDAS['mt']); toca('A', 120); f('lista de MT'); toca('R'); f('una MT'); toca('A', 30); f('MT: cuantas')
    abre('LilycoveCity_DepartmentStore_5F', *TIENDAS['decoracion']); toca('A', 120); f('decoracion'); [toca('D', 8) for _ in range(9)]; f('decoracion, mas abajo'); toca('A', 30); f('confirmar'); toca('A', 40); f('comprada')
    abre(*CENTRO, idioma=1); toca('A', 120); toca('A'); f('en ingles'); hoja('tienda_mas', L)
GRANDES = {'Malvalona': ('MauvilleCity_Mart', 1, 4), 'Ferrica': ('RustboroCity_Mart', 1, 4)}
TIENDAS = {'mt': (7, 4, 'D'), 'decoracion': (7, 4, 'U')}
def desafio():
    """the challenge modes: the mode and its rules when a game begins, the visited zones (all, and only the pending ones), the box of the fallen"""
    from reto import Reto, NUZLOCKE, PENDIENTE, CAPTURADO, DERROTADO, HUYO
    pon('LittlerootTown', 10, 10); L = []; f = lambda t: L.append((t, G.foto())); w32(NM['sChoiceReturn'], NM['CB2_ReturnToField'] | 1); llama('CB2_OpenChoice'); f('a. elegir modo'); toca('A'); f('a2. reglas del modo')
    toca('D'); toca('D'); toca('D'); toca('A'); f('a2. otra regla, cambiada'); toca('B'); toca('D'); f('a. Randomlocke'); toca('U'); toca('U'); f('a. Normal'); toca('B', 120)
    pon('LittlerootTown', 10, 10); R = Reto(G); R.pon(NUZLOCKE, vidas=2, dupes=1, shiny=1)
    for z, e, q in (('ROUTE_101', CAPTURADO, 263), ('ROUTE_102', DERROTADO, 280), ('ROUTE_103', CAPTURADO, 278), ('PETALBURG_WOODS', HUYO, 285), ('ROUTE_116', PENDIENTE, 0), ('ROUTE_104', PENDIENTE, 0), ('RUSTURF_TUNNEL', PENDIENTE, 0)): R.zona('MAPSEC_' + z, e, q)
    R.entierra([3, 2, 5, 0, 1, 4, 3]); w32(NM['sZonesReturn'], NM['CB2_ReturnToField'] | 1); llama('CB2_KChallengeZones'); f('b. zonas visitadas'); toca('D'); f('b. la segunda'); toca('D'); toca('D'); toca('D'); toca('D'); f('b. mas abajo')
    toca('SEL'); f('b2. solo pendientes'); toca('SEL'); toca('A', 90); f('d. caja Caidos'); toca('R'); toca('R'); f('d. otro elegido'); toca('D'); toca('D'); f('d. un sitio vacio'); toca('B', 90); toca('B', 120)
    pon('LittlerootTown', 10, 10); R = Reto(G); R.pon(NUZLOCKE, vidas=2); R.zona('MAPSEC_ROUTE_101', CAPTURADO, 263); G.run(60); G.run(4, K['START']); G.run(130); f('pausa: la tecla L'); G.run(4, 512); G.run(120); f('L abre las zonas')
    pon('LittlerootTown', 10, 10, 1); R = Reto(G); R.pon(NUZLOCKE, vidas=0)
    for z, e, q in (('ROUTE_101', CAPTURADO, 263), ('ROUTE_102', DERROTADO, 280), ('PETALBURG_WOODS', HUYO, 285), ('ROUTE_116', PENDIENTE, 0)): R.zona('MAPSEC_' + z, e, q)
    w32(NM['sZonesReturn'], NM['CB2_ReturnToField'] | 1); llama('CB2_KChallengeZones'); f('en ingles, sin la regla de vidas'); toca('B', 120); w32(NM['sChoiceReturn'], NM['CB2_ReturnToField'] | 1); llama('CB2_OpenChoice'); f('en ingles: modo'); toca('A'); f('en ingles: reglas')
    pon('LittlerootTown', 10, 10); R = Reto(G); R.pon(0); G.e.emu_w8(R.b2 + 0x4A, 3); G.e.emu_w8(R.b2 + 0x48, 0x80); G.run(420); f('e. sin vidas: el aviso, en la banda del mapa'); toca('A', 60)
    pon('LittlerootTown', 10, 10); R = Reto(G); R.pon(2, semilla=0x1234); llama('CB2_ChooseStarter'); f('Randomlocke: los iniciales'); toca('R'); f('Randomlocke: otro inicial'); hoja('desafio', L, 4)
if __name__ == '__main__':
    G = Juego()
    for n in sys.argv[1:] or ('tienda', 'inicial', 'reloj'): globals()[n]()
