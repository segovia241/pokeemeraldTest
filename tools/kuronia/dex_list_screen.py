#!/usr/bin/env python3
"""The art of the Pokédex's list (src/kuronia_dex_list.c), after previews/menu/paleta_bw2_boceto.png. Run from the project's root.

Writes graphics/kuronia/dex_list/ and src/data/kuronia_dex_list.h:
  bg.png, bg.bin    all that never changes, as tiles and their map (32x20). Two palettes: 0 the list's (Black 2 and White 2's red and near-black, gold
                    frames; the first and last rows already half faded into the red) and 1 the left side's, which the game loads for the chosen one's type
  bg.pal            palette 0. Its first color is the red, and is the backdrop: a clear pixel of the left side's tiles is red too
  ball.png          the caught and the seen-only marks, whole and faded, in the text's palette (16x16 each)
  spot.png          the shadow under one that floats (32x16)
  the header        the text's palette; for each type the left side's sixteen colors, the edge drawn around the picture and the number's color

Palette 1's places: 0 the red (clear), 1 the red's grid, 2 the strip above, 3 the arc, 4 the data's plate, 5 its line, 6 the tinted grid, 7 to 12 the shade, from top to bottom."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, 'tools/title_mock')
OUT = 'graphics/kuronia/dex_list'; W, H = 240, 160
RED, GRID, PLATE, EDGE, LIT, GOLD, CELL, STRIP = (182, 37, 20), (150, 28, 14), (26, 24, 24), (96, 92, 90), (8, 6, 6), (217, 172, 70), (44, 40, 38), (24, 24, 24)
X0, Y0, PITCH, OFF, FADE = 96, 16, 26, (16, 5, 0, 5, 16), .45      # the sketch's 15 for the outer rows is 16 here: their frames then keep clear of the tiles the arc runs through
TYPE_COL = dict(normal=(160,160,120), fighting=(192,48,40), flying=(150,136,232), poison=(160,64,160), ground=(224,192,104), rock=(184,160,56), bug=(168,184,32), ghost=(112,88,152), steel=(184,184,208), fire=(232,120,48),
                water=(96,136,232), grass=(120,200,80), electric=(232,190,40), psychic=(240,88,136), ice=(120,200,200), dragon=(112,88,216), dark=(112,88,72), fairy=(232,140,170))     # tools/title_mock/summary_chips_mock.py's
UNSEEN = (70, 78, 100); DARK = (8, 12, 24); WHITE = (255, 255, 255)
mix = lambda a, b, t: tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
q5 = lambda c: tuple(v >> 3 for v in c)
def hexa(x, y, w=32, h=23, tip=7): m = y + h // 2; return [(x, m), (x + tip, y), (x + w - tip, y), (x + w, m), (x + w - tip, y + h), (x + tip, y + h)]
edge_x = lambda y: 86 + .00555 * (y - 79) ** 2

def static():
    """the red and its grid, the strip, the five rows' bands and frames; rows 0 and 4 laid at FADE"""
    im = Image.new('RGBA', (W, H), RED + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, W, 6): d.line((x, 0, x, H), fill=GRID)
    for y in range(0, H, 6): d.line((0, y, W, y), fill=GRID)
    d.rectangle((0, 0, 239, 13), fill=STRIP)
    for j in range(5):
        L = Image.new('RGBA', (W, H), 0); d = ImageDraw.Draw(L); y = Y0 + j * PITCH; xx = X0 + OFF[j]; on = j == 2
        q = [(xx + 20, y + 2), (240, y + 2), (240, y + 21), (xx + 14, y + 21)]; d.polygon(q, fill=LIT if on else PLATE); e = GOLD if on else EDGE; d.line([q[3], q[0], q[1]], fill=e); d.line([q[3], q[2]], fill=e)
        h = hexa(xx, y); d.polygon(h, fill=CELL); d.line(h + [h[0]], fill=GOLD)
        if j in (0, 4): L.putalpha(L.getchannel('A').point(lambda v: int(v * FADE)))
        im.alpha_composite(L)
    return np.array(im.convert('RGB'))

def panel():
    """the left side as places of palette 1 (0 where it is not)"""
    a = np.zeros((H, W), np.uint8); k = Image.new('L', (W, H), 0); P = [(0, 14)] + [(edge_x(y), y) for y in range(14, 145)] + [(0, 144)]; ImageDraw.Draw(k).polygon(P, fill=255); inside = np.array(k) > 0
    for y in range(14, 144): a[y, :120] = 7 + min(5, (y - 14) * 6 // 130)
    a[:, 0:120:6] = 6; a[18:144:6, :120] = 6; a[110:144, :120] = 4; a[110, :120] = 5
    a[~inside] = 0; a[:14] = 0; a[144:] = 0
    e = Image.new('L', (W, H), 0); ImageDraw.Draw(e).line(P[1:-1], fill=255, width=2); e = np.array(e) > 0; e[:14] = False; e[144:] = False; a[e] = 3
    for y in range(110, 111): xs = np.where(a[y] == 5)[0]; a[y, xs[xs > edge_x(y) - 3]] = 4 if False else a[y, xs[xs > edge_x(y) - 3]]
    return a

def type_palette(col):
    L = [RED, GRID, STRIP, mix(col, WHITE, .65), mix(DARK, col, .22), mix(col, WHITE, .45), mix(DARK, col, .56)] + [mix(DARK, col, .70 - .22 * (s * 130 / 6 + 11) / 130) for s in range(6)]
    return L + [(0, 0, 0)] * (16 - len(L))

def main():
    os.makedirs(OUT, exist_ok=True); S = static(); Pn = panel()
    cols = [RED] + sorted({tuple(int(v) for v in c) for c in S.reshape(-1, 3)} - {RED}); byq = {}
    for c in cols: byq.setdefault(q5(c), c)                           # colors the screen cannot tell apart are one
    pal0 = list(byq.values()); assert len(pal0) <= 16, len(pal0); idx0 = {q: n for n, q in enumerate(byq)}
    tiles, order, tmap = {}, [], np.zeros((20, 32), np.uint16); same = {q5(RED): 0, q5(GRID): 1, q5(STRIP): 2}
    for ty in range(20):
        for tx in range(30):
            s = S[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]; p = Pn[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]; t = np.zeros((8, 8), np.uint8); pal = 1 if p.any() else 0
            for y in range(8):
                for x in range(8):
                    q = q5(tuple(int(v) for v in s[y, x]))
                    if pal: assert p[y, x] or q in same, ('a list color inside a tile of the left side', tx, ty, q); t[y, x] = p[y, x] or same[q]
                    else: t[y, x] = idx0[q]
            key = (pal, t.tobytes())
            if key not in tiles: tiles[key] = len(order); order.append(t)
            tmap[ty, tx] = tiles[key] | pal << 12
    sheet = np.zeros((-(-len(order) // 16) * 8, 128), np.uint8)
    for n, t in enumerate(order): sheet[n // 16 * 8:n // 16 * 8 + 8, n % 16 * 8:n % 16 * 8 + 8] = t
    i = Image.fromarray(sheet, 'P'); i.putpalette([v for c in (pal0 + [(0, 0, 0)] * (16 - len(pal0))) for v in c]); i.save(OUT + '/bg.png', bits=4); tmap.astype('<u2').tofile(OUT + '/bg.bin')
    open(OUT + '/bg.pal', 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in pal0 + [(0, 0, 0)] * (16 - len(pal0))))
    # the text's palette (2): letters, their faded twins for rows 0 and 4, the marks, the bar
    f = lambda c: mix(RED, c, FADE)
    TEXT = [(0, 0, 0), (240, 240, 240), (196, 196, 200), (232, 190, 80), (132, 128, 128), (16, 12, 12), f((240, 240, 240)), f((196, 196, 200)), f((132, 128, 128)), (232, 60, 60), (20, 18, 18), (40, 48, 68), (60, 68, 92), f((232, 60, 60)), f((60, 68, 92)), f((20, 18, 18))]
    def ball(on, faded):
        """the sketch's mark: a ball, red over white, or its empty twin; 9x9 in a square of 16"""
        A = dict(red=13 if faded else 9, white=6 if faded else 1, line=15 if faded else 10, off=15 if faded else 11, offl=14 if faded else 12); im = Image.new('P', (16, 16), 0); d = ImageDraw.Draw(im)
        d.ellipse((0, 0, 8, 8), fill=A['red'] if on else A['off'], outline=A['line']); d.pieslice((0, 0, 8, 8), 0, 180, fill=A['white'] if on else A['offl'], outline=A['line']); d.rectangle((3, 3, 5, 5), fill=A['white'] if on else A['offl'], outline=A['line']); return im
    b = Image.new('P', (64, 16), 0); [b.paste(ball(on, fd), (n * 16, 0)) for n, (on, fd) in enumerate(((1, 0), (0, 0), (1, 1), (0, 1)))]; b.putpalette([v for c in TEXT for v in c]); b.save(OUT + '/ball.png', bits=4)
    sp = Image.new('P', (32, 16), 0); ImageDraw.Draw(sp).ellipse((0, 3, 31, 12), fill=1); sp.putpalette([255, 0, 255, 0, 0, 0] + [0] * 42); sp.save(OUT + '/spot.png', bits=4)
    rgb = lambda c: 'RGB(%d, %d, %d)' % q5(c); names = [n for n in TYPE_COL]
    Hd = ['// Made by tools/kuronia/dex_list_screen.py: the Pokedex list\'s colors. Do not edit.',
          'static const u16 sKDexTextPal[16] = {%s};' % ', '.join(rgb(c) for c in TEXT), '',
          '// the left side, by the chosen one\'s first type: its sixteen colors, the edge around the picture, the number\'s color',
          'struct KDexTypeLook { u16 pal[16]; u16 outline; u16 soft; };', 'static const struct KDexTypeLook sKDexUnseen = {{%s}, %s, %s};' % (', '.join(rgb(c) for c in type_palette(UNSEEN)), rgb(mix(UNSEEN, WHITE, .85)), rgb(mix(UNSEEN, WHITE, .7))),
          'static const struct KDexTypeLook sKDexTypes[NUMBER_OF_MON_TYPES] =', '{']
    for n in names: c = TYPE_COL[n]; Hd.append('    [TYPE_%s] = {{%s}, %s, %s},' % (n.upper(), ', '.join(rgb(v) for v in type_palette(c)), rgb(mix(c, WHITE, .85)), rgb(mix(c, WHITE, .7))))
    open('src/data/kuronia_dex_list.h', 'w').write('\n'.join(Hd + ['};', ''])); print(f'{OUT}: {len(order)} tiles, {len(pal0)} colors in the list\'s palette')
    # what it adds up to, for a look: the map drawn back with water's colors
    P1 = type_palette(TYPE_COL['water']); o = np.zeros((H, W, 3), np.uint8)
    for ty in range(20):
        for tx in range(30): e = int(tmap[ty, tx]); t = order[e & 0xFFF]; pl = P1 if e >> 12 else pal0 + [(0, 0, 0)] * 16; o[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = np.array(pl, np.uint8)[t]
    Image.fromarray(o).resize((720, 480), 0).save('/tmp/m/dex_bg_check.png')
if __name__ == '__main__': main()
