#!/usr/bin/env python3
"""Hoenn's region map in the look of HeartGold and SoulSilver's, from the sheet Noom sent (tools/title_mock/region_map/hgss_world_map_sheet.png,
ripped by Mastered Realm: credit due). The sheet has Johto and Kanto: here the land is Hoenn's, taken from the game's own map (what is not sea
there), rounded, and painted with the sheet's colors and rims; the routes and towns are laid on the game's grid of 28x15 squares
(src/data/region_map/region_map_layout.h), so that the cursor and the names still fit; the trees, hills and mountains are the sheet's own pieces.
Run from the project's root: previews/menu/mapa_hgss_boceto.png"""
import os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = 'tools/title_mock/region_map/'; SH = np.array(Image.open(D + 'hgss_world_map_sheet.png').convert('RGB')).astype(int)
SEA, SEA2, SEA3, GRN, GRN2, TAN, TAN2, TAN3 = (82, 189, 222), (66, 181, 206), (57, 165, 189), (99, 198, 148), (82, 181, 132), (222, 165, 115), (198, 148, 107), (165, 132, 90)
INK, WH, RED, RED2, GRY, GRY2, GREEN, BLUE = (82, 82, 82), (255, 255, 255), (255, 82, 99), (206, 57, 74), (200, 200, 200), (148, 148, 148), (115, 206, 148), (99, 181, 255)
def actual():
    t = Image.open('graphics/pokenav/region_map/map.png'); a = np.array(t); m = np.fromfile('graphics/pokenav/region_map/map.bin', dtype='u1').reshape(64, 64)[:20, :30]; o = np.zeros((160, 240), np.uint8)
    for y in range(20):
        for x in range(30): ty, tx = divmod(int(m[y, x]), 16); o[y * 8:y * 8 + 8, x * 8:x * 8 + 8] = a[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
    i = Image.fromarray(o, 'P'); i.putpalette(t.getpalette()); return i.convert('RGB')
def rejilla():
    s = open('src/data/region_map/region_map_layout.h').read(); return [re.findall(r'MAPSEC_(\w+)', l) for l in s.split('\n') if l.strip().startswith('{MAPSEC')][:15]
MAR = {105, 106, 107, 108, 109, 122, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134}
def clase(n):
    if n == 'NONE': return None
    m = re.match(r'ROUTE_(\d+)', n)
    if m: return 'mar' if int(m.group(1)) in MAR else 'ruta'
    return 'ciudad' if n.endswith(('_TOWN', '_CITY')) else 'lugar'
def lejos(mask, n):
    """how many pixels each pixel of the mask is from its edge, up to n"""
    d = np.zeros(mask.shape, int); m = mask.copy()
    for i in range(n):
        p = np.pad(m, 1, constant_values=False); m = p[1:-1, 1:-1] & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]; d += m
    return d + mask
def piezas():
    a = SH[1216:1252, 396:690]; q = (a == (255, 0, 255)).all(2); ys, xs = np.where(q); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; fondo = (a == (255, 0, 255)).all(2)      # the row of loose pieces, on magenta
    cols = np.where(~fondo.all(0))[0]; cortes = np.split(cols, np.where(np.diff(cols) > 1)[0] + 1); L = []
    for c in cortes:
        b = a[:, c[0]:c[-1] + 1]; f = fondo[:, c[0]:c[-1] + 1]; r = np.where(~f.all(1))[0]; L.append(Image.fromarray(np.dstack([b[r[0]:r[-1] + 1], ~f[r[0]:r[-1] + 1] * 255]).astype(np.uint8), 'RGBA'))
    return L
def mapa(sin_visitar=()):
    G = rejilla(); A = np.array(actual()).astype(int); tierra = ~((A[..., 2] > A[..., 1]) & (A[..., 2] > A[..., 0]))
    t = Image.fromarray((tierra * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.6)); tierra = np.array(t) > 120       # holes shut, corners rounded
    dt = lejos(tierra, 4); dm = lejos(np.pad(~tierra, 8, constant_values=True), 7)[8:-8, 8:-8];      # the sea goes on past the screen's edges
    o = np.zeros((160, 240, 3), np.uint8); o[:] = SEA; o[(dm >= 1) & (dm <= 6)] = SEA2; o[(dm >= 1) & (dm <= 2)] = SEA3; o[tierra] = GRN; o[(dt >= 1) & (dt <= 2)] = GRN2
    # the dry highland around Mt. Chimney and the desert of Route 111: the sheet's tan ground, with its rims
    yy, xx = np.mgrid[0:160, 0:240]; alta = np.zeros((160, 240), bool)
    for cx, cy, r in ((60, 30, 22), (40, 26, 16), (74, 44, 14), (26, 22, 10)): alta |= (xx - cx) ** 2 + ((yy - cy) * 1.25) ** 2 < r * r
    alta &= dt >= 4; da = lejos(alta, 4); o[alta] = TAN3; o[da >= 2] = TAN2; o[da >= 4] = TAN
    im = Image.fromarray(o).convert('RGBA'); P = piezas(); d = ImageDraw.Draw(im)
    def pon(i, x, y):
        p = P[i]; x -= p.width // 2; y -= p.height // 2
        if 0 <= x and x + p.width <= 240 and 0 <= y and y + p.height <= 160 and tierra[y + p.height // 2, x + p.width // 2]: im.alpha_composite(p, (x, y))
    for i, x, y in ((13, 62, 30), (12, 40, 24), (5, 78, 44), (4, 24, 28), (0, 22, 78), (1, 30, 84), (2, 16, 90), (6, 110, 22), (7, 120, 28), (8, 104, 30), (0, 150, 38), (1, 160, 44), (11, 138, 62), (3, 70, 96), (2, 60, 104), (1, 96, 70), (4, 132, 44)): pon(i, x, y)
    centro = lambda cx, cy: ((cx + 1) * 8 + 4, (cy + 2) * 8 + 4); C = [[clase(n) for n in f] for f in G]
    # the sea routes: Hoenn's are whole stretches of sea, several squares wide: their squares filled, with an edge around the stretch
    for cy in range(15):
        for cx in range(28):
            if C[cy][cx] != 'mar': continue
            x, y = (cx + 1) * 8, (cy + 2) * 8; d.rectangle((x, y, x + 7, y + 7), fill=BLUE)
            for ax, ay, e in ((1, 0, (x + 7, y, x + 7, y + 7)), (-1, 0, (x, y, x, y + 7)), (0, 1, (x, y + 7, x + 7, y + 7)), (0, -1, (x, y, x + 7, y))):
                nx, ny = cx + ax, cy + ay
                if not (0 <= nx < 28 and 0 <= ny < 15) or C[ny][nx] not in ('mar', 'ciudad'): d.rectangle(e, fill=(24, 123, 222))
    for paso, ancho in ((0, 6), (1, 4)):                                   # the land routes: the dark edge first, then the white line
        for cy in range(15):
            for cx in range(28):
                if C[cy][cx] != 'ruta': continue
                x, y = centro(cx, cy); col = INK if paso == 0 else WH; h = ancho // 2; d.rectangle((x - h, y - h, x + h - 1, y + h - 1), fill=col)
                for ax, ay in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                    nx, ny = cx + ax, cy + ay
                    if 0 <= nx < 28 and 0 <= ny < 15 and C[ny][nx] in ('ruta', 'mar', 'ciudad'): x2, y2 = x + ax * 4, y + ay * 4; d.rectangle((min(x, x2) - h, min(y, y2) - h, max(x, x2) + h - 1, max(y, y2) + h - 1), fill=col)
    hecho = set()
    for cy in range(15):
        for cx in range(28):
            if C[cy][cx] not in ('ciudad', 'lugar') or (cx, cy) in hecho or G[cy][cx] == 'MT_CHIMNEY': continue
            n = G[cy][cx]; celdas = [(x, y) for y in range(15) for x in range(28) if G[y][x] == n and abs(x - cx) < 3 and abs(y - cy) < 3]; hecho |= set(celdas)
            x0, y0 = min(c[0] for c in celdas), min(c[1] for c in celdas); x1, y1 = max(c[0] for c in celdas), max(c[1] for c in celdas); px0, py0 = (x0 + 1) * 8, (y0 + 2) * 8; px1, py1 = (x1 + 2) * 8 - 1, (y1 + 3) * 8 - 1
            # the sheet's own block (12x12: red a town, grey one not yet visited, green another place), stretched from its middle over the town's squares
            q = P[17 if C[cy][cx] == 'lugar' else 16 if n in sin_visitar else 15]; w, h = px1 - px0 + 5, py1 - py0 + 5; b = Image.new('RGBA', (w, h))
            for (sx0, sx1, dx0, dx1) in ((0, 5, 0, 5), (5, 7, 5, w - 5), (7, 12, w - 5, w)):
                for (sy0, sy1, dy0, dy1) in ((0, 5, 0, 5), (5, 7, 5, h - 5), (7, 12, h - 5, h)): b.paste(q.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), 0), (dx0, dy0))
            im.alpha_composite(b, (px0 - 2, py0 - 2))
    return im.convert('RGB')
if __name__ == '__main__':
    N = mapa(); V = mapa(('FORTREE_CITY', 'LILYCOVE_CITY', 'MOSSDEEP_CITY', 'SOOTOPOLIS_CITY', 'EVER_GRANDE_CITY', 'PACIFIDLOG_TOWN', 'FALLARBOR_TOWN', 'LAVARIDGE_TOWN'))
    a = np.array(N); t = {a[y:y + 8, x:x + 8].tobytes() for y in range(0, 160, 8) for x in range(0, 240, 8)}; print('distinct tiles', len(t), 'of 600; colors', len(np.unique(a.reshape(-1, 3), axis=0)))
    L = [('Ahora (Esmeralda)', actual()), ('1 · Con el estilo de HeartGold y SoulSilver', N), ('2 · En Vuelo: gris, donde aún no has estado', V)]
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20); S = Image.new('RGB', (16 + 3 * 736, 44 + 480 + 12), (24, 26, 34)); d = ImageDraw.Draw(S)
    for i, (t_, p) in enumerate(L): d.text((16 + i * 736, 12), t_, (255, 255, 255), F); S.paste(p.resize((720, 480), 0), (16 + i * 736, 44))
    os.makedirs('previews/menu', exist_ok=True); S.save('previews/menu/mapa_hgss_boceto.png')
