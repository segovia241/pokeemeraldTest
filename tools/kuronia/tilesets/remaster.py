#!/usr/bin/env python3
"""One Emerald tileset pair out of the best of GS Chronicles (nature) and Ikarus
V3.2 (buildings, furniture), and Littleroot Town redrawn with it.

primary/remaster_general: reusable by any outdoor map (nature, Center, Mart, Gym).
secondary/remaster_littleroot: the houses, the lab and what only the town uses.
Its layout follows what Hoenn Adventures' published maps teach (see README).
Colours are never invented: every palette is one of the packs' own.

  remaster.py OUT_DIR [--write POKEEMERALD]   (sources: see README.md)
"""
import sys, os, json, math, struct
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ik
PACK = '/tmp/dl/pack/GBA-Tileset-Patches/GS Chronicles Tilesets/'
T = -1
OX, OY, W, H = 8, 5, 44, 39

def v555(a):
    a = np.asarray(a.convert('RGB') if isinstance(a, Image.Image) else a).astype(int) >> 3
    return a[..., 0] | a[..., 1] << 5 | a[..., 2] << 10
hexv = lambda s: (int(s[1:3], 16) >> 3) | (int(s[3:5], 16) >> 3) << 5 | (int(s[5:7], 16) >> 3) << 10
rgb = lambda v: np.stack([(v & 31) * 255 // 31, (v >> 5 & 31) * 255 // 31, (v >> 10 & 31) * 255 // 31], -1).astype(np.uint8)

_gs = v555(Image.open(PACK + 'blocks/General.png')); _gs[_gs == hexv('#52bdb4')] = hexv('#5ab494')
gs = lambda i: _gs[i // 8 * 16:i // 8 * 16 + 16, i % 8 * 16:i % 8 * 16 + 16]
_ik = {k: v555(b) for k, b in ik.build(1).items()}
ikb = lambda i: _ik[i]
ip = [[c[0] >> 3 | (c[1] >> 3) << 5 | (c[2] >> 3) << 10 for c in p] for p in ik.pals(0)[:7] + ik.pals(1)[7:]]
gp = [[hexv(c) for c in p] for p in json.load(open(PACK + 'tiles/General_palettes.json'))['palettes']]
for p in gp: p[:] = [hexv('#5ab494') if c == hexv('#52bdb4') else c for c in p]
PALS = [ip[1], gp[2], gp[3], gp[4], gp[5], gp[6], ip[7], ip[11], ip[12], ip[2], [0] * 16, [0] * 16, [0] * 16]
GRASS = gs(1)
BG = set(np.unique(np.concatenate([ikb(i).ravel() for i in (0, 1, 654, 662)])))

def cut(img, bg=None):
    """The object in img without its ground: what the outside reaches through ground colours."""
    h, w = img.shape; free = np.zeros((h, w), bool)
    if bg is None:
        same = np.tile(GRASS, (h // 16, w // 16)) == img
    else: same = np.isin(img, list(bg))
    todo = [(y, x) for y in range(h) for x in range(w) if (y in (0, h - 1) or x in (0, w - 1)) and same[y, x]]
    for p in todo: free[p] = True
    while todo:
        y, x = todo.pop()
        for a, b in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= a < h and 0 <= b < w and same[a, b] and not free[a, b]: free[a, b] = True; todo.append((a, b))
    return np.where(free, T, img)
def flower(i):
    """A flower without the green shadow its palette cannot show."""
    b = cut(gs(i)).copy(); green = [c for c in gp[2] + gp[3] + gp[4][8:] if (c >> 5 & 31) > (c & 31) + 3 and (c >> 5 & 31) >= (c >> 10 & 31)]
    b[np.isin(b, green)] = T; b[b == hexv('#ffc594')] = hexv('#ff9c41'); return b
join = lambda src, rows: np.block([[src(c) for c in r] for r in rows])

class Tileset:
    def __init__(s):
        s.tiles = {0: [np.zeros((8, 8), np.uint8)], 1: []}; s.ids = {s.tiles[0][0].tobytes(): 0}
        s.meta = {0: [], 1: []}; s.mids = {}; s.off = {}; s.px = 0; s.bad = 0; s.worst = 0
    def fit(s, t, pals):
        best = None; u = np.unique(t[t != T])
        for p in pals:
            c = rgb(np.array(PALS[p][1:])).astype(int); m = {}; e = 0
            for v in u:
                d = np.abs(c - rgb(np.array(v)).astype(int)); k = int(d.sum(1).argmin()); m[int(v)] = k + 1; e += int(d[k].sum()) * int((t == v).sum())
            if best is None or e < best[0]: best = (e, p, m)
        return best
    def ref(s, t, part):
        if (t == T).all(): return 0
        e, p, m = s.fit(t, range(6) if part == 0 else range(10))
        px = np.zeros((8, 8), np.uint8)
        for v, k in m.items(): px[t == v] = k
        s.px += int((t != T).sum())
        if e:
            d = np.abs(rgb(np.array(PALS[p])[px]).astype(int) - rgb(np.where(t == T, 0, t)).astype(int)).max(-1)[t != T]; s.bad += int((d > 0).sum()); s.worst = max(s.worst, int(d.max()))
        for f, q in ((0, px), (1, px[:, ::-1]), (2, px[::-1]), (3, px[::-1, ::-1])):
            if q.tobytes() in s.ids: return s.ids[q.tobytes()] | f << 10 | p << 12
        n = part * 512 + len(s.tiles[part]); s.ids[px.tobytes()] = n; s.tiles[part].append(px)
        return n | p << 12
    def add(s, ground, cover, over, part, beh=0):
        """A metatile (ground, under the player, over the player); returns its id."""
        key = (ground.tobytes(), cover.tobytes(), over.tobytes(), beh)
        if key in s.mids: return s.mids[key]
        flat = np.where(cover != T, cover, ground); quad = lambda a: [a[y:y + 8, x:x + 8] for y in (0, 8) for x in (0, 8)]
        exact = all(s.fit(q, range(6) if part == 0 else range(10))[0] == 0 for q in quad(flat))
        none = np.full((16, 16), T)
        if (over != T).any(): bottom, top, kind = flat, over, 0
        elif exact: bottom, top, kind = flat, none, 1
        else: bottom, top, kind = ground, cover, 1
        refs = tuple(s.ref(q, part) for q in quad(bottom) + quad(top))
        k2 = (refs, kind, beh)
        if k2 not in s.mids: s.mids[k2] = part * 512 + len(s.meta[part]); s.meta[part].append(k2)
        s.mids[key] = s.mids[k2]; return s.mids[k2]
    def draw(s, mid, over_only=False):
        refs, _, _ = s.meta[mid >> 9][mid & 511]; o = np.zeros((16, 16), int)
        for i, r in enumerate(refs):
            n = r & 1023; px = s.tiles[n >> 9][n & 511]
            if r & 1024: px = px[:, ::-1]
            if r & 2048: px = px[::-1]
            y, x = i % 4 // 2 * 8, i % 2 * 8; c = np.array(PALS[r >> 12])[px]; o[y:y + 8, x:x + 8] = np.where(px > 0, c, o[y:y + 8, x:x + 8])
        return rgb(o)

ts = Tileset(); NONE = np.full((16, 16), T)
R = lambda a, n: list(range(a, a + n))
WATER, TALL = 16, 2
# --- the reusable half -------------------------------------------------------
GS_ROWS = [[1, 2, 3, 4, 26, 46, 334, 88], [5, 6, 13, 14, 21, 22, 23, 64], [29, 30, 31, 37, 38, 39, 66, 67],
           [76, 77, 86, 87, 92, 93, 94, 95], [100, 101, 102, 103, 109, 110, 111, 34],
           [8, 9, 10, 16, 17, 18, 25, 32], [96, 229, 230, 231, 237, 238, 239, 90], [245, 246, 247, 104, 105, 106, 112, 113],
           [114, 120, 121, 122, 118, 119, 80, 81], [48, 49, 54, 55, 60, 61, 62, 63],
           [27, 28, 52, 44, 35, 36, 19, 20], [68, 69, 70, 71, 124, 125, 126, 127],
           [312, 313, 314, 320, 321, 322, 315, 316], [270, 271, 278, 279, 286, 287, 306, 307], [288, 289, 290, 296, 297, 298, 323, 324],
           [378, 379, 396, 397, 384, 385, 386, 387], [392, 393, 400, 401, 173, 181, 180, 182],
           [422, 423, 424, 425, 426, 427, 432, 433], [434, 435, 436, 429, 430, 431, 437, 438], [439, 443, 444, 445, 446, 7, 15, 53]]
CENTER = [R(409, 5), R(417, 5), R(425, 5), R(433, 5), R(441, 5)]
MART = [R(353, 4), R(361, 4), R(369, 4), [377, 378, 443, 380]]
GYM = [R(496, 7), R(504, 7), R(512, 7), R(520, 7), [528, 529, 530, 489, 532, 533, 534]]
gsid = {}
# The pond's rim shares no palette with its water: water below, rim (and its grass) above.
POND = (229, 230, 231, 237, 239, 245, 246, 247)
SHORE = (8, 9, 10, 16, 18, 25, 32)
BLUES = list(np.unique(gs(17)))
shore = lambda i: np.where(np.isin(gs(i), BLUES), T, gs(i))
rim = lambda i: np.where(gs(i) == gs(238)[8, 8], T, gs(i))
def behaviour(i):
    if i in (17, 96, 238, 113, 121): return WATER
    if i in (49, 54, 55, 60, 61, 62, 63): return TALL
    return 0
for row in GS_ROWS:
    for i in row:
        b = gs(i)
        if i in SHORE: gsid[i] = ts.add(gs(17), shore(i), NONE, 0)
        elif i in POND: gsid[i] = ts.add(gs(238), rim(i), NONE, 0)
        else: gsid[i] = ts.add(GRASS, flower(i) if i in (4, 26, 46, 334) else cut(b), NONE, 0, behaviour(i))
n_gs = len(ts.meta[0])
IK_ROWS = [[50, 57, 67, 75, 92, 100, 76, 82], [176, 177, 99, 107]]
for row in IK_ROWS + CENTER + MART + GYM:
    for i in row: ts.add(GRASS, cut(ikb(i)), NONE, 0)
for i in (52, 44):                                   # the inside of a wood, for any route
    ts.add(GRASS, np.where(np.isin(gs(i), np.unique(GRASS)), hexv('#31945a'), gs(i)), NONE, 0)
print('primary: tiles', len(ts.tiles[0]), 'metatiles', len(ts.meta[0]), '| off pixels', ts.bad, '/', ts.px, 'worst', ts.worst)

# --- Littleroot --------------------------------------------------------------
ground = np.tile(GRASS, (H, W)); cover = np.full((H * 16, W * 16), T); over = cover.copy()
solid = set(); water = set()
wood = set()
def at(x, y): return slice((y + OY) * 16, (y + OY) * 16 + 16), slice((x + OX) * 16, (x + OX) * 16 + 16)
inside = lambda x, y: -OX <= x < W - OX and -OY <= y < H - OY
def put(layer, x, y, b):
    if inside(x, y): s = at(x, y); layer[s] = np.where(b != T, b, layer[s])
def obj(img, x, y, solid_from, over_to):
    """img's cells at (x, y): rows < over_to are drawn over the player, rows >= solid_from block."""
    for r in range(img.shape[0] // 16):
        for c in range(img.shape[1] // 16):
            assert (x + c, y + r) not in wood or r < over_to, f'something stands in the wood at {(x + c, y + r)}'
            b = img[r * 16:r * 16 + 16, c * 16:c * 16 + 16]
            if (b == T).all(): continue
            put(over if r < over_to else cover, x + c, y + r, b)
            if r >= solid_from: solid.add((x + c, y + r))
def area(cells, ids, full, src=gs):
    """Ground of another kind over `cells`, its edges chosen by the corners each tile shows."""
    on = lambda x, y: (x, y) in cells or (not inside(x, y))
    lc, gc = src(full)[1, 1], None; g = rgb(GRASS).reshape(-1, 3).mean(0); l = rgb(src(full)).reshape(-1, 3).mean(0); tab = {}
    for i in ids:
        im = rgb(src(i)).astype(int); k = []
        for y0, x0 in ((0, 0), (0, 12), (12, 0), (12, 12)):
            m = im[y0:y0 + 4, x0:x0 + 4].reshape(-1, 3).mean(0); k.append(bool(np.abs(m - l).sum() < np.abs(m - g).sum()))
        tab.setdefault(tuple(k), i)
    vert = lambda x, y: all(on(x + a, y + b) for a in (-1, 0) for b in (-1, 0))
    for y in range(-OY, H - OY):
        for x in range(-OX, W - OX):
            k = tuple(vert(x + a, y + b) for b in (0, 1) for a in (0, 1))
            if any(k): ground[at(x, y)] = src(tab.get(k, full)); done.add((x, y))
done = set()
box = lambda x0, y0, x1, y1: {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
LIGHT = [5, 6, 13, 14, 21, 22, 23, 29, 30, 31, 37, 38, 39]
SAND = [86, 87, 92, 93, 94, 95, 100, 101, 102, 103, 109, 110, 111]
SIGN = (14, 9)
# The layout is that of Littleroot Town in Pokemon Hoenn Adventures (map by Master Brock and
# Jack Johnson), at the user's request, drawn with our own tiles. Rows of cells: (y, first x, last x).
rows = lambda r: {(x, y) for y, a, b in r for x in range(a, b + 1)}
sand = rows([(y, 10, 11) for y in range(1, 10)] + [(9, 9, 11), (10, 5, 16), (10, 19, 22), (11, 5, 22), (12, 11, 20), (13, 14, 17),
             (14, 15, 18), (15, 15, 18), (16, 17, 20), (17, 17, 20), (18, 19, 20), (19, 19, 21), (20, 19, 21), (21, 19, 21),
             (22, 12, 20), (23, 12, 20), (19, 5, 7), (20, 5, 7)])
light = set()
light -= {(x + a, y + b) for x, y in sand for a in (-1, 0, 1) for b in (-1, 0, 1)}
area(light, LIGHT, 30); area(sand, SAND, 103)

# The lake: its shore comes down in steps beside the path.
lake = rows([(13, 11, 12), (14, 10, 12), (15, 10, 14), (16, 10, 16), (17, 10, 16), (18, 10, 18), (19, 8, 18), (20, 8, 18)])
for x, y in sorted(lake):
    w = lambda a, b: (x + a, y + b) in lake or y + b > 20
    n, e, o = w(0, -1), w(1, 0), w(-1, 0)
    i = 8 if not n and not o else 10 if not n and not e else 9 if not n else 16 if not o else 18 if not e else 32 if not w(-1, -1) else 25 if not w(1, -1) else 0
    ground[at(x, y)] = gs(17 if i or (x + 2 * y) % 3 == 0 else 238)
    if i: put(cover, x, y, shore(i))
    solid.add((x, y)); done.add((x, y)); water.add((x, y))

for x in range(8, 19):                                               # the south shore: a thin rim on the lawn
    g = ground[at(x, 21)]; c0, c1 = (3 if x == 8 else 0), (13 if x == 18 else 16)
    for k, col in enumerate(('#8b6252', '#b4835a', '#5ab494')): g[k, c0:c1] = hexv(col)
    done.add((x, 21))

# The wood: trees of 2x2 cells, by their top left cell.
at_y = lambda y, *xs: {(x, y) for x in xs}
# In Adventures a tree's top row is y, its foot y + 2; ours has its tip, crown and foot in those same rows.
wood = (at_y(-1, 0, 2, 4, 6, 8, *range(12, 28, 2)) | at_y(1, 0, 2, 4, 6, *range(14, 28, 2)) | at_y(3, 0, 2, 13, 15, 17, 19, 26)
        | at_y(5, 0, 2, 13, 15, 17, 19, 26) | at_y(7, 0, 15, 17, 26) | at_y(9, 24, 26) | at_y(11, 0, 24, 26) | at_y(13, 0, 20, 22, 24, 26)
        | at_y(15, 0, 22, 24, 26) | at_y(17, 0, 22, 24, 26) | at_y(19, 0, 2, 24, 26) | at_y(21, 0, 2, 4, 22, 24, 26)
        | at_y(23, 0, 2, 4, 8, 10, 22, 24, 26) | {(x, y) for x in range(0, 28, 2) for y in range(25, 36, 2)}
        | {(x, y) for x in range(-OX, 36, 2) for y in range(-9, 36, 2) if (x < 0 or x >= 28 or y < -1) and x != 10})
wood = {(x, y + 1) for x, y in wood}
cells = {(x + a, y + b) for x, y in wood for a in (0, 1) for b in (0, 1)}
GREENS = set(np.unique(GRASS)) | {hexv(c) for c in ('#5acd83', '#4ab47b', '#41a462', '#31945a', '#297b5a')}
for x, y in sorted(wood, key=lambda p: p[1]):
    below, above = (x, y + 2) in wood, (x, y - 2) in wood
    for r, ids in ((0, (27, 28)), (1, (52, 44) if below else (35, 36))):
        for c in (0, 1):
            b = gs(ids[c])
            if r == 1 and below: b = np.where(np.isin(b, np.unique(GRASS)), hexv('#31945a'), b)     # no lawn shows inside the wood
            else: b = cut(b)
            side = (x - 1, y + r) if c == 0 else (x + 2, y + r)
            if r == 1 and side not in cells:
                b = cut(b, GREENS)                                   # nothing beside it: no strip of green between trees
            put(cover, x + c, y + r, b); solid.add((x + c, y + r))
    if not above:
        for c in (0, 1): put(over, x + c, y - 1, cut(gs((19, 20)[c])))
corners, wood = wood, {(x + a, y + b) for x, y in wood for a in (0, 1) for b in (0, 1)}
def tree(x, y): obj(cut(join(gs, [[19, 20], [27, 28], [35, 36]])), x, y, 1, 1)

def shade(x, y0, y1):
    """A building's shadow on the lawn at its right: 8 pixels wide, slanted at the top."""
    px, py0, py1 = (x + OX) * 16, (y0 + OY) * 16, (y1 + OY + 1) * 16
    lawn = np.isin(ground, list(np.unique(GRASS)) + list(np.unique(gs(2))))
    for py in range(py0, py1):
        n = min(8, (py - py0) // 2 + 1)
        ground[py, px:px + n] = np.where(lawn[py, px:px + n], hexv('#5ab494'), ground[py, px:px + n])

house = cut(join(ikb, [[662, 729 + 0, 730, 731, 662], R(736, 5), R(744, 5), R(752, 5), R(760, 5), R(768, 5)]), BG)
lab = cut(join(ikb, [R(784, 5) + [662, 662], R(792, 7), R(800, 7), R(808, 7), R(816, 7)]), BG)
lab[:, 6 * 16 + 5:] = T                                              # the lab without its side fence
obj(house, 4, 3, 2, 2); obj(house, 21, 3, 2, 2)
obj(lab, 3, 14, 1, 1); solid.discard((9, 15)); solid |= {(9, y) for y in range(16, 19)}
shade(9, 5, 8)
doors = [(5, 8), (22, 8), (6, 18)]
def slim(x, y):
    """A thin tree, as the hedges are made of: foot at (x, y), body and tip over the player above it."""
    put(cover, x, y, cut(ikb(35), set(np.unique(GRASS)))); solid.add((x, y))
    put(over, x, y - 1, cut(ikb(27))); put(over, x, y - 2, cut(ikb(19)))
for x, y in sorted([(3, 8), (9, 8), (12, 8), (14, 8), (13, 9), (19, 8), (20, 8), (17, 10), (18, 10), (4, 12), (21, 13), (22, 13), (21, 16), (23, 20)]
                   + [(x, 13) for x in range(3, 11)] + [(x, 25) for x in range(13, 21)], key=lambda p: p[1]): slim(x, y)
obj(cut(join(ikb, [[99], [107]]), BG), 3, 8, 1, 1)                       # Brendan's letterbox
obj(cut(join(ikb, [[856], [864]]), BG), 20, 8, 1, 1)                     # May's
obj(cut(join(ikb, [[67], [75]])), SIGN[0], SIGN[1] - 1, 1, 1)        # the town's sign
obj(cut(ikb(76)), 4, 19, 0, 0)                                       # the lab's plate
put(cover, 2, 9, cut(ikb(828))); solid.add((2, 9))
def recolour(b, m):
    b = b.copy(); src = b.copy()
    for k, v in m.items(): b[src == hexv(k)] = hexv(v)
    return b
BLOOM = flower(334); TONES = sorted(set(np.unique(BLOOM)) - {T}, key=lambda v: int(rgb(np.array(v)).sum()))
def bloom(x, y, ramp):
    b = BLOOM.copy()
    for k, v in enumerate(TONES): b[BLOOM == v] = hexv(ramp[min(k, len(ramp) - 1)] if len(TONES) <= len(ramp) else ramp[k * len(ramp) // len(TONES)])
    put(cover, x, y, b)
for x, y in ((6, 9), (13, 13), (19, 13), (7, 22)): bloom(x, y, ('#c85010', '#f08030', '#f89840'))
for x, y in ((7, 9), (13, 14), (21, 17), (8, 22)): bloom(x, y, ('#1070a8', '#18a0e8', '#28c0f0'))
for x, y in ((8, 9), (12, 3), (1, 10), (14, 14), (19, 15), (9, 22), (7, 23)): bloom(x, y, ('#a82808', '#c85010', '#e0e0c8'))
for x, y in ((5, 9), (22, 9)): ground[at(x, y)] = gs(34); done.add((x, y))
for x, y in ((12, 9), (2, 13), (24, 9), (4, 21), (22, 21), (12, 25), (23, 13)): put(cover, x, y, cut(ikb(57)) if (cover[at(x, y)] == T).all() else cover[at(x, y)]); solid.add((x, y))

def art(lines, key, h, w):
    a = np.full((h, w), T)
    for y, l in enumerate(lines):
        for x, ch in enumerate(l):
            if ch in key: a[y, x] = hexv(key[ch])
    return a
# A bench of our own: slatted back, seat, two legs.
K = {'o': '#283038', 'd': '#384048', 'm': '#686860', 'l': '#909088', 'h': '#c0c0b8', 'w': '#e0e0c8', 'b': '#1070a8', 's': '#18a0e8'}
wide = lambda a, m, z: a + m * (32 - len(a) - len(z)) + z
BENCH = [' ' * 32] * 10 + [wide(' o', 'o', 'o '), wide(' oh', 'w', 'ho '), wide(' ol', 's', 'lo '), wide(' ol', 'b', 'lo '), wide(' oo', 'o', 'oo '),
         wide(' oh', 'w', 'ho '), wide(' ol', 's', 'lo '), wide(' ol', 'b', 'lo '), wide(' oo', 'o', 'oo '), wide('oh', 'w', 'ho'), wide('ow', 'h', 'wo'),
         wide('ol', 'l', 'lo'), wide('oo', 'o', 'oo'), wide('om', 'd', 'mo'), wide(' oo', ' ', 'oo '), wide(' ol', ' ', 'lo '), wide(' oo', ' ', 'oo ')]
bench = art(BENCH, K, 32, 32)
for bx in (8, 12):
    for c in (0, 1):
        put(over, bx + c, 1, bench[:16, c * 16:c * 16 + 16]); put(cover, bx + c, 2, bench[16:, c * 16:c * 16 + 16]); solid.add((bx + c, 2))
LILY = ['', '', '', '', '    ooooooo', '  oolllllloo', ' ollmmllloo ', 'ollmmmlloo  o', 'olmmmmmmlllmo', 'ommmmmmmmmmmo', ' oommmmmmmoo', '   ooooooo']
lily = art(['  ' + l for l in LILY], {'o': '#315a41', 'm': '#73a44a', 'l': '#a4ee52'}, 16, 16)
for x, y in ((11, 16), (15, 19)): ground[at(x, y)] = gs(238); cover[at(x, y)] = lily
# A big tree's crown is 3 pixels wider than its two cells at each side: that rim goes into the cells beside it.
for x, y in corners:
    for nx, i in ((x - 1, 12), (x + 2, 11)):
        if (nx, y) in corners or (nx - 1, y) in corners or not inside(nx, y): continue      # another crown closes it
        t = at(nx, y); edge = cut(gs(i))
        if (over[t] != T).any() and (cover[t] == T).all(): cover[t], over[t] = over[t].copy(), T       # each on a layer, so on a palette, of its own
        layer = over if (over[t] == T).all() and (nx, y) not in wood and (cover[t] != T).any() else cover if (cover[t] == T).all() or (over[t] == T).all() else over
        layer[t] = np.where(edge != T, edge, layer[t])
# every tuft where Adventures has its own: grass blades, and little weeds
BLADES = [(11, 0), (12, 2), (9, 3), (9, 5), (9, 6), (12, 4), (12, 6), (4, 10), (22, 10 + 13), (2, 11), (23, 11), (23, 12), (18, 13), (20, 14), (21, 18),
          (22, 20), (6, 21), (11, 22), (21, 22), (7, 24), (21, 24), (0, 10), (23, 10)]
WEEDS = [(9, 2), (9, 4), (12, 5), (18, 9), (19, 9), (4, 9), (3, 10), (3, 11), (23, 9), (7, 21), (10, 22), (6, 23), (21, 23), (2, 17), (2, 15), (9, 21)]
for l, i in ((BLADES, 2), (WEEDS, 3)):
    for x, y in l:
        t = at(x, y)
        if (x, y) not in done and (cover[t] == T).all() and (ground[t] == GRASS).all(): ground[t] = gs(i)
for d in doors: solid.add(d)

seen = {(10, 10)}; todo = [(10, 10)]
while todo:
    x, y = todo.pop()
    for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if inside(*n) and n not in seen and n not in solid: seen.add(n); todo.append(n)
assert all((x, y + 1) in seen for x, y in doors) and {(10, 0), (12, 22), (11, 21)} <= seen
escaped = [p for p in seen if p[0] in (-OX, W - OX - 1) or p[1] == H - OY - 1]; assert not escaped, escaped

beh = {d: 0x69 for d in doors}
grid = np.zeros((H, W), int)
for y in range(-OY, H - OY):
    for x in range(-OX, W - OX):
        s = at(x, y); a = (ground[s], cover[s], over[s])
        b = beh.get((x, y), WATER if (x, y) in water else 0); k = tuple(q.tobytes() for q in a) + (b,)
        grid[y + OY, x + OX] = ts.mids[k] if k in ts.mids else ts.add(*a, 1, b)
print('secondary: tiles', len(ts.tiles[1]), 'metatiles', len(ts.meta[1]), '| off pixels', ts.bad, '/', ts.px, 'worst', ts.worst)
print('town cells from the primary', int((grid < 512).sum()), '/', grid.size)
assert len(ts.tiles[0]) <= 512 and len(ts.tiles[1]) <= 512 and max(map(len, ts.meta.values())) <= 512

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
im = np.block([[[ts.draw(grid[y, x])] for x in range(W)] for y in range(H)]) if 0 else np.concatenate([np.concatenate([ts.draw(m) for m in r], 1) for r in grid], 0)
Image.fromarray(im).save(f'{out}/town.png')
want = np.where(over != T, over, np.where(cover != T, cover, ground)); d = np.abs(rgb(want).astype(int) - im).max(-1); print('town vs art: differing pixels', int((d > 0).sum()), 'max', int(d.max()))
for part, n in ((0, 'primary'), (1, 'secondary')):
    m = len(ts.meta[part]); a = np.zeros((-(-m // 16) * 16, 256, 3), np.uint8)
    for i in range(m): a[i // 16 * 16:i // 16 * 16 + 16, i % 16 * 16:i % 16 * 16 + 16] = ts.draw(part * 512 + i)
    Image.fromarray(a).save(f'{out}/{n}.png')
