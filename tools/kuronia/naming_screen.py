#!/usr/bin/env python3
"""The text entry after Tessera Kuronia's: what the game needs of its art (addons/tessera_pokebw2/art/bw2/ui/name_input).

Writes to graphics/kuronia/naming/:
  backdrop_tiles.png + backdrop.bin + backdrop.pal   the backdrop's left 240x160, in sixteen colors, as tiles and a 30x20 map
  keys.png + ui.pal    a key and a lit key (16x20 each, in a 32x24 sheet) and the window's palette:
                       1-7 the keys' colors, 8 ink, 9 pale, 10 dark, 11 a bar, 12 a lit bar, 13 a lit tab, 14 teal, 15 fill
  corner.png + corner.pal   one corner of the cursor (8x8)
  pc.png + pc.pal      the PC's picture for a box's name (32x32)
Run from the repository's root; the art is read from the Tessera clone."""
import os, struct
from PIL import Image

OUT = 'graphics/kuronia/naming/'
ART = os.environ.get('KURONIA_NAMING_ART', '/home/claude/segovia241/tessera/addons/tessera_pokebw2/art/bw2/ui/name_input/')
FIXED = [(238, 244, 248), (150, 184, 196), (20, 30, 50), (60, 110, 130), (200, 240, 255), (40, 96, 104), (40, 190, 160), (22, 38, 56)]


def write_pal(path, colors):
    colors = list(colors) + [(0, 0, 0)] * (16 - len(colors))
    with open(path, 'w', newline='') as f: f.write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % tuple(c) for c in colors[:16]))


def palette_of(im, n):
    p = (im.getpalette() + [0] * (n * 3))[:n * 3]; return [tuple(p[i * 3:i * 3 + 3]) for i in range(n)]


def backdrop():
    im = Image.open(ART + 'background.png').convert('RGB').crop((0, 0, 240, 160)).quantize(16, dither=Image.NONE); cols = palette_of(im, 16); data = im.tobytes()
    tiles = []; table = {}; out = []
    for ty in range(20):
        for tx in range(30):
            t = bytes(data[(ty * 8 + y) * 240 + tx * 8 + x] for y in range(8) for x in range(8))
            if t not in table: table[t] = len(tiles); tiles.append(t)
            out.append(table[t])
    sheet = Image.new('P', (128, (len(tiles) + 15) // 16 * 8), 0)
    for i, t in enumerate(tiles): sheet.paste(Image.frombytes('P', (8, 8), t), (i % 16 * 8, i // 16 * 8))
    sheet.putpalette([v for c in cols for v in c]); sheet.save(OUT + 'backdrop_tiles.png'); write_pal(OUT + 'backdrop.pal', cols)
    open(OUT + 'backdrop.bin', 'wb').write(struct.pack('<%dH' % len(out), *out)); return len(tiles)


def keys():
    strip = Image.new('RGBA', (32, 24), (0, 0, 0, 0))
    for i, name in enumerate(('key.png', 'key_lit.png')):
        src = Image.open(ART + name).convert('RGBA'); strip.alpha_composite(src.crop((0, 0, 16, 10)), (i * 16, 0)); strip.alpha_composite(src.crop((0, 14, 16, 24)), (i * 16, 10))
    solid = Image.new('RGB', (32, 20)); solid.paste(strip.crop((0, 0, 32, 20)).convert('RGB')); q = solid.quantize(7, dither=Image.NONE); cols = palette_of(q, 7)
    out = Image.new('P', (32, 24), 0); alpha = strip.getchannel('A')
    for y in range(20):
        for x in range(32):
            if alpha.getpixel((x, y)) > 127: out.putpixel((x, y), q.getpixel((x, y)) + 1)
    pal = [(255, 0, 255)] + cols + FIXED; out.putpalette([v for c in pal for v in c]); out.save(OUT + 'keys.png'); write_pal(OUT + 'ui.pal', pal)


def corner():
    im = Image.new('P', (8, 8), 0)
    for i in range(5):
        for j in range(2): im.putpixel((i, j), 1); im.putpixel((j, i), 1)
    pal = [(255, 0, 255), (190, 240, 255)]; im.putpalette([v for c in pal for v in c] + [0] * 42); im.save(OUT + 'corner.png'); write_pal(OUT + 'corner.pal', pal)


def pc():
    src = Image.open(ART + 'icon_box.png').convert('RGBA'); q = src.convert('RGB').quantize(15, dither=Image.NONE); cols = palette_of(q, 15); out = Image.new('P', (32, 32), 0)
    for y in range(32):
        for x in range(32):
            if src.getpixel((x, y))[3] > 127: out.putpixel((x, y), q.getpixel((x, y)) + 1)
    pal = [(255, 0, 255)] + cols; out.putpalette([v for c in pal for v in c]); out.save(OUT + 'pc.png'); write_pal(OUT + 'pc.pal', pal)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); n = backdrop(); keys(); corner(); pc(); print('backdrop tiles', n)
