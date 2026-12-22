#!/usr/bin/env python3
"""Builds the pause menu's wheel icons from Tessera's start-menu icons.

Each icon becomes graphics/kuronia/pause/<name>.png: 32x64, the plain picture over the chosen one. The two halves
are drawn with two different palettes (pause_plain.pal and pause_chosen.pal), so the PNG's own palette is only the
plain one. Run from the project's root.
"""
import os
from PIL import Image

SRC = 'tools/kuronia/tessera/menu_icons/'
OUT = 'graphics/kuronia/pause/'
ICONS = ['pokedex', 'dexnav', 'pokemon', 'bag', 'town_map', 'trainer_card', 'save', 'options']

def colors_of(suffix):
    seen = []
    for n in ICONS:
        im = Image.open(SRC + n + suffix + '.png').convert('RGBA')
        for r, g, b, a in im.get_flattened_data() if hasattr(im, 'get_flattened_data') else im.getdata():
            c = (r >> 3 << 3, g >> 3 << 3, b >> 3 << 3)
            if a > 127 and c not in seen: seen.append(c)
    return seen

def nearest(c, pal): return min(range(len(pal)), key=lambda i: sum((a - b) ** 2 for a, b in zip(c, pal[i])))

def fit(cols):
    """At most 15 colors: the closest pairs are merged until they fit."""
    cols = list(cols)
    while len(cols) > 15:
        i, j = min(((i, j) for i in range(len(cols)) for j in range(i + 1, len(cols))), key=lambda p: sum((a - b) ** 2 for a, b in zip(cols[p[0]], cols[p[1]])))
        cols.pop(j)
    return cols

def write_pal(path, cols):
    cols = [(0, 255, 0)] + cols + [(0, 0, 0)] * (15 - len(cols))
    with open(path, 'w', newline='\r\n') as f: f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))
    return cols

def main():
    os.makedirs(OUT, exist_ok=True)
    plain = write_pal(OUT + 'pause_plain.pal', fit(colors_of('')))
    chosen = write_pal(OUT + 'pause_chosen.pal', fit(colors_of('_selected')))
    for n in ICONS:
        out = Image.new('P', (32, 64), 0); out.putpalette([v for c in plain for v in c])
        for half, (suffix, pal) in enumerate((('', plain), ('_selected', chosen))):
            im = Image.open(SRC + n + suffix + '.png').convert('RGBA'); px = im.load()
            for y in range(32):
                for x in range(32):
                    r, g, b, a = px[x, y]
                    if a > 127: out.putpixel((x, y + 32 * half), 1 + nearest((r >> 3 << 3, g >> 3 << 3, b >> 3 << 3), pal[1:]))
        out.save(OUT + n + '.png')
    print('plain', len(colors_of('')), 'chosen', len(colors_of('_selected')))

if __name__ == '__main__':
    main()
