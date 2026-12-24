#!/usr/bin/env python3
"""Builds the bag's pictures (src/kuronia_bag.c). Run from the project's root.

  src/data/kuronia_bag_backdrop.h   what never changes on the screen (backdrop, the bag's icon, both panels, the
                                    foot), as tiles, a map and as many palettes as its colors ask for
  graphics/kuronia/bag/cards.png    each pocket's card, closed (its icon in blue) and open (lit, without icon)
  graphics/kuronia/bag/pockets.png  each pocket's icon in its colors, one under another; one palette each
  graphics/kuronia/bag/bits.png     coin, boxes, arrows, cursor, key badge
  graphics/kuronia/bag/frame_*.png  the frames of the boxes the game draws by itself (numbers, yes/no, messages)

Everything but the backdrop and the pockets' icons uses one palette, UI, whose places the C code names too."""
import os
import numpy as np
from PIL import Image, ImageDraw

OUT = 'graphics/kuronia/bag/'
T = 'tools/kuronia/tessera/'
UI = [(0, 255, 0), (255, 255, 255), (236, 240, 248), (140, 152, 176), (250, 214, 90), (26, 70, 120), (40, 100, 160), (140, 205, 255),
      (64, 74, 100), (18, 22, 34), (10, 12, 20), (60, 150, 230), (4, 6, 10), (85, 140, 190), (115, 175, 225), (12, 16, 26)]
NONE, WHITE, INK, SOFT, GOLD, LIT, BAND, EDGE_ON, EDGE, ROW, DARK, SLANT, SHADOW, TINT1, TINT2, BOX = range(16)
POCKETS = ['pocket_medicine', 'pocket_items', 'pocket_tms_hms', 'pocket_berries', 'pocket_key_items']       # in the game's order

def c8(c5): return tuple(v * 255 // 31 for v in c5)
# The backdrop's colors, the save screen's own (tools/kuronia/save_screen.py), in the game's 5 bits a channel.
BACK, GRID, BACK2, SLANT_C, MARK_A, MARK_B, PANEL, BAND_C, EDGE_C = [c8(c) for c in ((1, 2, 3), (2, 3, 4), (3, 4, 7), (7, 18, 28), (2, 3, 6), (4, 6, 10), (3, 3, 5), (4, 5, 8), (9, 10, 14))]
FOOT = c8((1, 1, 2))

def write_pal(path, cols):
    with open(path, 'w', newline='\r\n') as f: f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % tuple(c) for c in cols))

def ui_image(w, h):
    im = Image.new('P', (w, h), 0); im.putpalette([v for c in UI for v in c]); return im, ImageDraw.Draw(im)

def backdrop():
    im = Image.new('RGB', (240, 160), BACK); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=GRID)
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=GRID)
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=BACK2); d.line((168, 0, 104, 160), fill=SLANT_C, width=2)
    mark = np.asarray(Image.open(T + 'bag/emblem.png').convert('RGBA').resize((112, 112), Image.BILINEAR))[..., 3] > 110
    for y in range(112):
        for x in range(112):
            px, py = 150 + x, 70 + y
            if mark[y, x] and px < 240 and py < 160 and im.getpixel((px, py)) != SLANT_C: im.putpixel((px, py), MARK_B if im.getpixel((px, py)) == BACK2 else MARK_A)
    im = im.convert('RGBA')
    im.alpha_composite(Image.open(T + 'menu_icons/bag_selected.png').convert('RGBA').crop((1, 3, 32, 29)), (0, 1)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((5, 32, 92, 140), 5, fill=PANEL, outline=EDGE_C); d.rectangle((6, 35, 91, 62), fill=BAND_C)
    im.alpha_composite(Image.open(T + 'save/k_ball_slot.png').convert('RGBA'), (11, 46)); d = ImageDraw.Draw(im)
    d.line((11, 79, 86, 79), fill=SLANT_C)
    d.rounded_rectangle((96, 32, 234, 140), 5, fill=PANEL, outline=EDGE_C)
    d.rectangle((0, 144, 240, 160), fill=FOOT); d.line((0, 144, 240, 144), fill=SLANT_C)      # the bar (include/kuronia_gfx.h)
    return im.convert('RGB')

def pack(im):
    """The picture as tiles without repeats, a map, and palettes of at most 15 colors (place 0 is never used)."""
    a = np.asarray(im) >> 3; cells = {}
    for ty in range(20):
        for tx in range(30):
            cells[(tx, ty)] = [[tuple(int(v) for v in a[ty * 8 + y, tx * 8 + x]) for x in range(8)] for y in range(8)]
    pals = []; of = {}
    for key in sorted(cells, key=lambda k: -len({c for r in cells[k] for c in r})):
        cols = {c for r in cells[key] for c in r}
        for i, p in enumerate(pals):
            if len(p | cols) <= 15: p |= cols; of[key] = i; break
        else: pals.append(set(cols)); of[key] = len(pals) - 1
    pals = [sorted(p) for p in pals]; tiles = []; where = {}; tmap = []
    for ty in range(20):
        for tx in range(32):
            if tx >= 30: tmap.append(0); continue
            p = of[(tx, ty)]; t = tuple(tuple(1 + pals[p].index(c) for c in r) for r in cells[(tx, ty)])
            if t not in where: where[t] = len(tiles); tiles.append(t)
            tmap.append((where[t], p))
    return tiles, tmap, pals

SLOTS = [0, 2, 3, 4, 5, 6]      # the palettes the backdrop may take (1 is UI's)

def write_backdrop():
    im = backdrop(); tiles, tmap, pals = pack(im); assert len(pals) <= len(SLOTS) and len(tiles) <= 832, (len(pals), len(tiles))
    words = []
    for t in tiles:
        for r in t:
            words += [sum(r[i] << (4 * i) for i in range(4)) | (sum(r[4 + i] << (4 * i) for i in range(4)) << 16)]
    with open('src/data/kuronia_bag_backdrop.h', 'w') as f:
        f.write('// The bag\'s backdrop. Written by tools/kuronia/bag_screen.py; do not edit by hand.\n')
        f.write('static const u32 sBackdropTiles[] = {\n')
        for i in range(0, len(words), 8): f.write('    ' + ' '.join('0x%08X,' % w for w in words[i:i + 8]) + '\n')
        f.write('};\nstatic const u16 sBackdropMap[] = {\n')
        for i in range(0, len(tmap), 32): f.write('    ' + ' '.join('0x%04X,' % (0 if m == 0 else m[0] | SLOTS[m[1]] << 12) for m in tmap[i:i + 32]) + '\n')
        f.write('};\nstatic const u8 sBackdropPalSlots[] = {%s};\n' % ', '.join(str(SLOTS[i]) for i in range(len(pals))))
        f.write('static const u16 sBackdropPals[][16] = {\n')
        for p in pals: f.write('    {0, ' + ', '.join('0x%04X' % (c[0] | c[1] << 5 | c[2] << 10) for c in p) + '},\n')
        f.write('};\n')
    print('backdrop: %d tiles, %d palettes' % (len(tiles), len(pals))); return im

def card(d, x, y, w, h, on, cut):
    shape = [(x, y), (x + w - cut, y), (x + w, y + cut), (x + w, y + h), (x, y + h)]
    d.polygon([(q[0] + 1, q[1] + 1) for q in shape], fill=SHADOW); d.polygon(shape, fill=LIT if on else ROW)
    if on: d.polygon([(x, y), (x + w - cut, y), (x + w, y + cut), (x, y + cut)], fill=BAND)
    d.line(shape + [shape[0]], fill=EDGE_ON if on else EDGE)

def cards():
    """Per pocket two cells of 32x32: closed, then open. The card's corner is at (1, 3) of its cell."""
    im, d = ui_image(320, 32); tints = [LIT, BAND, TINT1, TINT2, EDGE_ON]
    for i, name in enumerate(POCKETS):
        for on in (0, 1):
            x = (i * 2 + on) * 32 + 1; card(d, x, 3, 24, 19, on, 5)
            d.rectangle((x + 10, 26, x + 13, 27), fill=EDGE_ON if on else EDGE)
            if not on:      # the closed pockets all in blue, as in Black 2
                src = Image.open(T + 'bag/%s.png' % name).convert('RGBA').crop((4, 2, 28, 22))
                for py in range(20):
                    for px in range(24):
                        p = src.getpixel((px, py))
                        if p[3] > 127: im.putpixel((x + px, 2 + py), tints[min(4, int(sum(p[:3]) / 3 / 255 * 5))])
    im.save(OUT + 'cards.png'); write_pal(OUT + 'ui.pal', UI)

def pockets():
    """Each pocket's icon in its own colors: a 32x32 frame per pocket, one under another, a palette each."""
    out = Image.new('P', (32, 160), 0)
    for i, name in enumerate(POCKETS):
        src = Image.open(T + 'bag/%s.png' % name).convert('RGBA').crop((4, 2, 28, 22)); cols = []
        for py in range(20):
            for px in range(24):
                p = src.getpixel((px, py))
                if p[3] > 127:
                    c = (p[0] >> 3 << 3, p[1] >> 3 << 3, p[2] >> 3 << 3)
                    if c not in cols: cols.append(c)
                    out.putpixel((px, i * 32 + py), 1 + cols.index(c))
        pal = [(0, 255, 0)] + cols + [(0, 0, 0)] * (15 - len(cols)); write_pal(OUT + 'pocket_%d.pal' % i, pal)
        if i == 0: out.putpalette([v for c in pal for v in c])
    out.save(OUT + 'pockets.png')

def bits():
    """Cells of 16x16: coin, empty box, ticked box, arrows to the left, arrows to the right, cursor, key badge (two)."""
    im, d = ui_image(128, 16)
    d.ellipse((0, 0, 8, 8), outline=GOLD); d.line((4, 2, 4, 6), fill=GOLD)
    d.rectangle((16, 0, 23, 7), fill=DARK, outline=EDGE)
    d.rectangle((32, 0, 39, 7), fill=DARK, outline=EDGE_ON); d.line((34, 3, 35, 5), fill=WHITE); d.line((35, 5, 38, 1), fill=WHITE)
    for sx in (48, 53): d.line((sx + 3, 0, sx, 4), fill=EDGE_ON); d.line((sx, 4, sx + 3, 8), fill=EDGE_ON)
    for sx in (64, 69): d.line((sx, 0, sx + 3, 4), fill=EDGE_ON); d.line((sx + 3, 4, sx, 8), fill=EDGE_ON)
    d.polygon([(80, 0), (84, 2), (80, 5)], fill=WHITE)
    d.rounded_rectangle((96, 0, 113, 9), 3, fill=EDGE)
    im.save(OUT + 'bits.png')

def frames():
    """The boxes the game draws by itself. Their inside is filled with place 1 of palette 15, which the C code
    sets to BOX's color."""
    # numbers and yes/no: top-left, top, top-right, left, middle, right, bottom-left, bottom, bottom-right
    im, d = ui_image(24, 24); d.rounded_rectangle((3, 3, 20, 20), 3, fill=BOX, outline=SLANT)
    out, _ = ui_image(72, 8)
    for i in range(9): out.paste(im.crop((i % 3 * 8, i // 3 * 8, i % 3 * 8 + 8, i // 3 * 8 + 8)), (i * 8, 0))
    out.save(OUT + 'frame_std.png')
    # messages: of the fourteen tiles the game uses 1 (corner), 3-5 (top), 6 (the other corner), 7 (left),
    # 9 (inside), 10 (right); the bottom is the top upside down
    im, d = ui_image(48, 32); d.rounded_rectangle((2, 3, 45, 60), 4, fill=BOX, outline=SLANT)
    out, _ = ui_image(112, 8); tile = lambda x, y: im.crop((x * 8, y * 8, x * 8 + 8, y * 8 + 8))
    for at, (x, y) in {1: (0, 0), 3: (1, 0), 4: (1, 0), 5: (1, 0), 6: (5, 0), 7: (0, 1), 9: (1, 1), 10: (5, 1)}.items(): out.paste(tile(x, y), (at * 8, 0))
    out.save(OUT + 'frame_msg.png')

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); write_backdrop().save('/tmp/bag_backdrop.png'); cards(); pockets(); bits(); frames()
