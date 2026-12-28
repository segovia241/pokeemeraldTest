#!/usr/bin/env python3
"""Hoenn's three files for hgss_map.py, made once from the game's own map: the land is what is not sea in graphics/pokenav/region_map (rounded), the high
land its light patches, the mountain the ground around Mt. Chimney and the desert; the grid is src/data/region_map/region_map_layout.h.
After this the files in regions/hoenn/ are edited by hand: running it again writes over them."""
import os, re, sys
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hgss_map as M
D = M.AQUI + '/regions/hoenn'; os.makedirs(D, exist_ok=True)
t = Image.open('graphics/pokenav/region_map/map.png'); a = np.array(t); m = np.fromfile('graphics/pokenav/region_map/map.bin', dtype='u1').reshape(64, 64)[:20, :30]; o = np.zeros((160, 240), np.uint8)
for y in range(20):
    for x in range(30): ty, tx = divmod(int(m[y, x]), 16); o[y * 8:y * 8 + 8, x * 8:x * 8 + 8] = a[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
i = Image.fromarray(o, 'P'); i.putpalette(t.getpalette()); A = np.array(i.convert('RGB')).astype(int); i.convert('RGB').save(D + '/game_map.png')
blur = lambda mask, r, cut: np.array(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))) > cut
land = ~((A[..., 2] > A[..., 1]) & (A[..., 2] > A[..., 0])); land = np.array(Image.fromarray((land * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.6))) > 120
dl = M.depth(land, 4); high = blur((A[..., 0] > 110) & (A[..., 1] > 150) & (A[..., 2] < 110), 2.2, 110) & (dl >= 4); yy, xx = np.mgrid[0:160, 0:240]; mount = np.zeros((160, 240), bool)
for cx, cy, r in ((60, 30, 22), (40, 26, 16), (74, 44, 14), (26, 22, 10)): mount |= (xx - cx) ** 2 + ((yy - cy) * 1.25) ** 2 < r * r
mount &= dl >= 4; p = np.zeros((160, 240, 3), np.uint8); p[:] = M.TERRAIN['sea']; p[land] = M.TERRAIN['land']; p[high] = M.TERRAIN['high']; p[mount] = M.TERRAIN['mountain']; Image.fromarray(p).save(D + '/terrain.png')
G = [re.findall(r'MAPSEC_(\w+)', l) for l in open('src/data/region_map/region_map_layout.h').read().split('\n') if l.strip().startswith('{MAPSEC')][:15]
SEA = {105, 106, 107, 108, 109, 122, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134}; signs = {}; rows = []; letters = iter('ABCDEFGHIJKLMNOQSTUVXYZ0123456789')
for row in G:
    s = ''
    for n in row:
        r = re.match(r'ROUTE_(\d+)', n)
        if n == 'NONE' or n == 'MT_CHIMNEY': s += '.'                       # the mountain is drawn, not a block
        elif r: s += 'w' if int(r.group(1)) in SEA else 'r'
        elif n.endswith(('_TOWN', '_CITY')): signs.setdefault(n, next(letters)); s += signs[n]
        else: s += 'P' if n in ('SAFARI_ZONE', 'BATTLE_FRONTIER') else 'p'
    rows.append(s)
open(D + '/grid.txt', 'w').write('# Hoenn, from the game\'s grid. . nothing, r land route, w sea route, p small place, P wide place; the towns:\n# ' + ', '.join(f'{v} {k}' for k, v in signs.items()) + '\n' + '\n'.join(rows) + '\n')
obj = (('mountain_big', 62, 30), ('mountain', 40, 24), ('hill_big', 78, 44), ('hill', 24, 28), ('tree1', 22, 78), ('tree2', 30, 84), ('tree3', 16, 90), ('autumn1', 110, 22), ('autumn2', 120, 28), ('autumn3', 104, 30),
       ('tree1', 150, 38), ('tree2', 160, 44), ('hill_small', 70, 96), ('tree3', 60, 104), ('tree2', 96, 70), ('hill', 132, 44))
open(D + '/objects.txt', 'w').write('# piece x y (the middle). Placed by eye: not all stand for a real place.\n' + ''.join(f'{n} {x} {y}\n' for n, x, y in obj if land[y, x]))
