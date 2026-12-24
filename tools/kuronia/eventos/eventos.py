"""eventos.py : where every event of a remade map is. The game never reads this folder: it is Claude's reference.
  eventos.py revisar            compares the .json of each map with the game's files, and checks that the places make sense
  eventos.py aplicar [MAPA]     writes the .json into map.json and scripts.inc; the walks of the shoes scene are worked out again
Cells are the ones of map.json."""
import heapq, json, os, re, sys, glob
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(AQUI + '/../../..'); D = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}
class Mapa:
    def __init__(s, n):
        s.n = n; s.E = json.load(open(f'{AQUI}/{n}.json')); s.pj, s.ps = f'{R}/data/maps/{n}/map.json', f'{R}/data/maps/{n}/scripts.inc'; s.j = json.load(open(s.pj)); s.s = open(s.ps).read()
        l = next(l for l in json.load(open(R + '/data/layouts/layouts.json'))['layouts'] if l.get('id') == s.j['layout']); g = np.fromfile(f"{R}/{l['blockdata_filepath']}", '<u2').reshape(l['height'], l['width'])
        s.libre = {(x, y) for y in range(l['height']) for x in range(l['width']) if g[y, x] >> 10 == 3 << 2}; s.agua = {(x, y) for y in range(l['height']) for x in range(l['width']) if g[y, x] >> 10 == 1 << 2}
        s.sincroniza(); s.salidas = {(w['x'], w['y']) for w in s.j['warp_events']}
    def camino(s, a, fin, muro=()):
        """directions from a to the nearest cell of fin, with few turns; None if there is no way"""
        q = [(0, a, '', ())]; v = set()
        while q:
            c, p, d, w = heapq.heappop(q)
            if p in fin: return list(w)
            if (p, d) in v: continue
            v.add((p, d))
            for k, (x, y) in D.items():
                n = (p[0] + x, p[1] + y)
                if n in s.libre and n not in muro and n not in s.salidas: heapq.heappush(q, (c + 10 + (k != d), n, k, w + (k,)))
    def bloque(s, et):
        m = re.search(r'^%s::?\n(?:.*\n)*?(?=\n|\Z)' % et, s.s, re.M); assert m, et; return m
    def cambia(s, et, nuevo): m = s.bloque(et); s.s = s.s[:m.start()] + nuevo + s.s[m.end():]
    def listas(s): return ((s.E[k], s.j[v]) for k, v in (('objetos', 'object_events'), ('puertas', 'warp_events'), ('disparadores', 'coord_events'), ('letreros', 'bg_events')))
    def orden(s, g, escribe):
        """the coordinates of one script line"""
        m = s.bloque(g['guion']); r = re.compile(r'(\t%s,? )(\d+), (\d+)' % re.escape(g['orden'])); q = r.findall(m[0]); assert q, g
        if escribe: s.cambia(g['guion'], r.sub(lambda k: f"{k[1]}{g['en'][0]}, {g['en'][1]}", m[0]))
        return all([int(a), int(b)] == g['en'] for _, a, b in q)
    def zapatillas(s, escribe=False):
        """Mom's walks, for every trigger. She stops at whichever side of the player is nearest"""
        z = s.E.get('zapatillas'); bien = True
        if not z: return True
        P = 'LittlerootTown_'
        for n, c in z['casillas'].items():
            c = tuple(c)
            for g in ('',) if n in '01' else ('Male', 'Female'):
                a = tuple(z['mama_norte'][n] if not g else z['mama_chico'] if g == 'Male' else z['mama_chica']); lados = {(c[0] + x, c[1] + y): (k, v) for (k, (x, y)), v in zip(D.items(), ('down', 'up', 'right', 'left'))}
                w = s.camino(a, set(lados), {c}); assert w is not None, f'mama no llega a la casilla {c}'
                p = a; [p := (p[0] + D[k][0], p[1] + D[k][1]) for k in w]; mira, ella = lados[p]
                ida = ''.join(f'\twalk_{k}\n' for k in w) + (f'\twalk_in_place_faster_{ella}\n' if (w or ['down'])[-1] != ella else ''); op = dict(up='down', down='up', left='right', right='left'); vuelta = ''.join(f'\twalk_{op[k]}\n' for k in w[::-1]) + ('\twalk_in_place_faster_up\n' if g == 'Male' and (not w or w[0] != 'down') else '')
                for t, q in ((f'{P}Movement_MomApproachPlayer{g}{n}', ida), (f'{P}Movement_MomReturnHome{g}{n}', vuelta)):
                    nuevo = f'{t}:\n{q}\tstep_end\n'; bien &= s.bloque(t)[0] == nuevo
                    if escribe: s.cambia(t, nuevo)
                t = f'{P}EventScript_MomApproachPlayer{g}{n}'; v = s.bloque(t)[0]; nuevo = re.sub(r'(LOCALID_PLAYER, Common_Movement_WalkInPlaceFaster)\w+', r'\g<1>' + mira.capitalize(), v); bien &= v == nuevo
                if escribe: s.cambia(t, nuevo)
        return bien
    def sincroniza(s):
        z = s.E.get('zapatillas')
        if z:                                                   # the triggers of the scene come from the scene itself
            for k in [k for k in s.E['disparadores'] if k.startswith('zapatillas ')]: s.E['disparadores'][k] = z['casillas'].get(k[-1], [0, 0])
    def aplicar(s):
        sobra = [f'zapatillas {n}' for n in '012345' if s.E.get('zapatillas') and n not in s.E['zapatillas']['casillas']]
        for a, b in s.listas():
            assert len(a) == len(b), (len(a), len(b))
            for (k, (x, y)), o in zip(a.items(), b): o['x'], o['y'] = x, y; k in sobra and o.update(var_value='99')       # a trigger without a cell never fires
            for k, o in zip(a, b):
                if k.startswith('zapatillas ') and k not in sobra: o['var_value'] = '3'
        for g in s.E['guion']: s.orden(g, True)
        s.zapatillas(True); open(s.pj, 'w').write(json.dumps(s.j, indent=2, ensure_ascii=False) + '\n'); open(s.ps, 'w').write(s.s)
    def revisar(s):
        mal = []
        for a, b in s.listas():
            if len(a) != len(b): mal.append(f'faltan o sobran eventos: {len(a)} aqui, {len(b)} en el juego'); continue
            for (k, p), o in zip(a.items(), b):
                if [o['x'], o['y']] != p: mal.append(f"{k}: aqui {p}, en el juego {[o['x'], o['y']]}")
                if b is s.j['coord_events'] and p != [0, 0] and tuple(p) not in s.libre: mal.append(f'{k}: {p} no se puede pisar')
                if b is s.j['object_events'] and tuple(p) not in s.libre | s.agua | s.salidas and not k.startswith('camion'): mal.append(f'{k}: {p} esta dentro de algo')
        for g in s.E['guion']:
            if not s.orden(g, False): mal.append(f"{g['guion']}: no dice {g['en']}")
        z = s.E.get('zapatillas')
        if z:
            if not s.zapatillas(): mal.append('zapatillas: los pasos de mama no corresponden a las casillas')
            muro = {tuple(c) for n, c in z['casillas'].items() if n not in '01'}
            if s.camino(tuple(z['desde']), {tuple(z['hasta'])}, muro): mal.append('zapatillas: se puede pasar sin pisar la fila')
        return mal
def mapas(): return sorted(os.path.basename(f)[:-5] for f in glob.glob(AQUI + '/*.json'))
if __name__ == '__main__':
    if sys.argv[1:2] == ['aplicar']: [Mapa(n).aplicar() for n in sys.argv[2:] or mapas()]
    malo = 0
    for n in mapas(): m = Mapa(n).revisar(); malo += len(m); print(n, 'bien' if not m else '\n  ' + '\n  '.join(m))
    sys.exit(bool(malo))
