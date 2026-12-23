#!/usr/bin/env python3
"""The choice of boy or girl after Tessera Kuronia's (addons/tessera_pokebw2/screens/gender_select).

Writes to graphics/kuronia/gender/:
  boy.png, girl.png            the figures, 128x224, as eight pieces one under the other (64x64 x6, 64x32 x2), left
                               and right by turns: a piece is a sprite with a palette of its own
  boy.bin, girl.bin            their palettes: eight lit, then the same eight dim
  scene.png                    the tiles the bands and the backdrop share
  band_boy.bin, band_girl.bin  their 64x32 maps, as two screens; the bands' tips at x 271 and 0
  backdrop.bin                 its 32x32 map
  bands.bin                    the bands' palettes: four of the boy's lit, four dim, then the girl's
  backdrop_pal.bin             the backdrop's
and src/data/kuronia_gender_timeline.h, every frame of Tessera's two animations (tools/kuronia/godot/gender_timeline.gd
prints them, run in Godot) with its 320 wide stage brought to 240.
The bands are see-through in Tessera; here they are laid over the backdrop beforehand. Run from the repository's root."""
import os, struct
import numpy as np
from PIL import Image

OUT = 'graphics/kuronia/gender/'
ART = os.environ.get('KURONIA_GENDER_ART', '/home/claude/segovia241/tessera/addons/tessera_pokebw2/art/bw2/ui/gender_select/')
BAND_W, BAND_TOP = 272, 14
GROUPS = ((1, 2), (2, 4), (4, 6), (6, 15))      # the tile rows each of a band's four palettes serves


def load(name): return np.asarray(Image.open(ART + name + '.png').convert('RGBA')).astype(int)
def bgr(c): r, g, b = (min(31, int(round(v / 255 * 31))) for v in c); return r | g << 5 | b << 10


def fit(pixels, n):
    """n colors for the pixels (N x 3), and which of them each pixel takes."""
    strip = Image.fromarray(pixels.astype(np.uint8)[None]); q = strip.quantize(n, method=Image.MEDIANCUT, kmeans=4, dither=Image.NONE); idx = np.asarray(q)[0]
    return idx


def means(pixels, idx, n): return [tuple(pixels[idx == i].mean(0)) if (idx == i).any() else (0, 0, 0) for i in range(n)]


def save(a, path):
    im = Image.fromarray(a.astype(np.uint8), 'P'); im.putpalette([v for i in range(16) for v in (i * 17,) * 3]); im.save(path)


def figure(name):
    lit, dim = load(name), load(name + '_dim'); pieces, pal_lit, pal_dim = [], [], []
    for y, h in ((0, 64), (64, 64), (128, 64), (192, 32)):
        for x in (0, 64):
            a, d = lit[y:y + h, x:x + 64], dim[y:y + h, x:x + 64]; on = a[..., 3] > 127; out = np.zeros((h, 64), int); cl = cd = [(0, 0, 0)] * 15
            if on.any(): idx = fit(a[on][:, :3], 15); out[on] = idx + 1; cl = means(a[on][:, :3], idx, 15); cd = means(d[on][:, :3], idx, 15)
            pieces.append(out); pal_lit += [0] + [bgr(c) for c in cl]; pal_dim += [0] + [bgr(c) for c in cd]
    save(np.vstack(pieces), OUT + name + '.png'); open(OUT + name + '.bin', 'wb').write(struct.pack('<256H', *(pal_lit + pal_dim)))


tiles, table = [bytes(64)], {bytes(64): 0}
def tile(t):
    t = t.astype(np.uint8).tobytes()
    if t not in table: table[t] = len(tiles); tiles.append(t)
    return table[t]


def band(name, first_pal, back):
    crop = slice(82, 354) if name == 'boy' else slice(1, 273); lit, dim = load('band_%s_b2' % name)[:, crop], load('band_%s_dim_b2' % name)[:, crop]
    base = np.zeros((160, BAND_W, 3)); base[:] = back[:, None]; full = np.zeros((160, BAND_W), bool); rgb = []
    for src in (lit, dim):
        im = base.copy(); k = src[..., 3:] / 255; im[BAND_TOP:BAND_TOP + 100] = src[..., :3] * k + im[BAND_TOP:BAND_TOP + 100] * (1 - k); rgb.append(im)
    full[BAND_TOP:BAND_TOP + 100] = lit[..., 3] > 0; idx = np.zeros((160, BAND_W), int); pals = [[], []]; cells = [0] * 2048
    for g, (t0, t1) in enumerate(GROUPS):
        rows = slice(t0 * 8, t1 * 8); on = full[rows]; q = fit(rgb[0][rows][on], 15); part = np.zeros(on.shape, int); part[on] = q + 1; idx[rows] = part
        for k in range(2): pals[k] += [0] + [bgr(c) for c in means(rgb[k][rows][on], q, 15)]
        for ty in range(t0, t1):
            for tx in range(BAND_W // 8): cells[(tx // 32) * 1024 + ty * 32 + tx % 32] = tile(idx[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]) | (first_pal + g) << 12
    open(OUT + 'band_%s.bin' % name, 'wb').write(struct.pack('<2048H', *cells)); return pals[0] + pals[1]


def timeline():
    rows = {}
    for line in open('tools/kuronia/godot/gender_timeline.txt'):
        who, anim, f, bx, bs, bl, x, y, s, a, l = line.split(); bx, bs, x, y, s, a = map(float, (bx, bs, x, y, s, a))
        tip = round((bx + 96) * 0.75) if who == 'boy' else round((bx - 97) * 0.75)
        rows.setdefault((who, anim), []).append('{%d, %d, %s, %s, %d, %d, %d, %d}' % (tip, round(256 / bs), ('FALSE', 'TRUE')[int(bl)], ('FALSE', 'TRUE')[int(l)], round(x * 0.75), round(y - 128 * s), round(256 / s), round(a * 16)))
    o = '// Written by tools/kuronia/gender_screen.py from Tessera\'s own animations, a row a frame:\n// the band\'s tip, 256 / its height, whether it is lit; the figure lit, its middle, its top, 256 / its size, its opacity of 16.\n'
    for anim in ('open', 'choose'):
        n = len(rows['boy', anim]); o += '\nstatic const struct GenderFrame sTimeline_%s[2][%d] =\n{\n' % (anim.capitalize(), n)
        for who in ('boy', 'girl'): o += '    {\n' + ''.join('        %s,\n' % r for r in rows[who, anim]) + '    },\n'
        o += '};\n'
    open('src/data/kuronia_gender_timeline.h', 'w').write(o)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); figure('boy'); figure('girl')
    back = load('background_b2')[:160, 0, :3].astype(float); cols = sorted({tuple(c) for c in back}); at = {c: i + 1 for i, c in enumerate(cols)}; assert len(cols) <= 15
    pals = band('boy', 2, back) + band('girl', 6, back)
    cells = [0] * 1024
    for ty in range(20):
        t = tile(np.array([[at[tuple(back[ty * 8 + y])]] * 8 for y in range(8)]))
        for tx in range(32): cells[ty * 32 + tx] = t
    open(OUT + 'backdrop.bin', 'wb').write(struct.pack('<1024H', *cells)); open(OUT + 'bands.bin', 'wb').write(struct.pack('<256H', *pals))
    open(OUT + 'backdrop_pal.bin', 'wb').write(struct.pack('<16H', *([0] + [bgr(c) for c in cols] + [0] * (15 - len(cols)))))
    while len(tiles) % 16: tiles.append(bytes(64))
    sheet = np.vstack([np.hstack([np.frombuffer(t, np.uint8).reshape(8, 8) for t in tiles[i:i + 16]]) for i in range(0, len(tiles), 16)]); save(sheet, OUT + 'scene.png'); timeline(); print('tiles', len(tiles))
