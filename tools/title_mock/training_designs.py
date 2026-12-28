#!/usr/bin/env python3
"""Sketches: the base training of X/Y and Omega Ruby/Alpha Sapphire's Super Training (the punching bags), in the look of the Pokédex's pages:
Black 2 and White 2's red with its grid, the Pokémon at the left over the color of its type, near-black leaning plates, gold for what is chosen.
The bags are Noom's (graphics/kuronia/training/src). Run from the project's root; writes previews/menu/entreno_boceto.png. Example data."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dex_pages_designs import *
SRC = 'graphics/kuronia/training/src/'
bag = lambda f: Image.open(SRC + f + '.png').convert('RGBA')
STATS = ('PS', 'Ataque', 'Defensa', 'Velocidad', 'Def. Esp.', 'At. Esp.')        # around the hexagon, clockwise from the top

def hexagon(im, cx, cy, r, base, evs):
    """the species' base stats (dark) and over them what the effort has added (gold), as X/Y draws them"""
    d = ImageDraw.Draw(im); P_ = lambda k, v: (cx + r * v * math.sin(k * math.pi / 3), cy - r * v * math.cos(k * math.pi / 3))
    q = [P_(k, 1) for k in range(6)]; d.polygon(q, fill=P['plate']); d.line(q + [q[0]], fill=P['edge'])
    for k in range(6): d.line((cx, cy) + P_(k, 1), fill=P['cell'])
    b = [P_(k, .25 + .75 * min(v, 160) / 160) for k, v in enumerate(base)]; e = [P_(k, min(1, .25 + .75 * min(v, 160) / 160 + .30 * w / 252)) for k, (v, w) in enumerate(zip(base, evs))]
    d.polygon(e, fill=GOLD); d.polygon(b, fill=P['edge']); d.line(b + [b[0]], fill=W)
def screen(sel, hung, hits, need, evs, note=None, lunge=0, swing=0, burst=False):
    im = ground(); strip(im, title='Entreno base'); col = side(im, 'water'); pic_x = lunge
    if lunge: im.alpha_composite(dg.outlined(front('mudkip'), mix(col, W, .85)), (11 + lunge, 37))
    else: pic(im, 'mudkip', col)
    under(im, col, 110); e = t(im, 7, 111, 'Mudkip', W, 'narrow'); t(im, 84, 113, 'Nv. 12', mix(col, W, .7), at='r')
    d = ImageDraw.Draw(im); tot = sum(evs); t(im, 7, 127, 'Esfuerzo', mix(col, W, .7)); t(im, 86, 127, '%d/510' % tot, at='r'); d.rectangle((7, 139, 84, 141), fill=DARK); d.rectangle((7, 139, 7 + 77 * tot // 510, 141), fill=GOLD)
    # the bag, hung from the strip just past the arc
    g = bag(hung)
    if swing: g = g.rotate(-swing, resample=0, center=(g.width // 2, 0), expand=False)
    if not burst: im.alpha_composite(g, (104 - g.width // 2 + swing // 3, 14))
    else: [d.line((104 + 9 * math.cos(a), 44 + 9 * math.sin(a), 104 + 17 * math.cos(a), 44 + 17 * math.sin(a)), fill=GOLD, width=2) for a in [k * math.pi / 4 for k in range(8)]]
    d.rectangle((93, 68, 115, 71), fill=DARK); d.rectangle((93, 68, 93 + 22 * hits // need, 71), fill=GOLD); t(im, 104, 71, '%d/%d' % (hits, need), SOFTW, at='c')
    hexagon(im, 180, 50, 27, (50, 70, 50, 40, 50, 50), evs)
    for k, (n, v) in enumerate(zip(('PS', 'Atq', 'Def', 'Vel', 'DfE', 'AtE'), evs)):
        x = 180 + 37 * math.sin(k * math.pi / 3) * (1.18 if k % 3 else 1); y = 50 - 34 * math.cos(k * math.pi / 3) - 6
        if k % 3: t(im, x, y - 4, n, SOFTW, at='c'); t(im, x, y + 6, str(v), P['num_on'] if v else NONE, at='c')
        else: e = t(im, x - 12, y, n, SOFTW); t(im, e + 4, y, str(v), P['num_on'] if v else NONE)
    B = [('Saco normal', '', 'Da sacos'), ('Saco Ataque S', 'x3', 'Atq +1'), ('Saco Ataque M', 'x1', 'Atq +4'), ('Saco Velocidad L', 'x2', 'Vel +12'), ('Saco Reinicio', 'x1', 'Borra')]
    for j in range(3):
        i = sel - 1 + j
        if not 0 <= i < len(B): continue
        y = 90 + j * 18; x = 96 + (0, 2, 5)[j]; plate(im, x, y, 15, i == sel); n, k, w = B[i]; t(im, x + 9, y + 1, n, W if i == sel else P['name'], limit=176 - x); t(im, 196, y + 1, k, P['num_on'] if i == sel else SOFTW, at='r'); t(im, 234, y + 1, w, SOFTW if i != sel else W, at='r')
    d = ImageDraw.Draw(im); d.rectangle((237, 90, 238, 141), fill=P['cell']); d.rectangle((237, 90 + sel * 8, 238, 108 + sel * 8), fill=GOLD)
    bar(im, [('A', 'Golpear'), ('L/R', 'Otro'), ('B', 'Salir')], note); return im

if __name__ == '__main__':
    sheet('entreno', [('1. Elegir saco (el normal da sacos al romperse)', screen(1, 'Saco_Ataque_S', 0, 10, (0, 12, 0, 0, 0, 4))),
                      ('2. A: golpea, el saco se mece y la barra sube', screen(2, 'Saco_Ataque_M', 14, 25, (0, 12, 0, 0, 0, 4), lunge=14, swing=14)),
                      ('3. Saco roto: suben los puntos de esfuerzo', screen(2, 'Saco_Ataque_M', 25, 25, (0, 16, 0, 0, 0, 4), '¡Ataque +4!', burst=True)),
                      ('4. Ya entrenado: el oro crece sobre los stats base', screen(3, 'Saco_Velocidad_L', 31, 50, (6, 252, 0, 200, 0, 4)))])
    if MISSING: print('letters the font lacks:', MISSING)
