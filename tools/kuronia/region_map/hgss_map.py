#!/usr/bin/env python3
"""A region's map in the look of HeartGold and SoulSilver's, made from three small files that describe the region. For Hoenn and for any new region.

    python3 tools/kuronia/region_map/hgss_map.py hoenn            # reads regions/hoenn/, writes regions/hoenn/map.png and map_x3.png
    python3 tools/kuronia/region_map/hgss_map.py hoenn --fly A,B   # the same with those towns (their letters in grid.txt) not yet visited: grey
    python3 tools/kuronia/region_map/hgss_map.py --new johto       # a new region's folder, with empty files to fill in

A region's folder (see LEEME.md):
    terrain.png   240x160, painted flat with four colors: sea, land, high land, mountain (TERRAIN below). The coast's rims, the cliffs and the
                  mountain's tones are added here.
    grid.txt      the game's grid of 28x15 squares (each 8x8 pixels, from pixel (8, 16)): what each square is. `.` nothing, `r` a land route,
                  `w` a sea route, `p` a small place (a dot), `P` a wide place (a green block), any other letter or digit a town: squares with
                  the same sign that touch are one town.
    objects.txt   the trees, hills and mountains: a line each, `piece x y` (the piece's middle; PIECES below).

The pieces are those of the sheet ripped by Mastered Realm (hgss_world_map_sheet.png) and the way of building roads is that of the guide ripped by
Pocram (hgss_mapmaking_guide.png): credit both. Noom's guide map of Hoenn in this look is hoenn_guide_240.png."""
import os, re, sys
import numpy as np
from PIL import Image, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__)); W, H, COLS, ROWS, X0, Y0 = 240, 160, 28, 15, 8, 16
TERRAIN = {'sea': (81, 186, 218), 'land': (98, 195, 146), 'high': (81, 178, 130), 'mountain': (220, 162, 114)}      # the flat colors of terrain.png
FAR, COAST, CLIFF = (66, 181, 206), (57, 165, 189), (198, 148, 107); MOUNT = ((1, (162, 130, 89)), (2, (198, 148, 107)), (4, (220, 162, 114)), (8, (242, 178, 130)))
INK, WHITE, BLUE = (82, 82, 82), (255, 255, 255), (99, 181, 255)
PIECES = ('tree1', 'tree2', 'tree3', 'hill_small', 'hill', 'hill_big', 'autumn1', 'autumn2', 'autumn3', 'whirl', 'well', 'cave', 'mountain', 'mountain_big',
          'town_tall', 'town', 'town_grey', 'place', 'place_tall', 'dot')

def pieces():
    """the sheet's row of loose pieces, on magenta, cut one by one"""
    s = np.array(Image.open(AQUI + '/hgss_world_map_sheet.png').convert('RGB')).astype(int); a = s[1216:1252, 396:690]; q = (a == (255, 0, 255)).all(2); ys, xs = np.where(q)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; back = (a[..., 0] > 140) & (a[..., 2] > 140) & (a[..., 1] < 90);       # magenta, and the purple where the sheet blends into it
    cols = np.where(~back.all(0))[0]; out = {}
    for name, c in zip(PIECES, np.split(cols, np.where(np.diff(cols) > 1)[0] + 1)):
        b = a[:, c[0]:c[-1] + 1]; f = back[:, c[0]:c[-1] + 1]; r = np.where(~f.all(1))[0]; out[name] = Image.fromarray(np.dstack([b[r[0]:r[-1] + 1], ~f[r[0]:r[-1] + 1] * 255]).astype(np.uint8), 'RGBA')
    return out

def depth(mask, n, outside=False):
    """how many pixels each pixel of the mask is from the mask's edge, up to n; `outside`: what the mask counts as beyond the picture"""
    m = np.pad(mask, n + 1, constant_values=outside); d = np.zeros(m.shape, int)
    for i in range(n):
        p = np.pad(m, 1, constant_values=outside); m = p[1:-1, 1:-1] & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]; d += m
    return (d + np.pad(mask, n + 1, constant_values=outside))[n + 1:-n - 1, n + 1:-n - 1]

def terrain(path):
    """terrain.png's four flat colors into the guide's layers. Water: open, far coast, coast. Land: flat, high, and the cliffs of the coast. Mountain: four tones."""
    a = np.array(Image.open(path).convert('RGB').resize((W, H), 0)).astype(int); names = list(TERRAIN); kind = np.abs(a[:, :, None, :] - np.array([TERRAIN[k] for k in names])[None, None]).sum(3).argmin(2)
    land = kind != names.index('sea'); dl = depth(land, 4); ds = depth(~land, 9, True); o = np.zeros((H, W, 3), np.uint8); o[:] = TERRAIN['sea']; o[(ds >= 1) & (ds <= 8)] = FAR; o[(ds >= 1) & (ds <= 3)] = COAST
    o[land] = TERRAIN['land']; o[kind == names.index('high')] = TERRAIN['high']; o[dl == 1] = CLIFF; dm = depth(kind == names.index('mountain'), 9)
    for n, c in MOUNT: o[dm >= n] = c
    return Image.fromarray(o).convert('RGBA'), land

def grid(path):
    L = [l.rstrip('\n') for l in open(path) if l.strip() and not l.startswith('#')]; assert len(L) == ROWS and all(len(l) == COLS for l in L), 'grid.txt: %d rows of %d signs' % (ROWS, COLS); return L

def roads(im, G):
    """Each square of road is a whole 8x8, and all of them, land and sea, are one shape with a dark edge two pixels thick and rounded corners: white on land,
    blue on the sea, with nothing dark between the two. The shape goes on under the towns and the wide places, so that a road reaches a town's own edge and
    no more dark than that stands between them. Where the inside turns, one pixel of a middle tone."""
    U = np.zeros((H, W), bool); kind = np.zeros((H, W), int)
    for cy in range(ROWS):
        for cx in range(COLS):
            g = G[cy][cx]; near = any(0 <= cx + ax < COLS and 0 <= cy + ay < ROWS and G[cy + ay][cx + ax] in 'rw' for ax, ay in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if g in 'rw' or (g not in '.p' and near): box = (slice(Y0 + cy * 8, Y0 + cy * 8 + 8), slice(X0 + cx * 8, X0 + cx * 8 + 8)); U[box] = True; kind[box] = 2 if g == 'w' else 1
    def rounded(M, n):
        P = np.pad(M, 2, constant_values=False); R = M.copy()
        for sy, sx in ((1, 1), (1, -1), (-1, 1), (-1, -1)):          # each kind of outer corner: nothing above and beside it
            at = lambda dy, dx: P[2 + dy:H + 2 + dy, 2 + dx:W + 2 + dx]
            for y, x in zip(*np.where(M & ~at(-sy, 0) & ~at(0, -sx))):
                for dy, dx in ((0, 0), (0, 1), (1, 0))[:n]:
                    if 0 <= y + dy * sy < H and 0 <= x + dx * sx < W: R[y + dy * sy, x + dx * sx] = False
        return R
    U = rounded(U, 3); P = np.pad(U, 2, constant_values=False); N = U.copy()
    for dy in range(-2, 3):
        for dx in range(-2, 3): N &= P[2 + dy:H + 2 + dy, 2 + dx:W + 2 + dx]
    N = rounded(N, 1); Q = np.pad(N, 1, constant_values=False); turn = Q[:-2, 1:-1].astype(int) + Q[2:, 1:-1] + Q[1:-1, :-2] + Q[1:-1, 2:]; a = np.array(im); a[U] = INK + (255,)
    for k, fill, soft in ((1, WHITE, (148, 148, 148)), (2, BLUE, (24, 123, 222))): a[N & (kind == k)] = fill + (255,); a[U & ~N & (turn >= 2) & (kind == k)] = soft + (255,)
    return Image.fromarray(a)

def towns(im, G, P, unvisited=()):
    """the sheet's own block (12x12: red a town, grey one not yet visited, green a wide place) stretched from its middle over the town's squares; a small place is the dot"""
    done = set()
    for cy in range(ROWS):
        for cx in range(COLS):
            g = G[cy][cx]
            if g in '.rw' or (cx, cy) in done: continue
            if g == 'p': im.alpha_composite(P['dot'], (X0 + cx * 8, Y0 + cy * 8)); continue
            cells, todo = [], [(cx, cy)]
            while todo:
                c = todo.pop()
                if c in cells or not (0 <= c[0] < COLS and 0 <= c[1] < ROWS) or G[c[1]][c[0]] != g: continue
                cells.append(c); todo += [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
            done |= set(cells); x0, y0 = min(c[0] for c in cells), min(c[1] for c in cells); x1, y1 = max(c[0] for c in cells), max(c[1] for c in cells)
            q = P['place' if g == 'P' else 'town_grey' if g in unvisited else 'town']; w, h = (x1 - x0 + 1) * 8 + 4, (y1 - y0 + 1) * 8 + 4; b = Image.new('RGBA', (w, h))
            for (sx0, sx1, dx0, dx1) in ((0, 5, 0, 5), (5, 7, 5, w - 5), (7, 12, w - 5, w)):
                for (sy0, sy1, dy0, dy1) in ((0, 5, 0, 5), (5, 7, 5, h - 5), (7, 12, h - 5, h)): b.paste(q.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), 0), (dx0, dy0))
            im.alpha_composite(b, (X0 + x0 * 8 - 2, Y0 + y0 * 8 - 2))
    return im

def render(folder, unvisited=()):
    P = pieces(); im, land = terrain(folder + '/terrain.png'); G = grid(folder + '/grid.txt')
    if os.path.exists(folder + '/objects.txt'):
        for l in open(folder + '/objects.txt'):
            if l.strip() and not l.startswith('#'): n, x, y = l.split()[:3]; p = P[n]; im.alpha_composite(p, (int(x) - p.width // 2, int(y) - p.height // 2))
    return towns(roads(im, G), G, P, unvisited).convert('RGB')

def report(im):
    a = np.array(im); t = {a[y:y + 8, x:x + 8].tobytes() for y in range(0, H, 8) for x in range(0, W, 8)}; return len(t), len(np.unique(a.reshape(-1, 3), axis=0))

def new(folder):
    os.makedirs(folder); Image.new('RGB', (W, H), TERRAIN['sea']).save(folder + '/terrain.png')
    open(folder + '/grid.txt', 'w').write('# 15 rows of 28 signs. . nothing, r land route, w sea route, p small place, P wide place, another letter or digit a town\n' + ('.' * COLS + '\n') * ROWS)
    open(folder + '/objects.txt', 'w').write('# piece x y (the middle). Pieces: ' + ' '.join(PIECES[:14]) + '\n')

if __name__ == '__main__':
    if sys.argv[1] == '--new': new(AQUI + '/regions/' + sys.argv[2]); print('made', AQUI + '/regions/' + sys.argv[2]); sys.exit()
    folder = AQUI + '/regions/' + sys.argv[1]; fly = tuple(sys.argv[sys.argv.index('--fly') + 1].split(',')) if '--fly' in sys.argv else ()
    im = render(folder, fly); name = 'map_fly' if fly else 'map'; im.save(f'{folder}/{name}.png'); im.resize((W * 3, H * 3), 0).save(f'{folder}/{name}_x3.png'); t, c = report(im)
    print(f'{folder}/{name}.png: {t} different tiles of 600 (the game\'s map layer holds 256), {c} colors (its palette holds 48)')
