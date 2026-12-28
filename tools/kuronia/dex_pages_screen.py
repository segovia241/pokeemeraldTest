#!/usr/bin/env python3
"""The art of the Pokédex's pages (src/kuronia_dex_pages.c), after previews/menu/pokedex_ficha_boceto.png and pokedex_stats_bw2_boceto.png: what stands
behind every page in the look of the list. Run from the project's root. The plates, frames and letters are drawn by the game on a window over this.

Writes graphics/kuronia/dex_pages/ and src/data/kuronia_dex_pages.h:
  bg.png, bg.pal    the tiles of the four grounds, and the page's palette (the list's red and its grid, the strip's near-black, the edges' grey)
  full.bin          the left side as the list's: the type's color behind the arc, its darker foot from row 110 (STATS, EVOL., GRITO)
  info.bin          the side stops at row 94; under it, from edge to edge, the description's near-black (INFO, a new entry)
  moves.bin         the side dark from top to bottom, with a line at row 88: a move's data over its type's color
  plain.bin         no side (TALLA, the search)
  tabs_es/en.png    the strip's six tabs, 5x2 tiles each. Drawn in places that two palettes read apart: the open page's (a near-black plate with
                    a gold edge, white letters) and the others' (the plate is the strip's own color and so unseen, grey letters)
  the header        the window's palette and the tabs' two

In the maps a tile's palette is 1 (the page's) or 3 (the side's: the list's sixteen colors by type, src/data/kuronia_dex_list.h)."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, 'tools/kuronia'); sys.path.insert(0, 'tools/title_mock')
import dex_list_screen as D
OUT = 'graphics/kuronia/dex_pages'; W, H = 240, 160
RED, GRID, PLATE, EDGE, LIT, GOLD, CELL, STRIP = D.RED, D.GRID, D.PLATE, D.EDGE, D.LIT, D.GOLD, D.CELL, D.STRIP
q5 = D.q5; edge_x = D.edge_x

def static(kind):
    im = Image.new('RGB', (W, H), RED); d = ImageDraw.Draw(im)
    for x in range(0, W, 6): d.line((x, 0, x, H), fill=GRID)
    for y in range(0, H, 6): d.line((0, y, W, y), fill=GRID)
    d.rectangle((0, 0, 239, 13), fill=STRIP)
    if kind == 'info': d.rectangle((0, 94, 239, 143), fill=STRIP); d.line((0, 94, 239, 94), fill=EDGE)
    return np.array(im)

def panel(kind):
    """the left side as places of the side's palette (0 where it is not): 3 the arc, 4 the dark foot, 5 its line, 6 the tinted grid, 7 to 12 the shade"""
    a = np.zeros((H, W), np.uint8)
    if kind == 'plain': return a
    y1 = 94 if kind == 'info' else 144
    k = Image.new('L', (W, H), 0); P = [(0, 14)] + [(edge_x(y), y) for y in range(14, y1 + 1)] + [(0, y1)]; ImageDraw.Draw(k).polygon(P, fill=255); inside = np.array(k) > 0
    for y in range(14, y1): a[y, :120] = 7 + min(5, (y - 14) * 6 // 130)
    a[:, 0:120:6] = 6; a[18:y1:6, :120] = 6
    if kind == 'full': a[110:144, :120] = 4; a[110, :120] = 5
    if kind == 'moves': a[15:144, :120] = 4; a[88, :120] = 5
    a[~inside] = 0; a[:14] = 0; a[y1:] = 0
    e = Image.new('L', (W, H), 0); ImageDraw.Draw(e).line(P[1:-1], fill=255, width=2); e = np.array(e) > 0; e[:14] = False; e[y1:] = False; a[e] = 3
    if kind == 'info': a[94, :int(edge_x(94))] = 5         # the description's upper line, under the side, in the side's own light tone
    return a

def tabs(words):
    """six tabs of 40x16; places: 1 the plate, 2 its edge, 3 the letters, 4 the strip itself (its fourteen rows: over the area page's map there is no ground to give it)"""
    import ui_kit as U
    a = np.zeros((16, 240), np.uint8)
    for i, w_ in enumerate(words):
        x = i * 40; k = Image.new('L', (240, 16), 0); d = ImageDraw.Draw(k); q = [(x + 5, 1), (x + 39, 1), (x + 34, 12), (x, 12)]; d.polygon(q, fill=1); d.line(q + [q[0]], fill=2); k = np.array(k); a[k > 0] = k[k > 0]
        t = Image.new('RGBA', (240, 16), 0); n = U.m.width(w_, 'small') - 1; U.m.text(t, x + 20 - n // 2, 1, w_, 'small', (255, 255, 255), (1, 2, 3)); t = np.array(t); a[(t[..., :3] == 255).all(-1) & (t[..., 3] > 0)] = 3
    a[:14][a[:14] == 0] = 4
    return a

def main():
    os.makedirs(OUT, exist_ok=True); kinds = ['full', 'info', 'moves', 'plain']; S = {k: static(k) for k in kinds}; byq = {}
    for c in [RED, GRID, STRIP] + sorted({tuple(int(v) for v in c) for k in kinds for c in S[k].reshape(-1, 3)} - {RED, GRID, STRIP}): byq.setdefault(q5(c), c)
    pal0 = list(byq.values()); assert len(pal0) <= 16; idx0 = {q: n for n, q in enumerate(byq)}; same = {q5(RED): 0, q5(GRID): 1, q5(STRIP): 2, q5(EDGE): 5}      # the grey line, inside a tile of the side, takes the side's light tone
    tiles, order = {}, [np.zeros((8, 8), np.uint8)]       # the first tile stays clear: the layers that share these tiles (the tabs', the list's menu) have it all over their maps
    for kind in kinds:
        Pn = panel(kind); tmap = np.zeros((20, 32), np.uint16)
        for ty in range(20):
            for tx in range(30):
                s = S[kind][ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]; p = Pn[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]; t = np.zeros((8, 8), np.uint8); side = bool(p.any())
                for y in range(8):
                    for x in range(8):
                        q = q5(tuple(int(v) for v in s[y, x]))
                        if side: assert p[y, x] or q in same, ('a page color inside a tile of the side', kind, tx, ty, q); t[y, x] = p[y, x] or same[q]
                        else: t[y, x] = idx0[q]
                key = (side, t.tobytes())
                if key not in tiles: tiles[key] = len(order); order.append(t)
                tmap[ty, tx] = tiles[key] | (3 if side else 1) << 12
        tmap.astype('<u2').tofile(f'{OUT}/{kind}.bin')
    sheet = np.zeros((-(-len(order) // 16) * 8, 128), np.uint8)
    for n, t in enumerate(order): sheet[n // 16 * 8:n // 16 * 8 + 8, n % 16 * 8:n % 16 * 8 + 8] = t
    full = pal0 + [(0, 0, 0)] * (16 - len(pal0)); i = Image.fromarray(sheet, 'P'); i.putpalette([v for c in full for v in c]); i.save(OUT + '/bg.png', bits=4)
    open(OUT + '/bg.pal', 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in full))
    for lang, words in (('es', ['INFO', 'ÁREA', 'STATS', 'EVOL.', 'GRITO', 'TALLA']), ('en', ['INFO', 'AREA', 'STATS', 'EVOL.', 'CRY', 'SIZE'])):
        a = tabs(words); sh = np.zeros((32, 120), np.uint8)       # 60 tiles, 15 a row: tab by tab, its upper five and then its lower five
        for n in range(60): tab, r, c = n // 10, n % 10 // 5, n % 5; sh[n // 15 * 8:n // 15 * 8 + 8, n % 15 * 8:n % 15 * 8 + 8] = a[r * 8:r * 8 + 8, (tab * 5 + c) * 8:(tab * 5 + c) * 8 + 8]
        i = Image.fromarray(sh, 'P'); i.putpalette([255, 0, 255] + [v for c in (LIT, GOLD, (255, 255, 255), STRIP) for v in c] + [0] * 33); i.save(f'{OUT}/tabs_{lang}.png', bits=4)
    # the window's palette: letters, plates, marks
    TEXT = [RED, (240, 240, 240), (196, 196, 200), (232, 190, 80), (132, 128, 128), (16, 12, 12), PLATE, EDGE, LIT, (232, 60, 60), (20, 18, 18), CELL, STRIP, (196, 196, 200), GOLD, (136, 152, 176)]
    rgb = lambda c: 'RGB(%d, %d, %d)' % q5(c); p16 = lambda L: ', '.join(rgb(c) for c in L + [(0, 0, 0)] * (16 - len(L)))
    open('src/data/kuronia_dex_pages.h', 'w').write('\n'.join([
        '// Made by tools/kuronia/dex_pages_screen.py: the colors of the Pokedex\'s pages. Do not edit.',
        '// the window: 0 the red (clear in a window; the screen\'s backdrop, which the ground\'s clear red lets through), 1 white, 2 soft, 3 the accent, 4 unseen, 5 shadow, 6 plate, 7 its edge, 8 the chosen plate, 9 the ball\'s red, 10 dark, 11 cell, 12 the bar, 13 the type\'s soft tone (loaded by species), 14 gold, 15 a key\'s grey',
        'static const u16 sKPageTextPal[16] = {%s};' % p16(TEXT),
        '// the tabs: the open page\'s, and the others\' (their plate is the strip\'s color)',
        'static const u16 sKPageTabPal[2][16] = {{%s}, {%s}};' % (p16([(0, 0, 0), LIT, GOLD, (255, 255, 255), STRIP]), p16([(0, 0, 0), STRIP, STRIP, (196, 196, 200), STRIP])), '']))
    print(f'{OUT}: {len(order)} tiles, {len(pal0)} colors')
    P1 = D.type_palette(D.TYPE_COL['water']); o = np.zeros((H * 2, W * 2, 3), np.uint8)
    for n, kind in enumerate(kinds):
        tm = np.fromfile(f'{OUT}/{kind}.bin', '<u2').reshape(20, 32)
        for ty in range(20):
            for tx in range(30): e = int(tm[ty, tx]); pl = P1 if e >> 12 == 3 else full; o[n // 2 * H + ty * 8:n // 2 * H + ty * 8 + 8, n % 2 * W + tx * 8:n % 2 * W + tx * 8 + 8] = np.array(pl, np.uint8)[order[e & 0xFFF]]
    Image.fromarray(o).save('/tmp/m/dex_pages_check.png')
if __name__ == '__main__': main()
