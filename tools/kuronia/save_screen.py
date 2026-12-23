#!/usr/bin/env python3
"""Builds the save screen's pictures (src/kuronia_save.c): its backdrop, with every color of the screen at a fixed
place of one palette, and the stand under each party icon (Tessera Kuronia's). Run from the project's root."""
import os
import numpy as np
from PIL import Image, ImageDraw

OUT = 'graphics/kuronia/save/'
S = 'tools/kuronia/tessera/save/'
# The screen's palette, in the game's 5 bits a channel. The C code names the same places (enum in kuronia_save.c).
PAL5 = [(0, 31, 0), (1, 2, 3), (2, 3, 4), (3, 4, 7), (7, 18, 28), (2, 3, 6), (4, 6, 10), (3, 3, 5), (4, 5, 8), (9, 10, 14),
        (29, 30, 31), (17, 19, 22), (3, 9, 15), (5, 12, 20), (17, 25, 31), (0, 0, 1)]
BACK, GRID, BACK2, SLANT, MARK_A, MARK_B, PANEL, BAND, EDGE = 1, 2, 3, 4, 5, 6, 7, 8, 9
BOX = GRID     # the message's box has the grid's color (C_BOX in the C code)

def write_pal(path, cols):
    with open(path, 'w', newline='\r\n') as f: f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in cols))

def box(d, x, y, w, h, fill, edge):
    """A filled box with an edge and its four corners taken off (Box in the C code)."""
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=fill, outline=edge)
    for cx, cy, ix, iy in ((x, y, 1, 1), (x + w - 1, y, -1, 1), (x, y + h - 1, 1, -1), (x + w - 1, y + h - 1, -1, -1)):
        d.point((cx, cy), fill=BACK); d.point((cx + ix, cy + iy), fill=edge)

def backdrop():
    im = Image.new('P', (240, 160), BACK); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=GRID)
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=GRID)
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=BACK2); d.line((168, 0, 104, 160), fill=SLANT, width=2)
    mark = np.asarray(Image.open(S + 'k_watermark.png').convert('RGBA').resize((112, 112), Image.BILINEAR))[..., 3] > 110
    a = np.asarray(im).copy()
    for y in range(112):
        for x in range(112):
            px, py = 150 + x, 70 + y
            if mark[y, x] and px < 240 and py < 160 and a[py, px] != SLANT: a[py, px] = MARK_B if a[py, px] == BACK2 else MARK_A
    out = Image.fromarray(a, 'P'); d = ImageDraw.Draw(out)
    # the two boxes that never change, so that the game does not have to fill them each time: the message's and the report's
    box(d, 5, 27, 230, 20, BOX, SLANT); box(d, 5, 50, 230, 85, PANEL, EDGE); d.rectangle((6, 54, 233, 88), fill=BAND)
    cols = [tuple(v * 255 // 31 for v in c) for c in PAL5]
    out.putpalette([v for c in cols for v in c]); out.save(OUT + 'backdrop.png'); write_pal(OUT + 'backdrop.pal', cols)

def slot():
    src = Image.open(S + 'k_ball_slot.png').convert('RGBA'); cols = []
    for p in src.get_flattened_data() if hasattr(src, 'get_flattened_data') else src.getdata():
        c = (p[0] >> 3 << 3, p[1] >> 3 << 3, p[2] >> 3 << 3)
        if p[3] > 127 and c not in cols: cols.append(c)
    assert len(cols) <= 15, len(cols)
    pal = [(0, 255, 0)] + cols + [(0, 0, 0)] * (15 - len(cols)); out = Image.new('P', src.size, 0); out.putpalette([v for c in pal for v in c])
    for y in range(src.height):
        for x in range(src.width):
            p = src.getpixel((x, y))
            if p[3] > 127: out.putpixel((x, y), 1 + cols.index((p[0] >> 3 << 3, p[1] >> 3 << 3, p[2] >> 3 << 3)))
    out.save(OUT + 'slot.png'); write_pal(OUT + 'slot.pal', pal)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); backdrop(); slot()
