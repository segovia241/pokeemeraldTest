#!/usr/bin/env python3
"""One Emerald tileset pair out of the best of GS Chronicles (nature) and Ikarus
V3.2 (buildings, furniture), and Littleroot Town redrawn with it.

primary/remaster_general: reusable by any outdoor map (nature, Center, Mart, Gym).
secondary/remaster_littleroot: the houses, the lab and what only the town uses.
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
OX, OY, W, H = 8, 5, 36, 41

def v555(a):
    a = np.asarray(a.convert('RGB') if isinstance(a, Image.Image) else a).astype(int) >> 3
    return a[..., 0] | a[..., 1] << 5 | a[..., 2] << 10
hexv = lambda s: (int(s[1:3], 16) >> 3) | (int(s[3:5], 16) >> 3) << 5 | (int(s[5:7], 16) >> 3) << 10
rgb = lambda v: np.stack([(v & 31) * 255 // 31, (v >> 5 & 31) * 255 // 31, (v >> 10 & 31) * 255 // 31], -1).astype(np.uint8)

_gs = v555(Image.open(PACK + 'blocks/General.png'))
gs = lambda i: _gs[i // 8 * 16:i // 8 * 16 + 16, i % 8 * 16:i % 8 * 16 + 16]
_ik = {k: v555(b) for k, b in ik.build(1).items()}
ikb = lambda i: _ik[i]
ip = [[c[0] >> 3 | (c[1] >> 3) << 5 | (c[2] >> 3) << 10 for c in p] for p in ik.pals(0)[:7] + ik.pals(1)[7:]]
gp = [[hexv(c) for c in p] for p in json.load(open(PACK + 'tiles/General_palettes.json'))['palettes']]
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
rim = lambda i: np.where(gs(i) == gs(238)[8, 8], T, gs(i))
def behaviour(i):
    if i in (17, 96, 238, 113, 121): return WATER
    if i in (49, 54, 55, 60, 61, 62, 63): return TALL
    return 0
for row in GS_ROWS:
    for i in row:
        b = gs(i)
        if i in POND: gsid[i] = ts.add(gs(238), rim(i), NONE, 0)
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
def at(x, y): return slice((y + OY) * 16, (y + OY) * 16 + 16), slice((x + OX) * 16, (x + OX) * 16 + 16)
inside = lambda x, y: -OX <= x < W - OX and -OY <= y < H - OY
def put(layer, x, y, b):
    if inside(x, y): s = at(x, y); layer[s] = np.where(b != T, b, layer[s])
def obj(img, x, y, solid_from, over_to):
    """img's cells at (x, y): rows < over_to are drawn over the player, rows >= solid_from block."""
    for r in range(img.shape[0] // 16):
        for c in range(img.shape[1] // 16):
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
light = box(0, 13, 6, 20) | box(1, 12, 5, 21) | box(11, 12, 18, 17) | box(3, 27, 16, 30)| box(5, 26, 14, 31)
sand = box(10, -5, 11, 11) | box(3, 9, 16, 11) | box(7, 11, 9, 27) | box(7, 25, 14, 27)
light -= {(x + a, y + b) for x, y in sand for a in (-1, 0, 1) for b in (-1, 0, 1)}
area(light, LIGHT, 30); area(sand, SAND, 103)

def clearing(x, y):
    for cx, cy, rx, ry in ((9.5, 6.5, 11.5, 7.0), (9.5, 13.0, 11.5, 6.0), (9.5, 20.5, 10.8, 11.0)):
        a = math.atan2(y - cy, x - cx); k = 1 + .06 * math.sin(3 * a + cx) + .04 * math.sin(5 * a + cy)
        if ((x - cx) / rx / k) ** 2 + ((y - cy) / ry / k) ** 2 <= 1: return True
    return False
wood = {(x, y) for x in range(-OX, W - OX, 2) for y in range(-OY - 2, H - OY + 2, 2)
        if not (x == 10 and y < 5) and (y < 1 or not clearing(x + .5, y + .5))}
wood -= {(x, y) for x, y in wood if (x, y + 2) not in wood and (x, y - 2) not in wood and y > 1}
for x, y in sorted(wood, key=lambda p: p[1]):
    below, above = (x, y + 2) in wood, (x, y - 2) in wood
    for r, ids in ((0, (27, 28)), (1, (52, 44) if below else (35, 36))):
        for c in (0, 1):
            b = gs(ids[c])
            if r == 1 and below: b = np.where(np.isin(b, np.unique(GRASS)), hexv('#31945a'), b)     # no lawn shows inside the wood
            else: b = cut(b)
            put(cover, x + c, y + r, b); solid.add((x + c, y + r))
    if not above:
        for c in (0, 1): put(over, x + c, y - 1, cut(gs((19, 20)[c])))
def tree(x, y): obj(cut(join(gs, [[19, 20], [27, 28], [35, 36]])), x, y, 1, 1)

house = cut(join(ikb, [[662, 729 + 0, 730, 731, 662], R(736, 5), R(744, 5), R(752, 5), R(760, 5), R(768, 5)]), BG)
lab = cut(join(ikb, [R(784, 5) + [662, 662], R(792, 7), R(800, 7), R(808, 7), R(816, 7)]), BG)
obj(house[:, ::-1], 2, 3, 2, 2); obj(house, 13, 3, 2, 2)
obj(lab, 10, 20, 1, 1)
solid.discard((16, 21)); solid |= {(16, y) for y in range(21, 25)}
doors = [(5, 8), (14, 8), (13, 24)]
obj(cut(join(ikb, [[99], [107]])), 7, 7, 1, 1)                       # Brendan's letterbox
obj(cut(join(ikb, [[856], [864]])), 12, 7, 1, 1)                     # May's
obj(cut(join(ikb, [[92], [100]])), 5, 11, 1, 1)                      # the town's board
obj(cut(ikb(76)), 15, 25, 0, 0)                                      # the lab's plate
lightp = ground.copy()
for r, row in enumerate(((229, 230, 230, 231), (237, 96, 238, 239), (237, 238, 96, 239), (245, 246, 246, 247))):
    for c, i in enumerate(row):
        ground[at(1 + c, 14 + r)] = gs(i if i == 96 else 238)
        if i in POND:
            b = rim(i); g0 = cut(gs(i)) == T                          # around the rim, the ground that was there
            b[g0] = lightp[(OY + 14 + r) * 16:(OY + 15 + r) * 16, (OX + 1 + c) * 16:(OX + 2 + c) * 16][g0]; cover[at(1 + c, 14 + r)] = b
        solid.add((1 + c, 14 + r)); done.add((1 + c, 14 + r))
water = {(2, 15), (3, 15), (2, 16), (3, 16)}
fence = lambda n: cut(join(ikb, [[827] + [828] * (n - 2) + [829]]))
obj(fence(6), 12, 16, 0, 0)
for y in (13, 14, 15):
    for x in range(12, 18): put(cover, x, y, flower(26 if (x + 2 * y) % 5 == 0 else 4))
for x, y in ((3, 22), (4, 22), (3, 23), (4, 23), (5, 23), (9, 29), (10, 29), (11, 29), (9, 30), (12, 30), (0, 9), (1, 10), (17, 11)):
    put(cover, x, y, flower(334 if (x + y) % 3 == 0 else 26))
for x, y in ((3, 25), (5, 18), (12, 29), (18, 7)): obj(cut(ikb(50)), x, y, 0, 0)
for x, y in ((6, 19), (4, 28)): obj(cut(ikb(57)), x, y, 0, 0)
for x, y in ((0, 24), (8, -3)): pass
tree(0, 3); tree(18, 17); tree(1, 24)
# tufts and clover, in patches, where nothing else stands
for x, y, i in [(7, 3, 2), (8, 4, 2), (3, 12, 3), (13, 11, 0)] + [(x, y, 2 if (x * 5 + y * 3) % 7 else 3) for x in range(-1, 20) for y in range(2, 32) if (x * 7 + y * 11) % 9 < 2]:
    if i and (x, y) not in done and (cover[at(x, y)] == T).all(): ground[at(x, y)] = gs(i)
for d in doors: solid.add(d)

need = box(10, 0, 11, 9) | box(8, 2, 9, 3) | box(3, 9, 16, 10) | {(12, 13), (4, 13), (13, 25), (8, 11), (2, 10), (1, 10)}
assert not need & solid, sorted(need & solid)
seen = {(10, 10)}; todo = [(10, 10)]
while todo:
    x, y = todo.pop()
    for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if inside(*n) and n not in seen and n not in solid: seen.add(n); todo.append(n)
assert all((x, y + 1) in seen for x, y in doors) and (10, 0) in seen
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
