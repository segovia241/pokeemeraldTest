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
    extra = [mix(ring(3, glow), (56, 150, 96), .5), mix(ring(4, glow), (120, 206, 130), .55), mix(ring(6, glow), (170, 240, 255), .35 + .65 * arc), mix(ring(2, glow), (120, 110, 210), .25 + .5 * arc)]
    a = room + [dome] + extra
    b = [room[0]] + [mix(c, (120, 232, 255), bars) for c in room[1:]] + [mix(dome, (200, 250, 255), bars)] + extra
    pad = [(36, 84, 94), (104, 164, 160), (66, 122, 130), (150, 214, 226) if not lit else (190, 250, 255), (214, 244, 248) if not lit else (255, 255, 255)]
    if not lit: pad = [mix(c, ring(2, glow), .35) for c in pad]
    return a, b, room + pad

def room():
    y, x = np.mgrid[0:160, 0:240]; d = np.hypot((x - CX) / 150.0, (y - GY) / 95.0)
    v = np.maximum(np.clip(1 - d, 0, 1) ** 1.5, .62 * np.clip(1 - y / 64.0, 0, 1) * (.75 + .25 * np.cos((x - 60) / 38.0)))      # the Pokemon's light, and the light that comes from above
    a = (np.round(v * 9) + 1).astype(np.uint8); im = Image.fromarray(a, 'P'); dr = ImageDraw.Draw(im)
    dr.arc((CX - 92, -40, CX + 92, 200), 180, 360, fill=11, width=2)
    # from the captures of Omega Ruby and Alpha Sapphire: edges of the dome's six-sided panels, bands of green low in the room (dithered,
    # so that the light shows through), and a thin beam down to the Pokemon
    for line in (((150, 0), (176, 22), (228, 22)), ((176, 22), (166, 62)), ((62, 0), (50, 30), (8, 34))): dr.line(line, fill=15)
    a0 = np.asarray(im).copy()
    # (the bands of green were here, still; since Noom's "hay que hacerlo medio animado como auroras boreales" they are aurora(), a layer)
    im = Image.fromarray(a0, 'P'); dr = ImageDraw.Draw(im); dr.line((119, 0, 119, 40), fill=14); dr.line((120, 0, 120, 40), fill=14)
    pal = np.full((20, 30), 2, np.uint8)
    for c in BARS: pal[0:10, c] = 3
    a = np.asarray(im).copy(); padim = Image.new('P', (240, 160), 0); dr = ImageDraw.Draw(padim)
    for rx, ry, col in PAD: dr.ellipse((PX - rx, PY - ry, PX + rx, PY + ry), fill=col)
    # the pad's engraving: a ring of dots and a Poke Ball's line and button
    for k in range(40):
        t_ = k * math.pi / 20; dr.point((PX + 49 * math.cos(t_), PY + 10.4 * math.sin(t_)), fill=15)
    dr.line((PX - 37, PY, PX - 8, PY), fill=12); dr.line((PX + 8, PY, PX + 37, PY), fill=12); dr.ellipse((PX - 8, PY - 2, PX + 8, PY + 2), outline=12)
    p = np.asarray(padim)
    for r in range(20):
        for c in range(30):
            if p[r * 8:r * 8 + 8, c * 8:c * 8 + 8].any():
                assert pal[r, c] == 2 and not (a[r * 8:r * 8 + 8, c * 8:c * 8 + 8] == 11).any(), (r, c); pal[r, c] = 4
    a[p > 0] = p[p > 0]; return a, pal

def sprites():
    """the animation's own sprites, one sheet of 128x64 and one palette: the aura (64x64, turned and stretched around the egg of light), a ring
    (64x64, three of them turn inside the light), a streak (32x8) and a star of four points in two sizes (16x16 each)"""
    im = Image.new('P', (128, 64), 0); d = ImageDraw.Draw(im); a = np.zeros((64, 64), np.uint8)
    for y in range(64):
        for x in range(64):
            dx, dy = x - 31.5, y - 31.5; r = math.hypot(dx, dy); t_ = math.atan2(dy, dx); rim = 28.5 + 1.2 * math.sin(5 * t_) + .8 * math.sin(9 * t_ + 1)
            if r < rim - 7: a[y, x] = 1
            elif r < rim - 4: a[y, x] = 1 if (x + y) % 2 else 2
            elif r < rim - 2: a[y, x] = 2
            elif r < rim: a[y, x] = 2 if (x + y) % 2 else 3
            elif r < rim + 2 and (x + y) % 2 == 0: a[y, x] = 3
    im.paste(Image.fromarray(a, 'P'), (0, 0)); d.ellipse((66, 2, 125, 61), outline=4); d.ellipse((67, 3, 124, 60), outline=None)
    w = np.asarray(im).copy(); w[60:62, 64:96] = 0; im = Image.fromarray(w, 'P'); d = ImageDraw.Draw(im)
    return im, [(255, 0, 255), (255, 255, 255), (190, 250, 240), (110, 226, 200), (120, 214, 200), (255, 255, 255), (150, 240, 250)] + [(0, 0, 0)] * 9
def small():
    """32x24: a streak of 32x8, and under it the star in two sizes, 16x16 each"""
    im = Image.new('P', (32, 24), 0); d = ImageDraw.Draw(im); d.line((0, 3, 31, 3), fill=6); d.line((6, 3, 26, 3), fill=5); d.line((2, 4, 20, 4), fill=6)
    for k, r in enumerate((3, 6)):
        cx, cy = k * 16 + 7, 8 + 7; d.line((cx - r, cy, cx + r, cy), fill=5); d.line((cx, cy - r, cx, cy + r), fill=5); d.point((cx - 1, cy - 1), fill=6); d.point((cx + 1, cy + 1), fill=6); d.point((cx - 1, cy + 1), fill=6); d.point((cx + 1, cy - 1), fill=6)
    return im

def flecks():
    """two pieces of 32x32, each a handful of ovals that go up together"""
    im = Image.new('P', (64, 32), 0); d = ImageDraw.Draw(im); r = random.Random(4)
    for k in range(2):
        for _ in range(5 if k == 0 else 7):
            w = r.choice((3, 4, 6, 8) if k == 0 else (4, 6, 9, 12)); h = max(2, w // 2); x = k * 32 + r.randrange(0, 32 - w); y = r.randrange(0, 32 - h)
            d.ellipse((x, y, x + w, y + h), fill=r.choice((1, 2, 3)))
    return im, [(255, 0, 255), (52, 246, 246), (160, 250, 255), (30, 204, 232)] + [(0, 0, 0)] * 12

AURORA_ZONES = ((150, 110, 230), (60, 220, 200), (110, 255, 140))      # violet above, teal, green at its lower edge
def aurora(first):
    """Noom, 28 Dec 2026: "el fondo de evolucion hay que hacerlo medio animado como auroras boreales". A curtain of rays, 256 wide so that it
    goes around as its layer scrolls: violet and thin above, green with a ragged edge below. Its rays repeat every 64 pixels and its edge
    moves by whole tiles, so few tiles make it (they go where the second layer of flecks had its own). A pixel's color is 1 + zone * 5 + phase:
    the game makes each phase brighter and darker in turn, and the light runs along the curtain. Returns the tiles, the map and how many."""
    r = random.Random(11); a = np.zeros((256, 256), np.uint8)
    length = [r.randrange(1, 8) for _ in range(64)]; gap = [r.random() < .3 for _ in range(64)]
    phase = [int(2.5 + 1.6 * math.sin(k * math.pi / 32 * 3) + .9 * math.sin(k * math.pi / 32 * 7 + 1)) % 5 for k in range(64)]
    for c in range(32):
        low = 8 + int(round(1.5 * math.sin(c * math.pi / 16 * 2) + math.sin(c * math.pi / 16 * 3 + 1)))
        for k, kind in enumerate(('thin', 'half', 'teal', 'teal', 'green', 'edge')):
            row = low - 5 + k
            for y in range(8):
                for x in range(8):
                    xm = (c * 8 + x) % 64; zone = 0 if kind in ('thin', 'half') else 1 if kind == 'teal' else 2
                    if gap[xm]: continue
                    if kind == 'thin' and ((x + y) % 2 or (y // 2 + x // 2) % 2 or y < length[xm] - 2): continue
                    if kind == 'half' and (x + y) % 2: continue
                    if kind == 'teal' and k == 2 and y < 4 and (x + y) % 2: zone = 0
                    if kind == 'green' and y < 4 and (x + y) % 2: zone = 1
                    if kind == 'edge' and y > length[xm]: continue
                    a[row * 8 + y, c * 8 + x] = 1 + zone * 5 + phase[xm]
    seen = {bytes(64): 0}; order = [np.zeros((8, 8), np.uint8)]; m = np.zeros((32, 32), np.uint16)
    for rr in range(32):
        for c in range(32):
            t_ = a[rr * 8:rr * 8 + 8, c * 8:c * 8 + 8]; k = t_.tobytes()
            if k not in seen: seen[k] = len(order); order.append(t_)
            m[rr, c] = (first + seen[k]) | 11 << 12
    n = len(order); assert first + n <= 1024, n
    wide = np.zeros(((n + 15) // 16 * 8, 128), np.uint8)
    for k, t_ in enumerate(order): wide[k // 16 * 8:k // 16 * 8 + 8, k % 16 * 8:k % 16 * 8 + 8] = t_
    return wide, m, n, a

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
    sp, spal = sprites(); flat = [v for c in spal for v in c]; sp.putpalette(flat + [0] * (768 - len(flat))); jasc(OUT + '/light.pal', spal)
    def keep(im_, name): im_ = im_.copy(); im_.putpalette(flat + [0] * (768 - len(flat))); im_.save(OUT + '/' + name)
    sm = small(); keep(sp.crop((0, 0, 64, 64)), 'aura.png'); keep(sp.crop((64, 0, 128, 64)), 'ring.png'); keep(sm.crop((0, 0, 32, 8)), 'streak.png')
    st = Image.new('P', (16, 32), 0); st.paste(sm.crop((0, 8, 16, 24)), (0, 0)); st.paste(sm.crop((16, 8, 32, 24)), (0, 16)); keep(st, 'stars.png')
    f, fp = flecks(); flat = [v for c in fp for v in c]; f.putpalette(flat + [0] * (768 - len(flat))); f.save(OUT + '/flecks.png'); jasc(OUT + '/flecks.pal', fp)
    au, am, an, apic = aurora(0x200 + n); pal_a = [(255, 0, 255)] + [mix((0, 0, 0), z, .55 + .1 * k) for z in AURORA_ZONES for k in range(5)]
    im = Image.fromarray(au, 'P'); flat = [v for c in pal_a for v in c]; im.putpalette(flat + [0] * (768 - len(flat))); im.save(OUT + '/aurora.png')
    am.astype('<u2').tofile(OUT + '/aurora.bin'); Image.fromarray(np.array(pal_a, np.uint8)[apic], 'RGB').save('/tmp/m/aurora_look.png')
    rows = ['// Generated by tools/kuronia/evolution_screen.py: do not edit by hand.', '', 
            '#define KEVO_ROOM_TILES %d' % n, '#define KEVO_AURORA_TILES %d' % an, '// the aurora\'s three colors, of 0 to 31 a channel', 'static const u8 sKEvoAurora[3][3] = {' + ', '.join('{%d, %d, %d}' % tuple(v >> 3 for v in z) for z in AURORA_ZONES) + '};', '', '// palettes 2, 3 and 4 of each set', 'static const u16 sKEvoSets[4][48] = {']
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
