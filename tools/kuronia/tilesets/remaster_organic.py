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
on_lawn = lambda frames: [np.where(f != T, f, GRASS) for f in frames]
for b in [flower(i) for i in (4, 26, 46, 334)] + [ORANGE, BLUE, RED]: ts.animate('flower', on_lawn(leaning(b)))
ts.animate('grass', leaning(gs(2), GRASS))
ts.animate('water', [WAVES, dim, np.roll(dim, (8, 8), (0, 1)), np.roll(WAVES, (8, 8), (0, 1))])
for i in (8, 9, 10, 16, 18, 25, 32): ts.animate('shore', lapping(foam_block(i)))
ts.animate('lily', [lily, np.vstack([np.full((1, 16), T), lily[:-1]])])
NONE = np.full((16, 16), T)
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
# ---- an organic Littleroot: curves instead of bars, a wood without a grid --------------------
MAY = (22, 5)                                   # May's house, top left cell (was (21, 3)): the two houses no longer mirror each other
doors = [(5, 8), (MAY[0] + 1, MAY[1] + 5), (6, 18)]
def capsule(px, py, a, b, ra, rb):
    """Signed distance (cells, positive inside) to a stroke from a to b whose half width goes from ra to rb."""
    ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay; t = np.clip(((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
    return ra + (rb - ra) * t - np.hypot(px - ax - t * dx, py - ay - t * dy)
def curve(pts, n=10):
    """Catmull-Rom through (x, y, half width)."""
    p = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(p) - 2):
        for k in range(n):
            t = k / n; a, b, c, d = (np.array(q, float) for q in p[i - 1:i + 3])
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [np.array(pts[-1], float)]
def field(strokes, px, py):
    f = np.full(np.shape(px), -99.)
    for s in strokes:
        c = curve(s)
        for a, b in zip(c, c[1:]): f = np.maximum(f, capsule(px, py, a[:2], b[:2], a[2], b[2]))
    return f
# x, y are cell corners: the middle of cell (5, 9) is (5.5, 9.5)
PATHS = [[(11, .9, .8), (11.1, 3.2, .85), (10.5, 5.6, .9), (10.7, 8, 1.0), (12, 10.6, 1.45), (14.6, 11.7, 1.35), (17.3, 13, 1.1), (18.9, 15.6, .95),
          (19.3, 18.4, 1.0), (17.9, 21.2, 1.05), (14.8, 22.9, .9), (11.2, 23, .85), (8.2, 21.7, .9), (6.7, 19.5, .85)],
         [(12, 10.6, 1.2), (9.2, 11.6, .8), (6.9, 11.3, .75), (5.6, 10.4, .7), (5.5, 9.5, .7)],
         [(15.2, 11.9, 1.1), (18.2, 12.6, .8), (21, 12.7, .8), (23.5, 11.6, .75)],
         [(19.2, 17.6, .8), (21.2, 18.6, .7), (22.6, 18.4, .95)]]
LAKE = [[(12.2, 14.9, .95), (12.3, 16.2, 1.45), (12.6, 18, 1.95), (12.2, 19.1, 1.5)], [(12.8, 18.2, 1.8), (14.7, 18.2, 1.75), (16, 17.6, 1.25)]]
LEV = 4                                         # corner distances are rounded to this many pixels: few different tiles
def smooth(strokes, px=1):
    """Per-pixel distance rebuilt from rounded values at the cells' corners, so equal corners give equal tiles."""
    yy, xx = np.mgrid[0:H + 1, 0:W + 1]; c = np.clip(np.round(field(strokes, xx - OX, yy - OY) * 16 / LEV) * LEV, -8, 8)
    t = (np.arange(16) + .5) / 16; d = np.zeros((H * 16, W * 16))
    for y in range(H):
        for x in range(W):
            a, b, e, g = c[y, x], c[y, x + 1], c[y + 1, x], c[y + 1, x + 1]
            d[y * 16:y * 16 + 16, x * 16:x * 16 + 16] = np.outer(1 - t, a * (1 - t) + b * t) + np.outer(t, e * (1 - t) + g * t)
    return d
def cells_of(m, need=1): return {(x, y) for y in range(-OY, H - OY) for x in range(-OX, W - OX) if m[at(x, y)].sum() >= need}
rng = np.random.default_rng(7); JIT = rng.integers(-1, 2, (8, 8)) * .6; JIT = np.block([[JIT, JIT[:, ::-1]], [JIT[::-1], JIT[::-1, ::-1]]])
sd = smooth(PATHS); wob = np.tile(JIT, (H, W)); sandy = np.tile(gs(103), (H, W))
SANDC, SAND2 = hexv('#e6cd8b'), hexv('#bdac8b')
d = sd + wob
for lo, hi, col in ((0, 2, '#bdac8b'), (-2, 0, '#7b8b6a'), (-4, -2, '#5ab494')): ground[(d > lo) & (d <= hi)] = hexv(col)
ground[d > 2] = SANDC; speck = cells_of(d > 2, 256)
for c_ in speck: ground[at(*c_)] = gs(103)
done |= cells_of(d > -4); path = cells_of(d > 1, 100)

ld = smooth(LAKE); wet = ld > 0; lake = cells_of(wet, 1)
sh = lambda m, y, x=0: np.roll(np.roll(m, y, 0), x, 1)
bank = np.full(wet.shape, T); dry = ~wet
def paint(m, col): bank[m & (bank == T)] = hexv(col)
near = {0: wet}
for k in range(1, 9): near[k] = near[k - 1] | sh(wet, -k)                              # k pixels above the water: the far shore shows its height
side = {k: wet | sh(wet, 0, k) | sh(wet, 0, -k) for k in (1, 2, 3, 4, 5)}
for k, col in ((1, '#624a39'), (3, '#8b6252'), (4, '#b4835a'), (8, '#cdac7b')): paint(dry & near[k], col)
for k, col in ((1, '#624a39'), (2, '#8b6252'), (3, '#b4835a'), (5, '#cdac7b')): paint(dry & side[k], col)
low = sh(wet, 1) | sh(wet, 2); paint(dry & low, '#8b6252'); paint(dry & (low | sh(wet, 3)), '#b4835a')
edge = wet & (sh(dry, 1) | sh(dry, 2) | sh(dry, 0, 1) | sh(dry, 0, -1))
foam = np.where(edge, FOAM, T)
banks = cells_of(bank != T)
for x, y in sorted(lake | banks):
    s = at(x, y); full = wet[s].all(); water.add((x, y)) if wet[s].sum() > 110 else None
    if (x, y) in lake: ground[s] = gs(238 if not full else 17 if (x + 2 * y) % 3 == 0 else 238)
    if (x, y) in lake: cover[s] = np.where(foam[s] != T, foam[s], np.where(bank[s] != T, bank[s], np.where(wet[s], T, GRASS)))
    else: ground[s] = np.where(bank[s] != T, bank[s], ground[s])
    solid.add((x, y)) if wet[s].sum() > 40 or (bank[s] != T).sum() > 90 else None; done.add((x, y))

def shade(x, y0, y1):
    px, py0, py1 = (x + OX) * 16, (y0 + OY) * 16, (y1 + OY + 1) * 16; lawn = np.isin(ground, list(np.unique(GRASS)))
    for py in range(py0, py1):
        n = min(8, (py - py0) // 2 + 1); ground[py, px:px + n] = np.where(lawn[py, px:px + n], hexv('#5ab494'), ground[py, px:px + n])
house = cut(join(ikb, [[662, 729 + 0, 730, 731, 662], R(736, 5), R(744, 5), R(752, 5), R(760, 5), R(768, 5)]), BG)
lab = cut(join(ikb, [R(784, 5) + [662, 662], R(792, 7), R(800, 7), R(808, 7), R(816, 7)]), BG); lab[:, 6 * 16 + 5:] = T

# Where the wood may not grow: around paths, water and buildings, each with a margin of its own that wavers.
yy, xx = np.mgrid[0:H, 0:W]; cx, cy = xx - OX + .5, yy - OY + .5
wave = .55 * np.sin(cx * .9 + cy * .35) + .45 * np.sin(cy * 1.1 - cx * .5 + 1.3)
room = np.maximum.reduce([field(PATHS, cx, cy) + 1.55 + .6 * wave, field(LAKE, cx, cy) + 1.7 + .5 * wave,
    capsule(cx, cy, (3.4, 9.7), (7.5, 9.6), 1.75, 1.4), capsule(cx, cy, (MAY[0] - 1.6, MAY[1] + 6.7), (MAY[0] + 3, MAY[1] + 6.4), 1.6, 1.3),
    capsule(cx, cy, (3.4, 19.8), (8, 19.6), 1.3, 1.4), capsule(cx, cy, (22.4, 17.6), (22.8, 18.8), 1.9, 1.6) + .2 * wave, capsule(cx, cy, (3.6, 21.5), (5.4, 22), 1.0, 1.3)])
isroom = lambda x, y: inside(x, y) and room[y + OY, x + OX] > 0
built = {(x, y) for x0, y0, w, h in ((4, 3, 5, 6), (MAY[0], MAY[1], 5, 6), (3, 14, 7, 5)) for x in range(x0, x0 + w) for y in range(y0, y0 + h)}
front = {(x, y) for x in (10, 11) for y in range(-OY, 2)}
open_ = {(x, y) for y in range(-OY, H - OY) for x in range(-OX, W - OX) if isroom(x, y)} | built | front | lake | path
open_ |= {(x, y) for x, y in ((13, 3), (13, 4), (14, 3), (14, 2), (3, 8), (3, 9), (3, 10), (1, 9), (1, 10), (2, 10), (2, 9), (MAY[0] - 3, MAY[1] + 6), (MAY[0] - 2, MAY[1] + 6))}

GREENS = set(np.unique(GRASS)) | {hexv(c) for c in ('#5acd83', '#4ab47b', '#41a462', '#31945a', '#297b5a')}
FLOOR = hexv('#31945a')
# Big trees: rows two cells apart, every other row moved one cell (no columns), and at a wood's edge wherever they fit.
corners = set(); taken = set()
def fits(x, y): return all((x + a, y + b) not in open_ and (x + a, y + b) not in taken for a in (0, 1) for b in (0, 1))
def plant(x, y): corners.add((x, y)); taken.update((x + a, y + b) for a in (0, 1) for b in (0, 1))
for r, y in enumerate(range(-OY - 1, H - OY, 2)):
    x = -OX - 2 + r % 2
    while x < W - OX:
        if fits(x, y): plant(x, y); x += 2
        else: x += 1
for y in range(-OY, H - OY):                                          # the gaps left by the edges
    for x in range(-OX, W - OX):
        if fits(x, y): plant(x, y)
VR = np.random.default_rng(5)
for c_ in sorted(corners):
    x, y = c_; edge_ = any((x + a, y + b) in open_ for a in (-1, 2) for b in (0, 1)) or (x, y + 2) in open_ or (x + 1, y + 2) in open_
    if VR.random() < (.22 if edge_ else .07): corners.discard(c_); taken -= {(x + a, y + b) for a in (0, 1) for b in (0, 1)}
wood = {c for c in taken if inside(*c)}
for x, y in sorted(corners, key=lambda p: (p[1], p[0])):
    for r, ids in ((0, (27, 28)), (1, (35, 36))):
        for c in (0, 1):
            cell = (x + c, y + r); b = gs(ids[c])
            hid = (x, y + 2) in corners
            if r == 1 and hid: b = np.where(np.isin(gs((52, 44)[c]), np.unique(GRASS)), FLOOR, gs((52, 44)[c]))
            else: b = cut(b)
            side_ = (x - 1, y + r) if c == 0 else (x + 2, y + r)
            if r == 1 and side_ not in taken and not hid: b = cut(b, GREENS)
            deep = all((cell[0] + a, cell[1] + e) in taken or not inside(cell[0] + a, cell[1] + e) for a in (-1, 0, 1) for e in (-1, 0, 1))
            if deep and inside(*cell): ground[at(*cell)] = np.full((16, 16), FLOOR)
            put(cover, *cell, b)
            if inside(*cell): solid.add(cell)
for x, y in sorted(corners, key=lambda p: (p[1], p[0])):
    if (x, y - 2) in corners: continue
    for c in (0, 1):
        cell = (x + c, y - 1); tip = cut(gs((19, 20)[c]))
        if cell in taken: put(cover, *cell, tip)                         # over the foot of the tree behind it
        else: put(over, *cell, tip)
corners2 = corners
def slim(x, y):
    put(cover, x, y, cut(ikb(35), set(np.unique(GRASS)))); solid.add((x, y)); put(over if (x, y - 1) not in taken else cover, x, y - 1, cut(ikb(27))); put(over if (x, y - 2) not in taken else cover, x, y - 2, cut(ikb(19)))
# Holes one cell wide in the wood are bushes or thin trees: nothing there to stand on.
gaps = {(x, y) for y in range(-OY, H - OY) for x in range(-OX, W - OX) if (x, y) not in taken and (x, y) not in open_}
def clearing():
    reach = {(12, 10)}; todo = [(12, 10)]
    while todo:
        x, y = todo.pop()
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if inside(*n) and n not in reach and n not in solid and n not in built: reach.add(n); todo.append(n)
    return reach
obj(house, 4, 3, 2, 2); obj(house, *MAY, 2, 2); obj(lab, 3, 14, 1, 1); solid.discard((9, 15)); solid |= {(9, y) for y in range(16, 19)}
shade(9, 5, 8); shade(MAY[0] + 5, MAY[1] + 2, MAY[1] + 5)
for d_ in doors: solid.add(d_)
for x, y in sorted(gaps, key=lambda p: p[1]):
    if (x, y) in built: continue
    if not any((x + a, y + b) in open_ for a in (-1, 0, 1) for b in (-1, 0, 1)): ground[at(x, y)] = FLOOR
    up_free = (x, y - 1) not in taken
    if VR.random() < (.8 if up_free else .62): slim(x, y)
    else: put(cover, x, y, cut(ikb(50))); solid.add((x, y))
SLIM = [(9, 8), (13, 8), (14, 9), (15, 9), (9, 13), (10, 14), (8, 13), (16, 15), (21, 11), (17, 10), (20, 20), (21, 21), (2, 12), (4, 23)]
for x, y in sorted(SLIM, key=lambda p: p[1]):
    if (x, y) not in solid and (x, y) not in path and (x, y) not in lake and (x, y) not in banks: slim(x, y)
def small(b, x, y, block=1):
    if (x, y) not in solid and (cover[at(x, y)] == T).all() and (over[at(x, y)] == T).all():
        put(cover, x, y, b)
        if block: solid.add((x, y)); 
        done.add((x, y)); return True
SIGN = (14, 10)
obj(cut(join(ikb, [[99], [107]]), BG), 3, 8, 1, 1) if (3, 8) not in solid else None
bx, by = MAY[0] - 1, MAY[1] + 5
obj(cut(join(ikb, [[856], [864]]), BG), bx, by, 1, 1)
obj(cut(ikb(76)), 4, 19, 0, 0)
obj(cut(join(ikb, [[67], [75]])), SIGN[0], SIGN[1] - 1, 1, 1) if SIGN not in solid else None
# A bench of our own: slatted back, seat, two legs.
K = {'o': '#283038', 'd': '#384048', 'm': '#686860', 'l': '#909088', 'h': '#c0c0b8', 'w': '#e0e0c8', 'b': '#1070a8', 's': '#18a0e8'}
wide = lambda a, m, z: a + m * (32 - len(a) - len(z)) + z
BENCH = [' ' * 32] * 10 + [wide(' o', 'o', 'o '), wide(' oh', 'w', 'ho '), wide(' ol', 's', 'lo '), wide(' ol', 'b', 'lo '), wide(' oo', 'o', 'oo '),
         wide(' oh', 'w', 'ho '), wide(' ol', 's', 'lo '), wide(' ol', 'b', 'lo '), wide(' oo', 'o', 'oo '), wide('oh', 'w', 'ho'), wide('ow', 'h', 'wo'),
         wide('ol', 'l', 'lo'), wide('oo', 'o', 'oo'), wide('om', 'd', 'mo'), wide(' oo', ' ', 'oo '), wide(' ol', ' ', 'lo '), wide(' oo', ' ', 'oo ')]
bench = art(BENCH, K, 32, 32)

def seat(bx, by):
    for c in (0, 1): put(over, bx + c, by - 1, bench[:16, c * 16:c * 16 + 16]); put(cover, bx + c, by, bench[16:, c * 16:c * 16 + 16]); solid.add((bx + c, by)); done.add((bx + c, by))
for b_ in ((12, 2), (22, 17)): seat(*b_)
LILIES = {(12, 18), (13, 18), (15, 19), (13, 16)}
for x, y in LILIES:
    if wet[at(x, y)].all(): ground[at(x, y)] = gs(238); cover[at(x, y)] = lily
LILIES = {p for p in LILIES if wet[at(*p)].all()}
for x, y in corners2:
    for nx, i in ((x - 1, 12), (x + 2, 11)):
        if (nx, y) in taken or not inside(nx, y): continue
        t = at(nx, y); e_ = cut(gs(i))
        if (over[t] != T).any() and (cover[t] == T).all(): cover[t], over[t] = over[t].copy(), T
        layer = cover if (cover[t] == T).all() or (over[t] == T).all() else over
        layer[t] = np.where(e_ != T, e_, layer[t])
# Rocks and bushes by the turns; flowers in drifts, thicker in the middle.
for x, y, i in ((13, 9, 57), (17, 15, 57), (9, 12, 57), (21, 20, 57), (7, 23, 57), (19, 14, 50), (20, 14, 50), (16, 10, 50), (3, 12, 50), (10, 21, 57), (21, 16, 50)): small(cut(ikb(i)), x, y) if (x, y) not in path else None
free = clearing(); pathside = cells_of(sd > -4)
rng = np.random.default_rng(11); MIX = [ORANGE, BLUE, RED, flower(334), flower(4)]
for cx_, cy_, n, pal_ in ((7.4, 9.3, 5, (0, 1, 2)), (12.6, 13.3, 5, (1, 0, 4)), (MAY[0] + 3.4, MAY[1] + 6.4, 5, (2, 0, 4)), (16.7, 16.4, 4, (1, 4)), (3, 21, 6, (0, 2, 1)), (10.3, 16.6, 4, (2, 0, 4)), (9.6, 13.6, 3, (4, 1)), (13.6, 21.3, 5, (1, 2)),
                          (20.8, 16.9, 3, (0, 2)), (23.5, 19.4, 4, (1, 0)), (12.6, 4, 3, (2, 0)), (9, 4.6, 3, (1, 4)), (17, 24, 3, (0, 1)), (1.8, 11, 4, (2, 4))):
    spots = sorted((math.hypot(x + .5 - cx_, (y + .5 - cy_) * 1.3) + rng.random() * .9, x, y) for x, y in free if (x, y) not in done and (cover[at(x, y)] == T).all() and (over[at(x, y)] == T).all())
    for k, (r_, x, y) in enumerate(spots[:n + 2]):
        if r_ < 3.4: put(cover, x, y, MIX[pal_[k % len(pal_)]]); done.add((x, y))
for x, y in sorted(free):
    t = at(x, y)
    if (x, y) not in done and (cover[t] == T).all() and (ground[t] == GRASS).all():
        r_ = rng.random()
        if r_ > .86: put(cover, x, y, MIX[(x * 3 + y) % 5]); continue
        ground[t] = gs(2) if r_ < .26 else gs(3) if r_ < .5 else GRASS
for d_ in doors: solid.add(d_)
seen = clearing(); print('door fronts', [(x, y + 1) in seen for x, y in doors], 'exit', (10, 0) in seen, (11, 0) in seen, 'free cells', len(seen))
escaped = [p for p in seen if p[0] in (-OX, W - OX - 1) or p[1] == H - OY - 1]; print('escaped', escaped)

beh = {**{d: 0x69 for d in doors}, (10, 0): NORTH_WARP, (11, 0): NORTH_WARP}
grid = np.zeros((H, W), int)
for y in range(-OY, H - OY):
    for x in range(-OX, W - OX):
        s = at(x, y); a = (ground[s], cover[s], over[s])
        b = beh.get((x, y), WATER if (x, y) in water else 0); k = tuple(q.tobytes() for q in a) + (b,)
        bare = (a[1] == T).all() and (a[2] == T).all() and (x, y) in done and len(ts.tiles[0]) < 508
        grid[y + OY, x + OX] = ts.mids[k] if k in ts.mids else ts.add(*a, 0 if bare else 1, b)
print('primary now', len(ts.tiles[0]), len(ts.meta[0]))
print('secondary: tiles', len(ts.tiles[1]), 'metatiles', len(ts.meta[1]), '| off pixels', ts.bad, '/', ts.px, 'worst', ts.worst)
print('town cells from the primary', int((grid < 512).sum()), '/', grid.size)
print("OVER" if len(ts.tiles[1])>512 else "fits")

print('animated:', {k: (v['first'], len(v['frames'][0])) for k, v in ts.groups.items()}, 'cells left still', getattr(ts, 'still', 0))
import pickle; pickle.dump(dict(solid=solid,seen=seen,lake=lake,wet=wet,over=over,water=water),open('/tmp/kt/o2.pkl','wb')); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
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
