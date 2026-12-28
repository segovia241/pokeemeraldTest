"""probar.py [words] : plays every scene of the remade maps in seconds, without a window. With words, only the scenes whose name holds one.
Photos of what fails go to /tmp/ref/fallo_*.png; --fotos keeps one of every scene."""
import subprocess, itertools, json, os, sys, time, traceback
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
    parte = '' if m1 != 'OldaleTown' else '_north' if p[1] <= 15 else '' if p[1] <= 20 else '_south' if p[1] <= 27 else '_gate'      # Oldale's four parts
    d_ = {'LittlerootTown': 'littleroot', 'Route101': 'route101', 'OldaleTown': 'oldale', 'Route103': 'route103', 'Route102': 'route102', 'PetalburgCity': 'petalburg'}[m1] + parte; usa = {v & 1023 for q in ('primary', 'secondary') for v in np.fromfile(f'{RAIZ}/data/tilesets/{q}/kuronia_{d_}/metatiles.bin', '<u2').tolist()}
    t = {i // 32 for i in range(0x8000) if a[0][i] != b[0][i]} & usa; q = [i for i in range(208) if i % 16 and max(abs((a[1][i] >> k & 31) - (b[1][i] >> k & 31)) for k in (0, 5, 10)) > 2]
    if len(t) > 45 or q: raise Fallo(f'{len(t)} tiles distintos {sorted(t)[:8]}, colores {q[:8]}')
def distintos(a, b):
    """pixels that are not the same, nor the same under the shadow of a cloud: those drift"""
    a, b = a.astype(float) + 4, b.astype(float) + 4; q = a / b; k = q.mean(-1, keepdims=True)
    return (np.abs(a - b).max(-1) > 24) & ((np.abs(q / k - 1).max(-1) > .13) | (k[..., 0] < .6) | (k[..., 0] > 1.67))
def vista(m0, xy, d, m1):
    """a few steps past the seam, the tilemaps on screen are the ones drawn on arrival by warp"""
    for n in (0, 2, 4):
        pon(m0, *xy, fs={0x4000: 0}); cruza(d, m1); [G.paso(d) for _ in range(n)]; G.run(240); p = G.donde()[1]; a = G.foto(); pon(m1, *p); G.run(240); b = G.foto()
        a, b = (np.asarray(i.convert('RGB')).astype(int) for i in (a, b)); dif = distintos(a, b); dif[56:112, 88:152] = 0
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
    G.run(90); es(G.var(INTRO) >= 3, True, 'entro en casa')
def gemela(i):
    pon('Route101', *SUR[i], 0, 0, 0); cruza('D', 'LittlerootTown'); c = tuple(E['disparadores'][('gemela izq', 'gemela der')[i]]); ir((c[0], c[1] - 1)); a = G.objeto(GEMELA); G.paso('D'); G.habla(); G.run(20)
    es(G.donde()[1], (c[0], c[1] + 1), 'empujado a'); es(G.objeto(GEMELA), a, 'la gemela vuelve')
def gemela_lejos(i):
    """from the outer cells of the way out the player is drawn to the middle first"""
    pon('Route101', *SUR[i], 0, 0, 0); cruza('D', 'LittlerootTown'); c = tuple(E['disparadores'][('gemela lejos izq', 'gemela lejos der')[i]]); ir((c[0], c[1] - 1)); a = G.objeto(GEMELA); G.paso('D'); G.habla(); G.run(20)
    es(G.donde()[1], (c[0] + (1, -1)[i], c[1] + 1), 'empujado a'); es(G.objeto(GEMELA), a, 'la gemela vuelve')
def ayuda_lejos(i):
    pon('Route101', *SUR[i], 0, 1, 0); cruza('D', 'LittlerootTown'); c = E['disparadores'][('gemela pide ayuda izq', 'gemela pide ayuda der')[i]]; ir((c[0], c[1] - 1)); G.paso('D'); G.habla(); es(G.var(PUEBLO), 2, 'estado')
def ayuda():
    pon('Route101', *SUR[1], 0, 1, 0); cruza('D', 'LittlerootTown'); c = E['disparadores']['gemela pide ayuda']; ir((c[0], c[1] - 1)); G.paso('D'); G.habla(); es(G.var(PUEBLO), 2, 'estado')
def puerta(k, dentro):
    x, y = E['puertas'][k]; pon('LittlerootTown', x, y + 1); cambia_mapa('U', dentro); cambia_mapa('D', 'LittlerootTown'); es(G.donde()[1], (x, y + 1), 'sale a')
def norte(i):
    x, y = E['union norte'][i]; pon('LittlerootTown', x, y); cruza('U', 'Route101'); es(list(G.donde()[1]), SUR[i], 'sale a'); cruza('D', 'LittlerootTown'); es(G.donde()[1], (x, y), 'vuelve a')
def letrero(k):
    x, y = E['letreros'][k]; (a, b), d = next(((x - a, y - b), d) for d, (a, b) in VEC.items() if (x - a, y - b) in L.libre)
    pon('LittlerootTown', a, b); G.run(4, K[d]); G.run(20); G.run(3, K['A']); G.run(10)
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
    for d, n, v in (('D', 7, -1), ('U', 9, 1)):                      # nobody leaves before helping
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
def rescate_lejos(i, x1):
    """the other cells of the entrance start the same scene, from the way in the middle"""
    x, y = R1.E['disparadores'][f'rescate {i}']; pon('Route101', x, y + 1, 0, 2, 0, {R101: 1, INTRO: 7}, {0x860: 0, 0x2D0: 0, 0x2EE: 0, 0x2BC: 0, 0x381: 1, 0x3DF: 1}); G.paso('U'); malas = set()
    def mira():
        p = G.donde()[1]
        if p not in R1.libre: malas.add(p)
    G.habla(6000, mira); es(malas, set(), 'pisa'); es(G.var(R101), 2, 'estado'); es(G.donde()[1], (x1, y - 4), 'jugador')
def cerrado():
    """while Birch waits, no cell leads out of the clearing without a trigger"""
    t = {tuple(v) for k, v in R1.E['disparadores'].items() if k.startswith('no salir')}
    for fin in (*SUR, *NOR, (20, 13), (10, 14)): es(R1.camino((15, 20), {tuple(fin)}, t), None, f'se escapa a {fin}')
def tramos(baja):
    """through Oldale from end to end: at every change of tilesets the screen is the one a warp draws"""
    a, b = ((22, 1), (18, 32)) if baja else ((18, 32), (22, 1)); pon('OldaleTown', *a, fs={0x4000: 0}); d = 'D' if baja else 'U'
    for y in ((16, 21, 28, 31) if baja else (26, 19, 14, 3)):
        w = O1.camino(G.donde()[1], {(x, y) for x in range(38)} & O1.libre, {tuple(v) for v in O1.E['objetos'].values()}); assert w, y
        for k in w: G.paso(LADO[k])
        G.run(240); p = G.donde()[1]; es(p[1], y, 'fila'); A = np.asarray(G.foto().convert('RGB')).astype(int); G.foto().save(f'/tmp/ref/tramo_{d}{y}.png')
        F.setdefault((baja, y), (p, A))
    for (q, y), (p, A) in F.items():
        if q != baja: continue
        pon('OldaleTown', *p, fs={0x4000: 0}); G.run(240); B = np.asarray(G.foto().convert('RGB')).astype(int); dif = distintos(A, B); dif[32:112, 80:160] = 0
        if dif.mean() > .06: raise Fallo(f'en la fila {y} la pantalla difiere {dif.mean():.0%}')
F = {}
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
for i, x1 in ((2, 14), (3, 14), (4, 16), (5, 16)): T[f'ruta 101 rescate desde otra casilla {i}'] = (rescate_lejos, i, x1)
T['ruta 101 rescate cerrado'] = (cerrado,); T['escaso tramos hacia el sur'] = (tramos, True); T['escaso tramos hacia el norte'] = (tramos, False)
T['ruta 101 subir'] = (recorre, True); T['ruta 101 bajar por la repisa'] = (recorre, False)
for k in R1.E['letreros']: T['ruta 101 letrero ' + k] = (letrero_ruta, k)
for q in E['zapatillas']['casillas']:
    for c in (0, 1): T[f'zapatillas {q} {"chica" if c else "chico"}'] = (zapatillas, q, c)
for c in (0, 1): T[f'camion {"chica" if c else "chico"}'] = (camion, c); T[f'zapatillas en la puerta {"chica" if c else "chico"}'] = (mama_en_puerta, c)
for i in (0, 1): T[f'gemela {i}'] = (gemela, i); T[f'salida norte {i}'] = (norte, i)
T['gemela pide ayuda'] = (ayuda,)
for i in (0, 1): T[f'gemela lejos {i}'] = (gemela_lejos, i); T[f'gemela pide ayuda lejos {i}'] = (ayuda_lejos, i)
for k, d in (('casa de Aura', 'LittlerootTown_MaysHouse_1F'), ('casa de Bruno', 'LittlerootTown_BrendansHouse_1F'), ('laboratorio', 'LittlerootTown_ProfessorBirchsLab')): T['puerta ' + k] = (puerta, k, d)
for k in E['letreros']: T['letrero ' + k] = (letrero, k)
O1 = Mapa('OldaleTown')
for n, q in (('villa a ruta', ('LittlerootTown', E['union norte'][0], 'U', 'Route101')), ('ruta a villa', ('Route101', SUR[1], 'D', 'LittlerootTown')), ('ruta a escaso', ('Route101', NOR[0], 'U', 'OldaleTown')), ('escaso a ruta', ('OldaleTown', O1.E['union sur'][1], 'D', 'Route101'))): T['union ' + n] = (costura, *q); T['vista ' + n] = (vista, *q)
def puerta_escaso(i, dentro):
    x, y = [(w['x'], w['y']) for w in O1.j['warp_events']][i]; pon('OldaleTown', x, y + 1); cambia_mapa('U', dentro); cambia_mapa('D', 'OldaleTown'); es(G.donde()[1], (x, y + 1), 'sale a')
for i, d in enumerate(('House1', 'House2', 'PokemonCenter_1F')): T['escaso puerta ' + d] = (puerta_escaso, i, 'OldaleTown_' + d)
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
def salir(m, x, y, i):
    pon(m, x, y - 1); cambia_mapa('D', 'OldaleTown'); q = O1.j['warp_events'][i]; es(G.donde()[1], (q['x'], q['y'] + 1), 'sale a')
C1, T1, H1, H2 = ('OldaleTown_' + k for k in ('PokemonCenter_1F', 'Mart', 'House1', 'House2'))
for n, q in (('caballero', (C1, 3, 6, 'U')), ('chico', (C1, 12, 7, 'U')), ('chica', (C1, 3, 8, 'U')), ('estante centro', (C1, 0, 3, 'U')), ('vitrina centro', (C1, 18, 4, 'U')), ('estante tienda centro', (C1, 14, 7, 'U')), ('vendedor', (T1, 1, 4, 'U')), ('chica tienda', (T1, 5, 6, 'U')), ('chico tienda', (T1, 10, 4, 'U')), ('estante tienda', (T1, 7, 2, 'U')), ('mesa tienda', (T1, 8, 7, 'U')),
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
for i, (m, c) in enumerate(((H1, ((5, 8), (6, 8))), (H2, ((3, 8), (4, 8))), (C1, ((6, 8), (7, 8))))):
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
R3 = Mapa('Route103'); HR, HB, LIGA = 0x2D3, 0x382, 0x864; O3 = R3.E['objetos']; REP = {(x, 17) for x in range(21, 26)}
for n, q in (('escaso a 103', ('OldaleTown', O1.E['union norte'][0], 'U', 'Route103')), ('103 a escaso', ('Route103', R3.E['union sur'][1], 'D', 'OldaleTown'))): T['union ' + n] = (costura, *q); T['vista ' + n] = (vista, *q)
def combate(cada=None, tope=70000, entero=True):
    """A until the battle and its talk are over. In the "set" style, so that nobody asks to change the Pokemon"""
    n = 0; hubo = False; o = G.e.emu_r32(G.S['gSaveBlock2Ptr']) + 0x15; G.e.emu_w8(o, G.e.emu_r8(o) | 2)
    for i in range(tope):
        G.run(1, K['A'] if i % 14 < 2 and not (hubo and G.en_mapa() and G.libre()) else 0)
        cada and cada(); hubo |= not G.en_mapa()
        if hubo and not entero: return
        n = n + 1 if hubo and G.libre() else 0
        if n > 30: return
    raise Fallo('el combate no termina' if hubo else 'no hay combate')
def rival(d, chica):
    """the rival's scene from each side: battle, jump down the ledge and away"""
    x, y = O3['rival']; a, b = VEC[d]; pon('Route103', x - a, y - b, chica, vs={0x4023: 0, 0x4084: 3}, fs={HR: 0, 0x4000: 0}); es(G.objeto(2)[0], (x, y), 'el rival'); G.run(4, K[d]); G.run(20); G.run(3, K['A']); malas = set(); paso = []
    def mira():
        m = G.objeto(2)
        if m and G.en_mapa():
            if m[0] not in paso: paso.append(m[0])
            if m[0] not in R3.libre | REP or m[0] == G.donde()[1]: malas.add(m[0])
            if len(paso) == 5: G.foto().save(f'/tmp/ref/rival_{d}{chica}.png')
    combate(mira); es(malas, set(), 'pisa'); es((G.objeto(2), G.var(0x4084), G.var(0x40C7)), (None, 4, 1), 'estado'); es(any(p[1] == 18 for p in paso), True, 'salta la repisa')
for d in 'LRDU':
    if (O3['rival'][0] - VEC[d][0], O3['rival'][1] - VEC[d][1]) in R3.libre:
        for c in (0, 1): T[f'ruta 103 rival {d} {"chica" if c else "chico"}'] = (rival, d, c)
def cerca(k, m=R3, agua=False):
    x, y = m.E['objetos'][k]; return next(((x - a, y - b), d) for d, (a, b) in VEC.items() if (x - a, y - b) in m.libre)
def gente(k, fs={}, vs={}, R3=R3):
    (x, y), d = cerca(k, R3); pon(R3.n, x, y, vs=vs, fs=fs); G.run(30); n = list(R3.E['objetos']).index(k) + 1; m = G.objeto(n)[0]; dd = next((q for q, (a, b) in VEC.items() if (x + a, y + b) == m), None)
    if dd is None: return ir_y_hablar(n, R3)
    G.run(4, K[dd]); G.run(20); G.run(3, K['A']); G.run(10)
    if G.libre():
        if G.objeto(n)[0] != m: return ir_y_hablar(n, R3)                    # he walks about and left just before the button: go after him
        raise Fallo('no contesta')
    G.habla()
def ir_y_hablar(n, R3=R3):
    for _ in range(40):
        m = G.objeto(n)[0]; p = G.donde()[1]; d = next((q for q, (a, b) in VEC.items() if (p[0] + a, p[1] + b) == m), None)
        if d: G.run(4, K[d]); G.run(12); G.run(3, K['A']); G.run(10)
        if not G.libre(): return G.habla()
        w = R3.camino(p, {(m[0] - a, m[1] - b) for a, b in VEC.values()} & R3.libre, {m})
        if w: G.paso(LADO[w[0]])
        else: G.run(20)
    raise Fallo('no lo alcanza')
for k in ('hombre del atajo', 'chico', 'Taillow', 'Zigzagoon', 'Wingull', 'Poochyena'): T['ruta 103 habla ' + k] = (gente, k)
def pasea(k, fs, vs):
    x, y = O3[k]; pon('Route103', x, y + 1, vs=vs, fs=fs); ir_y_hablar(list(O3).index(k) + 1)
T['ruta 103 habla Abedul'] = (pasea, 'Abedul', {HB: 0}, {0x4049: 4, 0x4085: 2}); T['ruta 103 habla chico'] = (pasea, 'chico', {}, {})
def entrenador(k, x, y, ruta, m='Route103'):
    """walks into the sight of a trainer: the battle starts and ends"""
    pon(m, x, y, fs={i: 1 for i in range(0x867, 0x86F)})                     # with the badges the first of the party obeys and does not fall asleep
    for d in ruta:
        if not G.libre(): break
        G.paso(d)
    for _ in range(900):
        if not G.libre(): break
        G.run()
    else: raise Fallo('no lo ve')
    combate(entero=k not in ('Daisy', 'Andrew'))                             # theirs can faint the first of the party, and nobody chooses another here
for k, dx, dy, ruta in (('Daisy', 1, -1, 'L'), ('Amy', -1, -1, 'R'), ('Miguel', 1, -3, 'L'), ('Rhett', -3, 1, 'U'), ('Marcos', 1, 2, 'L'), ('Andrew', 0, -1, '')): T['ruta 103 combate ' + k] = (entrenador, k, O3[k][0] + dx, O3[k][1] + dy, ruta)
def objeto_103(k, f, m=R3):
    (x, y), d = cerca(k, m); pon(m.n, x, y, fs={f: 0}); G.run(4, K[d]); G.run(20); G.run(3, K['A']); G.run(10); G.habla(); es(G.objeto(list(m.E['objetos']).index(k) + 1), None, 'recogido')
T['ruta 103 objeto Especial X'] = (objeto_103, 'Especial X', 0x45A); T['ruta 103 objeto Mas PP'] = (objeto_103, 'Mas PP', 0x471)
def bayas(k, m=R3):
    (x, y), d = cerca(k, m); pon(m.n, x, y); G.run(4, K[d]); G.run(20); G.run(3, K['A']); G.run(10)
    if G.libre(): raise Fallo('no contesta')
    G.habla()
for k in ('baya 1', 'baya 2', 'baya 3'): T['ruta 103 ' + k] = (bayas, k)
for k, (x, y) in R3.E['letreros'].items(): T['ruta 103 letrero ' + k] = (habla_con, 'Route103', x, y + 1, 'U')
def repisa_103():
    x, y = R3.E['repisa']; pon('Route103', x, y - 1, vs={REPEL: 250}); G.paso('D'); G.run(60); es(G.donde()[1], (x, y + 1), 'salta a'); G.paso('U'); G.run(20); es(G.donde()[1], (x, y + 1), 'no se sube')
T['ruta 103 repisa'] = (repisa_103,)
def ruta_110(i):
    x, y = R3.E['puertas'][f'ruta 110 {i}']; pon('Route103', x - 1, y, vs={REPEL: 250}); G.paso('R'); cambia_mapa('R', 'Route110'); G.foto().save(f'/tmp/ref/r110_{i}.png'); a = G.donde()[1]; es(a, (7, 67 + i), 'llega a'); G.paso('R'); es(G.donde()[1], (8, a[1]), 'camina'); G.paso('L'); cambia_mapa('L', 'Route103'); es(G.donde()[1], (x, y), 'vuelve a')
for i in (1, 2, 3, 4): T[f'ruta 103 a ruta 110 {i}'] = (ruta_110, i)
def desde_67(): pon('Route110', 7, 67, vs={REPEL: 250}); cambia_mapa('L', 'Route103'); es(G.donde()[1], tuple(R3.E['puertas']['ruta 110 1']), 'llega a')
T['ruta 110 fila 67'] = (desde_67,)
# --- Route 102: the lily pond
R2 = Mapa('Route102'); O2 = R2.E['objetos']
for n, q in (('escaso a 102', ('OldaleTown', O1.E['union oeste'][0], 'L', 'Route102')), ('102 a escaso', ('Route102', R2.E['union este'][1], 'R', 'OldaleTown'))): T['union ' + n] = (costura, *q); T['vista ' + n] = (vista, *q)
for k in ('nino', 'chico', 'Zigzagoon', 'Taillow', 'Wurmple', 'Poochyena'): T['ruta 102 habla ' + k] = (gente, k, {}, {}, R2)
for k, dx, dy, ruta in (('Calvin', 2, -1, 'D'), ('Rick', 2, 1, 'U'), ('Tiana', 0, 3, 'U'), ('Allen', -2, -1, 'D')): T['ruta 102 combate ' + k] = (entrenador, k, O2[k][0] + dx, O2[k][1] + dy, ruta, 'Route102')
T['ruta 102 objeto Pocion'] = (objeto_103, 'Pocion', 0x3E8, R2)
for k in ('baya 1', 'baya 2'): T['ruta 102 ' + k] = (bayas, k, R2)
for k, (x, y) in R2.E['letreros'].items(): T['ruta 102 letrero ' + k] = (habla_con, 'Route102', x, y + 1, 'U')
def escalera_102(k):
    """down the steps and up again; the rock beside them is shut"""
    x, y = R2.E['escaleras'][k]; pon('Route102', x, y, vs={REPEL: 250})
    for _ in range(4): G.paso('D')
    es(G.donde()[1], (x, y + 4), 'baja a')
    for _ in range(4): G.paso('U')
    es(G.donde()[1], (x, y), 'sube a')
for k in ('oeste', 'norte'): T['ruta 102 escalera ' + k] = (escalera_102, k)
def cruza_102():
    """the whole route on foot, from Oldale to Petalburg's side"""
    pon('Route102', 58, 15, vs={REPEL: 250}, fs={i: 1 for i in range(0x500, 0x500 + 900)}); p = G.donde()[1]
    for _ in range(300):
        p = G.donde()[1]
        if p == (1, 12): return
        g = {o[0] for o in (G.objeto(i) for i in range(1, 26)) if o}; w = R2.camino(p, {(1, 12)}, g - {(1, 12)})
        if w: G.paso(LADO[w[0]])
        else: G.run(20)
    raise Fallo(f'se queda en {p}')
T['ruta 102 entera'] = (cruza_102,)
# --- Petalburg City
P1 = Mapa('PetalburgCity'); OP = P1.E['objetos']; CIUDAD, SCOTT = 0x4057, 0x40C9      # VAR_PETALBURG_CITY_STATE, VAR_SCOTT_PETALBURG_ENCOUNTER
VP = {REPEL: 250, CIUDAD: 1, SCOTT: 1}
for n, q in (('petalia a 102', ('PetalburgCity', P1.E['union este'][1], 'R', 'Route102')), ('102 a petalia', ('Route102', R2.E['union oeste'][0], 'L', 'PetalburgCity'))): T['union ' + n] = (costura, *q); T['vista ' + n] = (vista, *q)
def puerta_petalia(k, dentro):
    x, y = P1.E['puertas'][k]; pon('PetalburgCity', x, y + 1, vs=VP); cambia_mapa('U', 'PetalburgCity_' + dentro); cambia_mapa('D', 'PetalburgCity'); es(G.donde()[1], (x, y + 1), 'sale a')
for k, d in (('casa 1', 'House1'), ('casa de Blasco', 'WallysHouse'), ('gimnasio', 'Gym'), ('centro', 'PokemonCenter_1F'), ('casa 2', 'House2')): T['petalia puerta ' + k] = (puerta_petalia, k, d)
def ruta_104(i):
    """to Route 104 and back, by each row of the way"""
    x, y = P1.E['puertas'][f'ruta 104 {i}']; pon('PetalburgCity', x + 1, y, vs=VP); cambia_mapa('L', 'Route104'); G.run(60); G.foto().save(f'/tmp/ref/r104_{i}.png'); a = G.donde()[1]; es(a, (40, 67 + i), 'llega a'); G.paso('L'); es(G.donde()[1], (39, a[1]), 'camina'); G.paso('R'); cambia_mapa('R', 'PetalburgCity'); es(G.donde()[1], (7, 9 + i), 'vuelve a')
for i in (1, 2, 3, 4): T[f'petalia a ruta 104 {i}'] = (ruta_104, i)
for k in ('chico del lago', 'chico del gimnasio', 'caballero', 'mama de Blasco'): T['petalia habla ' + k] = (gente, k, {}, VP, P1)
for k, (x, y) in P1.E['letreros'].items():
    if k != 'Caramelo Raro': T['petalia letrero ' + k] = (habla_con, 'PetalburgCity', x, y + 1, 'U')
def escena_petalia(i, cual):
    """from each row of the way in: the boy who shows the gym, or Scott; nobody walks through anything"""
    x, y = P1.E['disparadores'][f'{cual} {i}']; pon('PetalburgCity', x - 1, y, vs={REPEL: 250, CIUDAD: 0 if cual == 'gimnasio' else 1, SCOTT: 1 if cual == 'gimnasio' else 0}); n = {'gimnasio': 7, 'Scott': 8}[cual]; malas = set(); G.paso('R')
    def mira():
        for m in (G.objeto(0), G.objeto(n + 1)):
            if m and m[0] not in P1.libre: malas.add(m[0])
    G.habla(12000, mira); es(malas, set(), 'pisan'); cual == 'Scott' and es(G.var(SCOTT), 1, 'estado')
    if cual == 'gimnasio': es(G.donde()[1], (23, 10), 'el jugador acaba ante el gimnasio')
for i in range(4): T[f'petalia escena gimnasio {i}'] = (escena_petalia, i, 'gimnasio'); T[f'petalia escena Scott {i}'] = (escena_petalia, i, 'Scott')
def blasco_casa():
    """Wally's father leads the player from the gym to his house"""
    pon('PetalburgCity', 23, 8, vs={**VP, CIUDAD: 4}, fs={0x33E: 0}); G.run(330); G.foto().save('/tmp/ref/blasco_casa.png')
    for _ in range(1500):
        G.run()
        if G.donde()[0] == mapa('PetalburgCity_WallysHouse'): return
    raise Fallo(f'no entra en la casa: {G.donde()}')
T['petalia a casa de Blasco'] = (blasco_casa,)
def leccion():
    """Wally's lesson: he and the player walk from the gym to the grass, and go back in"""
    pon('PetalburgCity', 23, 8, vs={**VP, CIUDAD: 2}, fs={0x2D6: 0}); malas = set()
    for i in range(30000):
        G.run(1, K['A'] if i % 16 < 2 else 0)
        if G.donde()[0] == mapa('PetalburgCity') and G.en_mapa():
            for m in (G.objeto(0), G.objeto(2)):
                if m and m[0] not in P1.libre | {(23, 8)}: malas.add(m[0])
        if G.donde()[0] == mapa('PetalburgCity_Gym'): return es(malas, set(), 'pisan')
    raise Fallo(f'no termina: {G.donde()}')
T['petalia leccion de Blasco'] = (leccion,)
def escalera_petalia():
    x, y = P1.E['escalera']; pon('PetalburgCity', x, y - 2, vs=VP); [G.paso('D') for _ in range(6)]; es(G.donde()[1], (x, y + 4), 'baja a'); [G.paso('U') for _ in range(6)]; es(G.donde()[1], (x, y - 2), 'sube a')
T['petalia escalera'] = (escalera_petalia,)
def vendedor(m, x):
    """each clerk of the Center's shop opens it, and one leaves it with B"""
    pon(m, x, 4, vs=VP); G.run(4, K['U']); G.run(20); G.foto().save(f'/tmp/ref/centro_{m[:3]}_{x}.png'); G.run(3, K['A']); G.run(120)
    if G.libre(): raise Fallo('no contesta')
    G.foto().save(f'/tmp/ref/vendedor_{m[:3]}_{x}.png'); [(G.run(3, K['A']), G.run(120)) for _ in range(2)]; es(G.en_mapa(), False, 'sigue en el mapa'); G.foto().save(f'/tmp/ref/tienda_{m[:3]}_{x}.png'); G.habla(3000)
for m, n in (('OldaleTown', 'escaso'), ('PetalburgCity', 'petalia')):
    for x in (13,): T[f'{n} vendedor {x}'] = (vendedor, m + '_PokemonCenter_1F', x)
def ensena(mov):
    """the first of the party knows this move"""
    a = G.S['gParties']; r32 = lambda o: G.e.emu_r32(a + o); k = r32(0) ^ r32(4); q = list(itertools.permutations(range(4)))[r32(0) % 24].index(1) * 12 + 32
    v = [r32(32 + 4 * i) ^ k for i in range(12)]; i = (q - 32) // 4; v[i] = v[i] & ~0x7FF | mov; c = sum((w & 0xFFFF) + (w >> 16) for w in v) & 0xFFFF
    for n, w in enumerate(v):
        for b in range(4): G.e.emu_w8(a + 32 + 4 * n + b, (w ^ k) >> 8 * b & 255)
    for b in range(2): G.e.emu_w8(a + 28 + b, c >> 8 * b & 255)
def surf():
    """from the west shore to the east one"""
    pon('Route103', 26, 15, vs={REPEL: 250}, fs={0x86B: 1}); ensena(57); m = Mapa('Route103'); G.run(4, K['R']); G.run(20)
    while G.paso('R') and G.donde()[1] not in m.agua and (G.donde()[1][0] + 1, G.donde()[1][1]) in m.libre: pass
    G.run(3, K['A']); G.run(10)
    if G.libre(): raise Fallo('no ofrece surf')
    for i in range(900):
        G.run(1, K['A'] if i % 16 < 2 else 0)
        if G.donde()[1] in m.agua and G.libre(): break
    else: raise Fallo('no se sube')
    G.run(30); G.foto().save('/tmp/ref/surf.png'); tierra = m.libre; m.libre = m.agua
    este = max(m.agua, key=lambda p: (p[1] == 18, p[0]))
    for _ in range(400):
        p = G.donde()[1]
        if p == este: break
        g = {o[0] for o in (G.objeto(i) for i in range(1, 26)) if o}; lejos = {(x + a, y + b) for x, y in g for a in range(-6, 7) for b in (0,)} | {(x + b, y + a) for x, y in g for a in range(-6, 7) for b in (0,)}
        w = m.camino(p, {este}, (lejos & m.agua) - {este, p}) or m.camino(p, {este}, g); G.paso(LADO[w[0]])
        if not G.libre(): combate()
    m.libre = tierra
    for _ in range(3): G.paso('R')
    G.run(60); es(G.donde()[1] in tierra, True, f'desembarca {G.donde()}')
T['ruta 103 surf'] = (surf,)
def corte():
    x, y = O3['arbol de corte']; (a, b), d = cerca('arbol de corte'); pon('Route103', a, b, fs={0x867: 1, 0x12: 0, 0x500 + 36: 1}); ensena(15); G.run(4, K[d]); G.run(20); G.run(3, K['A']); G.run(10)
    if G.libre(): raise Fallo('no contesta')
    for i in range(1200):
        G.run(1, K['A'] if i % 16 < 2 and G.objeto(14) else 0)
        if not G.objeto(14) and G.libre(): break
    else: raise Fallo('no lo corta')
    G.paso(d); es(G.donde()[1], (x, y), 'pasa'); q = O3['Mas PP']; ir(next((q[0] + i, q[1] + j) for i, j in VEC.values() if (q[0] + i, q[1] + j) in R3.libre), R3)
T['ruta 103 corte'] = (corte,)
def cueva(liga):
    """the cave of the cliff, shut before the League and open after it"""
    x, y = R3.E['puertas']['cueva']; pon('Route103', x, y + 1, vs={REPEL: 250}, fs={LIGA: liga}); G.run(60); G.foto().save(f'/tmp/ref/cueva_{liga}.png')
    if not liga: G.paso('U'); G.run(30); return es((G.donde()), (mapa('Route103'), (x, y + 1)), 'sigue fuera')
    cambia_mapa('U', 'AlteringCave'); cambia_mapa('D', 'Route103'); es(G.donde()[1], (x, y + 1), 'sale a')
for l in (0, 1): T[f'ruta 103 cueva {"abierta" if l else "cerrada"}'] = (cueva, l)
def resumen(lugar):
    """the summary opens and goes back to where it was opened from; SELECT does nothing in it, and A only on the moves"""
    k = lambda q, n=60: (G.run(4, K[q]), G.run(n)); cb = lambda: G.e.emu_r32(G.S['gMain'] + 4); pon('OldaleTown', 18, 23, fs={DEX: 1}); pausa()
    if lugar == 'equipo': k('R'); k('A', 220); k('R'); k('R'); antes = cb(); k('A', 120); k('A', 260)
    else:
        st, a = G.e.emu_r32(G.S['gPokemonStoragePtr']), G.S['gParties']; [G.e.emu_w8(st + 4 + b, G.e.emu_r8(a + 200 + b)) for b in range(80)]; k('SEL', 260); antes = cb(); k('A', 90); k('D', 40); k('A', 300)
    r = cb(); es(r != antes, True, 'abre el resumen'); v = lambda: bytes(G.foto().convert('RGB').crop((0, 0, 150, 160)).tobytes()); a = v(); k('SEL', 200); k('A', 60); k('START', 60); es((cb(), v() == a), (r, True), 'INFO no tiene acciones')
    k('R'); a = v(); k('A'); es(v() == a, True, 'A en STATS'); k('START'); es(v() != a, True, 'START en STATS'); k('R'); a = v(); k('A'); es(v() != a, True, 'A en MOVS.'); k('B'); k('B', 300); es(cb(), antes, 'vuelve a su sitio')
    for _ in range(4):
        k('B', 200)
        if G.en_mapa() and G.libre(): return
    raise Fallo('no vuelve al mapa')
for q in ('equipo', 'cajas'): T['resumen desde ' + q] = (resumen, q)
def simbolo(n): return next(int(l.split()[0], 16) for l in subprocess.check_output(['arm-none-eabi-nm', RAIZ + '/pokeemerald.elf'], text=True).splitlines() if l.split()[-1] == n)
def caramelo():
    """a Rare Candy on the team screen: the plate keeps its HP, one level up"""
    k = lambda q, n=60: (G.run(4, K[q]), G.run(n)); pon('OldaleTown', 18, 23, fs={DEX: 1}); b = G.e.emu_r32(G.S['gSaveBlock1Ptr']) + 0x560; q = 2 ^ G.e.emu_r16(G.e.emu_r32(G.S['gSaveBlock2Ptr']) + 172)
    [G.e.emu_w8(b + i, v) for i, v in enumerate((102, 0, q & 255, q >> 8))]; n = G.e.emu_r8(G.S['gParties'] + 84); pausa(); k('R'); k('R'); k('A', 200); k('A', 60); k('A', 200); ve = lambda n: G.foto().convert('RGB').save(f'/tmp/ref/caramelo_{n}.png'); ve(0); k('A', 40)
    for i in range(1, 6): ve(i); k('A' if i > 1 else 'SEL', 60) if i < 5 else None
    z = np.array(Image.open('/tmp/ref/caramelo_5.png').crop((110, 72, 165, 82))).min(2) > 200; es(z.sum() > 60, True, f'se ven los PS {z.sum()}')
    es(G.e.emu_r8(G.S['gParties'] + 84), n + 1, 'sube de nivel')
T['equipo caramelo raro'] = (caramelo,)
def gritos():
    """the one the cursor stops on cries; opening the screen is silent"""
    k = lambda q, n=60: (G.run(4, K[q]), G.run(n)); pon('OldaleTown', 18, 23, fs={DEX: 1}); p = simbolo('gMPlay_PokemonCry'); suena = lambda: G.e.emu_r32(p) != 0 and G.e.emu_r32(G.e.emu_r32(p) + 4) & 0xFFFF != 0 and not G.e.emu_r32(G.e.emu_r32(p) + 4) >> 31
    pausa(); k('R'); k('A', 220); es(suena(), False, 'al abrir')
    for q in 'DU':
        k(q, 0); r = [(G.run(), suena())[1] for _ in range(40)]; es(any(r), True, 'grita al moverse ' + q); G.run(200); es(suena(), False, 'termina ' + q)
    G.foto().save('/tmp/ref/gritos.png')
T['equipo gritos'] = (gritos,)
def objetivo():
    """a double battle: choosing a target puts up the cards (one lit, the user's own faint), B gives the moves back and A takes them away"""
    k = lambda q, n=40: (G.run(3, K[q]), G.run(n)); r8 = G.e.emu_r8; y = simbolo('gBattle_BG0_Y'); ab = simbolo('gKuroniaTargetsOpen'); st = simbolo('sState'); pon('Route103', O3['Amy'][0] - 1, O3['Amy'][1] - 1); G.paso('R')
    for i in range(6000):
        G.run(1, K['A'] if i % 14 < 2 and not (not G.en_mapa() and G.e.emu_r16(y) == 160) else 0)
        if not G.en_mapa() and G.e.emu_r16(y) == 160 and i % 14 == 13: break
    else: raise Fallo('no llega a las órdenes')
    G.run(30); k('A'); es(G.e.emu_r16(y), 320, 'movimientos'); k('A'); es((r8(ab), G.e.emu_r16(y)), (1, 0), 'salen las cartas'); e = sorted(r8(st + i) for i in range(4)); es(e, [1, 2, 2, 3], 'una encendida, la propia apagada')
    G.foto().convert('RGB').save('/tmp/ref/objetivo.png'); k('B'); es((r8(ab), G.e.emu_r16(y)), (0, 320), 'B vuelve a los movimientos'); k('A'); es(r8(ab), 1, 'otra vez'); k('A', 10); es(r8(ab), 0, 'A las quita')
T['dobles objetivo'] = (objetivo,)
def datos():
    """the R Button at the commands: the cards of all four, A opens the data of the chosen one, B goes back a step each time"""
    k = lambda q, n=50: (G.run(3, q), G.run(n)); r8 = G.e.emu_r8; y = simbolo('gBattle_BG0_Y'); ab = simbolo('gKuroniaTargetsOpen'); st = simbolo('sState'); pa = simbolo('gKuroniaStatusOpen'); pon('Route103', O3['Amy'][0] - 1, O3['Amy'][1] - 1); G.paso('R')
    for i in range(6000):
        G.run(1, K['A'] if i % 14 < 2 and not (not G.en_mapa() and G.e.emu_r16(y) == 160) else 0)
        if not G.en_mapa() and G.e.emu_r16(y) == 160 and i % 14 == 13: break
    else: raise Fallo('no llega a las órdenes')
    G.run(30); k(256); es((r8(ab), r8(pa), G.e.emu_r16(y)), (1, 0, 0), 'R: las cartas'); es(sorted(r8(st + i) for i in range(4)), [2, 2, 2, 3], 'todas se pueden elegir'); G.foto().convert('RGB').save('/tmp/ref/datos.png')
    k(K['A']); es((r8(ab), r8(pa)), (0, 1), 'A: los datos'); k(K['B']); es((r8(ab), r8(pa)), (1, 0), 'B: las cartas'); k(K['B']); es((r8(ab), r8(pa), G.e.emu_r16(y)), (0, 0, 160), 'B: las órdenes')
T['dobles datos con R'] = (datos,)
def correr(m, x, y):
    """B runs without the Running Shoes (flag 0x8C0 off): half the frames for each cell"""
    r = []
    for k in (0, K['B']):
        pon(m, x, y, fs={0x8C0: 0}); G.run(30); G.paso('L'); p = G.donde()[1]; t = [i for i in range(60) if (G.run(1, K['L'] | k), G.donde()[1] != p, p := G.donde()[1])[1]]
        if len(t) < 2: raise Fallo('no hay sitio para dos casillas')
        r.append(t[1] - t[0])
    es(r, [16, 8], 'cuadros por casilla')
T['correr en el pueblo'] = (correr, 'LittlerootTown', 14, 13); T['correr en casa'] = (correr, 'LittlerootTown_BrendansHouse_1F', 8, 8)
# ---- Route 104: one map with two layouts, the lake (north) and the beach (south)
R4 = Mapa('Route104'); O4 = R4.E['objetos']; V4 = {REPEL: 250, 0x4063: 2}; PLANO = json.load(open(RAIZ + '/data/layouts/layouts.json'))['layouts']
def plano(y):
    """the layout that is loaded is the one of the player's half"""
    i = [l.get('id') for l in PLANO].index('LAYOUT_ROUTE104_NORTH' if y < 42 else 'LAYOUT_ROUTE104') + 1; b = G.e.emu_r32(G.S['gSaveBlock1Ptr']); es(G.e.emu_r16(b + 0x32), i, 'plano')
def ida_vuelta(k, d, otro, vuelta):
    x, y = R4.E['puertas'][k]; a, b = VEC[d]; pon('Route104', x - a, y - b, vs=V4); plano(y); cambia_mapa(d, otro); cambia_mapa(vuelta, 'Route104'); G.run(20); plano(y); es(G.donde()[1][1] in range(y - 1, y + 2) and abs(G.donde()[1][0] - x) < 2, True, f'vuelve a {G.donde()[1]}'); G.foto().save(f'/tmp/ref/r104_{k.replace(" ", "_")}.png')
for k, d, o_, v in (('casa de Arenque', 'U', 'Route104_MrBrineysHouse', 'D'), ('floristeria', 'U', 'Route104_PrettyPetalFlowerShop', 'D'), ('bosque norte 1', 'D', 'PetalburgWoods', 'U'), ('bosque norte 2', 'D', 'PetalburgWoods', 'U'), ('bosque sur 1', 'U', 'PetalburgWoods', 'D'), ('bosque sur 2', 'U', 'PetalburgWoods', 'D'), ('bosque claro 1', 'U', 'PetalburgWoods', 'D'), ('bosque claro 2', 'U', 'PetalburgWoods', 'D'), *((f'Ferrica {i}', 'U', 'RustboroCity', 'D') for i in (1, 2, 3, 4))): T['ruta 104 ' + k] = (ida_vuelta, k, d, o_, v)
def mar_105(vuelve):
    """surfing over the seam with Route 105, that is still Emerald's: no fade, and the water goes on"""
    pon('Route104', 25, 87, vs=V4, fs={0x86B: 1}) if 0 else pon('Route104', 17, 80, vs=V4, fs={0x86B: 1}); ensena(57); m = R4
    while G.paso('L') and (G.donde()[1][0] - 1, G.donde()[1][1]) in m.libre: pass
    G.run(3, K['A']); G.run(10)
    if G.libre(): raise Fallo('no ofrece surf')
    for i in range(900):
        G.run(1, K['A'] if i % 16 < 2 else 0)
        if G.donde()[1] in m.agua and G.libre(): break
    else: raise Fallo('no se sube')
    while G.donde()[1][1] < 87: G.paso('D')
    G.run(20); G.foto().save('/tmp/ref/mar_104.png'); x = G.donde()[1][0]; cruza('D', 'Route105'); G.run(30); G.foto().save('/tmp/ref/mar_105.png'); es(G.donde()[1], (x, 0), 'sigue')
    for _ in range(3): G.paso('D')
    for _ in range(3): G.paso('U')
    G.run(20); G.foto().save('/tmp/ref/mar_105b.png'); cruza('U', 'Route104'); G.run(60); plano(87); es(G.donde()[1], (x, 87), 'vuelve'); G.foto().save('/tmp/ref/mar_104b.png')
T['ruta 104 mar'] = (mar_105, 1)
def barco():
    """Mr. Briney's boat from his jetty to Dewford, through two seams"""
    pon('Route104', 13, 59, vs={**V4, 0x408E: 1, 0x4096: 1}, fs={0x2E2: 0, 0x2E6: 0, 0x132: 1}); G.run(60); G.foto().save('/tmp/ref/barco_0.png'); y = set()
    for i in range(9000):
        G.run(1, K['A'] if i % 16 < 2 else 0); y.add(G.donde()[0])
        if i in (200, 330, 420, 470): G.foto().save(f'/tmp/ref/barco_{i}.png')
        if G.donde()[0] == mapa('DewfordTown') and G.libre(): break
    else: raise Fallo(f'no llega {G.donde()}')
    G.run(30); G.foto().save('/tmp/ref/barco_fin.png'); es(mapa('Route105') in y, True, 'pasa por la 105')
T['ruta 104 barco'] = (barco,)
def rival_104(chica):
    """outside the cottage, on the way back from the woods: the talk, and the battle"""
    x, y = R4.E['disparadores']['rival']; pon('Route104', x, y + 1, chica, vs={**V4, 0x4063: 1}, fs={0x2CF: 1, 0x7C: 0}); G.paso('U'); vistos = set()
    def mira():
        m = G.objeto(34)
        if m and G.en_mapa(): vistos.add(m[0]); G.foto().save(f'/tmp/ref/rival104_{chica}.png') if len(vistos) == 3 else None
    combate(mira); es(vistos - R4.libre - {(x, y - 1)}, set(), 'pisa'); es(G.var(0x4063), 2, 'estado')
for c in (0, 1): T[f'ruta 104 rival {"chica" if c else "chico"}'] = (rival_104, c)
for k in ('chica', 'chico', 'mujer', 'chica de la playa', 'experta', 'chico Semilladora'): T['ruta 104 habla ' + k] = (gente, k, {}, V4, R4)
T['ruta 104 habla acuario'] = (gente, 'acuario', {}, V4, R4)
def gemelas(x):
    """from the north bridge to the south one there is no way round the twins"""
    pon('Route104', x, 20, vs=V4, fs={i: 1 for i in range(0x867, 0x86F)}); m = R4
    for q in ('DDD' + 'R' * 6):
        if not G.libre(): break
        G.paso(q)
    if G.libre(): G.run(60)
    if G.libre(): raise Fallo(f'pasa sin combatir {G.donde()[1]}')
    combate(entero=False)
for x in (23, 24, 25): T[f'ruta 104 gemelas {x}'] = (gemelas, x)
for k, x, y, r_ in (('Haley', 29, 30, 'D'), ('Winston', 21, 32, ''), ('Cindy', 13, 51, '')): T['ruta 104 combate ' + k] = (entrenador, k, x, y, r_, 'Route104')
for k, (x, y) in R4.E['letreros'].items():
    if k in ('casa de Arenque', 'hacia Petalia', 'hacia Ferrica', 'floristeria', 'consejos'): T['ruta 104 letrero ' + k] = (habla_con, 'Route104', x, y + 1, 'U')
def objeto_104(k, f):
    (a, b), d = cerca(k, R4); pon('Route104', a, b, vs=V4, fs={f: 0}); G.run(4, K[d]); G.run(20); G.run(3, K['A']); G.run(10); G.habla(); es(G.objeto(list(O4).index(k) + 1), None, 'sigue ahi')
for k, f in (('Poke Ball', 0x421), ('Precision X', 0x45B), ('Pocion', 0x46F), ('Mas PP', 0x3EA)): T['ruta 104 objeto ' + k] = (objeto_104, k, f)
def corte_104():
    x, y = O4['arbol de Corte']; pon('Route104', x, y + 1, vs=V4, fs={0x867: 1, 0x45B: 0}); ensena(15); n = list(O4).index('arbol de Corte') + 1; G.run(4, K['U']); G.run(20); G.run(3, K['A']); G.run(10)
    if G.libre(): raise Fallo('no contesta')
    for i in range(1200):
        G.run(1, K['A'] if i % 16 < 2 and G.objeto(n) else 0)
        if not G.objeto(n) and G.libre(): break
    else: raise Fallo('no lo corta')
    G.paso('U'); es(G.donde()[1], (x, y), 'pasa')
T['ruta 104 corte'] = (corte_104,)
def caminos_104():
    """what the plan promises: grass on the meadow and none on the beach; the clearing, the islet and Cut's corner cannot be walked into"""
    b = np.fromfile(RAIZ + '/data/layouts/Route104/map.bin', '<u2').reshape(88, 48); at = {q: v for q, v in ((p_, np.fromfile(f'{RAIZ}/data/tilesets/{p_}/kuronia_route104_beach/metatile_attributes.bin', '<u2')) for p_ in ('primary', 'secondary'))}; be = lambda x, y: int((at['primary'] if b[y, x] & 1023 < 512 else at['secondary'])[b[y, x] & 511]) & 255
    def llega(a, malo=lambda p: False):
        v = {a}; pl = [a]
        while pl:
            x, y = pl.pop()
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q in v or q not in R4.libre or malo(q): continue
                v.add(q); pl.append(q)
        return v
    a = (38, 70); casa = (17, 59); es(casa in llega(a, lambda p: be(*p) == 2), True, 'por la playa sin hierba'); es(casa in llega(a, lambda p: be(*p) in (2, 33)), False, 'por el prado sin hierba'); es(casa in llega(a, lambda p: be(*p) == 33), True, 'por el prado')
    v = llega(a); es([k for k in ('Poke Ball', 'Mas PP') if any((O4[k][0] + i, O4[k][1] + j) in v for i, j in VEC.values())], [], 'sin saltos ni surf')
    n = llega((15, 10)); es((14, 22) in n, True, 'al arbol'); es(tuple(O4['Precision X']) in llega((15, 10), lambda p: p == tuple(O4['arbol de Corte'])), False, 'sin cortar'); isla = {(x, 23) for x in range(18, 34)}; es((10, 37) in llega((15, 10), lambda p: p in isla), False, 'sin pasar por la isla')
def reta(k):
    """a trainer who fights when spoken to, or who walks about"""
    (a, b), d = cerca(k, R4); pon('Route104', a, b, vs=V4, fs={i: 1 for i in range(0x867, 0x86F)}); G.run(30); n = list(O4).index(k) + 1
    for _ in range(60):
        m = G.objeto(n)[0]; p = G.donde()[1]; d = next((q for q, (i, j) in VEC.items() if (p[0] + i, p[1] + j) == m), None)
        if d: G.run(4, K[d]); G.run(12); G.run(3, K['A']); G.run(10)
        if not G.libre(): return combate(entero=k == 'Billy')
        w = R4.camino(p, {(m[0] - i, m[1] - j) for i, j in VEC.values()} & R4.libre, {m}); G.paso(LADO[w[0]]) if w else G.run(20)
    raise Fallo('no lo alcanza')
for k in ('Ivan', 'Darian', 'Billy'): T['ruta 104 combate ' + k] = (reta, k)
T['ruta 104 caminos'] = (caminos_104,)
def pasa_ferrica():
    """down through Rustboro's south, by the four cells"""
    pon('RustboroCity', 15, 56, vs=V4); cambia_mapa('D', 'Route104', 6); plano(6); es(G.donde()[1][1], 6, 'fila')
T['ferrica a ruta 104'] = (pasa_ferrica,)
def pisa(m, x, y, d, llega, cx={}):
    """one step: whether the cell lets one in or not"""
    pon(m, x, y, vs={**V4, **cx}); G.paso(d); es(G.donde()[1], llega, 'queda en')
T['colision 101 cesped'] = (pisa, 'Route101', 9, 10, 'R', (10, 10))
for n, x, y, d, q in (('estrella', 16, 73, 'R', (17, 73)), ('toalla', 22, 67, 'D', (22, 68)), ('junto al palo', 18, 69, 'R', (19, 69)), ('palo', 19, 69, 'R', (19, 69)), ('sombra', 21, 68, 'D', (21, 69)), ('palo rojo', 26, 83, 'R', (26, 83)), ('sombra roja', 28, 82, 'D', (28, 83))): T['colision playa ' + n] = (pisa, 'Route104', x, y, d, q)
T['colision mostrador'] = (pisa, 'OldaleTown_PokemonCenter_1F', 11, 2, 'R', (11, 2))
def auditoria():
    """no way out of a map but its exits, everybody within reach, and nobody in a wall: all maps, from their files"""
    sys.path[:0] = [os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + '/../valle/world')]; import collisions as C
    r = [q for m in C.MAPAS for q in C.fallos(m)]
    if r: raise Fallo('; '.join(r))
def entreno():
    """the base training (kuronia_training.c): the last hit on a large Attack bag raises the stat, leaves the empty bag hanging, and B goes back to the map"""
    pon('LittlerootTown', 10, 10); b = G.e.emu_r32(G.S['gSaveBlock2Ptr']) + 0x28; G.e.emu_w8(b + 23, 6); G.e.emu_w8(b + 24, 49); a = G.e.emu_r16(G.S['gParties'] + 90); M = G.S['gMain']
    w = lambda at, v: [G.e.emu_w8(at + i, v >> 8 * i & 255) for i in range(4)]; w(M, 0); w(M + 8, G.S['CB2_ReturnToField'] | 1); w(M + 4, G.S['CB2_KuroniaTraining'] | 1); G.e.emu_w8(M + 0x438, 0); G.run(90)
    G.run(3, K['A']); G.run(70); es(G.e.emu_r16(G.S['gParties'] + 90) > a, True, 'sube el Ataque'); es((G.e.emu_r8(b + 23), G.e.emu_r8(b + 24)), (0, 0), 'queda el saco vacio')
    G.e.emu_w8(b + 23, 22); G.e.emu_w8(b + 24, 24); n = G.e.emu_r16(b + 26); G.run(60); G.run(3, K['A']); G.run(70); es(G.e.emu_r16(b + 26) - n, 3, 'fichas del saco mediano')
    k = lambda x, w=8: (G.run(3, K[x]), G.run(w)); d0 = G.e.emu_r16(G.S['gParties'] + 92); n = G.e.emu_r16(b + 26); G.run(60); k('SEL', 20); k('D'); [k('L') for _ in range(3)]; k('D'); [k('R') for _ in range(3)]; k('A', 30)
    es(n - G.e.emu_r16(b + 26), 3, 'fichas gastadas al mover 12 puntos'); es(G.e.emu_r16(G.S['gParties'] + 92) > d0, True, 'sube la Defensa'); es(G.e.emu_r16(G.S['gParties'] + 90), a, 'el Ataque vuelve a como estaba')
    G.run(3, K['B']); G.run(150); es(G.en_mapa(), True, 'vuelve al mapa')
T['entreno saco'] = (entreno,)
def nivelar():
    """the pause menu's R with a level cap of 50 set by the story: everyone under 48 ends at 48 through the team's own screen (stats, moves,
    evolutions; the prompts are answered at random, mostly yes), the others stay as they were, and the pause menu is back at the end"""
    import random; rnd = random.Random(5); pon('LittlerootTown', 10, 10, vs={0x40F7: 50}); lv = lambda: [G.e.emu_r8(G.S['gParties'] + 100 * i + 84) for i in range(6)]; a = lv(); pausa(); G.run(40); G.run(3, 256); G.run(300)
    for i in range(3000):
        G.run(3, K['A'] if rnd.random() < .8 else K['B']); G.run(13)
        if i > 20 and G.en_mapa() and G.e.emu_r32(G.S['sPause']): break
    else: raise Fallo(f'no vuelve a la pausa: niveles {lv()}')
    es(lv(), [max(n, 48) for n in a], 'niveles')
T['pausa nivelar'] = (nivelar,)
def idioma(tecla, quiere):
    """the screen that asks for the language (kuronia_lang.c), opened as the copyright screen does with SELECT held over a game in Spanish:
    the cursor starts on the game's language, a key moves it (or none), A keeps the choice and the intro follows"""
    pon('LittlerootTown', 10, 10); G.idioma(2); M = G.S['gMain']; w = lambda at, v: [G.e.emu_w8(at + i, v >> 8 * i & 255) for i in range(4)]; G.run(4, K['SEL'])
    w(M, 0); w(M + 4, simbolo('CB2_KuroniaLanguageGate') | 1); G.e.emu_w8(M + 0x438, 0); G.run(6, K['SEL']); G.run(60); es(G.en_mapa(), False, 'se abre la pantalla')
    for k in tecla: G.run(3, K[k]); G.run(12)
    es(G.e.emu_r8(G.S['gKuroniaLanguage']), 2, 'no cambia hasta pulsar A'); G.run(3, K['A']); G.run(60); es(G.e.emu_r8(G.S['gKuroniaLanguage']), quiere, 'idioma elegido')
    es(G.e.emu_r32(M + 4) & ~1, simbolo('MainCB2_Intro') & ~1, 'sigue la intro')
for n, tecla, quiere in (('sin mover', '', 2), ('izquierda', 'L', 1), ('derecha', 'R', 1), ('arriba', 'U', 1), ('abajo', 'D', 1), ('ida y vuelta', 'LR', 2), ('dos a la izquierda', 'LL', 2)): T['idioma ' + n] = (idioma, tecla, quiere)
class Genero:
    """the choice of boy or girl (kuronia_gender.c) read from the game's memory: its state, who is in front, the timeline's times"""
    def __init__(s):
        s.N = {p[2]: int(p[0], 16) for p in (l.split() for l in subprocess.check_output(['arm-none-eabi-nm', RAIZ + '/pokeemerald.elf'], text=True).splitlines()) if len(p) == 3}
        s.a = s.N['sG'] + 2 * 161 * 8 + 4; s.sino = {v & ~1 for n, v in s.N.items() if 'YesNo' in n}
    def en(s, f): return G.e.emu_r32(G.S['gMain'] + 4) & ~1 == s.N[f] & ~1
    def v(s): r = lambda i: G.e.emu_r8(s.a + i); return dict(estado=r(2), frente=r(3), no=r(4), t=(r(6), r(7)), meta=(r(8), r(9)))
    def guardado(s): return G.e.emu_r8(G.e.emu_r32(G.S['gSaveBlock2Ptr']) + 8)
    def pregunta(s): return any(G.e.emu_r8(G.S_TASKS + 40 * i + 4) and G.e.emu_r32(G.S_TASKS + 40 * i) & ~1 in s.sino for i in range(16))
    def hasta(s, f, k='A', n=6000):
        for i in range(n):
            if s.en(f): return
            G.run(1, K[k] if i % 20 < 2 else 0)
        raise Fallo('no llega a ' + f)
    def quieto(s, estado=2, sigue=None):
        """waits for the state; `sigue` sees every frame on the way"""
        for _ in range(600):
            if s.en('CB2_KGender') and s.v()['estado'] == estado: return
            G.run(); sigue and sigue()
        raise Fallo(f'la pantalla de genero no llega al estado {estado}: {s.v()}')
    def frente(s, chica):
        s.quieto()
        if s.v()['frente'] != chica: G.run(3, K['R' if chica else 'L']); s.quieto()
        es(s.v()['frente'], chica, 'en frente')
    def elige(s, chica, si=True):
        """chooses; with `si` false answers no, and then the same one must stay in front without the timeline running past its pose"""
        s.frente(chica); G.run(3, K['A']); s.quieto(4)
        if si:
            G.run(3, K['A']); return
        pose = (50, 70)[chica]; G.run(3, K['B']); G.run(2)
        def mira():
            v = s.v(); es(v['frente'], chica, 'en frente tras el no')
            if any((t - pose) * (1 if chica else -1) < 0 for t in v['t']): raise Fallo(f'la linea de tiempo pasa de la pose y vuelve: {v}')
        s.quieto(2, mira); es(s.v()['t'], (pose, pose), 'pose tras el no')
    def restos(s, ref, que):
        """only the screen's sixteen pieces in OAM, and the picture is the one of the first time"""
        n = sum(1 for i in range(128) if (G.e.emu_r16(0x07000000 + 8 * i) >> 8 & 3) != 2 and (G.e.emu_r16(0x07000000 + 8 * i) & 255, G.e.emu_r16(0x07000002 + 8 * i) & 511) != (160, 304))
        if n > 16: raise Fallo(f'{que}: {n} sprites en pantalla')
        d = (np.asarray(G.foto()).astype(int) != np.asarray(ref).astype(int)).any(-1).sum()
        if d: raise Fallo(f'{que}: {d} pixeles distintos de la primera vez')
def genero_volver(primero):
    """new game: choose, answer no, choose, go on to the name, answer no there, choose the other one and go on to the map"""
    g = Genero(); G.S_TASKS = g.N['gTasks']; otro = primero ^ 1; G.e.emu_save(b'\xff' * 131072, 131072); g.hasta('CB2_KGender'); g.quieto(); es(g.v()['frente'], 0, 'en frente al abrir'); ref = {}
    for c in (0, 1): g.frente(c); G.run(4); ref[c] = G.foto()
    g.elige(otro, False); G.run(4); g.restos(ref[otro], "tras el no"); g.elige(primero, False); G.run(4); g.restos(ref[primero], 'tras el segundo no'); g.elige(primero)
    def nombre(si):
        g.hasta('CB2_KNaming', 'B'); G.run(60); G.run(3, K['START']); G.run(20); G.run(3, K['A'])
        for i in range(1200):
            if g.pregunta(): break
            G.run(1, K['B'] if i % 20 < 2 and not g.en('CB2_KNaming') else 0)
        else: raise Fallo('no pregunta por el nombre')
        G.run(20); G.run(3, K['A'] if si else K['B'])
    nombre(False); es(g.guardado(), primero, 'genero guardado'); g.hasta('CB2_KGender', 'SEL'); g.quieto(); es(g.v()['frente'], primero, 'en frente al volver del nombre'); G.run(4); g.restos(ref[primero], 'al volver del nombre')
    g.frente(otro); G.run(4); g.restos(ref[otro], 'al cambiar tras volver'); g.elige(otro); nombre(True); es(g.guardado(), otro, 'genero guardado')
    for i in range(9000):
        if G.en_mapa(): break
        G.run(1, K['A'] if i % 20 < 2 else K['START'] if i % 200 in (110, 111) else 0)      # START accepts the challenge mode's screen as it comes
    else: raise Fallo('no llega al mapa')
    G.run(120); es(g.guardado(), otro, 'genero en el mapa'); es(G.e.emu_r8(G.S['gPlayerAvatar'] + 7), otro, 'personaje del mapa')
def genero_mapa(chica):
    """the test man of Littleroot asks it again on the map: afterwards the one walking is the one chosen"""
    g = Genero(); G.S_TASKS = g.N['gTasks']; pon('LittlerootTown', 11, 24, chica); G.run(4, K['U']); G.run(20); G.run(3, K['A']); G.run(30); n = 0; a = G.e.emu_r16(G.S['gObjectEvents'] + 4)
    for i in range(6000):
        if g.en('CB2_KGender'): break
        if g.pregunta(): n += 1; G.run(10); G.run(3, K['A'] if n == 5 else K['B']); G.run(8)
        else: G.run(1, K['B'] if i % 10 < 2 and n < 5 else 0)
    else: raise Fallo('no abre la pantalla')
    g.quieto(); es(g.v()['frente'], chica, 'en frente al abrir'); g.elige(chica ^ 1); G.espera(G.libre, 900, 'el mapa'); G.run(30)
    es(g.guardado(), chica ^ 1, 'genero guardado'); es(G.e.emu_r8(G.S['gPlayerAvatar'] + 7), chica ^ 1, 'genero del personaje'); es(G.e.emu_r16(G.S['gObjectEvents'] + 4) != a, True, 'cambia el dibujo del personaje')
for c in (0, 1): T[f"genero volver {'chica' if c else 'chico'} primero"] = (genero_volver, c); T[f"genero mapa {'chica' if c else 'chico'}"] = (genero_mapa, c)
def especie(a, pon_=None):
    """the species of the Pokemon at this address, read out of its coded data (or written into it, with the sum made right again)"""
    r = G.e.emu_r32; k = r(a) ^ r(a + 4); d = [r(a + 32 + 4 * i) ^ k for i in range(12)]
    i = [0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3][r(a) % 24] * 3        # where the block with the species is
    if pon_ is None: return d[i] & 0x7FF
    d[i] = d[i] & ~0x7FF | pon_; c = sum((w & 0xFFFF) + (w >> 16) for w in d) & 0xFFFF; G.e.emu_w16(a + 28, c)
    for b in range(4): G.e.emu_w8(a + 32 + 4 * i + b, (d[i] ^ k) >> 8 * b & 255)
def intercambio(evoluciona, cada=None):
    """a trade with a character of the game, whole, as its script starts it: the Pokemon received (Seedot, DOTS) takes the place of the one
    given. With `evoluciona` the one received is a Kadabra, which evolves in the evolution's room and comes back to the map as Alakazam"""
    SEEDOT, KADABRA, ALAKAZAM = 273, 64, 65; pon('LittlerootTown', 10, 10); G.idioma(2); S = {n: simbolo(n) for n in ('gSpecialVar_0x8004', 'gSpecialVar_0x8005', 'CreateInGameTradePokemon', 'CB2_InitInGameTrade')}
    w32 = lambda a, v: [G.e.emu_w8(a + i, v >> 8 * i & 255) for i in range(4)]; yo, otro = G.S['gParties'], G.S['gParties'] + 600; dado = especie(yo); m = G.S['gMain']
    G.e.emu_w16(S['gSpecialVar_0x8004'], 0); G.e.emu_w16(S['gSpecialVar_0x8005'], 0); cb = G.e.emu_r32(m + 4); w32(m + 4, S['CreateInGameTradePokemon'] | 1); G.run(1); w32(m + 4, cb); es(especie(otro), SEEDOT, 'el que ofrece')
    if evoluciona: especie(otro, KADABRA); es(especie(otro), KADABRA, 'cambiado a Kadabra')
    G.e.emu_w8(m + 0x438, 0); w32(m + 4, S['CB2_InitInGameTrade'] | 1); G.run(30); es(G.en_mapa(), False, 'empieza la escena')
    for i in range(9000):
        G.run(1, K['A'] if i % 40 < 3 else 0); cada and cada(i)
        if i > 200 and G.libre(): break
    else: raise Fallo('la escena no termina')
    es(especie(yo), ALAKAZAM if evoluciona else SEEDOT, 'el recibido, en el sitio del dado'); es(especie(yo) != dado, True, 'ya no esta el dado'); es(bytes(G.e.emu_r8(yo + 8 + i) for i in range(4)), bytes((0xBE, 0xC9, 0xCE, 0xCD)), 'su mote, DOTS')
T['intercambio con personaje'] = (intercambio, False)
T['intercambio y evolucion'] = (intercambio, True)
# --- the challenge modes (src/kuronia_challenge.c). The wild battles come from the game's own hook for tests (reto.py, Reto.salvaje) ---
from reto import simbolo as reto_simbolo
from reto import Reto, NORMAL, NUZLOCKE, RANDOMLOCKE, PENDIENTE, CAPTURADO, DERROTADO, HUYO
ZIGZAGOON, RALTS, BLISSEY, MEWTWO, MASTER, POCION = 263, 280, 242, 150, 4, 28; R101Z = 'MAPSEC_ROUTE_101'
def reto(modo, balls=5, **kw):
    """a game on Route 101 in this mode, with Master Balls"""
    pon('Route101', 18, 8, vs=kw.pop('vs', {})); r = Reto(G); r.pon(modo, **kw); G.mochila(balls=[(MASTER, balls)] if balls else [(0, 0)]); return r
def tengo(objeto, bolsillo=0):
    """how many of an item the bag holds (bolsillo: 0 items, 60 balls)"""
    b = G.e.emu_r32(G.S['gSaveBlock1Ptr']) + 1376 + 4 * bolsillo; k = G.e.emu_r32(G.e.emu_r32(G.S['gSaveBlock2Ptr']) + 172) & 0xffff
    return sum(G.e.emu_r16(b + 4 * i + 2) ^ k for i in range(16 if bolsillo else 30) if G.e.emu_r16(b + 4 * i) == objeto)
def salvaje(r, especie, nivel, **kw):
    """a wild battle, up to its menu of actions"""
    r.salvaje(especie, nivel, **kw)
    for i in range(900): G.run(1, K['A'] if i % 14 < 2 else 0)
    es(G.en_mapa(), False, 'hay combate'); G.run(150)
def huye(): [(G.run(3, K['R']), G.run(12)) for _ in range(3)]; combate()
def equipo(): return G.e.emu_r8(reto_simbolo('gPartiesCount'))
def reto_captura():
    """the zone's first encounter is caught (its name is asked for without a question, and typed); the zone's second one cannot be: the ball
    stays in the bag; with the duplicates clause, one of a line already caught cannot be caught and does not spend a zone"""
    r = reto(NUZLOCKE, vidas=2); salvaje(r, ZIGZAGOON, 2); G.run(3, 512)
    for i in range(2400): G.run(1, K['A'] if i % 14 < 2 and i > 600 else 0)      # the throw, the Pokedex's entry, the keyboard and its letters
    G.run(3, K['START']); G.run(20); G.run(3, K['A']); G.run(200); nick = [G.e.emu_r8(reto_simbolo('gBattleResults') + i) for i in range(200)]
    for i in range(1500): G.run(1, K['B'] if i % 14 < 2 else 0)                   # to the boxes
    G.espera(G.libre, 900, 'el mapa'); es(r.zona(R101Z), (CAPTURADO, ZIGZAGOON), 'zona tras capturar'); es(tengo(MASTER, 60), 4, 'Master Balls')
    es(bytes([0xBB, 0xBB, 0xFF]) in bytes(nick), True, 'el mote tecleado (AA...)')
    salvaje(r, RALTS, 2); G.run(3, 512); G.run(300); G.run(3, K['A']); G.run(120); G.run(3, K['B']); G.run(60); huye(); es(tengo(MASTER, 60), 4, 'la bola no se gasta en el segundo'); es(r.zona(R101Z), (CAPTURADO, ZIGZAGOON), 'la zona no cambia')
    r.pon(NUZLOCKE, vidas=2, dupes=1); r.zona(R101Z, PENDIENTE); salvaje(r, ZIGZAGOON, 2); G.run(3, 512); G.run(300); G.run(3, K['A']); G.run(120); G.run(3, K['B']); G.run(60); huye()
    es(tengo(MASTER, 60), 4, 'duplicado: la bola no se gasta'); es(r.zona(R101Z), (PENDIENTE, 0), 'duplicado: la zona sigue pendiente')
T['reto captura, segundo y duplicado'] = (reto_captura,)
def reto_zona(como, espera, balls=5, modo=NUZLOCKE):
    """what becomes of the zone when its first encounter is beaten or run from; without a ball it does not count; nothing in a Normal game"""
    r = reto(modo, balls=balls, vidas=2); salvaje(r, ZIGZAGOON, 2); combate() if como == 'gana' else huye(); es(r.zona(R101Z), espera, 'la zona')
for n, q in (('derrotado', ('gana', (DERROTADO, ZIGZAGOON))), ('huido', ('huye', (HUYO, ZIGZAGOON))), ('sin Poke Balls', ('gana', (PENDIENTE, 0), 0)), ('modo Normal', ('gana', (0, 0), 5, NORMAL))): T['reto primer encuentro ' + n] = (reto_zona, *q)
def reto_caido():
    """who ends a battle fainted goes to the box of the fallen and its item back to the bag; the rest of the team closes up"""
    r = reto(NUZLOCKE, vidas=2); n = tengo(POCION); a = r.nivel(1); es(r.caidos(), [], 'caja Caidos al empezar'); salvaje(r, ZIGZAGOON, 2, objeto=POCION, debilita=1); combate()
    es((equipo(), r.caidos(), tengo(POCION) - n, r.nivel(0)), (4, [0, 1], 1, a), 'equipo, caja Caidos (el primero y Snorlax, que ya estaba debilitado), pociones de mas, el nuevo primero'); es((r.modo(), r.vidas()), (NUZLOCKE, 2), 'modo y vidas')
    r = reto(NORMAL); salvaje(r, ZIGZAGOON, 2, debilita=1); combate(); es((equipo(), r.caidos()), (6, []), 'en modo Normal nadie va a la caja')
T['reto caido a la caja'] = (reto_caido,)
def reto_vidas(vidas, modo, quedan):
    """the whole team falls: a life goes and the team stays; with the last one the game turns Normal and says so once"""
    r = reto(NUZLOCKE, vidas=vidas); r.solo(3); visto = []
    def mira():
        if G.en_mapa() and G.e.emu_r8(G.S['sLockFieldControls']) and len(visto) < 400: visto.append(1)
    salvaje(r, MEWTWO, 60); combate(cada=mira); G.run(120)
    for i in range(600): G.run(1, K['A'] if i % 14 < 2 else 0)
    es((r.modo(), r.vidas(), equipo(), r.caidos()), (modo, quedan, 1, []), 'modo, vidas, equipo, caja Caidos'); es(G.e.emu_r8(r.b2 + 0x48) >> 7, 0, 'el aviso ya se dio'); es(G.libre(), True, 'control')
for n, q in (('pierde una de dos', (2, NUZLOCKE, 1)), ('pierde la ultima', (1, NORMAL, 0)), ('sin la regla de vidas', (0, NORMAL, 0))): T['reto vidas ' + n] = (reto_vidas, *q)
def reto_entra():
    """walking into a map with wild Pokemon leaves its zone pending; a town does not count"""
    pon('OldaleTown', *O1.E['union norte'][0]); r = Reto(G); r.pon(NUZLOCKE); es(r.zona('MAPSEC_ROUTE_103')[0], 0, 'antes'); cambia_mapa('U', 'Route103'); es((r.zona('MAPSEC_ROUTE_103'), r.zona('MAPSEC_OLDALE_TOWN')), ((PENDIENTE, 0), (0, 0)), 'la ruta y el pueblo')
T['reto zona pendiente al entrar'] = (reto_entra,)
def reto_partida_nueva():
    """a new game from an empty save: the professor's talk reaches the mode's screen after the name; B there asks about the name again; Nuzlocke
    with its rules as they come is kept, the talk goes on to the map, and the game begins with its lives, a seed and the box of the fallen named"""
    G.e.emu_save(bytes([255]) * 131072, 131072); abierto = reto_simbolo('sChoiceReturn'); r = Reto(G)
    def hasta_el_modo():
        for i in range(900):
            G.run(3, K[('START', 'A', 'A', 'A')[i % 4]]); G.run(12)
            if G.e.emu_r32(abierto): return G.run(60)
        raise Fallo('la charla no llega a la pantalla de modo')
    hasta_el_modo(); G.run(3, K['B']); G.run(90); [G.e.emu_w8(abierto + i, 0) for i in range(4)]; hasta_el_modo()      # back, and the name's yes or no opens it again
    G.run(3, K['A']); G.run(20); G.run(3, K['START']); G.run(120); es((r.modo(), r.vidas()), (NUZLOCKE, 3), 'modo y vidas elegidos')
    for i in range(500):
        G.run(3, K['A']); G.run(12)
        if G.en_mapa(): break
    else: raise Fallo('la charla no llega al mapa')
    G.run(200); nombre = bytes(G.e.emu_r8(r.pc + 4 + 80 * 420 + 9 * 13 + i) for i in range(6))
    es((r.modo(), r.vidas(), G.e.emu_r8(r.b2 + 0x48) >> 2, nombre), (NUZLOCKE, 3, 0b1011, bytes([0xC0, 0xD5, 0xE0, 0xE0, 0xD9, 0xE2])), 'modo, vidas, reglas (duplicados, shiny, estilo fijo) y nombre de la caja (Fallen)')
    es(G.e.emu_r32(r.b2 + 0x44) != 0, True, 'hay semilla'); es(r.caidos(), [], 'caja Caidos vacia')
T['reto partida nueva'] = (reto_partida_nueva,)
def reto_rivales():
    """Randomlocke: a trainer's Pokemon is another species, the same one in every battle of a game (the rival on Route 103)"""
    visto = []; x, y = O3['rival']; mons = reto_simbolo('gBattleMons')
    for modo in (NORMAL, RANDOMLOCKE, RANDOMLOCKE):
        pon('Route103', x - 1, y, 0, vs={0x4023: 0, 0x4084: 3}, fs={HR: 0, 0x4000: 0}); r = Reto(G); r.pon(modo); q = []; G.run(4, K['R']); G.run(20); G.run(3, K['A'])
        def mira():
            if not G.en_mapa() and G.e.emu_r16(mons + 0x8C): q.append(G.e.emu_r16(mons + 0x8C))
        combate(mira); visto.append(q[-1] if q else None)
    es(None in visto, False, f'se ve al rival {visto}'); es(visto[0] != visto[1], True, f'otra especie {visto}'); es(visto[1], visto[2], 'la misma cada vez')
T['reto randomlocke rival'] = (reto_rivales,)
def reto_tope():
    """the story's level cap: in a challenge nobody passes it by battling; in a Normal game it does not bind"""
    for modo, sube in ((NORMAL, True), (NUZLOCKE, False)):
        r = reto(modo, vs={0x40F7: 5}); r.solo(3); r.ps(0, 21); es(r.nivel(0), 5, 'nivel al empezar'); salvaje(r, BLISSEY, 2); combate(); es(r.nivel(0) > 5, sube, f'sube de nivel en modo {modo} (nivel {r.nivel(0)})')
T['reto tope de nivel'] = (reto_tope,)
def reto_azar():
    """Randomlocke: a zone gives another species than its table's, the same one every time, and a seed gives its own"""
    vistos = []
    for semilla in (0x1234, 0x1234, 0x777):
        r = reto(RANDOMLOCKE, semilla=semilla); salvaje(r, ZIGZAGOON, 2); combate(); vistos.append(r.zona(R101Z))
    es(vistos[0][0], DERROTADO, 'la zona'); es(vistos[0][1] not in (0, ZIGZAGOON), True, f'otra especie {vistos}'); es(vistos[0], vistos[1], 'la misma semilla da lo mismo'); es(vistos[0] != vistos[2], True, f'otra semilla da otra {vistos}')
T['reto randomlocke salvajes'] = (reto_azar,)
T['colision auditoria'] = (auditoria,)
# The PC's boxes from inside (cajas.py builds what the boxes hold): what the hunt of 28 Dec 2026 found, kept fixed.
import cajas as CJ
PC = ('RustboroCity_PokemonCenter_1F', 10, 2)          # the square under a PC; the remade Centers have none
def cj(pc=None, uno=False):
    """the boxes open, filled: from the pause menu, or from a Center's PC by that row of its menu"""
    pon(*(PC if pc is not None else ('OldaleTown', 18, 23)), fs={DEX: 1}); c = CJ.Cajas(G); c.llena()
    if uno: c.solo_uno()
    c.pc(pc) if pc is not None else c.pausa(); return c
def caja_mover():
    """take with the menu, put in an empty place, swap with another, carry to another box; B puts down what is carried"""
    c = cj(); a = c.especies(); c.va('R A A:60'); es(c.estado()['lleva'], 1, 'lleva a Bulbasaur'); c.va('D A A:60'); b = c.especies(); es((b[1], b[7], c.estado()['lleva']), (None, a[1], 1), 'cambio con el de abajo: ahora lleva al otro')
    c.va('D*2 B:60'); b = c.especies(); es((b[19], c.estado()['lleva']), (a[7], 0), 'B lo deja donde esta la flecha')
    c.va('A A:60 U*4 R:90 R:90 D D B:60'); es((c.estado()['caja'], c.especies(2)[8], c.especies()[19]), (2, a[7], None), 'llevado a la caja 3')
T['cajas mover'] = (caja_mover,)
def caja_equipo():
    """a Pokemon taken from the party: the others close ranks inside the tray (they used to fly over the box) and the lit cell follows"""
    c = cj(); box = lambda: G.foto().crop((66, 24, 240, 144)).tobytes(); e = c.equipo(); c.va('START:60'); antes = box(); c.va('A A:160')
    es((c.equipo(), c.estado()['lleva']), (e[1:] + [None], 1), 'equipo sin el primero'); es(box() == antes, True, 'la caja sigue igual (nadie del equipo sobre ella)')
    lit = lambda i: G.foto().getpixel((6 + i % 2 * 29 + 1, 21 + i // 2 * 29 + i % 2 * 8 + 2)); c.va('D'); es((c.estado()['pos'], lit(2) != lit(4)), (2, True), 'la celda encendida sigue a la flecha')
    c.va('R A A:60'); es(c.equipo()[3], e[0], 'cambiado por el cuarto'); c.va('D:60 A A:60'); es((c.equipo(), c.estado()['lleva']), (e[1:4] + [e[0]] + e[5:] + [e[4]], 0), 'puesto al final')
    c.va('B:60 A D*2:20 A:90'); es((c.especies()[0], c.equipo()), (25, e[1:4] + [e[0]] + e[5:] + [e[4]]), 'con el equipo completo no saca')
T['cajas equipo'] = (caja_equipo,)
def caja_ultimo():
    """the last Pokemon of the party does not move, is not stored and is not released"""
    c = cj(uno=True); e = c.equipo(); c.va('START:60')
    for q in ('A A:60 A:60', 'A D*2:20 A:60 A:60', 'A D*4:20 A:60 A:60', 'SEL:30 A:60 A:60 SEL:30'): c.va(q); es((c.equipo(), c.estado()['lleva']), (e, 0), 'sigue en el equipo tras ' + q)
T['cajas ultimo del equipo'] = (caja_ultimo,)
def caja_soltar():
    """released: gone; one that knows Surf comes back"""
    c = cj(); a = c.especies(); c.va('R A D*4:20 A:60 U:20 A:240 A:60 A:60'); es(c.especies()[1], None, 'Bulbasaur suelto')
    c.va('R*2 A D*4:20 A:60 U:20 A:200 A:120 A:120 A:60 A:60'); es(c.especies()[3], a[3], 'el de Surf vuelve')
T['cajas soltar'] = (caja_soltar,)
def caja_grupo():
    """several at once (SELECT, then A held): the group is drawn over its own icons and lands where it is put"""
    c = cj(); a = c.especies(); c.k('SEL', 30); import numpy as np; sin = np.asarray(G.foto().crop((66, 16, 240, 144)).convert('L'), int); G.run(34, 1)
    for d in 'RRD': G.run(4, 1 | K[d]); G.run(30, 1)
    d = (np.asarray(G.foto().crop((66, 16, 240, 144)).convert('L'), int) != sin)[:, 96:]; G.run(60); es(bool(d.any()), False, 'el dibujo de los elegidos cae sobre sus iconos, no a su derecha'); es(c.especies()[:8], [None] * 3 + a[3:6] + [None] * 2, 'cogidos seis lugares')
    c.va('D R*3 D*2 A:60'); b = c.especies(); es((b[21:24], b[27:29], c.estado()['pos']), (a[0:3], a[6:8], 29), 'puestos abajo a la derecha')
    c.va('SEL:30'); G.run(34, 1); G.run(4, 1 | K['L']); G.run(30, 1); G.run(60); c.va('U*2 A:60'); es(c.especies() == b, True, 'no caben sobre otros: nada cambia')
T['cajas grupo'] = (caja_grupo,)
def caja_objetos():
    """the PC's "move items": take one, give it to another, in the box and in the party"""
    c = cj(3); ob = lambda p: c.caja(0, p)['objeto']; c.va('R A A:60 R*3 A A:60 A'); es((ob(1), ob(4)), (0, 28), 'la Pocion pasa a Mew')
    c.va('L*2 A A:60 START:60 R A A:60 A'); es((ob(2), CJ.partes(c.lee(CJ.nm('gParties') + 100, 80))['G'][2] | CJ.partes(c.lee(CJ.nm('gParties') + 100, 80))['G'][3] << 8 & 0x300), (0, 472), 'los Restos, al segundo del equipo')
T['cajas objetos'] = (caja_objetos,)
def caja_nombre():
    """the box's name changed with the keyboard; back from it the screen answers and the panel fills as soon as there is a Pokemon under the arrow"""
    c = cj(); panel = lambda: G.foto().crop((0, 0, 64, 144)).tobytes(); c.va('U'); vacio = panel(); c.va('A D*2:20 A:300 A:30 A:30 START:30 A:300')
    es((c.lee(c.st + 4 + 14 * 30 * 80, 3), c.estado()['area'], panel() == vacio), (CJ.letras('AA', 3), 2, True), 'nombre, flecha en el nombre, panel sin nadie'); c.va('D'); es(panel() != vacio, True, 'panel con datos')
T['cajas nombre'] = (caja_nombre,)
def caja_pc():
    """from a Center's PC: in, B asks, "No" leaves to the PC's menu and from it to the map"""
    c = cj(0); c.va('B:60 D:20 A:200'); es((G.en_mapa(), c.tarea('Task_PCMainMenu')), (True, True), 'de vuelta en el menu del PC'); G.habla(); es(G.libre(), True, 'control')
T['cajas desde el PC'] = (caja_pc,)
def dexnav_abre(m, x, y, vistos=(), capturados=()):
    """the DexNav from the pause menu, where it is the first card while the game has no Pokedex"""
    pon(m, x, y, vs={0x4021: 250}, fs={0x21: 1}); b = G.e.emu_r32(G.S['gSaveBlock1Ptr'])
    for o, q in ((13720, tuple(vistos) + tuple(capturados)), (13849, capturados)):
        for n in q: G.e.emu_w8(b + o + (n - 1) // 8, G.e.emu_r8(b + o + (n - 1) // 8) | 1 << (n - 1) % 8)
    pausa(); G.run(3, K['A']); G.run(120); es((G.en_mapa(), G.e.emu_r32(simbolo('sDexNavUiDataPtr')) != 0), (False, True), 'el DexNav abierto')
def dexnav():
    """the DexNav on Route 101 (src/dexnav.c): opens from the pause menu with its flag set, the cursor walks every row, R registers the species, B goes
    back to the tabs, to the menu and to the map; then A searches: the Pokemon hides in the grass, the player creeps up to it (A held) and its battle begins"""
    k = lambda x, w=12: (G.run(3, x if isinstance(x, int) else K[x]), G.run(w)); ui = simbolo('sDexNavUiDataPtr'); busca = simbolo('sDexNavSearchDataPtr'); POOCHYENA = 261
    for intento in range(8):
        dexnav_abre('Route101', 10, 10, vistos=(265,), capturados=(POOCHYENA, 263)); k('A'); [k('D') for _ in range(4)]; [k('U') for _ in range(4)]; k('D'); k(256, 60); es(G.var(0x404E), POOCHYENA, 'especie registrada con R')
        k('B'); k('B', 150); es((G.en_mapa(), G.e.emu_r32(G.S['sPause']) != 0), (True, True), 'B vuelve al menu de pausa'); k('A', 120); k('A'); k('D'); k('A')
        G.espera(lambda: G.en_mapa() and (G.libre() or not G.e.emu_r8(G.S['gPaletteFade'] + 7) & 0x80 and G.e.emu_r8(G.S['sGlobalScriptContextStatus']) != 2), 600, 'el mapa tras elegir Buscar'); G.run(30)
        p = G.e.emu_r32(busca)
        if not p: continue                                      # "it couldn't be found nearby": the expansion picks the cell at random and may find none
        es(G.e.emu_r16(p), POOCHYENA, 'especie buscada'); meta = (G.e.emu_r16(p + 18) - 7, G.e.emu_r16(p + 20) - 7)
        for _ in range(40):
            a = G.donde()[1]
            if not G.libre() or not G.e.emu_r32(busca): break
            w = R1.camino(a, {meta}, set())
            if not w: break
            for _ in range(90):                                 # one slow step: the direction with A held
                G.run(1, K[LADO[w[0]]] | K['A'])
                if G.donde()[1] != a or not G.libre(): break
            G.run(36, K['A'])                                   # the step ends (a slow one takes 32 frames); A stays down, or pressing it anew would read a sign
        if G.libre() or not G.e.emu_r16(simbolo('gDexNavSpecies')): continue      # no way to it, or it went away (a message): once more
        es(G.e.emu_r16(simbolo('gDexNavSpecies')), POOCHYENA, 'el encuentro'); G.espera(lambda: not G.en_mapa(), 900, 'el combate'); return
    raise Fallo('ocho busquedas sin llegar al Pokemon')
T['dexnav busca'] = (dexnav,)
def dexnav_vacio():
    """on a map without wild Pokemon the DexNav opens, says so, and B goes back"""
    dexnav_abre('LittlerootTown', 10, 10); G.run(3, K['A']); G.run(20); G.run(3, K['B']); G.run(150); es((G.en_mapa(), G.e.emu_r32(G.S['sPause']) != 0), (True, True), 'B vuelve al menu de pausa')
T['dexnav sin Pokemon'] = (dexnav_vacio,)
def dexnav_r():
    """R on the map looks for the registered species: the search begins, or the DexNav says that it found no cell for it"""
    pon('Route101', 10, 10, vs={0x4021: 250, 0x404E: 261}, fs={0x21: 1}); G.run(60); G.run(3, 256); G.run(40)
    es(bool(G.e.emu_r32(simbolo('sDexNavSearchDataPtr'))) or not G.libre(), True, 'la busqueda con R')
T['dexnav R en el mapa'] = (dexnav_r,)
def dexnav_npc():
    """the test man of Littleroot: no to his five other offers, yes to the DexNav, and its flag is set. A is held while a text is printed (that only
    hurries it: a choice wants a new press), and let go before every answer"""
    flag = lambda i: G.e.emu_r8(G.e.emu_r32(G.S['gSaveBlock1Ptr']) + 4720 + i // 8) >> i % 8 & 1
    pon('LittlerootTown', 11, 24); G.run(4, K['U']); G.run(20); es(flag(0x21), 0, 'la bandera antes'); G.run(400, K['A']); G.run(6); G.run(400, K['A']); G.run(6)
    for _ in range(5): G.run(3, K['D']); G.run(20); G.run(400, K['A']); G.run(6)
    G.run(3, K['A']); G.run(120); es(flag(0x21), 1, 'la bandera del DexNav'); G.habla()
T['dexnav cientifico'] = (dexnav_npc,)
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
