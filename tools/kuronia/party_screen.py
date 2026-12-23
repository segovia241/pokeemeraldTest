#!/usr/bin/env python3
"""Builds the party menu's pictures (src/kuronia_party.c). Run from the project's root.

  src/data/kuronia_party_backdrop.h  the backdrop with the Cancel plate at its foot, as tiles, a map and palettes
                                     (the plate has a palette of its own and a second one for when it is chosen),
                                     and the colors each look of a plate puts in its palette
  graphics/kuronia/party/plates.png  the three plates one under another (120x40 each): the first of the party's,
                                     the others', and an empty place
  graphics/kuronia/party/bits.png    Tessera Kuronia's HP pieces: the label (HP and PS), the gauge, the digits,
                                     the gender marks, the mark of a held item
  graphics/kuronia/party/slot.pal    a plate's palette, with the colors of the plain look

A plate's palette (one per place of the party, so each can change look by itself):
  1-4 base, band, edge, inner edge: what the look changes       5 the plate's shadow on the backdrop
  6 white  7 dark  8 grey: letters, the gauge                   9-14 the gauge's fill: green, yellow, red, two tones each
  15 the blue of the male mark (the female one uses the red)"""
import os, importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('bag', 'tools/kuronia/bag_screen.py'); bag = importlib.util.module_from_spec(spec); spec.loader.exec_module(bag)

OUT = 'graphics/kuronia/party/'
K = 'tools/kuronia/tessera/'
NONE, BASE, BAND, EDGE, INNER, SHADOW, WHITE, DARK, GREY, GREEN, GREEN2, YELLOW, YELLOW2, RED, RED2, BLUE = range(16)
# base, band, edge, inner edge: Black 2's own plates' colors
LOOKS = [('NORMAL', (0, 40, 64), (0, 24, 44), (72, 216, 240), (0, 16, 32)), ('CHOSEN', (0, 136, 224), (8, 104, 152), (200, 255, 255), (0, 176, 248)),
         ('FAINTED', (120, 16, 20), (92, 24, 20), (248, 104, 152), (60, 8, 12)), ('FAINTED_CHOSEN', (176, 32, 40), (136, 36, 32), (255, 200, 216), (224, 72, 96)),
         ('MARKED', (8, 150, 128), (8, 108, 90), (160, 240, 216), (4, 84, 72)), ('MARKED_CHOSEN', (8, 190, 160), (8, 128, 104), (232, 255, 248), (4, 100, 84)),
         ('PARTNER', (48, 32, 88), (36, 20, 64), (176, 152, 248), (20, 12, 40)), ('PARTNER_CHOSEN', (104, 72, 200), (80, 52, 152), (224, 208, 255), (136, 104, 232)),
         ('EMPTY', (0, 0, 0), (16, 56, 84), (0, 0, 0), (0, 0, 0))]
FIXED = {SHADOW: (2, 4, 8), WHITE: (246, 246, 246), DARK: (16, 16, 16), GREY: (156, 148, 156), GREEN: (0, 255, 74), GREEN2: (0, 139, 41),
         YELLOW: (255, 213, 0), YELLOW2: (172, 131, 0), RED: (255, 49, 65), RED2: (148, 16, 32), BLUE: (0, 164, 238)}
W, H, CUT = 116, 38, 5

def slot_palette(look=0):
    pal = [(0, 255, 0)] * 16
    for i in range(4): pal[1 + i] = LOOKS[look][1 + i]
    for k, v in FIXED.items(): pal[k] = v
    return pal

def image(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([v for c in slot_palette() for v in c]); return im

def octagon(x, y, w, h, c): return [(x + c, y), (x + w - 1 - c, y), (x + w - 1, y + c), (x + w - 1, y + h - 1 - c), (x + w - 1 - c, y + h - 1), (x + c, y + h - 1), (x, y + h - 1 - c), (x, y + c)]

def plate(im, x, y, w, h, kind, cut=CUT):
    """A plate with cut corners and Black 2's slanted bands (arrowheads on the first of the party's)."""
    layer = Image.new('P', im.size, 0); d = ImageDraw.Draw(layer)
    if kind == 'empty':
        for yy in range(y + 1, y + h, 2): d.line((x, yy, x + w, yy), fill=BAND)
        mask = Image.new('1', im.size, 0); ImageDraw.Draw(mask).polygon(octagon(x, y, w, h, cut + 3), fill=1); im.paste(layer, (0, 0), mask); return
    d.rectangle((x, y, x + w, y + h), fill=BASE)
    if kind == 'leader':
        for ox in (int(w * 0.22), int(w * 0.72)):
            mid = y + h // 2; d.polygon([(x + ox + h // 2, y), (x + ox + h // 2 + int(w * 0.3), y), (x + ox + int(w * 0.3), mid), (x + ox + h // 2 + int(w * 0.3), y + h), (x + ox + h // 2, y + h), (x + ox, mid)], fill=BAND)
    else:
        d.polygon([(x + int(w * 0.3) + h, y), (x + int(w * 0.72) + h, y), (x + int(w * 0.72), y + h), (x + int(w * 0.3), y + h)], fill=BAND)
    ImageDraw.Draw(im).polygon(octagon(x + 1, y + 2, w, h, cut), fill=SHADOW)
    mask = Image.new('1', im.size, 0); ImageDraw.Draw(mask).polygon(octagon(x, y, w, h, cut), fill=1); im.paste(layer, (0, 0), mask)
    d = ImageDraw.Draw(im); pts = octagon(x, y, w, h, cut); d.line(pts + [pts[0]], fill=EDGE)
    pts = octagon(x + 1, y + 1, w - 2, h - 2, cut - 1); d.line(pts + [pts[0]], fill=INNER)

def plates():
    im = image(120, 120)
    for i, kind in enumerate(('leader', 'other', 'empty')): plate(im, 2, i * 40 + 1, W, H, kind)
    im.save(OUT + 'plates.png')
    with open(OUT + 'slot.pal', 'w', newline='\r\n') as f: f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in slot_palette()))

LETTERS = dict(H=['..##.##', '..#..#.', '.#####.', '.#..#..', '##.##..'], P=['..####.', '..#..##', '.####..', '.##....', '##.....'],
               S=['..####.', '.##....', '..###..', '....##.', '####...'])

def edged(im, x0, y0, on):
    """White pixels where `on` is set, with a dark edge all around them."""
    h, w = on.shape; pad = np.pad(on, 1)
    for y in range(-1, h + 1):
        for x in range(-1, w + 1):
            near = pad[max(0, y):y + 3, max(0, x):x + 3].any()
            if 0 <= y < h and 0 <= x < w and on[y, x]: im.putpixel((x0 + x, y0 + y), WHITE)
            elif near: im.putpixel((x0 + x, y0 + y), DARK)

def nearest(c):
    cols = slot_palette(); best = min(range(5, 16), key=lambda i: sum((cols[i][k] - c[k]) ** 2 for k in range(3))); return best

def bits():
    """Row 0 (y 0-7): the two labels, 16 wide each (HP at 0, PS at 16), then the gauge (50x5) at x 32.
    Row 1 (y 8-15): the digits and the slash, cells of 8. Row 2 (y 16-31): male, female (8x10) and the item's mark."""
    im = image(96, 32)
    for i, text in enumerate(('HP', 'PS')):
        on = np.zeros((5, 14), bool)
        for j, ch in enumerate(text):
            for y, row in enumerate(LETTERS[ch]):
                for x, c in enumerate(row): on[y, j * 7 + x] |= c == '#'
        edged(im, i * 16 + 1, 1, on)
    g = Image.open(K + 'hp_gauge.png').convert('RGBA')
    for y in range(5):
        for x in range(50): im.putpixel((32 + x, y), nearest(g.getpixel((x, y))))
    dg = Image.open(K + 'hp_digits.png').convert('RGBA')
    for y in range(8):
        for x in range(88):
            p = dg.getpixel((x, y))
            if p[3] > 127: im.putpixel((x, 8 + y), WHITE if sum(p[:3]) > 600 else GREY if sum(p[:3]) > 250 else DARK)
    for i, name in enumerate(('gender_male', 'gender_female')):
        s = Image.open(K + name + '.png').convert('RGBA')
        for y in range(10):
            for x in range(8):
                p = s.getpixel((x, y))
                if p[3] > 127: im.putpixel((i * 8 + x, 16 + y), DARK if sum(p[:3]) < 150 else (BLUE if i == 0 else RED))
    d = ImageDraw.Draw(im); d.rectangle((16, 16, 21, 23), fill=GREEN2, outline=DARK); d.line((18, 18, 19, 18), fill=WHITE)
    im.save(OUT + 'bits.png')

def backdrop():
    """The bag's backdrop without its panels, and the Cancel plate at tiles (23, 17) to (29, 18)."""
    im = Image.new('RGB', (240, 160), bag.BACK); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=bag.GRID)
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=bag.GRID)
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=bag.BACK2); d.line((168, 0, 104, 160), fill=bag.SLANT_C, width=2)
    return im

def button(im, look):
    """The Cancel plate, 55x15 at (185, 137), in a look's colors."""
    cols = slot_palette(look); p = Image.new('P', (240, 160), 0); p.putpalette([v for c in cols for v in c]); plate(p, 185, 137, 54, 14, 'other', cut=4)
    a = np.asarray(p); px = im.load()
    for y in range(136, 152):
        for x in range(184, 240):
            if a[y, x]: px[x, y] = cols[a[y, x]]
    return im

def write_backdrop():
    plain = backdrop(); normal = button(plain.copy(), 0); chosen = button(plain.copy(), 1)
    a = np.asarray(normal) >> 3; c = np.asarray(chosen) >> 3
    tiles = []; where = {}; tmap = []; pal0 = []; pal1 = []; pal2 = []
    for ty in range(20):
        for tx in range(32):
            if tx >= 30: tmap.append(0); continue
            is_button = 23 <= tx <= 29 and 17 <= ty <= 18; t = []
            for y in range(8):
                row = []
                for x in range(8):
                    col = tuple(int(v) for v in a[ty * 8 + y, tx * 8 + x])
                    if is_button:       # the same place of the palette for a pixel in both looks
                        pair = (col, tuple(int(v) for v in c[ty * 8 + y, tx * 8 + x]))
                        if pair not in list(zip(pal1, pal2)): pal1.append(pair[0]); pal2.append(pair[1])
                        row.append(1 + list(zip(pal1, pal2)).index(pair))
                    else:
                        if col not in pal0: pal0.append(col)
                        row.append(1 + pal0.index(col))
                t.append(tuple(row))
            t = tuple(t)
            if t not in where: where[t] = len(tiles); tiles.append(t)
            tmap.append(where[t] | (1 if is_button else 0) << 12)
    assert len(pal0) <= 15 and len(pal1) <= 15, (len(pal0), len(pal1))
    words = [sum(r[i] << (4 * i) for i in range(8)) for t in tiles for r in t]
    gba = lambda col: col[0] | col[1] << 5 | col[2] << 10
    with open('src/data/kuronia_party_backdrop.h', 'w') as f:
        f.write('// The party menu\'s backdrop. Written by tools/kuronia/party_screen.py; do not edit by hand.\n')
        f.write('static const u32 sBackdropTiles[] = {\n')
        for i in range(0, len(words), 8): f.write('    ' + ' '.join('0x%08X,' % w for w in words[i:i + 8]) + '\n')
        f.write('};\nstatic const u16 sBackdropMap[] = {\n')
        for i in range(0, len(tmap), 32): f.write('    ' + ' '.join('0x%04X,' % m for m in tmap[i:i + 32]) + '\n')
        f.write('};\n// Palettes 0 (the backdrop), 1 (the Cancel plate) and 2 (the same when it is the chosen one).\nstatic const u16 sBackdropPals[3][16] = {\n')
        for p in (pal0, pal1, pal2): f.write('    {0, ' + ', '.join('0x%04X' % gba(col) for col in p) + '},\n')
        f.write('};\n// What each look puts in places 1 to 4 of a plate\'s palette.\nenum { ' + ', '.join('KLOOK_' + l[0] for l in LOOKS) + ' };\nstatic const u16 sLookColors[][4] = {\n')
        for l in LOOKS: f.write('    {' + ', '.join('0x%04X' % gba(tuple(v >> 3 for v in col)) for col in l[1:]) + '},\n')
        f.write('};\n')
    print('backdrop: %d tiles' % len(tiles)); return normal

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); plates(); bits(); write_backdrop().save('/tmp/party_backdrop.png')
    Image.open(OUT + 'plates.png').convert('RGB').resize((480, 480), Image.NEAREST).save('/tmp/party_plates.png')
    Image.open(OUT + 'bits.png').convert('RGB').resize((768, 256), Image.NEAREST).save('/tmp/party_bits.png')
