#!/usr/bin/env python3
"""Builds the first Pokemon's choice's ground (src/kuronia_starter.c), from the project's root: three leaning strips in the colors of the
three types, wide where the choice is. src/data/kuronia_starter_field.h has one set of tiles, and a map and palettes for each choice.
The sketch is tools/title_mock/ui_mocks.py's "inicial"; the types' colors are the summary's."""
import os, re, sys
sys.argv = sys.argv[:1]; sys.path.insert(0, 'tools/title_mock')
from PIL import Image, ImageDraw
import ui_kit as k
sys.path.insert(0, 'tools/kuronia'); import bag_screen as bag
TYPES = ('grass', 'fire', 'water'); WIDE, THIN = 116, 62; DARK = (8, 10, 18); mix = k.mix
def ground(chosen):
    im = Image.new('RGB', (240, 160), DARK); x = 26
    for i, ty in enumerate(TYPES):
        on = i == chosen; w = WIDE if on else THIN; col = k.c.COL[ty]; x0, x1 = x if i else -60, x + w if i < 2 else 330; q = lambda a, z: [(a, 0), (z, 0), (z - 52, 144), (a - 52, 144)]
        mask = Image.new('L', (240, 160), 0); ImageDraw.Draw(mask).polygon(q(x0 + 2, x1 - 2), fill=255); l = Image.new('RGB', (240, 160), mix(DARK, col, .75 if on else .3)); d = ImageDraw.Draw(l)
        d.polygon(q(x + w - 34, x + w + 80), fill=mix(DARK, col, .58 if on else .22)); d.polygon(q(x + 6, x + 12), fill=mix(DARK, mix(col, k.W, .3), .8 if on else .35)); cx = x + w // 2 - 26
        if on: d.ellipse((cx - 38, 88, cx + 38, 102), fill=mix(DARK, col, .4))
        im.paste(l, (0, 0), mask); x += w
    d = ImageDraw.Draw(im); d.rectangle((0, 144, 239, 159), fill=k.BACK); d.line((0, 144, 239, 144), fill=k.LINE); return im
def main():
    tiles = []; where = {}; out = []
    for c in range(3):
        t, tmap, pals = bag.pack(ground(c)); assert len(pals) == 1, len(pals); words = []
        for e in tmap:
            if e == 0: words.append(0); continue
            q = t[e[0]]
            if q not in where: where[q] = len(tiles); tiles.append(q)
            words.append(where[q])
        out.append((words, [(0, 0, 0)] + pals[0]))
    print(len(tiles), 'tiles'); assert len(tiles) < 1000
    with open('src/data/kuronia_starter_field.h', 'w') as f:
        f.write('// Made by tools/kuronia/starter_screen.py\n\nstatic const u32 sFieldTiles[] =\n{\n')
        for t in tiles: f.write('    ' + ' '.join('0x' + ''.join('%X' % v for v in reversed(r)) + ',' for r in t) + '\n')
        f.write('};\n\nstatic const u16 sFieldMaps[3][32 * 20] =\n{\n')
        for w, _ in out: f.write('    {\n' + ''.join('        ' + ' '.join('%d,' % v for v in w[r * 32:r * 32 + 32]) + '\n' for r in range(20)) + '    },\n')
        f.write('};\n\nstatic const u16 sFieldPals[3][16] =\n{\n')
        for _, p in out: f.write('    {' + ', '.join('RGB(%d, %d, %d)' % c for c in p) + '},\n')
        f.write('};\n\nstatic const u16 sTypeColors[3] = {' + ', '.join('RGB(%d, %d, %d)' % tuple(v >> 3 for v in k.c.COL[t]) for t in TYPES) + '};\n')
if __name__ == '__main__': main()
