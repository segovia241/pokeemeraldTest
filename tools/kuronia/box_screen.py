#!/usr/bin/env python3
"""The PC's boxes in graphite: what the game needs of the sketch (tools/title_mock/box_mock.py, `v8`).

Writes to graphics/kuronia/box/:
  left.png          64x288   the left panel as the window holds it: the Pokemon's data above, the party's tray below
  foot.png          240x32   the foot under each of the cursor's two ways
  frame_tiles.png + frame.bin   the box's frame, as tiles and a 30x18 map
  cursor.png        16x32    the arrow, and the same a pixel up and right
  buttons.png       16x32    the buttons that change box
  red.pal, blue.pal          the sprites' two palettes
  wallpapers/NN/{tiles.png,tilemap.bin,a.pal,b.pal}   the sixteen wallpapers, 21x18 tiles, the head's rows darker

Run from the repository's root; the wallpapers are read from the Tessera clone.
"""
import os, struct, sys
import numpy as np
from PIL import Image, ImageDraw

OUT = 'graphics/kuronia/box/'
WALL = os.environ.get('KURONIA_WALLPAPERS', '/home/claude/segovia241/tessera/addons/tessera_pokebw2/art/bw2/ui/box/')

# the left window's palette
LEFT = [(255, 0, 255), (44, 44, 50), (50, 50, 57), (32, 32, 38), (40, 40, 47), (58, 58, 68), (48, 48, 56), (56, 56, 66),
        (26, 26, 31), (96, 96, 108), (238, 238, 242), (156, 156, 168), (44, 44, 52), (70, 78, 104), (240, 96, 96), (104, 160, 248)]
T, BACK, DOT, PANEL, SHADE, HEAD, WELL, WELL2, GROUND, EDGE, INK, SOFT, CELL, CELL_ON, RED_F, BLUE_M = range(16)
# the frame's and the foot's
FOOT = [(255, 0, 255), (44, 44, 50), (50, 50, 57), (22, 22, 26), (96, 96, 108), (20, 20, 24), (78, 78, 90), (255, 255, 255),
        (228, 228, 236), (200, 0, 0), (0, 96, 216), (83, 20, 22), (20, 47, 91), (128, 20, 22), (20, 66, 139), (150, 156, 170)]
F_BACK, F_DOT, F_FRAME, F_EDGE, F_FOOT, F_KEY, F_WHITE, F_TEXT, F_RED, F_BLUE, F_RED_OFF, F_BLUE_OFF, F_RED_RIM, F_BLUE_RIM = range(1, 15)


def write_pal(path, colors):
    colors = list(colors) + [(0, 0, 0)] * (16 - len(colors))
    with open(path, 'w', newline='') as f:
        f.write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in colors))


def save(im, path, pal):
    im.putpalette([v for c in pal for v in c]); im.save(path)


def dots(d, box, back, dot):
    x0, y0, x1, y1 = box; d.rectangle(box, fill=back)
    for y in range(y0, y1 + 1):
        if y % 2: continue
        for x in range(x0, x1 + 1):
            if (x + y % 4 // 2) % 2 == 0: d.point((x, y), fill=dot)


def rounded(d, box, r, fill, outline=None):
    d.rounded_rectangle(box, r, fill=fill, outline=outline)


def left():
    im = Image.new('P', (64, 288), BACK); d = ImageDraw.Draw(im)
    for top in (0, 144):
        dots(d, (0, top, 63, top + 143), BACK, DOT); rounded(d, (2, top + 2, 63, top + 143), 3, PANEL, EDGE); d.rectangle((3, top + 3, 62, top + 15), fill=HEAD)
    # the Pokemon's data: the picture's well, and five rows
    d.rectangle((3, 16, 62, 81), fill=WELL); d.polygon([(40, 16), (62, 16), (62, 81), (8, 81)], fill=WELL2); d.ellipse((10, 68, 55, 79), fill=GROUND); d.line((3, 82, 62, 82), fill=EDGE)
    for j in (0, 2, 4): d.rectangle((3, 86 + j * 11, 62, 96 + j * 11), fill=SHADE)
    # the party's tray: six places in two staggered columns, and two rows
    for i in range(6):
        col, row = i % 2, i // 2; x = 5 + col * 29; y = 144 + 20 + row * 29 + col * 8; rounded(d, (x, y, x + 26, y + 24), 4, CELL, SHADE)
    d.line((3, 144 + 115, 62, 144 + 115), fill=EDGE); d.rectangle((3, 144 + 119, 62, 144 + 129), fill=SHADE)
    save(im, OUT + 'left.png', LEFT); write_pal(OUT + 'left.pal', LEFT)


def foot():
    im = Image.new('P', (240, 32), F_FOOT); d = ImageDraw.Draw(im)
    for m in range(2):
        top = m * 16; dots(d, (0, top, 239, top + 1), F_BACK, F_DOT); d.line((65, top, 238, top), fill=F_FRAME); d.line((65, top + 1, 238, top + 1), fill=F_EDGE)
        d.point((65, top), fill=F_EDGE); d.point((238, top), fill=F_EDGE); d.rectangle((0, top + 2, 239, top + 15), fill=F_FOOT); d.line((0, top + 2, 239, top + 2), fill=F_EDGE)
        for i, (on, off, rim) in enumerate(((F_RED, F_RED_OFF, F_RED_RIM), (F_BLUE, F_BLUE_OFF, F_BLUE_RIM))):
            x = 4 + i * 15; rounded(d, (x, top + 5, x + 12, top + 14), 2, on if i == m else off, F_WHITE if i == m else rim)
    save(im, OUT + 'foot.png', FOOT); write_pal(OUT + 'foot.pal', FOOT)


def frame():
    """Around the box: an edge and two rows of dark at its left, top and right; clear where the wallpaper shows."""
    im = Image.new('P', (240, 144), 0); d = ImageDraw.Draw(im)
    dots(d, (64, 0, 239, 143), F_BACK, F_DOT); d.rectangle((65, 1, 238, 143), fill=F_FRAME, outline=F_EDGE); d.rectangle((68, 3, 235, 143), fill=0); d.rectangle((66, 143, 237, 143), fill=F_FRAME)
    d.rectangle((0, 0, 63, 143), fill=0)
    a = np.asarray(im); tiles = [bytes(64)]; table = {tiles[0]: 0}; out = []
    for ty in range(18):
        for tx in range(30):
            t = a[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].tobytes()
            if t not in table: table[t] = len(tiles); tiles.append(t)
            out.append(table[t])
    sheet = Image.new('P', (len(tiles) * 8, 8), 0)
    for i, t in enumerate(tiles): sheet.paste(Image.frombytes('P', (8, 8), t), (i * 8, 0))
    save(sheet, OUT + 'frame_tiles.png', FOOT)
    open(OUT + 'frame.bin', 'wb').write(struct.pack('<%dH' % len(out), *out)); return len(tiles)


ARROW = (".........CC", "........CCC", "....CC.CCC.", "....CCCCC..", "...CCCCC...", "...CCCCCC..", "..CCCCCCC..", "..CCCCC....", ".CCCC......", ".CC........", "C..........")


def sprites():
    im = Image.new('P', (16, 32), 0)
    for f, (ox, oy) in enumerate(((1, 4), (2, 3))):
        on = {(x + ox, y + oy + f * 16) for y, row in enumerate(ARROW) for x, ch in enumerate(row) if ch == 'C'}
        for (x, y) in on:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if f * 16 <= y + dy < f * 16 + 16 and 0 <= x + dx < 16: im.putpixel((x + dx, y + dy), 1)
        for q in on: im.putpixel(q, 2)
    # the game's own palettes for these two tags hold other sprites' colors from the fourth place on; kept as they are
    for name, color, src in (('red', (200, 0, 0), 'waveform'), ('blue', (0, 96, 216), 'hand_cursor')):
        p = Image.open('graphics/pokemon_storage/%s.png' % src).getpalette()[:48]; cols = [tuple(p[i * 3:i * 3 + 3]) for i in range(16)]
        cols[1] = (255, 255, 255); cols[2] = color; cols[3] = (22, 22, 26); cols[9] = (120, 120, 132)
        write_pal(OUT + name + '.pal', cols)
        if name == 'red': save(im, OUT + 'cursor.png', cols)
    b = Image.new('P', (16, 32), 0); d = ImageDraw.Draw(b)
    for f in range(2):
        top = f * 16; d.rounded_rectangle((0, top, 15, top + 14), 2, fill=3, outline=9)
        for k in (0, 5):
            x0, x1 = (7 + k, 4 + k) if f == 0 else (4 + k, 7 + k)
            for o in (0, 1): d.line([(x0 + o, top + 4), (x1 + o, top + 7), (x0 + o, top + 10)], fill=1)
    p = Image.open(OUT + 'cursor.png').getpalette()[:48]; b.putpalette(p); b.save(OUT + 'buttons.png')


def wallpapers():
    """Each of Kuronia's first sixteen, cut to the box (21x18 tiles from its eleventh row), dimmed as the sketch has it;
    the three rows under the box's name use a second, darker palette with the same tiles."""
    worst = 0
    for n in range(16):
        src = np.asarray(Image.open(WALL + 'wallpaper_%02d.png' % n).convert('RGB'))[10:154].astype(int)
        cols = sorted({tuple(p) for p in src.reshape(-1, 3)})
        while len(cols) > 15:      # index 0 is the clear one: fifteen at most, the two nearest made one
            best = min(((sum((a - b) ** 2 for a, b in zip(cols[i], cols[j])), i, j) for i in range(len(cols)) for j in range(i)), key=lambda q: q[0])
            src[(src == cols[best[1]]).all(axis=2)] = cols[best[2]]; cols.pop(best[1])
        index = {c: i + 1 for i, c in enumerate(cols)}; a = np.zeros((144, 168), np.uint8)
        for c, i in index.items(): a[(src == c).all(axis=2)] = i
        tiles = [bytes(64)]; table = {}; out = []
        for ty in range(18):
            for tx in range(21):
                t = a[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].tobytes()
                if t not in table: table[t] = len(tiles); tiles.append(t)
                out.append(table[t] | ((2 if ty < 3 else 1) << 12))
        worst = max(worst, len(tiles)); assert len(tiles) <= 256
        folder = OUT + 'wallpapers/%02d/' % n; os.makedirs(folder, exist_ok=True)
        sheet = Image.new('P', (128, (len(tiles) + 15) // 16 * 8), 0)
        for i, t in enumerate(tiles): sheet.paste(Image.frombytes('P', (8, 8), t), (i % 16 * 8, i // 16 * 8))
        body = [tuple(int((v * 0.85 + g * 0.15) * 0.74) for v, g in zip(c, (40, 40, 46))) for c in cols]
        head = [tuple(int(v * 0.41 + g * 0.59) for v, g in zip(c, (22, 22, 26))) for c in body]
        save(sheet, folder + 'tiles.png', [(255, 0, 255)] + body); write_pal(folder + 'a.pal', [(255, 0, 255)] + body); write_pal(folder + 'b.pal', [(255, 0, 255)] + head)
        open(folder + 'tilemap.bin', 'wb').write(struct.pack('<%dH' % len(out), *out))
    return worst


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); left(); foot(); n = frame(); sprites(); w = wallpapers()
    print('frame tiles', n, '- most tiles in a wallpaper', w)
