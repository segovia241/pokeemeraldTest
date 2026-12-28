#!/usr/bin/env python3
"""The art of the DexNav (src/dexnav.c), after previews/menu/dexnav_tessera_boceto.png. Run from the project's root.
The plates, frames and letters are drawn by the game on a window over this; the ball is the Pokedex's (graphics/kuronia/dex_list/ball.png).

Writes graphics/kuronia/dexnav/ and src/data/kuronia_dexnav.h:
  bg.png, bg.bin    the ground as tiles and their map (32x20), palette 1: the new screens' sky blue with its grid, and the strip above
  bg.pal            its colors. To give the screen another ground, change BACK and GRID here (tools/title_mock/challenge_mock.py's FONDOS)
  the header        the window's palette; the search's on the map; the color of a seen species' silhouette

The window's places are the Pokedex's pages' (the ball reads 1, 9 and 10): 1 white, 2 soft, 3 the accent, 4 unseen, 5 shadow, 6 plate,
7 its edge, 8 the chosen plate, 9 the ball's red, 10 the bar, 11 cell, 12 the strip, 13 Tessera's blue, 14 gold, 15 a key's grey.
The search's, on the map: 1 white, 2 soft, 3 yellow, 4 unseen, 5 shadow, 6 the plate, 7 the hint's plate, 8 the icon's hexagon, 9 the ball's
red, 10 dark (the ball's line, the chain's number), 13 Tessera's blue."""
import os
import numpy as np
from PIL import Image, ImageDraw
OUT = 'graphics/kuronia/dexnav'; W, H = 240, 160
BACK, GRID = (84, 128, 164), (70, 112, 146)
PLATE, EDGE, LIT, GOLD, CELL, STRIP = (26, 24, 24), (96, 92, 90), (8, 6, 6), (217, 172, 70), (44, 40, 38), (24, 24, 24)
BLUE = (34, 167, 253)
q5 = lambda c: tuple(v >> 3 for v in c)

def main():
    os.makedirs(OUT, exist_ok=True); im = Image.new('RGB', (W, H), BACK); d = ImageDraw.Draw(im)
    for x in range(0, W, 6): d.line((x, 0, x, H), fill=GRID)
    for y in range(0, H, 6): d.line((0, y, W, y), fill=GRID)
    d.rectangle((0, 0, 239, 13), fill=STRIP); a = np.array(im); pal = [BACK, GRID, STRIP]; idx = {q5(c): n for n, c in enumerate(pal)}
    tiles, order = {}, [np.zeros((8, 8), np.uint8)]; tmap = np.zeros((20, 32), np.uint16)
    for ty in range(20):
        for tx in range(30):
            t = np.array([[idx[q5(tuple(int(v) for v in a[ty * 8 + y, tx * 8 + x]))] for x in range(8)] for y in range(8)], np.uint8); key = t.tobytes()
            if key not in tiles: tiles[key] = len(order); order.append(t)
            tmap[ty, tx] = tiles[key] | 1 << 12
    tmap.astype('<u2').tofile(OUT + '/bg.bin'); sheet = np.zeros((-(-len(order) // 16) * 8, 128), np.uint8)
    for n, t in enumerate(order): sheet[n // 16 * 8:n // 16 * 8 + 8, n % 16 * 8:n % 16 * 8 + 8] = t
    full = pal + [(0, 0, 0)] * 13; i = Image.fromarray(sheet, 'P'); i.putpalette([v for c in full for v in c]); i.save(OUT + '/bg.png', bits=4)
    open(OUT + '/bg.pal', 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in full))
    TEXT = [BACK, (240, 240, 240), (196, 196, 200), (232, 190, 80), (132, 128, 128), (16, 12, 12), PLATE, EDGE, LIT, (232, 60, 60), (20, 18, 18), CELL, STRIP, BLUE, GOLD, (136, 152, 176)]
    HUD = [(0, 0, 0), (255, 255, 255), (196, 196, 200), (250, 214, 90), (132, 128, 128), (0, 16, 32), (11, 16, 20), (20, 26, 38), (17, 47, 70), (232, 60, 60), (10, 16, 20), (0, 0, 0), (0, 0, 0), BLUE, (0, 0, 0), (0, 0, 0)]
    rgb = lambda c: 'RGB(%d, %d, %d)' % q5(c); p16 = lambda L: ', '.join(rgb(c) for c in L)
    open('src/data/kuronia_dexnav.h', 'w').write('\n'.join([
        '// Made by tools/kuronia/dexnav_screen.py: the colors of the DexNav. Do not edit.',
        '// the window: 0 clear, 1 white, 2 soft, 3 the accent, 4 unseen, 5 shadow, 6 plate, 7 its edge, 8 the chosen plate, 9 the ball\'s red, 10 the bar, 11 cell, 12 the strip, 13 Tessera\'s blue, 14 gold, 15 a key\'s grey',
        'static const u16 sKDexNavTextPal[16] = {%s};' % p16(TEXT),
        '// the search on the map: 0 clear, 1 white, 2 soft, 3 yellow, 4 unseen, 5 shadow, 6 the plate, 7 the hint\'s plate, 8 the icon\'s hexagon, 9 the ball\'s red, 10 dark, 13 Tessera\'s blue',
        'static const u16 sKDexNavHudPal[16] = {%s};' % p16(HUD),
        '// a species seen and not caught, in the list: its icon in one color',
        '#define KDEXNAV_SILHOUETTE %s' % rgb((40, 46, 60)), '']))
    print(f'{OUT}: {len(order)} tiles')
if __name__ == '__main__': main()
