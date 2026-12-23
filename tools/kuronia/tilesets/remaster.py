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
WATER, TALL, NORTH_WARP = 16, 2, 0x64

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
# Flowers share a palette with the lawn: the colours of GS's teal building and of its waterfall give way in theirs.
_free = [i for i in range(1, 16) if gp[4][i] in [hexv(c) for c in ('#39b4b4', '#29a49c', '#20948b', '#086a5a')]]
_lawn = [int(v) for v in np.unique(GRASS)]; assert len(_lawn) <= len(_free), (len(_lawn), len(_free))
for i, v in zip(_free, _lawn): PALS[3][i] = v
for c, new in (('#cdf6ff', '#ac2908'), ('#a4f6ff', '#f68331')): PALS[3][gp[4].index(hexv(c))] = hexv(new)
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
        s.anim = {}; s.groups = {}
    def animate(s, group, frames):
        """Give a 16x16 block (frames[0]) tiles of its own, that the game rewrites while it runs (primary tileset)."""
        g = s.groups.setdefault(group, dict(first=len(s.tiles[0]), frames=[[] for _ in frames])); refs = []
        for y in (0, 8):
            for x in (0, 8):
                q = [f[y:y + 8, x:x + 8] for f in frames]
                if all((t == T).all() for t in q): refs.append(0); continue
                _, p, m = s.fit(np.concatenate(q), range(6)); px = []
                for t in q:
                    a = np.zeros((8, 8), np.uint8)
                    for v, k in m.items(): a[t == v] = k
                    px.append(a)
                refs.append(len(s.tiles[0]) | p << 12); s.tiles[0].append(px[0])
                for lst, a in zip(g['frames'], px): lst.append(a)
        assert g['first'] + len(g['frames'][0]) == len(s.tiles[0]), 'a group must be added in one go'
        s.anim[frames[0].tobytes()] = refs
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
        # One layer whenever a palette can show it, the lawn's faint speckle aside: on two, the ground lies where reflections do.
        def close(q):
            _, p, m = s.fit(q, range(6) if part == 0 else range(10))
            return all(np.abs(rgb(np.array(PALS[p][k])).astype(int) - rgb(np.array(v)).astype(int)).max() <= 17 for v, k in m.items())
        exact = all(close(q) for q in quad(flat))
        none = np.full((16, 16), T)
        if (over == T).all() and flat.tobytes() in s.anim and beh != WATER:
            k2 = (tuple(s.anim[flat.tobytes()]) + (0,) * 4, 0, beh)
            if k2 not in s.mids: s.mids[k2] = part * 512 + len(s.meta[part]); s.meta[part].append(k2)
            s.mids[key] = s.mids[k2]; return s.mids[k2]
        moving = s.anim.get(ground.tobytes()), s.anim.get(cover.tobytes())
        if any(moving) and (over != T).any(): s.still = getattr(s, 'still', 0) + 1
        elif any(moving):
            refs = tuple(moving[0] or [s.ref(q, part) for q in quad(ground)]) + tuple(moving[1] or [s.ref(q, part) for q in quad(cover)])
            k2 = (refs, 1, beh)
            if k2 not in s.mids: s.mids[k2] = part * 512 + len(s.meta[part]); s.meta[part].append(k2)
            s.mids[key] = s.mids[k2]; return s.mids[k2]
        if (over != T).any(): bottom, top, kind = flat, over, 0
        elif exact: bottom, top, kind = flat, none, 1 if beh == WATER else 0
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

ts = Tileset()
BLOOM = flower(334); TONES = sorted(set(np.unique(BLOOM)) - {T}, key=lambda v: int(rgb(np.array(v)).sum()))
def tinted(ramp):
    b = BLOOM.copy()
    for k, v in enumerate(TONES): b[BLOOM == v] = hexv(ramp[min(k, len(ramp) - 1)] if len(TONES) <= len(ramp) else ramp[k * len(ramp) // len(TONES)])
    return b
def art(lines, key, h, w):
    a = np.full((h, w), T)
    for y, l in enumerate(lines):
        for x, ch in enumerate(l):
            if ch in key: a[y, x] = hexv(key[ch])
    return a
LILY = ['', '', '', '', '    ooooooo', '  oolllllloo', ' ollmmllloo ', 'ollmmmlloo  o', 'olmmmmmmlllmo', 'ommmmmmmmmmmo', ' oommmmmmmoo', '   ooooooo']
lily = art(['  ' + l for l in LILY], {'o': '#315a41', 'm': '#73a44a', 'l': '#a4ee52'}, 16, 16)
ORANGE, BLUE, RED = (tinted(q) for q in (('#cd6231', '#f68331', '#ffb473'), ('#1894ff', '#10c5f6', '#ffffff'), ('#ac2908', '#cd6231', '#ffdec5')))

def parts(mask):
    """The connected pieces of a mask (corners count)."""
    left = {tuple(p) for p in np.argwhere(mask)}; out = []
    while left:
        todo = [left.pop()]; piece = set(todo)
        while todo:
            y, x = todo.pop()
            for n in [(y + a, x + b) for a in (-1, 0, 1) for b in (-1, 0, 1)]:
                if n in left: left.remove(n); piece.add(n); todo.append(n)
        out.append(piece)
    return out
def sway(b, dx, back=None):
    """The upper half of every plant in b leans dx pixels. back: the ground it is drawn on, if any."""
    empty = T if back is None else back; mask = b != empty; o = np.where(mask, empty, b) if back is None else back.copy()
    for piece in parts(mask):
        ys = [y for y, _ in piece]; mid = (min(ys) + max(ys) + 1) / 2
        for y, x in piece:
            nx = x + (dx if y < mid else 0)
            if 0 <= nx < 16: o[y, nx] = b[y, x]
    return o
def leaning(b, back=None): return [b, sway(b, 1, back), sway(b, -1, back)]
WAVES = gs(17); dim = WAVES.copy(); dim[WAVES == hexv('#18deee')] = hexv('#10c5f6'); dim[WAVES == hexv('#62eef6')] = hexv('#18deee')
FOAM = hexv('#d5eeff')
def lapping(b):
    """The foam of a shore, coming one pixel into the water and going back."""
    near = np.zeros((16, 16), bool); f = b == FOAM
    near[1:] |= f[:-1]; near[:-1] |= f[1:]; near[:, 1:] |= f[:, :-1]; near[:, :-1] |= f[:, 1:]
    near &= b == T; half = near & (np.add.outer(np.arange(16), np.arange(16)) % 2 == 0)
    return [b, np.where(half, FOAM, b), np.where(near, FOAM, b)]
def foam_block(i): return np.where(np.isin(gs(i), np.unique(gs(17))), T, gs(i))
def variants(b):
    # The pair, one of its two flowers, and their mirrors: the same moving tiles, so no two beds look stamped.
    full = np.where(b != T, b, GRASS); q = ts.anim[full.tobytes()]; g = [ts.ref(GRASS[y:y + 8, x:x + 8], 0) for y in (0, 8) for x in (0, 8)]; out = [b]
    top, low = b.copy(), b.copy(); top[8:] = T; low[:8] = T
    flip = lambda e: [e[1] ^ 1024, e[0] ^ 1024, e[3] ^ 1024, e[2] ^ 1024]
    for c, e in ((top, q[:2] + g[2:]), (low, g[:2] + q[2:])): out.append(c); ts.anim.setdefault(np.where(c != T, c, GRASS).tobytes(), e)
    for c in list(out):
        e = ts.anim[np.where(c != T, c, GRASS).tobytes()]; m = c[:, ::-1]; out.append(m); k = np.where(m != T, m, GRASS).tobytes(); ts.anim.setdefault(k, flip(e))
    return out
on_lawn = lambda frames: [np.where(f != T, f, GRASS) for f in frames]
for b in [flower(i) for i in (4, 26, 46, 334)] + [ORANGE, BLUE, RED]: ts.animate('flower', on_lawn(leaning(b)))
ts.animate('grass', leaning(gs(2), GRASS))
ts.animate('water', [WAVES, dim, np.roll(dim, (8, 8), (0, 1)), np.roll(WAVES, (8, 8), (0, 1))])
for i in (8, 9, 10, 16, 18, 25, 32): ts.animate('shore', lapping(foam_block(i)))
ts.animate('lily', [lily, np.vstack([np.full((1, 16), T), lily[:-1]])])
NONE = np.full((16, 16), T)
VAR = {k: variants(b) for k, b in dict(o=ORANGE, b=BLUE, r=RED, w=flower(334)).items()}
R = lambda a, n: list(range(a, a + n))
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
        if i in SHORE: gsid[i] = ts.add(gs(17), shore(i), NONE, 0, WATER)
        elif i in POND: gsid[i] = ts.add(gs(238), rim(i), NONE, 0)
        else: gsid[i] = ts.add(GRASS, flower(i) if i in (4, 26, 46, 334) else cut(b), NONE, 0, behaviour(i))
for b in (ORANGE, BLUE, RED): ts.add(GRASS, b, NONE, 0)
ts.add(gs(238), lily, NONE, 0, WATER); ts.add(gs(238), NONE, NONE, 0, WATER)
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
sand = rows([(y, 10, 11) for y in (1, 2, 3, 4)] + [(5, 10, 12), (6, 10, 12), (7, 11, 12), (8, 11, 12), (9, 9, 12), (10, 5, 14), (11, 5, 16), (12, 12, 23),
             (13, 15, 23), (14, 15, 18), (15, 15, 18), (16, 17, 20), (17, 17, 20), (18, 19, 21), (19, 19, 22), (20, 19, 22), (21, 19, 21), (22, 18, 21), (23, 6, 20), (24, 9, 19),
             (19, 5, 7), (20, 5, 7), (21, 5, 7), (22, 5, 10)])
MAY = (21, 5)
light = set()
light -= {(x + a, y + b) for x, y in sand for a in (-1, 0, 1) for b in (-1, 0, 1)}
area(light, LIGHT, 30); area(sand, SAND, 103)

# The lake: its shore comes down in steps beside the path.
lake = rows([(13, 11, 12), (14, 10, 12), (15, 10, 14), (16, 10, 16), (17, 10, 16), (18, 10, 18), (19, 8, 18), (20, 8, 18), (21, 11, 15)])
for x, y in sorted(lake):
    w = lambda a, b: (x + a, y + b) in lake or (b > 0 and a == 0)
    n, e, o = w(0, -1), w(1, 0), w(-1, 0)
    i = 8 if not n and not o else 10 if not n and not e else 9 if not n else 16 if not o else 18 if not e else 32 if not w(-1, -1) else 25 if not w(1, -1) else 0
    ground[at(x, y)] = gs(17 if i or (x + 2 * y) % 3 == 0 else 238)
    if i: put(cover, x, y, shore(i))
    solid.add((x, y)); done.add((x, y)); water.add((x, y))

for x, y in sorted(lake):                                            # the near shore: a thin rim on the lawn below
    if (x, y + 1) in lake: continue
    g = ground[at(x, y + 1)]; c0, c1 = (3 if (x - 1, y) not in lake else 0), (13 if (x + 1, y) not in lake else 16)
    for k, col in enumerate(('#8b6252', '#b4835a', '#5ab494')): g[k, c0:c1] = hexv(col)
    done.add((x, y + 1))

# The wood: trees of 2x2 cells, by their top left cell.
ROWS = {1: [[0, 2, 4, 6], [13]], 3: [[0, 2], [14, 16, 18, 20, 22, 24, 26]], 5: [[0, 2], [15, 17, 19], [26]], 7: [[-1], [16, 18], [27]], 9: [[-2], [26]], 11: [[0], [25]],
        13: [[-1], [22]], 15: [[0], [23]], 17: [[0], [23]], 19: [[1], [24]], 21: [[0, 2], [23]], 23: [[1, 3], [7], [21]], 25: [[0, 2, 4], [8], [21]]}
wood = set()
for y in range(-9, 36, 2):
    g = ROWS.get(y, [[8], [12]] if y < 1 else [[0]]); wood |= {(x, y) for q in g for x in q}
    wood |= {(x, y) for x in range(min(g[0]) - 2, -OX - 2, -2)} | {(x, y) for x in range(max(g[-1]) + 2, W - OX, 2)}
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
obj(house, 4, 3, 2, 2); obj(house, *MAY, 2, 2)
obj(lab, 3, 14, 1, 1); solid.discard((9, 15)); solid |= {(9, y) for y in range(16, 19)}
shade(9, 5, 8); shade(26, 7, 10)
doors = [(5, 8), (22, 10), (6, 18)]
def slim(x, y):
    """A thin tree, as the hedges are made of: foot at (x, y), body and tip over the player above it."""
    put(cover, x, y, cut(ikb(35), set(np.unique(GRASS)))); solid.add((x, y))
    put(over, x, y - 1, cut(ikb(27))); put(over, x, y - 2, cut(ikb(19)))
SLIM = [(3, 8), (9, 8), (13, 5), (13, 8), (15, 9), (20, 9), (18, 10), (4, 12), (8, 12), (3, 13), (4, 13), (5, 13), (7, 13), (8, 13), (9, 13),
        (22, 17), (23, 20), (17, 25), (14, 13), (9, 12), (11, 26), (12, 26), (14, 26), (15, 26), (16, 26), (19, 26), (20, 25), (3, 20), (6, 26)]
for x, y in sorted(SLIM, key=lambda p: p[1]):
    assert (x, y) not in wood and (x, y) not in sand and (x, y) not in lake, (x, y)
    slim(x, y)
obj(cut(join(ikb, [[99], [107]]), BG), 3, 8, 1, 1)                       # Brendan's letterbox
obj(cut(join(ikb, [[856], [864]]), BG), 20, 10 , 1, 1)                     # May's
obj(cut(join(ikb, [[67], [75]])), SIGN[0], SIGN[1] - 1, 1, 1)        # the town's sign
obj(cut(ikb(76)), 4, 19, 0, 0)                                       # the lab's plate
put(cover, 2, 9, cut(ikb(828))); solid.add((2, 9))
BEDS = dict(o=[(6, 9, 0), (13, 14, 3), (11, 12, 1), (20, 14, 1), (13, 25, 3), (2, 16, 0), (24, 12, 0), (3, 23, 2), (13, 4, 2), (4, 22, 0), (16, 22, 1)], b=[(7, 9, 3), (1, 10, 0), (15, 15, 3), (3, 21, 3), (22, 18, 0), (23, 11, 3), (14, 14, 1), (10, 25, 4), (19, 11, 0)],
            r=[(8, 9, 1), (2, 10, 3), (12, 3, 0), (13, 13, 0), (3, 22, 3), (9, 4, 4), (21, 16, 3), (20, 11, 1), (17, 22, 5), (24, 19, 3)], w=[(12, 4, 0), (14, 15, 2), (2, 17, 4), (9, 14, 1), (8, 3, 5), (16, 14, 2), (10, 21, 3), (17, 25, 0), (19, 14, 5)])
for k, l in BEDS.items():
    for x, y, v in l:
        t = at(x, y)
        if (x, y) in solid or (x, y) in done or (cover[t] != T).any() or (over[t] != T).any(): print('no bed at', x, y); continue
        put(cover, x, y, VAR[k][v])
for x, y in ((5, 9), (22, 11)): ground[at(x, y)] = gs(34); done.add((x, y))
for x, y in ((14, 6), (2, 13), (13, 9), (24, 14), (17, 9), (16, 9), (9, 25), (22, 23)): put(cover, x, y, cut(ikb(57)) if (cover[at(x, y)] == T).all() else cover[at(x, y)]); solid.add((x, y))
for x, y in ((12, 2), (2, 12), (17, 21), (21, 25), (10, 12), (17, 10), (21, 17)): put(cover, x, y, cut(ikb(50))) if (cover[at(x, y)] == T).all() else None; solid.add((x, y))

# A bench of our own: slatted back, seat, two legs.
K = {'o': '#283038', 'd': '#384048', 'm': '#686860', 'l': '#909088', 'h': '#c0c0b8', 'w': '#e0e0c8', 'b': '#1070a8', 's': '#18a0e8'}
wide = lambda a, m, z: a + m * (32 - len(a) - len(z)) + z
BENCH = [' ' * 32] * 10 + [wide(' o', 'o', 'o '), wide(' oh', 'w', 'ho '), wide(' ol', 's', 'lo '), wide(' ol', 'b', 'lo '), wide(' oo', 'o', 'oo '),
         wide(' oh', 'w', 'ho '), wide(' ol', 's', 'lo '), wide(' ol', 'b', 'lo '), wide(' oo', 'o', 'oo '), wide('oh', 'w', 'ho'), wide('ow', 'h', 'wo'),
         wide('ol', 'l', 'lo'), wide('oo', 'o', 'oo'), wide('om', 'd', 'mo'), wide(' oo', ' ', 'oo '), wide(' ol', ' ', 'lo '), wide(' oo', ' ', 'oo ')]
bench = art(BENCH, K, 32, 32)
for bx, by in ((8, 2), (20, 15)):
    for c in (0, 1):
        put(over, bx + c, by - 1, bench[:16, c * 16:c * 16 + 16]); put(cover, bx + c, by, bench[16:, c * 16:c * 16 + 16]); solid.add((bx + c, by))
LILIES = {(11, 16), (12, 18), (16, 19)}
for x, y in LILIES: ground[at(x, y)] = gs(238); cover[at(x, y)] = lily
# A big tree's crown is 3 pixels wider than its two cells at each side: that rim goes into the cells beside it.
for x, y in corners:
    for nx, i in ((x - 1, 12), (x + 2, 11)):
        if (nx, y) in corners or (nx - 1, y) in corners or not inside(nx, y): continue      # another crown closes it
        t = at(nx, y); edge = cut(gs(i))
        if (over[t] != T).any() and (cover[t] == T).all(): cover[t], over[t] = over[t].copy(), T       # each on a layer, so on a palette, of its own
        layer = over if (over[t] == T).all() and (nx, y) not in wood and (cover[t] != T).any() else cover if (cover[t] == T).all() or (over[t] == T).all() else over
        layer[t] = np.where(edge != T, edge, layer[t])
# every tuft where Adventures has its own: grass blades, and little weeds
_r = np.random.default_rng(3); _f = [(x, y) for y in range(0, 26) for x in range(-1, 28)]
BLADES = [p for p in _f if _r.random() < .38]; WEEDS = [p for p in _f if _r.random() < .1]
t = at(10, 13); over[t], cover[t] = np.where(cover[t] != T, cover[t], over[t]), T        # beside the lake: in front of any reflection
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
assert all((x, y + 1) in seen for x, y in doors) and {(10, 0), (12, 23)} <= seen
escaped = [p for p in seen if p[0] in (-OX, W - OX - 1) or p[1] == H - OY - 1]; assert not escaped, escaped

beh = {**{d: 0x69 for d in doors}, (10, 0): NORTH_WARP, (11, 0): NORTH_WARP}
grid = np.zeros((H, W), int)
for y in range(-OY, H - OY):
    for x in range(-OX, W - OX):
        s = at(x, y); a = (ground[s], cover[s], over[s])
        b = beh.get((x, y), WATER if (x, y) in water else 0); k = tuple(q.tobytes() for q in a) + (b,)
        grid[y + OY, x + OX] = ts.mids[k] if k in ts.mids else ts.add(*a, 1, b)
print('secondary: tiles', len(ts.tiles[1]), 'metatiles', len(ts.meta[1]), '| off pixels', ts.bad, '/', ts.px, 'worst', ts.worst)
print('town cells from the primary', int((grid < 512).sum()), '/', grid.size)
assert len(ts.tiles[0]) <= 512 and len(ts.tiles[1]) <= 512 and max(map(len, ts.meta.values())) <= 512

print('animated:', {k: (v['first'], len(v['frames'][0])) for k, v in ts.groups.items()}, 'cells left still', getattr(ts, 'still', 0))
import pickle; pickle.dump(dict(grid=grid,solid=solid,seen=seen,lake=lake,over=over,cover=cover,ground=ground,sand=sand,grass=GRASS),open('/tmp/kt/o3.pkl','wb')); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
im = np.block([[[ts.draw(grid[y, x])] for x in range(W)] for y in range(H)]) if 0 else np.concatenate([np.concatenate([ts.draw(m) for m in r], 1) for r in grid], 0)
Image.fromarray(im).save(f'{out}/town.png')
keep = list(ts.tiles[0]); SQ = {'flower': (0, 0, 1, 1, 0, 0, 2, 2), 'grass': (0, 0, 1, 1, 0, 0, 2, 2), 'water': (0, 0, 1, 2, 3, 3, 2, 1), 'shore': (0,) * 8, 'lily': (0, 0, 1, 1, 0, 0, 1, 1)}
for k in range(8):
    for name, g in ts.groups.items():
        for i, t in enumerate(g['frames'][SQ[name][k]]): ts.tiles[0][g['first'] + i] = t
    memo = {}; draw = lambda m: memo.setdefault(m, ts.draw(m)) if m not in memo else memo[m]
    Image.fromarray(np.concatenate([np.concatenate([draw(m) for m in q], 1) for q in grid], 0)).save(f'{out}/f{k}.png')
ts.tiles[0][:] = keep
want = np.where(over != T, over, np.where(cover != T, cover, ground)); d = np.abs(rgb(want).astype(int) - im).max(-1); print('town vs art: differing pixels', int((d > 0).sum()), 'max', int(d.max()))
for part, n in ((0, 'primary'), (1, 'secondary')):
    m = len(ts.meta[part]); a = np.zeros((-(-m // 16) * 16, 256, 3), np.uint8)
    for i in range(m): a[i // 16 * 16:i // 16 * 16 + 16, i % 16 * 16:i % 16 * 16 + 16] = ts.draw(part * 512 + i)
    Image.fromarray(a).save(f'{out}/{n}.png')

# ---- into the game ----------------------------------------------------------
if '--write' in sys.argv:
    root = sys.argv[sys.argv.index('--write') + 1]
    J = lambda *p: os.path.join(root, *p)
    def png(path, tiles, wide):
        n = len(tiles); a = np.zeros((-(-n // wide) * 8, wide * 8), np.uint8)
        for i, t in enumerate(tiles): a[i // wide * 8:i // wide * 8 + 8, i % wide * 8:i % wide * 8 + 8] = t
        im = Image.fromarray(a, 'P'); im.putpalette(sum(([i * 17] * 3 for i in range(16)), [])); os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path, bits=4)
    for part, d in ((0, 'data/tilesets/primary/remaster_general'), (1, 'data/tilesets/secondary/remaster_littleroot')):
        png(J(d, 'tiles.png'), ts.tiles[part], 16); os.makedirs(J(d, 'palettes'), exist_ok=True)
        for i in range(16):
            use = i < len(PALS) and (i < 6) == (part == 0)
            rows_ = [' '.join(map(str, rgb(np.array(c)))) for c in (PALS[i] if use else [0] * 16)]
            open(J(d, 'palettes', f'{i:02d}.pal'), 'w', newline='').write('\r\n'.join(['JASC-PAL', '0100', '16'] + rows_) + '\r\n')
        open(J(d, 'metatiles.bin'), 'wb').write(b''.join(struct.pack('<8H', *m[0]) for m in ts.meta[part]))
        open(J(d, 'metatile_attributes.bin'), 'wb').write(b''.join(struct.pack('<H', m[1] << 12 | m[2]) for m in ts.meta[part]))
    for name, g in ts.groups.items():
        for k, f in enumerate(g['frames']): png(J('data/tilesets/primary/remaster_general/anim', name, f'{k}.png'), f, len(f))
    SEQ = {'flower': (0, 1, 0, 2), 'grass': (0, 0, 1, 1, 0, 0, 2, 2), 'water': (0, 0, 1, 2, 3, 3, 2, 1), 'shore': (0, 0, 1, 2, 2, 2, 1, 0), 'lily': (0, 0, 0, 1, 1, 1)}
    SEQ['lily'] = (0, 0, 1, 1)
    h = ['// Generated by tools/kuronia/tilesets/remaster.py. The tiles of gTileset_RemasterGeneral that move.', '']
    for name, g in ts.groups.items():
        N = name.capitalize()
        for k in range(len(g['frames'])): h.append(f'static const u16 sRemaster_{N}{k}[] = INCGFX_U16("data/tilesets/primary/remaster_general/anim/{name}/{k}.png", ".4bpp");')
        h.append(f'static const u16 *const sRemaster_{N}[] = {{' + ', '.join(f'sRemaster_{N}{k}' for k in SEQ[name]) + '};'); h.append('')
    h.append('static const struct RemasterAnim sRemasterAnims[] =\n{')
    for name, g in ts.groups.items():
        N = name.capitalize(); h.append(f'    {{sRemaster_{N}, ARRAY_COUNT(sRemaster_{N}), {len(g["frames"][0])}, {g["first"]}}},')
    h.append('};'); open(J('src/data/tilesets/remaster_anims.h'), 'w').write('\n'.join(h) + '\n')

    flags = np.zeros((H, W), int)
    for y in range(-OY, H - OY):
        for x in range(-OX, W - OX):
            open_water = (x, y) in water and (x, y) not in LILIES
            flags[y + OY, x + OX] = 1 << 12 if open_water else (3 << 12) | ((x, y) in solid) << 10
    open(J('data/layouts/LittlerootTown/map.bin'), 'wb').write((grid | flags).astype('<u2').tobytes())
    # outside the map: the wood goes on. The game takes block (y & 1) * 2 + (x & 1).
    edge = [int(grid[y, x]) | 1 << 10 | 3 << 12 for y in (2, 3) for x in (0, 1)]
    open(J('data/layouts/LittlerootTown/border.bin'), 'wb').write(struct.pack('<4H', *edge))

    # Doors: the leaf slides away in three steps (a fourth copy, as the game reads 8 tiles at a time).
    door_c = ['// Generated by tools/kuronia/tilesets/remaster.py. Doors of gTileset_RemasterLittleroot.', '']
    for name, (x, y), (x0, y0, x1, y1), dark in (('House', doors[0], (2, 1, 14, 13), '#404868'), ('Lab', doors[2], (3, 4, 13, 14), '#283840')):
        b = np.where(cover[at(x, y)] != T, cover[at(x, y)], ground[at(x, y)]); frames = []
        for k in (1, 2, 3):
            f = b.copy(); f[y0:y1, x0:x0 + (x1 - x0) * k // 3] = hexv(dark); frames.append(f)
        out_t, pal = [], []
        for q in range(4):
            sl = np.s_[q // 2 * 8:q // 2 * 8 + 8, q % 2 * 8:q % 2 * 8 + 8]; _, p, m = ts.fit(np.concatenate([f[sl] for f in frames]), range(10)); pal.append((p, m))
        for f in frames + [frames[-1]]:
            for q in range(4):
                t = f[q // 2 * 8:q // 2 * 8 + 8, q % 2 * 8:q % 2 * 8 + 8]; px = np.zeros((8, 8), np.uint8)
                for v, k in pal[q][1].items(): px[t == v] = k
                out_t.append(px)
        png(J(f'graphics/door_anims/remaster_{name.lower()}.png'), [out_t[i * 4 + j] for i in range(4) for j in range(4)], 2)
        mid = int(grid[y + OY, x + OX]); door_c += [f'#define METATILE_RemasterLittleroot_Door_{name} 0x{mid:03X}',
            f'static const u8 sDoorAnimTiles_Remaster{name}[] = INCGFX_U8("graphics/door_anims/remaster_{name.lower()}.png", ".4bpp");',
            f'static const u8 sDoorAnimPalettes_Remaster{name}[] = {{' + ', '.join(str(p) for p, _ in pal) + ', ' + ', '.join(['0'] * 4) + '};', '']
    assert grid[doors[0][1] + OY, doors[0][0] + OX] == grid[doors[1][1] + OY, doors[1][0] + OX], 'both houses share their door'
    open(J('src/data/remaster_doors.h'), 'w').write('\n'.join(door_c))
    print('written to', root, f'map {W}x{H}')
