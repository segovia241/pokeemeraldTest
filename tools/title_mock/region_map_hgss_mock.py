#!/usr/bin/env python3
"""Hoenn's region map in the look of HeartGold and SoulSilver's, from the sheet Noom sent (tools/title_mock/region_map/hgss_world_map_sheet.png,
ripped by Mastered Realm: credit due) and the guide of its pieces (hgss_mapmaking_guide.png, ripped by Pocram: credit wanted). The sheet has Johto and Kanto: here the land is Hoenn's, taken from the game's own map (what is not sea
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
def franja(im, celdas, relleno, suave):
    """Roads as the sheet's guide builds them (hgss_mapmaking_guide.png, "Road" and "Accessible water"): each square of the grid is a whole 8x8 of road, joined
    with its neighbors into one shape with a dark edge two pixels thick and rounded corners; where the inside turns, one pixel of a middle tone"""
    U = np.zeros((160, 240), bool)
    for cx, cy in celdas: U[(cy + 2) * 8:(cy + 3) * 8, (cx + 1) * 8:(cx + 2) * 8] = True
    def redondea(M, n):
        P = np.pad(M, 2, constant_values=False); R = M.copy()
        for sy, sx in ((1, 1), (1, -1), (-1, 1), (-1, -1)):          # each kind of outer corner: nothing above and beside it
            arr = lambda dy, dx: P[2 + dy:162 + dy, 2 + dx:242 + dx]; esq = M & ~arr(-sy, 0) & ~arr(0, -sx)
            for y, x in zip(*np.where(esq)):
                for dy, dx in ((0, 0), (0, 1), (1, 0))[:n]:
                    yy, xx = y + dy * sy, x + dx * sx
                    if 0 <= yy < 160 and 0 <= xx < 240: R[yy, xx] = False
        return R
    U = redondea(U, 3); P = np.pad(U, 2, constant_values=False); N = U.copy()
    for dy in range(-2, 3):
        for dx in range(-2, 3): N &= P[2 + dy:162 + dy, 2 + dx:242 + dx]
    N = redondea(N, 1); Q = np.pad(N, 1, constant_values=False); vec = Q[:-2, 1:-1].astype(int) + Q[2:, 1:-1] + Q[1:-1, :-2] + Q[1:-1, 2:]
    a = np.array(im); a[U] = INK + (255,); a[N] = relleno + (255,); a[U & ~N & (vec >= 2)] = suave + (255,); return Image.fromarray(a)
def mapa(sin_visitar=()):
    G = rejilla(); A = np.array(actual()).astype(int); tierra = ~((A[..., 2] > A[..., 1]) & (A[..., 2] > A[..., 0]))
    t = Image.fromarray((tierra * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.6)); tierra = np.array(t) > 120       # holes shut, corners rounded
    dt = lejos(tierra, 4); dm = lejos(np.pad(~tierra, 10, constant_values=True), 9)[10:-10, 10:-10]      # the sea goes on past the screen's edges
    # the guide's layers. Water: open, far coast, coast. Land: flat, high (darker), and the cliffs of the coast. Mountains: four tones
    o = np.zeros((160, 240, 3), np.uint8); o[:] = (81, 186, 218); o[(dm >= 1) & (dm <= 8)] = (66, 181, 206); o[(dm >= 1) & (dm <= 3)] = (57, 165, 189); o[tierra] = (98, 195, 146)
    alto = (A[..., 0] > 110) & (A[..., 1] > 150) & (A[..., 2] < 110)                                        # the old map's light highlands, as the guide's high land
    alto = np.array(Image.fromarray((alto * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))) > 110; o[alto & (dt >= 4)] = (81, 178, 130)
    o[dt == 1] = (198, 148, 107)
    yy, xx = np.mgrid[0:160, 0:240]; mont = np.zeros((160, 240), bool)
    for cx, cy, r in ((60, 30, 22), (40, 26, 16), (74, 44, 14), (26, 22, 10)): mont |= (xx - cx) ** 2 + ((yy - cy) * 1.25) ** 2 < r * r
    mont &= dt >= 4; da = lejos(mont, 9)
    for n, c in ((1, (162, 130, 89)), (2, (198, 148, 107)), (4, (220, 162, 114)), (8, (242, 178, 130))): o[da >= n] = c
    im = Image.fromarray(o).convert('RGBA'); P = piezas()
    def pon(i, x, y):
        p = P[i]; x -= p.width // 2; y -= p.height // 2
        if 0 <= x and x + p.width <= 240 and 0 <= y and y + p.height <= 160 and tierra[y + p.height // 2, x + p.width // 2]: im.alpha_composite(p, (x, y))
    for i, x, y in ((13, 62, 30), (12, 40, 24), (5, 78, 44), (4, 24, 28), (0, 22, 78), (1, 30, 84), (2, 16, 90), (6, 110, 22), (7, 120, 28), (8, 104, 30), (0, 150, 38), (1, 160, 44), (11, 138, 62), (3, 70, 96), (2, 60, 104), (1, 96, 70), (4, 132, 44)): pon(i, x, y)
    C = [[clase(n) for n in f] for f in G]
    im = franja(im, [(x, y) for y in range(15) for x in range(28) if C[y][x] == 'mar'], BLUE, (24, 123, 222))
    im = franja(im, [(x, y) for y in range(15) for x in range(28) if C[y][x] == 'ruta'], WH, (148, 148, 148))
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
