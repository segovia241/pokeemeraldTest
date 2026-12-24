"""probar.py [words] : plays every scene of the remade maps in seconds, without a window. With words, only the scenes whose name holds one.
Photos of what fails go to /tmp/ref/fallo_*.png; --fotos keeps one of every scene."""
import os, sys, time, traceback
from multiprocessing import Pool
from juego import *
from eventos import Mapa, D as DIR
INTRO, PUEBLO, R101, CASA_A, CASA_B, RIVAL = 0x92, 0x50, 0x60, 0x82, 0x8C, 0x8D; RESCATE, AVENTURA = 0x52, 0x74; DEX = 0x861
SIN_CAMION = {0x51: 1, 0x2F0: 1, 0x2F2: 1, 0x2F3: 1, 0x2F9: 1, 0x2FA: 1}
MAMA, GEMELA = 4, 1; L = Mapa('LittlerootTown'); E = L.E; R1 = Mapa('Route101'); SUR, NOR = R1.E['union sur'], R1.E['union norte']; G = None; BASE = open(AQUI + '/base.sav', 'rb').read()
LADO = dict(up='U', down='D', left='L', right='R')
def pon(m, x, y, chica=0, pueblo=4, rescate=1, vs={}, fs={}):
    G.carga(partida(BASE, *mapa(m), x, y, chica, {INTRO: 7, PUEBLO: pueblo, R101: 3, CASA_A: 2, CASA_B: 2, RIVAL: 2, **vs}, {**SIN_CAMION, RESCATE: rescate, AVENTURA: int(pueblo == 4), **fs}))
def es(a, b, que): 
    if a != b: raise Fallo(f'{que}: {a}, se esperaba {b}')
def ir(meta, m=L, evita=()):
    """walks to the cell, going round whoever is in the way"""
    ultimo = None
    for _ in range(300):
        p = G.donde()[1]
        if p == tuple(meta): return
        gente = {o[0] for o in (G.objeto(i) for i in range(1, 20)) if o}; w = m.camino(p, {tuple(meta)}, (gente | set(map(tuple, evita))) - {tuple(meta)})
        if w is None: G.run(30); ultimo = gente; continue
        G.paso(LADO[w[0]])
        if not G.libre(): return
    raise Fallo(f'no llega a {meta}, se queda en {G.donde()}, estorban {ultimo}')
def cruza(d, m):
    """one step over a seam: another map, and the player never loses control"""
    a = G.donde()[0]; G.run(4, K[d]); n = 0
    while G.donde()[0] == a and n < 40: G.run(1, K[d]); n += 1
    es(G.donde()[0], mapa(m), 'mapa')
    for _ in range(30):
        G.run()
        if not G.en_mapa() or G.e.emu_r8(G.S['gPaletteFade'] + 7) & 0x80: raise Fallo('hay fundido')
def costura(m0, xy, d, m1):
    """after crossing, tiles and palettes are what the map loads by itself"""
    leer = lambda: (bytes(G.e.emu_r8(0x06000000 + i) for i in range(0x8000)), [G.e.emu_r16(0x05000000 + 2 * i) for i in range(13 * 16)])
    pon(m0, *xy); cruza(d, m1); G.run(200); p = G.donde()[1]; a = leer(); pon(m1, *p); G.run(200); b = leer()
    d_ = {'LittlerootTown': 'littleroot', 'Route101': 'route101', 'OldaleTown': 'oldale'}[m1]; usa = {v & 1023 for q in ('primary', 'secondary') for v in np.fromfile(f'{RAIZ}/data/tilesets/{q}/kuronia_{d_}/metatiles.bin', '<u2').tolist()}
    t = {i // 32 for i in range(0x8000) if a[0][i] != b[0][i]} & usa; q = [i for i in range(208) if i % 16 and max(abs((a[1][i] >> k & 31) - (b[1][i] >> k & 31)) for k in (0, 5, 10)) > 2]
    if len(t) > 45 or q: raise Fallo(f'{len(t)} tiles distintos {sorted(t)[:8]}, colores {q[:8]}')
def vista(m0, xy, d, m1):
    """a few steps past the seam, the tilemaps on screen are the ones drawn on arrival by warp"""
    for n in (0, 2, 4):
        pon(m0, *xy, fs={0x4000: 0}); cruza(d, m1); [G.paso(d) for _ in range(n)]; G.run(240); p = G.donde()[1]; a = G.foto(); pon(m1, *p); G.run(240); b = G.foto()
        a, b = (np.asarray(i.convert('RGB')).astype(int) for i in (a, b)); dif = (np.abs(a - b).max(-1) > 24); dif[56:112, 88:152] = 0
        if dif.mean() > .06: raise Fallo(f'{n} pasos tras la union la pantalla difiere {dif.mean():.0%}')
def cambia_mapa(d, m, n=3):
    a = G.donde()[0]
    for _ in range(n):
        G.paso(d)
        for _ in range(200):
            if G.donde()[0] != a and G.libre(): break
            G.run()
        if G.donde()[0] != a: break
    G.run(30); es(G.donde()[0], mapa(m), 'mapa')
def zapatillas(n, chica):
    c = tuple(E['zapatillas']['casillas'][n]); t = [v for v in E['zapatillas']['casillas'].values() if tuple(v) != c]
    if n in '01': pon('Route101', *SUR[int(n)], chica, 3); cruza('D', 'LittlerootTown')
    else: pon('LittlerootTown_ProfessorBirchsLab', 10, 11, chica, 3); cambia_mapa('D', 'LittlerootTown')
    ir(c, evita=t); es(G.donde()[1], c, 'casilla'); malas = set(); visto = []
    def mira():
        m = G.objeto(MAMA)
        if m:
            visto.append(m)
            if m[0] not in L.libre | L.salidas: malas.add(m[0])
    G.habla(12000, mira); es(malas, set(), 'mama pisa'); es(G.var(PUEBLO), 4, 'estado'); es(G.objeto(MAMA), None, 'mama al final'); es(G.donde()[1], c, 'jugador')
    j = min(abs(m[0][0] - c[0]) + abs(m[0][1] - c[1]) for m in visto); es(j, 1, 'distancia de mama')
def camion(chica):
    pon('InsideOfTruck', 1, 2, chica, 0, 0, {INTRO: 0, CASA_A: 0, CASA_B: 0, RIVAL: 0}, {0x2F0: 1, 0x2F9: 0, 0x2FA: 0, 0x2F2: 0, 0x2F3: 0})
    for _ in range(6):
        G.paso('R')
        if not G.libre(): break
        if G.donde()[0] == mapa('LittlerootTown'): break
    for _ in range(12000):
        G.run(1, K['A'] if _ % 10 < 2 else 0)
        if G.donde()[0] == mapa('LittlerootTown_%sHouse_1F' % ('Mays' if chica else 'Brendans')): break
    else: raise Fallo(f'no entra en casa: {G.donde()}')
    es(G.var(INTRO) >= 3, True, 'entro en casa')
def gemela(i):
    pon('Route101', *SUR[i], 0, 0, 0); cruza('D', 'LittlerootTown'); c = tuple(E['disparadores'][('gemela izq', 'gemela der')[i]]); ir((c[0], c[1] - 1)); a = G.objeto(GEMELA); G.paso('D'); G.habla(); G.run(20)
    es(G.donde()[1], (c[0], c[1] + 1), 'empujado a'); es(G.objeto(GEMELA), a, 'la gemela vuelve')
def ayuda():
    pon('Route101', *SUR[1], 0, 1, 0); cruza('D', 'LittlerootTown'); c = E['disparadores']['gemela pide ayuda']; ir((c[0], c[1] - 1)); G.paso('D'); G.habla(); es(G.var(PUEBLO), 2, 'estado')
def puerta(k, dentro):
    x, y = E['puertas'][k]; pon('LittlerootTown', x, y + 1); cambia_mapa('U', dentro); cambia_mapa('D', 'LittlerootTown'); es(G.donde()[1], (x, y + 1), 'sale a')
def norte(i):
    x, y = E['union norte'][i]; pon('LittlerootTown', x, y); cruza('U', 'Route101'); es(list(G.donde()[1]), SUR[i], 'sale a'); cruza('D', 'LittlerootTown'); es(G.donde()[1], (x, y), 'vuelve a')
def letrero(k):
    x, y = E['letreros'][k]; pon('LittlerootTown', x, y + 1); G.run(4, K['U']); G.run(20); G.run(3, K['A']); G.run(10)
    if G.libre(): raise Fallo('no dice nada')
    G.habla()
def mama_en_puerta(chica):
    """talking to her at the door, before going north"""
    pon('LittlerootTown_ProfessorBirchsLab', 10, 11, chica, 3); cambia_mapa('D', 'LittlerootTown'); x, y = E['puertas']['casa de Aura' if chica else 'casa de Bruno']
    ir((x, y + 2), evita=E['zapatillas']['casillas'].values()); G.run(4, K['U']); G.run(20); G.run(3, K['A']); G.run(10); G.habla(12000); es(G.var(PUEBLO), 4, 'estado')
ABEDUL, ZIG, REPEL = 2, 4, 0x21
def rescate(i, chica):
    """the whole first scene of Route 101, to the laboratory"""
    x, y = E['union norte'][i]; pon('LittlerootTown', x, y, chica, 2, 0, {R101: 0, INTRO: 7}, {0x860: 0, 0x2D0: 0, 0x2EE: 0, 0x2BC: 0, 0x381: 1, 0x3DF: 1}); cruza('U', 'Route101')
    for _ in range(12):
        G.paso('U')
        if not G.libre(): break
    if not G.objeto(ABEDUL): raise Fallo('Abedul no esta')
    malas = set(); z = R1.E['rescate']
    def mira():
        for k in (ABEDUL, ZIG):
            m = G.objeto(k)
            if m and m[0] not in R1.libre: malas.add((k, m[0]))
    G.habla(6000, mira); es(malas, set(), 'pisan'); es(G.var(R101), 2, 'estado'); es([list(G.objeto(k)[0]) for k in (ABEDUL, ZIG)], [z['Abedul acaba en'], z['Zigzagoon acaba en']], 'acaban en'); es(G.donde()[1], (SUR[i][0], R1.E['disparadores'][f'rescate {i}'][1] - 4), 'jugador')
    for d, n, v in (('D', 3, -1), ('U', 9, 1)):                      # nobody leaves before helping
        for _ in range(n):
            p = G.donde()[1]; G.paso(d)
            if not G.libre(): G.habla(); break
        else: raise Fallo('se puede ir hacia ' + d)
        es(G.donde()[0], mapa('Route101'), 'mapa')
    x, y = R1.E['objetos']['mochila']; ir((x, y + 1), R1); G.run(4, K['U']); G.run(20)
    for _ in range(40000):
        G.run(1, K['A'] if _ % 12 < 2 else 0)
        if G.donde()[0] == mapa('LittlerootTown_ProfessorBirchsLab'): break
    else: raise Fallo('no termina el rescate')
    es(G.var(R101), 3, 'estado')
def recorre(sube):
    a, b = (SUR[0], NOR[0]) if sube else (NOR[0], SUR[0]); pon('Route101', a[0], a[1], vs={REPEL: 250}); n = 0; hierba = 0
    if sube: ir(b, R1); cruza('U', 'OldaleTown')
    else:
        r = R1.E['repisa']; ir((r[0], r[1] - 1), R1); G.paso('D'); G.run(60); es(G.donde()[1], (r[0], r[1] + 1), 'salta a'); G.paso('U'); G.run(20); es(G.donde()[1], (r[0], r[1] + 1), 'la repisa no se sube'); ir(b, R1); cruza('D', 'LittlerootTown')
def letrero_ruta(k):
    x, y = R1.E['letreros'][k]; pon('Route101', x, y + 1); G.run(4, K['U']); G.run(20); G.run(3, K['A']); G.run(10)
    if G.libre(): raise Fallo('no dice nada')
    G.habla()
T = {}
for i in (0, 1):
    for c in (0, 1): T[f'ruta 101 rescate {i} {"chica" if c else "chico"}'] = (rescate, i, c)
T['ruta 101 subir'] = (recorre, True); T['ruta 101 bajar por la repisa'] = (recorre, False)
for k in R1.E['letreros']: T['ruta 101 letrero ' + k] = (letrero_ruta, k)
for q in E['zapatillas']['casillas']:
    for c in (0, 1): T[f'zapatillas {q} {"chica" if c else "chico"}'] = (zapatillas, q, c)
for c in (0, 1): T[f'camion {"chica" if c else "chico"}'] = (camion, c); T[f'zapatillas en la puerta {"chica" if c else "chico"}'] = (mama_en_puerta, c)
for i in (0, 1): T[f'gemela {i}'] = (gemela, i); T[f'salida norte {i}'] = (norte, i)
T['gemela pide ayuda'] = (ayuda,)
for k, d in (('casa de Aura', 'LittlerootTown_MaysHouse_1F'), ('casa de Bruno', 'LittlerootTown_BrendansHouse_1F'), ('laboratorio', 'LittlerootTown_ProfessorBirchsLab')): T['puerta ' + k] = (puerta, k, d)
for k in E['letreros']: T['letrero ' + k] = (letrero, k)
O1 = Mapa('OldaleTown')
for n, q in (('villa a ruta', ('LittlerootTown', E['union norte'][0], 'U', 'Route101')), ('ruta a villa', ('Route101', SUR[1], 'D', 'LittlerootTown')), ('ruta a escaso', ('Route101', NOR[0], 'U', 'OldaleTown')), ('escaso a ruta', ('OldaleTown', O1.E['union sur'][1], 'D', 'Route101'))): T['union ' + n] = (costura, *q); T['vista ' + n] = (vista, *q)
def puerta_escaso(i, dentro):
    x, y = [(w['x'], w['y']) for w in O1.j['warp_events']][i]; pon('OldaleTown', x, y + 1); cambia_mapa('U', dentro); cambia_mapa('D', 'OldaleTown'); es(G.donde()[1], (x, y + 1), 'sale a')
for i, d in enumerate(('House1', 'House2', 'PokemonCenter_1F', 'Mart')): T['escaso puerta ' + d] = (puerta_escaso, i, 'OldaleTown_' + d)
def habla_con(m, x, y, d, que=None):
    """stands on (x, y), faces d and talks: somebody or something has to answer"""
    pon(m, x, y); G.run(4, K[d]); G.run(20); G.run(3, K['A']); G.run(10)
    if G.libre(): raise Fallo('no contesta')
    G.habla()
def curar():
    """the nurse heals the party: a photo of the machine at work is kept"""
    pon('OldaleTown_PokemonCenter_1F', 7, 4); G.run(4, K['U']); G.run(20); n = 0
    for i in range(2400):
        G.run(1, K['A'] if i % 16 < 2 and i < 700 else K['B'] if i % 16 < 2 else 0)
        if i in (330, 420, 520, 620): G.foto().save(f'/tmp/ref/curar_{i}.png')
        n = n + 1 if G.libre() else 0
        if n > 60 and i > 700: return
    raise Fallo('no termina')
def escalera(x):
    pon('OldaleTown_PokemonCenter_1F', x, 3); cambia_mapa('U', 'OldaleTown_PokemonCenter_2F'); G.run(60); G.foto().save('/tmp/ref/piso2.png'); G.paso('R'); es(G.libre(), True, 'control arriba')
    cambia_mapa('L', 'OldaleTown_PokemonCenter_1F'); G.run(60); es(G.libre(), True, 'control abajo'); es(G.donde()[1], (1, 3), 'baja a')
def salir(m, x, y, i):
    pon(m, x, y - 1); cambia_mapa('D', 'OldaleTown'); q = O1.j['warp_events'][i]; es(G.donde()[1], (q['x'], q['y'] + 1), 'sale a')
C1, T1, H1, H2 = ('OldaleTown_' + k for k in ('PokemonCenter_1F', 'Mart', 'House1', 'House2'))
for n, q in (('caballero', (C1, 3, 6, 'U')), ('chico', (C1, 11, 8, 'U')), ('chica', (C1, 3, 8, 'U')), ('estante centro', (C1, 0, 7, 'U')), ('libreros nuevos', (C1, 12, 3, 'U')), ('vendedor', (T1, 1, 4, 'U')), ('chica tienda', (T1, 5, 6, 'U')), ('chico tienda', (T1, 10, 4, 'U')), ('estante tienda', (T1, 7, 2, 'U')), ('mesa tienda', (T1, 8, 7, 'U')),
             ('madre', (H2, 4, 5, 'U')), ('hijo', (H2, 7, 5, 'U')), ('libros azul', (H2, 1, 3, 'U')), ('basurero', (H1, 5, 2, 'U'))): T['escaso interior ' + n] = (habla_con, *q)
def centro_viejo():
    """healing ends in the Centers that are still Emerald's too"""
    pon('PetalburgCity_PokemonCenter_1F', 7, 4); G.run(4, K['U']); G.run(20); n = 0
    for i in range(2400):
        G.run(1, K['A'] if i % 16 < 2 and i < 700 else K['B'] if i % 16 < 2 else 0); n = n + 1 if G.libre() else 0
        if n > 60 and i > 700: return
    raise Fallo('no termina')
T['curar en Ciudad Petalia'] = (centro_viejo,)
T['escaso interior curar'] = (curar,);
for x in (1, 2): T[f'escaso interior escalera {x}'] = (escalera, x)
for i, (m, c) in enumerate(((H1, ((5, 8), (6, 8))), (H2, ((3, 8), (4, 8))), (C1, ((6, 8), (7, 8))), (T1, ((3, 7), (4, 7))))):
    for x, y in c: T[f'escaso interior salir {m[11:]} {x}'] = (salir, m, x, y, i)
def pausa():
    """the pause menu, open for sure"""
    G.run(60); G.run(4, K['START']); G.run(90)
    if not G.e.emu_r32(G.S['sPause']): raise Fallo('el menu de pausa no se abre')
def cajas(m, x, y):
    """SELECT on the pause menu opens the boxes; B goes back to the menu and to the map"""
    pon(m, x, y, fs={DEX: 1}); pausa(); G.run(4, K['SEL']); G.run(200); es(G.en_mapa(), False, 'sigue en el mapa'); G.run(4, K['B']); G.run(200); es((G.en_mapa(), G.libre()), (True, False), 'de vuelta en el menu')
    G.run(4, K['B']); G.run(60); es((G.libre(), G.donde()[1]), (True, (x, y)), 'de vuelta en el mapa'); es(any(G.paso(d) and G.donde()[1] != (x, y) for d in 'UDLR'), True, 'camina')
for n, q in (('pueblo', ('OldaleTown', 18, 23)), ('ruta', ('Route101', 18, 4)), ('centro', ('OldaleTown_PokemonCenter_1F', 7, 6)), ('casa', ('LittlerootTown_BrendansHouse_1F', 8, 6))): T['cajas desde ' + n] = (cajas, *q)
def cajas_no(m, x, y, dex=1):
    """there SELECT does nothing: the menu stays"""
    pon(m, x, y, fs={DEX: dex}); pausa(); G.run(4, K['SEL']); G.run(200); es((G.en_mapa(), G.libre()), (True, False), 'el menu sigue'); G.foto().save(f'/tmp/ref/cajas_no_{m}_{dex}.png')
    G.run(4, K['B']); G.run(60); es(G.libre(), True, 'control')
for n, q in (('gimnasio', ('RustboroCity_Gym', 5, 18)), ('alto mando', ('EverGrandeCity_Hall1', 5, 8)), ('pueblo sin pokedex', ('OldaleTown', 18, 23, 0))): T['cajas cerradas en ' + n] = (cajas_no, *q)
for n, q in (('cueva', ('GraniteCave_1F', 38, 11)), ('vestibulo de la liga', ('EverGrandeCity_PokemonLeague_1F', 9, 9))): T['cajas desde ' + n] = (cajas, *q)
def cajas_desafio(m, x, y):
    """shut while a Battle Frontier challenge is under way (frontier.challengeStatus, 0xCA8 of the second save block), open again after it"""
    pon(m, x, y, fs={DEX: 1}); d = G.e.emu_r32(G.S['gSaveBlock2Ptr']) + 0xCA8
    for v, dentro in ((1, True), (2, True), (0, False)):
        G.e.emu_w8(d, v); pausa(); G.run(4, K['SEL']); G.run(200); es(G.en_mapa(), dentro, f'con el desafio en {v}')
        if dentro: G.run(4, K['B']); G.run(60); es(G.libre(), True, 'control')
T['cajas cerradas en un desafio'] = (cajas_desafio, 'OldaleTown', 18, 23)
def cajas_colina():
    """shut inside Trainer Hill only while its challenge is on"""
    for v in (0, 1):
        pon('TrainerHill_1F', 9, 9, vs={0xD6: v}, fs={DEX: 1}); pausa(); G.run(4, K['SEL']); G.run(200); es(G.en_mapa(), bool(v), f'con el desafio en {v}')
T['cajas cerradas en la Colina Entrenador'] = (cajas_colina,)
def corre(n):
    global G
    t = time.time(); m = ''
    try:
        G = G or Juego(); G.t = 0; T[n][0](*T[n][1:])
    except Exception as e: m = f'{type(e).__name__}: {e}' if not isinstance(e, Fallo) else str(e)
    if G and (m or '--fotos' in sys.argv): os.makedirs('/tmp/ref', exist_ok=True); G.foto(f"/tmp/ref/{'fallo' if m else 'ok'}_{n.replace(' ', '_')}.png")
    return n, m, time.time() - t, G.t / 60 if G else 0
if __name__ == '__main__':
    w = [a for a in sys.argv[1:] if a[0] != '-']; N = [n for n in T if not w or any(a in n for a in w)]; t = time.time(); j = 0; malo = 0
    with Pool(2) as p:
        for n, m, s, g in p.imap_unordered(corre, N): j += g; malo += bool(m); print(f"{'MAL ' if m else 'bien'} {n:32} {s:5.1f} s   {m}", flush=True)
    print(f'{len(N) - malo} de {len(N)} bien en {time.time() - t:.0f} s ({j / 60:.1f} minutos de juego)'); sys.exit(malo > 0)
