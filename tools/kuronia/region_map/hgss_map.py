#!/usr/bin/env python3
"""A region's map in the look of HeartGold and SoulSilver's, made from three small files that describe the region. For Hoenn and for any new region.

    python3 tools/kuronia/region_map/hgss_map.py hoenn            # reads regions/hoenn/, writes regions/hoenn/map.png and map_x3.png
    python3 tools/kuronia/region_map/hgss_map.py hoenn --fly A,B   # the same with those towns (their letters in grid.txt) not yet visited: grey
    python3 tools/kuronia/region_map/hgss_map.py --new johto       # a new region's folder, with empty files to fill in
    python3 tools/kuronia/region_map/hgss_map.py hoenn --rom       # what the game's map screen (src/kuronia_region_map.c) is built from: the ground as one
                                                                   # picture cut in tiles, the roads as a layer of their own, the towns as a list

A region's folder (see LEEME.md):
    terrain.png   240x160, painted flat with four colors: sea, land, high land, mountain (TERRAIN below). The coast's rims, the cliffs and the
                  mountain's tones are added here.
    grid.txt      the game's grid of 28x15 squares (each 8x8 pixels, from pixel (8, 16)): what each square is. `.` nothing, `r` a land route,
                  `w` a sea route, `R` and `W` the same with a green dot on that square (a place of interest on the route, not the route itself), `p` a
                  small place off the roads (a dot), `P` a wide place (a green block), any other letter or digit a town: squares with the same sign that touch are one town.
    names.txt     for the game: a line for each town's sign, `sign MAPSEC FLAG` (the flag set once the town is visited), without MAPSEC_.
    objects.txt   the trees, hills and mountains: a line each, `piece x y` (the piece's middle; PIECES below).

The pieces are those of the sheet ripped by Mastered Realm (hgss_world_map_sheet.png) and the way of building roads is that of the guide ripped by
Pocram (hgss_mapmaking_guide.png): credit both. Noom's guide map of Hoenn in this look is hoenn_guide_240.png."""
import os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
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
            g = G[cy][cx]; near = any(0 <= cx + ax < COLS and 0 <= cy + ay < ROWS and G[cy + ay][cx + ax] in 'rwRW' for ax, ay in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if g in 'rwRW' or (g not in '.p' and near): box = (slice(Y0 + cy * 8, Y0 + cy * 8 + 8), slice(X0 + cx * 8, X0 + cx * 8 + 8)); U[box] = True; kind[box] = 2 if g in 'wW' else 1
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

def town_block(q, w, h):
    """a block of the sheet (12x12) stretched from its middle to w by h"""
    b = Image.new('RGBA', (w, h))
    for (sx0, sx1, dx0, dx1) in ((0, 5, 0, 5), (5, 7, 5, w - 5), (7, 12, w - 5, w)):
        for (sy0, sy1, dy0, dy1) in ((0, 5, 0, 5), (5, 7, 5, h - 5), (7, 12, h - 5, h)): b.paste(q.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), 0), (dx0, dy0))
    return b

def blocks(G, sign_test):
    """the towns (or wide places): each sign's squares that touch, as (sign, first column, first row, columns, rows)"""
    done, out = set(), []
    for cy in range(ROWS):
        for cx in range(COLS):
            g = G[cy][cx]
            if not sign_test(g) or (cx, cy) in done: continue
            cells, todo = [], [(cx, cy)]
            while todo:
                c = todo.pop()
                if c in cells or not (0 <= c[0] < COLS and 0 <= c[1] < ROWS) or G[c[1]][c[0]] != g: continue
                cells.append(c); todo += [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
            done |= set(cells); x0, y0 = min(c[0] for c in cells), min(c[1] for c in cells); out.append((g, x0, y0, max(c[0] for c in cells) - x0 + 1, max(c[1] for c in cells) - y0 + 1))
    return out

is_town = lambda g: g not in '.rwRWpP'

def places(im, G, P):
    """what stands on the roads and never changes: the green dots (places of interest, on a route or off it) and the wide places (the sheet's green block)"""
    for cy in range(ROWS):
        for cx in range(COLS):
            if G[cy][cx] in 'RWp': im.alpha_composite(P['dot'], (X0 + cx * 8, Y0 + cy * 8))
    for g, x, y, w, h in blocks(G, lambda g: g == 'P'): im.alpha_composite(town_block(P['place'], w * 8 + 4, h * 8 + 4), (X0 + x * 8 - 2, Y0 + y * 8 - 2))
    return im

def towns(im, G, P, unvisited=()):
    """the sheet's own block, red a town and grey one not yet visited, over the town's squares and two pixels around them"""
    for g, x, y, w, h in blocks(G, is_town): im.alpha_composite(town_block(P['town_grey' if g in unvisited else 'town'], w * 8 + 4, h * 8 + 4), (X0 + x * 8 - 2, Y0 + y * 8 - 2))
    return im

def ground(folder, P):
    im, land = terrain(folder + '/terrain.png')
    if os.path.exists(folder + '/objects.txt'):
        for l in open(folder + '/objects.txt'):
            if l.strip() and not l.startswith('#'): n, x, y = l.split()[:3]; p = P[n]; im.alpha_composite(p, (int(x) - p.width // 2, int(y) - p.height // 2))
    return im

def render(folder, unvisited=()):
    P = pieces(); G = grid(folder + '/grid.txt'); return towns(places(roads(ground(folder, P), G), G, P), G, P, unvisited).convert('RGB')

def tiles_of(a):
    """an array of palette numbers (160x240) as its different 8x8 tiles and the map of them, 32 squares a row"""
    kinds, order, m = {}, [], np.zeros((H // 8, 32), int)
    for y in range(H // 8):
        for x in range(W // 8):
            t = a[y * 8:y * 8 + 8, x * 8:x * 8 + 8]; k = t.tobytes()
            if k not in kinds: kinds[k] = len(order); order.append(t)
            m[y, x] = kinds[k]
    return order, m

def sheet(order, colors, first, path):
    """the tiles sixteen a row as an indexed picture; `first`: the palette number of colors[0]"""
    rows = -(-len(order) // 16); s = np.zeros((rows * 8, 128), np.uint8)
    for i, t in enumerate(order): s[i // 16 * 8:i // 16 * 8 + 8, i % 16 * 8:i % 16 * 8 + 8] = t
    i = Image.fromarray(s, 'P'); pal = [0] * 768
    for n, c in enumerate(colors): pal[(first + n) * 3:(first + n) * 3 + 3] = c
    i.putpalette(pal); i.save(path)

def jasc(colors, path): open(path, 'w', newline='').write('JASC-PAL\r\n0100\r\n%d\r\n' % len(colors) + ''.join('%d %d %d\r\n' % tuple(c) for c in colors))

def rom(name):
    """graphics/kuronia/region_map/<name>/ and src/data/kuronia_region_map_<name>.h, for src/kuronia_region_map.c.
    The ground: the whole picture (terrain and objects) in 256-color tiles whose colors start at palette entry 64. The roads: a layer of 16-color tiles of
    its own (palette 1), with the places' dots and blocks. The towns: a list; the game draws them as sprites, red or grey."""
    folder = AQUI + '/regions/' + name; out = 'graphics/kuronia/region_map/' + name; os.makedirs(out, exist_ok=True); P = pieces(); G = grid(folder + '/grid.txt')
    g = np.array(ground(folder, P).convert('RGB')); cols = [tuple(int(v) for v in c) for c in np.unique(g.reshape(-1, 3), axis=0)]; assert len(cols) <= 96, 'too many colors in the ground'
    idx = np.zeros((H, W), np.uint8)
    for n, c in enumerate(cols): idx[(g == c).all(2)] = 64 + n
    order, m = tiles_of(idx); assert len(order) <= 512, 'the ground has too many different tiles'; sheet(order, cols, 64, out + '/terrain.png'); m.astype('<u2').tofile(out + '/terrain.bin'); jasc(cols, out + '/terrain.pal')
    r = np.array(places(roads(Image.new('RGBA', (W, H)), G), G, P)); rc = [tuple(int(v) for v in c[:3]) for c in np.unique(r.reshape(-1, 4), axis=0) if c[3] > 0]; assert len(rc) <= 15, 'too many colors on the roads'
    ridx = np.zeros((H, W), np.uint8)
    for n, c in enumerate(rc): ridx[(r[..., :3] == c).all(2) & (r[..., 3] > 0)] = 1 + n
    ro, rm = tiles_of(ridx)
    if ro[0].any(): ro = [np.zeros((8, 8), np.uint8)] + ro; rm += 1                      # tile 0 is the clear one
    assert len(ro) <= 256; sheet(ro, [(255, 0, 255)] + rc, 0, out + '/roads.png'); (rm | 0x1000).astype('<u2').tofile(out + '/roads.bin'); jasc([(255, 0, 255)] + rc + [(0, 0, 0)] * (15 - len(rc)), out + '/roads.pal')
    # the towns' sprites, the same for every region: one cell, two across, two down; each red and then grey
    tc = sorted({tuple(int(v) for v in c[:3]) for k in ('town', 'town_grey') for c in np.array(P[k]).reshape(-1, 4) if c[3] > 0}); assert len(tc) <= 15
    for shape, (w, h, sw, sh) in {'1x1': (12, 12, 16, 16), '2x1': (20, 12, 32, 16), '1x2': (12, 20, 16, 32)}.items():
        s2 = np.zeros((sh * 2, sw), np.uint8)
        for f, k in enumerate(('town', 'town_grey')):
            b = np.array(town_block(P[k], w, h))
            for n, c in enumerate(tc): s2[f * sh:f * sh + h, :w][(b[..., :3] == c).all(2) & (b[..., 3] > 0)] = 1 + n
        i = Image.fromarray(s2, 'P'); i.putpalette([v for c in ([(255, 0, 255)] + tc + [(0, 0, 0)] * (15 - len(tc))) for v in c]); i.save('graphics/kuronia/region_map/town_%s.png' % shape, bits=4)
    # the Pokedex's area page has one layer for the map: the whole of it (ground, roads, places and towns) as one picture, its colors from palette entry 112
    d = np.array(towns(places(roads(ground(folder, P), G), G, P), G, P).convert('RGB')); dc = [tuple(int(v) for v in c) for c in np.unique(d.reshape(-1, 3), axis=0)]; assert len(dc) <= 48, 'too many colors in the whole map'
    didx = np.zeros((H, W), np.uint8)
    for n, c in enumerate(dc): didx[(d == c).all(2)] = 112 + n
    do, dm = tiles_of(didx); assert len(do) <= 448, 'the whole map has too many different tiles for the Pokedex'; sheet(do, dc, 112, out + '/dex.png'); dm.astype('<u2').tofile(out + '/dex.bin'); jasc(dc, out + '/dex.pal')
    # the Pokedex's mark for a place off the roads (a cave), the same for every region: a disc that keeps its place lit, then the ring drawn around it
    sp = Image.new('P', (16, 32), 0); sp.putpalette([255, 0, 255, 255, 232, 96] + [0] * 42); q = ImageDraw.Draw(sp); q.ellipse((1, 1, 14, 14), fill=1); q.ellipse((1, 17, 14, 30), outline=1); sp.save('graphics/kuronia/region_map/dex_spot.png', bits=4)
    names = {l.split()[0]: l.split()[1:] for l in open(folder + '/names.txt') if l.strip() and not l.startswith('#')}; U = name.upper(); C = name.capitalize(); L = []
    for sign, x, y, w, h in blocks(G, is_town):
        assert (w, h) in ((1, 1), (2, 1), (1, 2)), 'a town of %dx%d squares: only 1x1, 2x1 and 1x2 have a sprite' % (w, h); assert sign in names, 'names.txt has no line for the town ' + sign
        L.append('    {%d, %d, KMAP_TOWN_%dX%d, MAPSEC_%s, %s},' % (x, y, w, h, names[sign][0], names[sign][1] if len(names[sign]) > 1 else '0'))
    open('src/data/kuronia_region_map_%s.h' % name, 'w').write('\n'.join([
        '// Made by tools/kuronia/region_map/hgss_map.py %s --rom: the map of %s for src/kuronia_region_map.c.' % (name, C),
        'static const u32 sKMap%s_TerrainGfx[] = INCGFX_U32("%s/terrain.png", ".8bpp.smol", "-num_tiles %d -Wnum_tiles");' % (C, out, len(order)),
        'static const u16 sKMap%s_TerrainMap[] = INCBIN_U16("%s/terrain.bin");' % (C, out),
        'static const u16 sKMap%s_TerrainPal[] = INCGFX_U16("%s/terrain.pal", ".gbapal");' % (C, out),
        'static const u32 sKMap%s_RoadsGfx[] = INCGFX_U32("%s/roads.png", ".4bpp.smol", "-num_tiles %d -Wnum_tiles");' % (C, out, len(ro)),
        'static const u16 sKMap%s_RoadsMap[] = INCBIN_U16("%s/roads.bin");' % (C, out),
        'static const u16 sKMap%s_RoadsPal[] = INCGFX_U16("%s/roads.pal", ".gbapal");' % (C, out),
        'static const u32 sKMap%s_DexGfx[] = INCGFX_U32("%s/dex.png", ".8bpp.smol", "-num_tiles %d -Wnum_tiles");' % (C, out, len(do)),
        'static const u16 sKMap%s_DexMap[] = INCBIN_U16("%s/dex.bin");' % (C, out),
        'static const u16 sKMap%s_DexPal[] = INCGFX_U16("%s/dex.pal", ".gbapal");' % (C, out),
        '// column and row on the grid, shape, the place, the flag set once it is visited',
        'static const struct KuroniaMapTown sKMap%s_Towns[] =' % C, '{'] + L + ['};', '']))
    print(f'{out}: the whole map for the Pokedex {len(do)} tiles and {len(dc)} colors; the ground {len(order)} tiles and {len(cols)} colors, the roads {len(ro)} tiles and {len(rc)} colors, {len(L)} towns')

def report(im):
    a = np.array(im); t = {a[y:y + 8, x:x + 8].tobytes() for y in range(0, H, 8) for x in range(0, W, 8)}; return len(t), len(np.unique(a.reshape(-1, 3), axis=0))

def new(folder):
    os.makedirs(folder); Image.new('RGB', (W, H), TERRAIN['sea']).save(folder + '/terrain.png')
    open(folder + '/grid.txt', 'w').write('# 15 rows of 28 signs. . nothing, r land route, w sea route (R, W: with the dot of a place of interest), p small place, P wide place, another letter or digit a town\n' + ('.' * COLS + '\n') * ROWS)
    open(folder + '/objects.txt', 'w').write('# piece x y (the middle). Pieces: ' + ' '.join(PIECES[:14]) + '\n')
    open(folder + '/names.txt', 'w').write('# sign MAPSEC FLAG, a line for each town (for the game)\n')

if __name__ == '__main__':
    if sys.argv[1] == '--new': new(AQUI + '/regions/' + sys.argv[2]); print('made', AQUI + '/regions/' + sys.argv[2]); sys.exit()
    if '--rom' in sys.argv: rom(sys.argv[1]); sys.exit()
    folder = AQUI + '/regions/' + sys.argv[1]; fly = tuple(sys.argv[sys.argv.index('--fly') + 1].split(',')) if '--fly' in sys.argv else ()
    im = render(folder, fly); name = 'map_fly' if fly else 'map'; im.save(f'{folder}/{name}.png'); im.resize((W * 3, H * 3), 0).save(f'{folder}/{name}_x3.png'); t, c = report(im)
    print(f'{folder}/{name}.png: {t} different tiles of 600 (the game\'s map layer holds 256), {c} colors (its palette holds 48)')
