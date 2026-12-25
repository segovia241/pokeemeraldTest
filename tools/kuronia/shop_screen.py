#!/usr/bin/env python3
"""Builds the shop's shelves (src/kuronia_shop.c) from their sketch, tools/title_mock/shop_shelf_mock.py. Run from the project's root.
graphics/kuronia/shop/: one, two and long .png, 240x80, what goes from y 24 to 103 (one shelf under the awning, two shelves, two shelves
with room for the bar at the right), without things nor prices; beam.png, the light over the chosen thing, 64x32 for two shelves over
64x64 for one. src/data/kuronia_shop_pals.h has the palettes. The awning's rows of tiles have a palette of their own, and so has the bar's
column; both keep the shelves' places for what the game draws: enum SHELF_ below is the same as in kuronia_shop.c."""
import os, sys
sys.argv = sys.argv[:1]; sys.path.insert(0, 'tools/title_mock')
import numpy as np
from PIL import Image, ImageDraw
import shop_shelf_mock as k
OUT = 'graphics/kuronia/shop/'; os.makedirs(OUT, exist_ok=True); q5 = lambda c: tuple(int(v) >> 3 for v in c)
KEY = (255, 0, 255)
FIXED = [k.TOP, (186, 214, 246), (70, 98, 150), k.LIP, k.LIP2]                              # 1-5: board, its light, rail's edge, rail, tag
LETTERS = [(255, 255, 255), k.YEL, (240, 88, 88), (24, 80, 152), (4, 6, 12)]                # 11-15
def empty(one, wide):
    im = Image.new('RGBA', (240, 160), KEY + (255,)); k.frame(im, 28, 103)
    if one: k.shelf(im, 42, 48, [], None, 0, (), True); k.awning(im, 28)
    else: [k.shelf(im, 28 + r * 38, 25, [], None, 0, (), wide) for r in range(2)]
    return np.array(im.convert('RGB'))[24:104]
def beam(h):
    a, c = [Image.new('RGBA', (240, 160), KEY + (255,)) for _ in range(2)]; k.shelf(a, 40, h, [], 2, 0, (), True); k.shelf(c, 40, h, [], None, 0, (), True)
    a, c = [np.array(i.convert('RGB')) for i in (a, c)]; a[(a == c).all(-1)] = KEY; a[:43] = KEY; a[40 + h:] = KEY
    o = np.zeros((64 if h > 32 else 32, 64, 3), np.uint8); o[:] = KEY; o[-h:] = a[40:40 + h, 120 - 32:120 + 32]; return o                 # its foot is the picture's
def colors(px, n):
    """at most n of them; the least used go to the one they look most like"""
    u, w = np.unique(px.reshape(-1, 3) >> 3, axis=0, return_counts=True); L = {tuple(map(int, c)): int(v) for c, v in zip(u, w) if tuple(c) != q5(KEY)}
    while len(L) > n: c = min(L, key=L.get); v = L.pop(c); e = min(L, key=lambda o: sum((x - y) ** 2 for x, y in zip(o, c))); L[e] += v
    return list(L)
def index(px, pal):
    p = np.array(pal[1:], int); d = (((px[..., None, :] >> 3).astype(int) - p) ** 2).sum(-1); o = d.argmin(-1) + 1; o[(px == KEY).all(-1)] = 0; return o.astype(np.uint8)
def save(n, a, pal): i = Image.fromarray(a, 'P'); i.putpalette([v << 3 for c in pal for v in c] + [0] * (768 - 48)); i.save(OUT + n + '.png', bits=4)
one, two, long_ = empty(True, True), empty(False, True), empty(False, False)
fix, let = [q5(c) for c in FIXED], [q5(c) for c in LETTERS]
def rest(px, n, have):  # the colors that no fixed place has already
    m = ~np.isin((px.reshape(-1, 3) >> 3) @ [1024, 32, 1], [np.dot(c, [1024, 32, 1]) for c in have]); return colors(px.reshape(-1, 3)[m][:, None], n)
free = rest(np.concatenate([one[24:], two, long_]), 5, fix + let); SHELF = [(0, 0, 0)] + fix + (free + [(0, 0, 0)] * 5)[:5] + let
top = colors(one[:24], 15); AWNING = [(0, 0, 0)] + (top + [(0, 0, 0)] * 15)[:15]
BAR = list(SHELF); BAR[14] = q5(k.T['slant'])
a = index(one, SHELF); a[:24] = index(one[:24], AWNING); save('one', a, SHELF); save('two', index(two, SHELF), SHELF); save('long', index(long_, SHELF), SHELF)
short, tall = beam(25), beam(48); b = np.concatenate([short, tall]); BEAM = [(0, 0, 0)] + colors(b, 14); BEAM += [(0, 0, 0)] * (15 - len(BEAM)) + [(31, 31, 31)]; bi = index(b, BEAM[:15]); save('beam', bi, BEAM)
with open('src/data/kuronia_shop_pals.h', 'w') as f:
    f.write('// Made by tools/kuronia/shop_screen.py\n\n')
    for n, p in (('Shelf', SHELF), ('Awning', AWNING), ('Bar', BAR), ('Beam', BEAM)): f.write(f'static const u16 s{n}Pal[16] =\n{{\n    ' + ', '.join('RGB(%d, %d, %d)' % c for c in p) + ',\n};\n')
    f.write('static const u16 sPanelColor[] = {RGB(%d, %d, %d)};\n' % q5(k.T['panel']))
print('free', free, 'awning', len(top), 'beam', len(set(BEAM)))
