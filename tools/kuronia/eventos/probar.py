"""probar.py [words] : plays every scene of the remade maps in seconds, without a window. With words, only the scenes whose name holds one.
Photos of what fails go to /tmp/ref/fallo_*.png; --fotos keeps one of every scene."""
import os, sys, time, traceback
from multiprocessing import Pool
from juego import *
from eventos import Mapa, D as DIR
INTRO, PUEBLO, R101, CASA_A, CASA_B, RIVAL = 0x92, 0x50, 0x60, 0x82, 0x8C, 0x8D; RESCATE, AVENTURA = 0x52, 0x74
SIN_CAMION = {0x51: 1, 0x2F0: 1, 0x2F2: 1, 0x2F3: 1, 0x2F9: 1, 0x2FA: 1}
MAMA, GEMELA = 4, 1; L = Mapa('LittlerootTown'); E = L.E; R1 = Mapa('Route101'); SUR = [R1.E['puertas'][k] for k in ('sur izq', 'sur der')]; NOR = [R1.E['puertas'][k] for k in ('norte izq', 'norte der')]; G = None; BASE = open(AQUI + '/base.sav', 'rb').read()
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
    if n in '01': pon('Route101', *SUR[int(n)], chica, 3); cambia_mapa('D', 'LittlerootTown')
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
    pon('Route101', *SUR[i], 0, 0, 0); cambia_mapa('D', 'LittlerootTown'); c = tuple(E['disparadores'][('gemela izq', 'gemela der')[i]]); a = G.objeto(GEMELA); G.paso('D'); G.habla(); G.run(20)
    es(G.donde()[1], (c[0], c[1] + 1), 'empujado a'); es(G.objeto(GEMELA), a, 'la gemela vuelve')
def ayuda():
    pon('Route101', *SUR[1], 0, 1, 0); cambia_mapa('D', 'LittlerootTown'); G.paso('D'); G.habla(); es(G.var(PUEBLO), 2, 'estado')
def puerta(k, dentro):
    x, y = E['puertas'][k]; pon('LittlerootTown', x, y + 1); cambia_mapa('U', dentro); cambia_mapa('D', 'LittlerootTown'); es(G.donde()[1], (x, y + 1), 'sale a')
def norte(i):
    x, y = E['puertas'][('norte izq', 'norte der')[i]]; pon('LittlerootTown', x, y + 1); G.paso('U'); cambia_mapa('U', 'Route101'); cambia_mapa('D', 'LittlerootTown'); es(G.donde()[1], (x, y), 'vuelve a')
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
    x, y = E['puertas'][('norte izq', 'norte der')[i]]; pon('LittlerootTown', x, y + 1, chica, 2, 0, {R101: 0, INTRO: 7}, {0x860: 0, 0x2D0: 0, 0x2EE: 0, 0x2BC: 0, 0x381: 1, 0x3DF: 1}); G.paso('U'); G.run(2, K['U'])
    for _ in range(400):
        G.run(1, K['U'] if G.donde()[0] == mapa('LittlerootTown') else 0)
        if G.donde()[0] == mapa('Route101') and not G.libre() and G.en_mapa() and G.objeto(ABEDUL): break
    malas = set(); z = R1.E['rescate']
    def mira():
        for k in (ABEDUL, ZIG):
            m = G.objeto(k)
            if m and m[0] not in R1.libre: malas.add((k, m[0]))
    G.habla(6000, mira); es(malas, set(), 'pisan'); es(G.var(R101), 2, 'estado'); es([list(G.objeto(k)[0]) for k in (ABEDUL, ZIG)], [z['Abedul acaba en'], z['Zigzagoon acaba en']], 'acaban en'); es(G.donde()[1], (SUR[i][0], SUR[i][1] - 4), 'jugador')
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
    if sube: ir((b[0], b[1] + 1), R1); G.paso('U'); cambia_mapa('U', 'OldaleTown') if G.donde()[0] == mapa('Route101') else None; G.run(60); es(G.donde()[0], mapa('OldaleTown'), 'mapa')
    else:
        r = R1.E['repisa']; ir((r[0], r[1] - 1), R1); G.paso('D'); G.run(60); es(G.donde()[1], (r[0], r[1] + 1), 'salta a'); G.paso('U'); G.run(20); es(G.donde()[1], (r[0], r[1] + 1), 'la repisa no se sube'); ir((b[0], b[1] - 1), R1); G.paso('D'); cambia_mapa('D', 'LittlerootTown')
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
def puerta_escaso(i, dentro):
    x, y = [(w['x'], w['y']) for w in O1.j['warp_events']][i]; pon('OldaleTown', x, y + 1); cambia_mapa('U', dentro); cambia_mapa('D', 'OldaleTown'); es(G.donde()[1], (x, y + 1), 'sale a')
for i, d in enumerate(('House1', 'House2', 'PokemonCenter_1F', 'Mart')): T['escaso puerta ' + d] = (puerta_escaso, i, 'OldaleTown_' + d)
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
