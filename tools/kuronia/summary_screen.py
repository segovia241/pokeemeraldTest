#!/usr/bin/env python3
"""Builds the summary screen's pictures (src/kuronia_summary.c). Run from the project's root.

  src/data/kuronia_summary_field.h         the ground behind everything, as tiles and a map: the party menu's regions,
                                           the Pokemon's own wide one at the right; its colors are set by the type
  graphics/kuronia/summary/head.png        the head: a leaning tab per page, each with a fill and an edge of its own
  graphics/kuronia/summary/marks.png       in the party plate's palette: the six marks, off and on (8x8 cells), and a ball
  graphics/kuronia/summary/categories.png  sprites: physical, special, status (32x16 each, one under another)

The field's palette: 1 dark, 2 3 the dim region at the left, 4 light 5 base 6 deep 7 deeper (the Pokemon's region),
8 its sheen, 9 the cut's gap, 10 its bright line, 11 the line of the type's color beside it."""
import os, importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('ps', 'tools/kuronia/party_screen.py'); ps = importlib.util.module_from_spec(spec); spec.loader.exec_module(ps)
OUT = 'graphics/kuronia/summary/'; K = 'tools/kuronia/tessera/'
S = '/home/claude/segovia241/tessera/addons/tessera_pokebw2/art/bw2/ui/summary/'
TOP, FOOT = 16, 144
DARK, LEFT, LEFT2, LIGHT, BASE, DEEP, DEEPER, SHEEN, GAP, BRIGHT, ACCENT = range(1, 12)

def field():
    im = Image.new('P', (240, 160), DARK); rect = [(0, TOP), (240, TOP), (240, FOOT), (0, FOOT)]
    band = lambda t0, t1: ps.clip(ps.clip(rect, 1, 2, t0 + 2 * TOP, False), 1, 2, t1 + 2 * TOP, True)
    def fill(t0, t1, a, b=None):
        mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).polygon(band(t0, t1), fill=255); m = np.asarray(mask) > 0; px = np.asarray(im).copy()
        yy, xx = np.indices(px.shape); px[m] = a
        if b is not None: px[m & ((xx + yy) % 2 == 0)] = b
        im.paste(Image.fromarray(px), (0, 0))
    fill(-10, 40, LEFT); fill(40, 60, LEFT, LEFT2); fill(60, 268, LEFT2)
    fill(268, 296, LIGHT); fill(296, 384, BASE); fill(384, 400, BASE, DEEP); fill(400, 440, DEEP); fill(440, 452, DEEP, DEEPER); fill(452, 600, DEEPER)
    fill(308, 310, SHEEN); fill(316, 318, SHEEN); fill(262, 273, GAP); fill(266, 268, BRIGHT); fill(274, 276, ACCENT)
    a = np.asarray(im); tiles = [tuple([(0,) * 8] * 8)]; where = {tiles[0]: 0}; tmap = []
    for ty in range(20):
        for tx in range(32):
            if tx >= 30 or ty < TOP // 8 or ty >= FOOT // 8: tmap.append(0); continue
            t = tuple(tuple(int(v) for v in a[ty * 8 + y, tx * 8:tx * 8 + 8]) for y in range(8))
            if t not in where: where[t] = len(tiles); tiles.append(t)
            tmap.append(where[t])
    words = [sum(r[i] << (4 * i) for i in range(8)) for t in tiles for r in t]
    with open('src/data/kuronia_summary_field.h', 'w') as f:
        f.write('// The summary screen\'s ground. Written by tools/kuronia/summary_screen.py; do not edit by hand.\nstatic const u32 sFieldTiles[] = {\n')
        for i in range(0, len(words), 8): f.write('    ' + ' '.join('0x%08X,' % w for w in words[i:i + 8]) + '\n')
        f.write('};\nstatic const u16 sFieldMap[] = {\n')
        for i in range(0, len(tmap), 32): f.write('    ' + ' '.join('0x%04X,' % v for v in tmap[i:i + 32]) + '\n')
        f.write('};\n')
    print('field: %d tiles' % len(tiles))

H_BG, H_LINE, H_WHITE, H_SOFT, H_INK = 1, 2, 11, 12, 13     # then a fill and an edge for each of the four tabs (3 + 2i, 4 + 2i)
HEAD_PAL = [(0, 255, 0), (8, 10, 18), (60, 150, 230)] + [(16, 22, 36), (40, 58, 86)] * 4 + [(255, 255, 255), (150, 160, 184), (0, 16, 32)]

def head():
    im = ps.indexed(240, 16, HEAD_PAL); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=H_BG)
    for i in range(4):
        x = 6 + i * 44; poly = [(x + 6, 1), (x + 44, 1), (x + 38, 12), (x, 12)]; d.polygon(poly, fill=3 + 2 * i); d.line(poly + [poly[0]], fill=4 + 2 * i)
    d.line((0, 15, 239, 15), fill=H_LINE); im.save(OUT + 'head.png'); ps.write_pal(OUT + 'head.pal', HEAD_PAL)

def marks():
    """Row 0: the six marks off (grey), row 1: on (the accent), cells of 8x8. At (48, 0): a ball, 10x10."""
    im = ps.indexed(64, 16, ps.PLATE_PAL)
    for i, name in enumerate(('circle', 'triangle', 'square', 'heart', 'star', 'diamond')):
        for j, state in enumerate(('off', 'on')):
            s = Image.open(S + 'markings/%s_%s.png' % (name, state)).convert('RGBA')
            for y in range(min(8, s.height)):
                for x in range(min(8, s.width)):
                    if s.getpixel((x, y))[3] > 127: im.putpixel((i * 8 + x + (8 - min(8, s.width)) // 2, j * 8 + y + (8 - min(8, s.height)) // 2), ps.ACCENT if j else ps.GREY)
    d = ImageDraw.Draw(im); d.ellipse((49, 1, 57, 9), fill=ps.RED, outline=ps.DARK); d.rectangle((50, 6, 56, 8), fill=ps.WHITE); d.line((49, 5, 57, 5), fill=ps.DARK); d.ellipse((49, 1, 57, 9), outline=ps.DARK)
    im.save(OUT + 'marks.png')

def categories():
    ims = [Image.open(K + 'categories/%s.png' % n).convert('RGBA') for n in ('physical', 'special', 'status')]
    sheet = Image.new('RGBA', (32, 48), (0, 0, 0, 0))
    for i, s in enumerate(ims): sheet.alpha_composite(s, (2, i * 16 + 1))
    q = sheet.convert('RGB').quantize(15, method=Image.MEDIANCUT, dither=Image.NONE); pal = q.getpalette()[:45]; cols = [tuple(pal[i * 3:i * 3 + 3]) for i in range(15)]
    im = ps.indexed(32, 48, [(0, 255, 0)] + cols); qa = np.asarray(q); al = np.asarray(sheet)[..., 3]
    for y in range(48):
        for x in range(32):
            if al[y, x] > 127: im.putpixel((x, y), 1 + int(qa[y, x]))
    im.save(OUT + 'categories.png'); ps.write_pal(OUT + 'categories.pal', [(0, 255, 0)] + cols)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); field(); head(); marks(); categories()
