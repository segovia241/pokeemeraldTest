#!/usr/bin/env python3
"""Builds the party menu's pictures and geometry (src/kuronia_party.c). Run from the project's root.

The menu: a strip at the head (28 pixels) with the six icons; under it, down to the foot (16 pixels), the screen
cut by parallel lines x + 2y = t into one region per Pokemon, the first of the party in the upper left corner and
the last in the lower right one; the chosen one's region is wider, and a plate over it has its data.

  graphics/kuronia/party/plate.png       the data plate, 96x53 in a window of 12x7 tiles
  graphics/kuronia/party/bits.png        Tessera Kuronia's HP label (HP and PS), digits, gender marks, state tags
  graphics/kuronia/party/plate.pal       the plate's palette
  graphics/kuronia/party/strip.png       the strip at the head: six leaning plates, each with a fill and an edge
                                         of its own in the palette
  graphics/kuronia/party/foot.png        the foot's ground
  graphics/kuronia/party/buttons.png     Cancel (58 wide), and Cancel and Confirm (44 wide) for when both stand
  graphics/kuronia/party/type_icons.png  Kuronia's type icons, 16x16, one under another by the game's type numbers
  graphics/kuronia/party/marks.png       sprites: the mark under the chosen icon and the shadow under the chosen picture
  src/data/kuronia_party_geometry.h      for each size of party and each chosen place: where the cuts are, where
                                         each picture stands, where the plate goes

The plate's palette:
  1 head, 2 accent, 3 inner edge: by the Pokemon's type       4, 5 the state tag's two colors, by the state
  6 white  7 dark (the plate's ground too)  8 grey            9-14 the gauge's fill: green, yellow, red, two tones each
  15 the blue of the male mark (the female one uses the red)"""
import os, glob
import numpy as np
from PIL import Image, ImageDraw

OUT = 'graphics/kuronia/party/'
K = 'tools/kuronia/tessera/'
NONE, HEAD, ACCENT, INNER, STAT1, STAT2, WHITE, DARK, GREY, GREEN, GREEN2, YELLOW, YELLOW2, RED, RED2, BLUE = range(16)
PLATE_PAL = [(0, 255, 0), (60, 48, 110), (190, 180, 240), (40, 36, 70), (106, 41, 65), (180, 0, 0), (246, 246, 246), (10, 14, 24), (156, 148, 156),
             (0, 255, 74), (0, 139, 41), (255, 213, 0), (172, 131, 0), (255, 49, 65), (148, 16, 32), (0, 164, 238)]
PLATE_W, PLATE_H = 96, 53
TOP, FOOT = 28, 144         # the strip's height; where the foot begins
W = 240; H = FOOT - TOP; TMAX = W + 2 * H

def indexed(w, h, pal):
    im = Image.new('P', (w, h), 0); im.putpalette([v for c in (pal + [(0, 0, 0)] * 16)[:16] for v in c]); return im

def write_pal(path, pal):
    with open(path, 'w', newline='\r\n') as f: f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in (pal + [(0, 0, 0)] * 16)[:16]))

def octagon(x, y, w, h, c): return [(x + c, y), (x + w - 1 - c, y), (x + w - 1, y + c), (x + w - 1, y + h - 1 - c), (x + w - 1 - c, y + h - 1), (x + c, y + h - 1), (x, y + h - 1 - c), (x, y + c)]

def plate():
    im = indexed(96, 56, PLATE_PAL); d = ImageDraw.Draw(im); w, h = PLATE_W, PLATE_H
    shape = octagon(0, 0, w, h, 5); d.polygon(shape, fill=DARK); d.polygon(octagon(0, 0, w, 16, 5)[:4] + [(w - 1, 15), (0, 15)], fill=HEAD)
    d.line(shape + [shape[0]], fill=ACCENT); d.line((1, 16, w - 2, 16), fill=ACCENT)
    inner = octagon(2, 2, w - 4, h - 4, 4); d.line(inner + [inner[0]], fill=INNER)
    im.save(OUT + 'plate.png'); write_pal(OUT + 'plate.pal', PLATE_PAL)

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

STATES = ('psn', 'par', 'slp', 'frz', 'brn', 'fnt', 'tox')     # the order of the tags in bits.png

def bits():
    """y 0-7: the two labels, 16 wide each (HP at 0, PS at 16). y 8-15: the digits and the slash, cells of 8.
    y 16-25: male, female (8x10). y 32-39: the state tags, 32 wide each, in the order of STATES; their two colors
    are places 4 and 5 (the colors themselves are in the C file)."""
    im = indexed(224, 40, PLATE_PAL)
    for i, text in enumerate(('HP', 'PS')):
        on = np.zeros((5, 14), bool)
        for j, ch in enumerate(text):
            for y, row in enumerate(LETTERS[ch]):
                for x, c in enumerate(row): on[y, j * 7 + x] |= c == '#'
        edged(im, i * 16 + 1, 1, on)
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
    colors = []
    for i, name in enumerate(STATES):
        s = Image.open(K + 'status/%s.png' % name).convert('RGBA'); counts = sorted(((n, c[:3]) for n, c in s.getcolors(99) if c[3]), reverse=True)
        body = counts[0][1]; rest = [c for n, c in counts[1:]]
        if (255, 255, 255) in rest: accent = [c for c in rest if c != (255, 255, 255)][0]; place = {body: STAT1, (255, 255, 255): WHITE, accent: STAT2}
        else: accent = rest[0]; place = {body: STAT1, rest[0]: STAT2, rest[1]: STAT1}      # the heavy poison's letters are not white
        colors.append((body, accent))
        for y in range(8):
            for x in range(32):
                p = s.getpixel((x, y))
                if p[3] > 127: im.putpixel((i * 32 + x, 32 + y), place[p[:3]])
    im.save(OUT + 'bits.png'); return colors

S_BG, S_LINE = 1, 2         # the strip's palette: then a fill and an edge for each of the six plates (3 + 2i, 4 + 2i)
STRIP_PAL = [(0, 255, 0), (8, 10, 18), (60, 150, 230)] + [(30, 40, 60), (40, 58, 86)] * 6
ICON_X = lambda i: 22 + i * 39

def strip():
    im = indexed(240, 32, STRIP_PAL); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, TOP - 1), fill=S_BG)
    for i in range(6):
        cx = ICON_X(i); poly = [(cx - 14, 4), (cx + 20, 4), (cx + 14, TOP - 4), (cx - 20, TOP - 4)]
        d.polygon(poly, fill=3 + 2 * i); d.line(poly + [poly[0]], fill=4 + 2 * i)
    d.line((0, TOP - 1, 239, TOP - 1), fill=S_LINE); im.save(OUT + 'strip.png'); write_pal(OUT + 'strip.pal', STRIP_PAL)

F_BG, F_LINE, F_BLOCK1, F_BLOCK2, F_WHITE, F_SHADE, F_A, F_B = 1, 2, 3, 4, 5, 6, 7, 11      # a button's base, band, edge, inner edge from F_A (Cancel) or F_B (Confirm)
BUTTON = [(0, 40, 64), (0, 24, 44), (72, 216, 240), (0, 16, 32)]; BUTTON_ON = [(0, 136, 224), (8, 104, 152), (200, 255, 255), (0, 176, 248)]
FOOT_PAL = [(0, 255, 0), (8, 10, 18), (60, 150, 230), (60, 150, 230), (30, 80, 130), (255, 255, 255), (0, 16, 32)] + BUTTON + BUTTON

def foot():
    im = indexed(240, 16, FOOT_PAL); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=F_BG); d.line((0, 0, 239, 0), fill=F_LINE)
    d.polygon([(0, 1), (12, 1), (5, 15), (0, 15)], fill=F_BLOCK1); d.polygon([(15, 1), (18, 1), (11, 15), (8, 15)], fill=F_BLOCK2)
    im.save(OUT + 'foot.png'); write_pal(OUT + 'foot.pal', FOOT_PAL)

def button(im, x, y, w, h, first, cut=4):
    """A plate with cut corners and one slanted band, as Black 2's."""
    layer = Image.new('P', im.size, 0); d = ImageDraw.Draw(layer); d.rectangle((x, y, x + w, y + h), fill=first)
    d.polygon([(x + int(w * 0.3) + h, y), (x + int(w * 0.72) + h, y), (x + int(w * 0.72), y + h), (x + int(w * 0.3), y + h)], fill=first + 1)
    mask = Image.new('1', im.size, 0); ImageDraw.Draw(mask).polygon(octagon(x, y, w, h, cut), fill=1); im.paste(layer, (0, 0), mask)
    d = ImageDraw.Draw(im); pts = octagon(x, y, w, h, cut); d.line(pts + [pts[0]], fill=first + 2)
    pts = octagon(x + 1, y + 1, w - 2, h - 2, cut - 1); d.line(pts + [pts[0]], fill=first + 3)

def buttons():
    """Three cells of 64x16: Cancel alone (58x14), Cancel beside Confirm (44x14), Confirm (44x14)."""
    im = indexed(64, 48, FOOT_PAL); d = ImageDraw.Draw(im); d.rectangle((0, 0, 63, 47), fill=F_BG)
    button(im, 0, 0, 58, 14, F_A); button(im, 0, 16, 44, 14, F_A); button(im, 0, 32, 44, 14, F_B); im.save(OUT + 'buttons.png')

TYPES = ['normal', 'normal', 'fighting', 'flying', 'poison', 'ground', 'rock', 'bug', 'ghost', 'steel', 'normal', 'fire', 'water', 'grass', 'electric', 'psychic',
         'ice', 'dragon', 'dark', 'fairy', 'normal']       # by the game's numbers: none, ..., mystery (10), ..., stellar (20)
TYPE_COLOR = dict(normal=(160, 160, 120), fighting=(192, 48, 40), flying=(150, 136, 232), poison=(160, 64, 160), ground=(224, 192, 104), rock=(184, 160, 56),
                  bug=(168, 184, 32), ghost=(112, 88, 152), steel=(184, 184, 208), fire=(232, 120, 48), water=(96, 136, 232), grass=(120, 200, 80),
                  electric=(232, 190, 40), psychic=(240, 88, 136), ice=(120, 200, 200), dragon=(112, 88, 216), dark=(112, 88, 72), fairy=(232, 140, 170))

def type_icons():
    cols = []
    for f in sorted(glob.glob(K + 'type_icons/*.png')):
        for n, c in Image.open(f).convert('RGBA').getcolors(999):
            if c[3] and c[:3] not in cols: cols.append(c[:3])
    assert len(cols) <= 15; pal = [(0, 255, 0)] + cols; im = indexed(16, 16 * len(TYPES), pal)
    for i, name in enumerate(TYPES):
        s = Image.open(K + 'type_icons/%s.png' % name).convert('RGBA')
        for y in range(16):
            for x in range(16):
                p = s.getpixel((x, y))
                if p[3]: im.putpixel((x, i * 16 + y), 1 + cols.index(p[:3]))
    im.save(OUT + 'type_icons.png'); write_pal(OUT + 'type_icons.pal', pal)

def marks():
    """64x40: the shadow (64x32: an ellipse in color 2 with a smaller one in color 3 inside), then the mark under
    the chosen icon (8x8 at (0, 32), color 1). Color 1 is also the chosen picture's outline."""
    im = indexed(64, 40, [(0, 255, 0), (255, 255, 255), (60, 60, 60), (0, 0, 0)]); d = ImageDraw.Draw(im)
    d.ellipse((0, 7, 63, 24), fill=2); d.ellipse((7, 10, 56, 22), fill=3); d.polygon([(0, 34), (8, 34), (4, 38)], fill=1); d.line((0, 33, 8, 33), fill=1)
    im.save(OUT + 'marks.png')

# --- geometry ---------------------------------------------------------------------------------------------------

def clip(poly, a, b, c, keep_less):
    """The part of a polygon where a*x + b*y <= c (or >= c)."""
    out = []; n = len(poly)
    for i in range(n):
        p0, p1 = poly[i], poly[(i + 1) % n]; v0 = a * p0[0] + b * p0[1] - c; v1 = a * p1[0] + b * p1[1] - c
        if not keep_less: v0, v1 = -v0, -v1
        if v0 <= 0: out.append(p0)
        if (v0 < 0 < v1) or (v1 < 0 < v0):
            t = v0 / (v0 - v1); out.append((p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t))
    return out

def area(poly): return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))) / 2

def centroid(poly):
    a = cx = cy = 0
    for i in range(len(poly)):
        x0, y0 = poly[i]; x1, y1 = poly[(i + 1) % len(poly)]; f = x0 * y1 - x1 * y0; a += f; cx += (x0 + x1) * f; cy += (y0 + y1) * f
    return cx / (3 * a), cy / (3 * a)

RECT = [(0, TOP), (W, TOP), (W, FOOT), (0, FOOT)]
below = lambda t: clip(RECT, 1, 2, t + 2 * TOP, True)       # the part of the field where x + 2(y - TOP) <= t

def t_for_share(f):
    lo, hi = 0.0, float(TMAX)
    for _ in range(40):
        mid = (lo + hi) / 2
        if (area(below(mid)) if mid > 0 else 0) < f * W * H: lo = mid
        else: hi = mid
    return lo

def layout(n, chosen, weight=3.2):
    """The cuts (n + 1 of them, from 0 to TMAX), each picture's middle, and the plate's corner."""
    shares = [weight if i == chosen else 1.0 for i in range(n)]; total = sum(shares); f = 0; bounds = [0]
    for sh in shares[:-1]:
        f += sh / total; bounds.append(int(round((t_for_share(f) + TMAX * f) / 2 / 2)) * 2)    # between equal areas and equal widths; even, so a cut is a clean line
    bounds.append(TMAX); ux, uy = 2 / 5 ** 0.5, -1 / 5 ** 0.5; spots = []; px = py = 0
    for i in range(n):
        poly = clip(below(bounds[i + 1]), 1, 2, bounds[i] + 2 * TOP, False); gx, gy = centroid(poly)
        if i == chosen:
            sx = int(min(max(gx - ux * 36, 36), W - 36)); sy = int(min(max(gy - uy * 36, TOP + 34), FOOT - 36))
            px = int(min(max(gx + ux * 54 - 48, 4), W - 100)); py = int(min(max(gy + uy * 54 - 27, TOP + 4), FOOT - 58))
            if abs(px + 48 - sx) < 80 and abs(py + 27 - sy) < 54: px = sx + 38 if sx < W / 2 else sx - 134       # never over the picture
            px = min(max(px, 4), W - 100); spots.append((sx, sy))
        else: spots.append((int(round(gx)), int(round(gy))))
    return bounds, spots, (px, py)

def geometry():
    gba = lambda c: (c[0] >> 3) | (c[1] >> 3) << 5 | (c[2] >> 3) << 10
    with open('src/data/kuronia_party_geometry.h', 'w') as f:
        f.write('// The party menu\'s geometry and colors. Written by tools/kuronia/party_screen.py; do not edit by hand.\n\n')
        f.write('#define KGEO_TOP %d\n#define KGEO_FOOT %d\n#define KGEO_TMAX %d\n\n' % (TOP, FOOT, TMAX))
        f.write('struct KGeometry\n{\n    s16 cuts[PARTY_SIZE + 1];   // a region is cuts[i] <= x + 2 * (y - KGEO_TOP) < cuts[i + 1]\n    u8 x[PARTY_SIZE];           // each picture\'s middle\n    u8 y[PARTY_SIZE];\n    u8 plateX, plateY;\n};\n\n')
        f.write('// [regions - 1][the chosen region, or as many as there are for none]\nstatic const struct KGeometry sGeometry[PARTY_SIZE][PARTY_SIZE + 1] =\n{\n')
        for n in range(1, 7):
            f.write('    {\n')
            for chosen in list(range(n)) + [None]:
                b, s, p = layout(n, chosen); b += [TMAX] * (7 - len(b)); s += [(0, 0)] * (6 - len(s))
                assert all(b[i + 1] - b[i] >= 24 for i in range(n)), (n, chosen, b)      # a tile never touches three regions
                f.write('        {{%s}, {%s}, {%s}, %d, %d},\n' % (', '.join(map(str, b)), ', '.join(str(x) for x, y in s), ', '.join(str(y) for x, y in s), p[0], p[1]))
            f.write('    },\n')
        f.write('};\n\n// A type\'s color (8 bits a part), by the game\'s type numbers.\nstatic const u8 sTypeColors[][3] =\n{\n')
        for name in TYPES: f.write('    {%d, %d, %d},\n' % TYPE_COLOR[name])
        f.write('};\n\n// The two colors of each state\'s tag: %s.\nstatic const u16 sStateColors[][2] =\n{\n' % ', '.join(STATES))
        for body, accent in STATE_COLORS: f.write('    {0x%04X, 0x%04X},\n' % (gba(body), gba(accent)))
        f.write('};\n\nstatic const u16 sButtonColors[2][4] =\n{\n    {%s},\n    {%s},      // the chosen one\n};\n' % (', '.join('0x%04X' % gba(c) for c in BUTTON), ', '.join('0x%04X' % gba(c) for c in BUTTON_ON)))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); plate(); STATE_COLORS = bits(); strip(); foot(); buttons(); type_icons(); marks(); geometry()
    for n in (6,):
        for c in (2, 0, 5, None): print(n, c, layout(n, c))
