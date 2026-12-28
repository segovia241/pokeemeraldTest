#!/usr/bin/env python3
"""The evolution scene after Omega Ruby and Alpha Sapphire's (sketch: tools/title_mock/evolution_mock.py, previews/menu/evolucion_boceto.png).

Run from the project's root. Writes graphics/kuronia/evolution/{room.png,room.pal,room.bin,flecks.png,flecks.pal} and src/data/kuronia_evolution.h.

The room is one picture of sixteen colors shown with three palettes, so that parts of it light up by themselves:
  palette 2  the room: colors 1 to 10 are its rings of light, dark to bright; 11 is the dome's outline
  palette 3  the same, for the tiles of the upright bars of light (they light when their palette does)
  palette 4  the same rings, and 11 to 15 the round pad under the Pokemon
Four sets of those palettes (KEVO_DIM, KEVO_FULL, KEVO_CALM, KEVO_PEAK) are what the scene fades between.
"""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw

OUT = 'graphics/kuronia/evolution'
CX, GY = 120, 70          # the middle of the light
PX, PY = 120, 100         # the pad's centre: the Pokemon's sprite stands at (120, 64), its feet near y = 94
BARS = (5, 8, 11, 18, 21, 24)           # tile columns of the upright bars, down to row 9
PAD = ((76, 19, 11), (72, 17, 12), (60, 14, 13), (56, 12, 12), (42, 9, 13), (38, 8, 14), (22, 5, 13), (18, 3, 15))      # radii and color index
jasc = lambda path, pal: open(path, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % tuple(c) for c in pal))
gba = lambda c: (c[0] >> 3) | (c[1] >> 3) << 5 | (c[2] >> 3) << 10

def ring(k, glow):
    # Omega Ruby and Alpha Sapphire's room is teal and cyan, not navy: measured on Bulbapedia's capture, dark (10, 58, 64), middle (53, 129, 139),
    # light (158, 241, 244). Past full light the color goes toward white.
    v = k / 9 * glow; w = max(0.0, v - 1); v = min(1.0, v); c = (2 + 66 * v ** 1.6, 34 + 204 * v, 56 + 192 * v)
    return tuple(int(x + (255 - x) * min(1, w * 3)) for x in c)
def mix(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def palettes(glow, bars, lit, arc):
    """the three palettes of a set"""
    room = [(255, 0, 255)] + [ring(k, glow) for k in range(10)]; dome = mix(ring(1, glow), (150, 240, 255), arc)
    a = room + [dome] + [(0, 0, 0)] * 4
    b = [room[0]] + [mix(c, (120, 232, 255), bars) for c in room[1:]] + [mix(dome, (200, 250, 255), bars)] + [(0, 0, 0)] * 4
    pad = [(36, 84, 94), (104, 164, 160), (66, 122, 130), (150, 214, 226) if not lit else (190, 250, 255), (214, 244, 248) if not lit else (255, 255, 255)]
    if not lit: pad = [mix(c, ring(2, glow), .35) for c in pad]
    return a, b, room + pad

def room():
    y, x = np.mgrid[0:160, 0:240]; d = np.hypot((x - CX) / 150.0, (y - GY) / 95.0)
    v = np.maximum(np.clip(1 - d, 0, 1) ** 1.5, .62 * np.clip(1 - y / 64.0, 0, 1) * (.75 + .25 * np.cos((x - 60) / 38.0)))      # the Pokemon's light, and the light that comes from above
    a = (np.round(v * 9) + 1).astype(np.uint8); im = Image.fromarray(a, 'P'); dr = ImageDraw.Draw(im)
    dr.arc((CX - 92, -40, CX + 92, 200), 180, 360, fill=11, width=2)
    pal = np.full((20, 30), 2, np.uint8)
    for c in BARS: pal[0:10, c] = 3
    a = np.asarray(im).copy(); padim = Image.new('P', (240, 160), 0); dr = ImageDraw.Draw(padim)
    for rx, ry, col in PAD: dr.ellipse((PX - rx, PY - ry, PX + rx, PY + ry), fill=col)
    p = np.asarray(padim)
    for r in range(20):
        for c in range(30):
            if p[r * 8:r * 8 + 8, c * 8:c * 8 + 8].any():
                assert pal[r, c] == 2 and not (a[r * 8:r * 8 + 8, c * 8:c * 8 + 8] == 11).any(), (r, c); pal[r, c] = 4
    a[p > 0] = p[p > 0]; return a, pal

def flecks():
    """two pieces of 32x32, each a handful of ovals that go up together"""
    im = Image.new('P', (64, 32), 0); d = ImageDraw.Draw(im); r = random.Random(4)
    for k in range(2):
        for _ in range(5 if k == 0 else 7):
            w = r.choice((3, 4, 6, 8) if k == 0 else (4, 6, 9, 12)); h = max(2, w // 2); x = k * 32 + r.randrange(0, 32 - w); y = r.randrange(0, 32 - h)
            d.ellipse((x, y, x + w, y + h), fill=r.choice((1, 2, 3)))
    return im, [(255, 0, 255), (52, 246, 246), (160, 250, 255), (30, 204, 232)] + [(0, 0, 0)] * 12

def main():
    os.makedirs(OUT, exist_ok=True); a, pal = room(); sets = [palettes(.5, 0, False, 0), palettes(1.0, .3, True, .8), palettes(.72, .12, True, .4), palettes(1.22, .5, True, 1.0)]
    # equal tiles once: the block the room's tiles go in has room for 512, and the layers of flecks keep 16 of them
    seen = {}; order = []; idx = np.zeros((20, 30), int)
    for r in range(20):
        for c in range(30):
            k = a[r * 8:r * 8 + 8, c * 8:c * 8 + 8].tobytes()
            if k not in seen: seen[k] = len(order); order.append(a[r * 8:r * 8 + 8, c * 8:c * 8 + 8])
            idx[r, c] = seen[k]
    n = len(order); assert n + 16 <= 512, n
    wide = np.zeros(((n + 15) // 16 * 8, 128), np.uint8)
    for k, t_ in enumerate(order): wide[k // 16 * 8:k // 16 * 8 + 8, k % 16 * 8:k % 16 * 8 + 8] = t_
    im = Image.fromarray(wide, 'P'); flat = [v for c in sets[1][2][:16] for v in c]; im.putpalette(flat + [0] * (768 - len(flat))); im.save(OUT + '/room.png')
    jasc(OUT + '/room.pal', sets[1][2][:16])
    m = np.zeros((32, 32), np.uint16)
    for r in range(20):
        for c in range(30): m[r, c] = int(idx[r, c]) | int(pal[r, c]) << 12
    m.astype('<u2').tofile(OUT + '/room.bin')
    f, fp = flecks(); flat = [v for c in fp for v in c]; f.putpalette(flat + [0] * (768 - len(flat))); f.save(OUT + '/flecks.png'); jasc(OUT + '/flecks.pal', fp)
    rows = ['// Generated by tools/kuronia/evolution_screen.py: do not edit by hand.', '', 
            '#define KEVO_ROOM_TILES %d' % n, '', '// palettes 2, 3 and 4 of each set', 'static const u16 sKEvoSets[4][48] = {']
    for s in sets: rows.append('    {' + ', '.join('0x%04X' % gba(c) for p in s for c in (p + [(0, 0, 0)] * 16)[:16]) + '},')
    rows += ['};', '']; open('src/data/kuronia_evolution.h', 'w').write('\n'.join(rows))
    # a look at the three sets, for checking
    look = Image.new('RGB', (960, 160))
    for k, s in enumerate(sets):
        o = np.zeros((160, 240, 3), np.uint8)
        for r in range(20):
            for c in range(30): p = s[pal[r, c] - 2]; t_ = a[r * 8:r * 8 + 8, c * 8:c * 8 + 8]; o[r * 8:r * 8 + 8, c * 8:c * 8 + 8] = np.array([p[i] if i < len(p) else (0, 0, 0) for i in range(16)], np.uint8)[t_]
        look.paste(Image.fromarray(o, 'RGB'), (k * 240, 0))
    look.save('/tmp/m/evo_sets.png')
if __name__ == '__main__': main()
