AUTUMN = [(7, 1)]
SLIMS = [(2, 4), (1, 7), (13, 3), (18, 10), (18, 12), (7, 15), (6, 14), (10, 20), (18, 14), (18, 17), (9, 1), (0, 6), (18, 7), (14, 9)]
SIGNS = [(7, 5), (13, 0), (1, 9)]
PROPS = {57: [(9, 5), (1, 5), (18, 9), (7, 20)], 50: [(2, 6), (4, 12), (17, 8), (13, 9), (18, 16), (10, 0), (6, 16), (11, 18), (1, 12)]}
BEDS = dict(o=[(3, 6, 0), (8, 5, 1), (6, 15, 1), (10, 21, 0), (4, 8, 0), (17, 9, 1)], b=[(10, -1, 0), (17, 6, 0), (2, 7, 0), (11, 17, 0), (5, 9, 1), (3, 12, 0), (12, 17, 1)],
    r=[(3, 7, 0), (18, 8, 1), (2, 12, 3), (7, 14, 0), (13, 4, 0), (14, 17, 1), (7, 21, 0), (18, 15, 0)], w=[(5, 12, 3), (3, 8, 3), (18, 13, 1), (1, 8, 0), (15, 8, 0)])
# ---- Oldale Town, a plan of our own: a small crossroads around one old tree ----
import io, contextlib
def ikset(n):
    with contextlib.redirect_stdout(io.StringIO()): return {k: v555(b) for k, b in ik.build(n).items()}
v5 = lambda n, i: [c[0] >> 3 | (c[1] >> 3) << 5 | (c[2] >> 3) << 10 for c in ik.pals(n)[i]]
S2, S8, S58 = ikset(2), ikset(8), ikset(58)
for slot, p in zip(range(6, 13), (v5(8, 7), v5(8, 11), v5(58, 12), v5(2, 11), v5(2, 10), v5(0, 3), v5(8, 8))): PALS[slot] = p
R_ = lambda y0, y1, a, b: [(y, a, b) for y in range(y0, y1 + 1)]
rows = lambda r: {(x, y) for y, a, b in r for x in range(a, b + 1)}
BEH = {}
open_ = rows(R_(-5, -1, 10, 13) + [(0, 9, 13), (1, 9, 13), (2, 2, 18), (3, 2, 18), (4, 1, 18), (5, 1, 18), (6, 0, 18), (7, 0, 18), (8, 1, 19), (9, 1, 19)] + R_(10, 11, -8, 18)
    + [(12, 1, 18), (13, 1, 18), (14, 1, 18), (15, 1, 18), (16, 1, 18), (17, 1, 17), (18, 1, 11), (19, 1, 11)] + R_(20, 24, 7, 10))
sand = rows(R_(-5, 2, 11, 12) + R_(3, 5, 10, 12) + [(6, 4, 16), (7, 4, 16), (8, 5, 7), (8, 11, 13), (9, 6, 7), (9, 11, 12), (10, -8, 7), (10, 11, 12), (11, -8, 7), (11, 11, 12), (12, 6, 12), (13, 6, 12), (14, 8, 12), (15, 8, 17), (16, 8, 17),
    (17, 1, 10), (18, 1, 10)] + R_(19, 24, 8, 9))
TREE = (8, 8)                                                                    # the old tree's top left cell: 3 x 4, on a lawn of its own
area(sand, SAND, 103)
wood = set()
for y in range(-OY - 1, H - OY, 2):
    shut = [all((x, y + a) not in open_ for a in (0, 1)) for x in range(-OX - 2, W - OX + 2)]; x0 = -OX - 2; n = len(shut); x = 0
    while x < n:
        if not shut[x]: x += 1; continue
        e = x
        while e < n and shut[e]: e += 1
        a, b = x + x0, e + x0 - 1
        if x == 0: wood |= {(q, y) for q in range(b - 1, a - 2, -2)}
        else: wood |= {(q, y) for q in range(a, b, 2)}
        x = e
#TREES#
gaps = {(x, y) for y in range(-OY, H - OY) for x in range(-OX, W - OX) if (x, y) not in open_ and (x, y) not in wood}
#SHADE#
#SLIM#
# Buildings. Green cottage with its flower boxes, thatched cottage, Center and Mart.
def piece(S, rs): return np.block([[S[i] if i else np.full((16, 16), T) for i in r] for r in rs])
def trim(a, *more):
    b = cut(a.copy(), BG | set(np.unique(GRASS))); return b
green = trim(piece(S2, [R(640, 5), R(648, 5), R(656, 5), R(664, 5), [672, 0, 674, 675, 676]]))
straw = trim(piece(S8, [[920, 921, 921, 921, 924], [928, 929, 929, 929, 932], R(936, 5), R(944, 5)]))
center, mart = cut(join(ikb, CENTER)), cut(join(ikb, MART))
GREEN, STRAW, CENT, SHOP = (14, 1), (1, 13), (13, 10), (3, 2)
obj(green, *GREEN, 2, 2); solid.discard((15, 5))
obj(straw, *STRAW, 1, 1); obj(center, *CENT, 2, 2); obj(mart, *SHOP, 1, 1)
shade(19, 3, 5); shade(6, 14, 16); shade(18, 12, 14); shade(7, 3, 5)
doors = [(15, 4), (2, 16), (15, 14), (5, 5)]
# The old tree: crown over the player, trunk and roots in the way.
old = piece(S8, [[784, 785, 786], [765, 766, 767], [773, 774, 775], [781, 782, 783]])
print('halo', [(c, tuple(rgb(np.array(int(c)))), int(n)) for c, n in zip(*np.unique(S8[781], return_counts=True))])
old = cut(old, BG | set(np.unique(GRASS)) | set(np.unique(S8[784][:4])) | {int(S8[781][0, 0]), int(S8[765][0, 0]), int(S8[773][15, 0]), int(S8[781][15, 0])})
for r in range(4):
    for c in range(3):
        x, y = TREE[0] + c, TREE[1] + r; b = old[r * 16:r * 16 + 16, c * 16:c * 16 + 16]
        put(over if r < 2 else cover, x, y, b)
        if r >= 2: solid.add((x, y)); done.add((x, y))
def autumn(x, y):
    """A broad tree in autumn, 3 x 4: tip and crown over the player."""
    t = cut(piece(S58, [[0, 689, 0], [696, 697, 698], [704, 705, 706], [712, 713, 714]]), BG | set(np.unique(GRASS)))
    for r in range(4):
        for c in range(3):
            b = t[r * 16:r * 16 + 16, c * 16:c * 16 + 16]; put(over if r < 2 else cover, x + c, y + r, b)
            if r >= 2: solid.add((x + c, y + r)); done.add((x + c, y + r))
for x, y in AUTUMN: autumn(x, y)
#BENCH#
for bx, by in ((2, 9), (15, 9)):
    for c in (0, 1):
        put(over, bx + c, by - 1, bench[:16, c * 16:c * 16 + 16]); put(cover, bx + c, by, bench[16:, c * 16:c * 16 + 16]); solid.add((bx + c, by)); done.add((bx + c, by))
free = lambda x, y: (cover[at(x, y)] == T).all() and (x, y) not in solid and (x, y) not in done
def prop(i, x, y, S=ikb):
    if not free(x, y) or (x, y) in sand: print('no prop at', x, y); return
    put(cover, x, y, cut(S(i))); solid.add((x, y)); done.add((x, y))
SLIM_LOG = []; BUSH_LOG = []
_slim = slim
def slim(x, y): SLIM_LOG.append((x, y)); _slim(x, y)
rnd = np.random.default_rng(6)
for x, y in sorted(gaps, key=lambda p: p[1]):
    if rnd.random() < .72: slim(x, y)
    else: put(cover, x, y, cut(ikb(50))); solid.add((x, y)); BUSH_LOG.append((x, y))
for x, y in sorted(SLIMS, key=lambda p: p[1]):
    if not free(x, y) or (x, y) not in open_ or (x, y) in sand: print('no thin tree at', x, y); continue
    slim(x, y); done.add((x, y))
for x, y in SIGNS: obj(cut(join(ikb, [[67], [75]])), x, y - 1, 1, 1); done.add((x, y))
for i, l in PROPS.items():
    for x, y in l: prop(i, x, y)
for k, l in BEDS.items():
    for x, y, v in l:
        if not free(x, y) or (over[at(x, y)] != T).any(): print('no bed at', x, y); continue
        put(cover, x, y, VAR[k][v]); done.add((x, y))
#CROWN#
_r = np.random.default_rng(9)
for y in range(-OY, H - OY):
    for x in range(-OX, W - OX):
        t = at(x, y); v = _r.random()
        if (x, y) in open_ and (x, y) not in done and (x, y) not in solid and (cover[t] == T).all() and (ground[t] == GRASS).all() and v < .8: ground[t] = gs(2 if v < .55 else 3)
def reach(start):
    seen = {start}; todo = [start]
    while todo:
        x, y = todo.pop()
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if inside(*n) and n not in seen and n not in solid: seen.add(n); todo.append(n)
    return seen
seen = reach((9, 17)); lake = set()
print('alcanza:', {n: p in seen for n, p in dict(norte=(11, 0), oeste=(-3, 10), casa1=(15, 5), casa2=(2, 17), centro=(15, 15), tienda=(5, 6), sur=(8, 19)).items()}, 'colinas', len(seen))
LILIES = set()
