SLIMS = [(9, 3), (17, 2), (10, 6), (2, 7), (9, 6), (15, 5), (15, 8), (24, 4), (18, 6), (17, 9), (2, 13), (3, 14), (4, 13), (24, 14), (22, 14), (0, 19), (17, 16), (18, 17), (24, 17), (7, 24), (6, 26),
    (13, 20), (14, 17), (8, 21), (1, 12), (12, 27), (26, 19), (3, 10)]
SIGNS = [(8, 11), (12, -1 + 1), (4, 15)]
PROPS = {57: [(15, 2), (1, 8), (23, 16), (25, 11), (12, 22), (7, 7 - 1)], 50: [(3, 9), (15, 10), (18, 4), (6, 23), (25, 20), (21, 15), (0, 14 - 1), (15, 16), (14, 27), (7, 18), (23, 9)]}
BEDS = dict(o=[(3, 8, 0), (8, 7, 1), (17, 5, 3), (19, 16, 2), (7, 19, 0), (16, 12, 3), (12, 21, 0), (24, 20, 3), (5, 10, 0)], b=[(16, 1, 0), (9, 7, 0), (18, 8, 3), (24, 9, 3), (4, 10, 0), (12, 23 - 1, 3), (25, 22, 0), (16, 11, 0), (6, 17 + 1, 3), (20, 17, 0)],
    r=[(10, 3, 0), (2, 9, 3), (17, 10, 0), (22, 16, 0), (18, 18, 1), (6, 19, 3), (9, 12, 0), (1, 14, 0), (13, 22, 3), (15, 4, 0)], w=[(16, 3, 0), (2, 10, 0), (14, 9, 1), (22, 17, 3), (11, 12, 3), (3, 18, 0), (16, 14 + 1, 4), (8, 6, 0), (13, 19, 0), (15, 15, 0), (1, 11, 0)])
# ---- Oldale Town, a plan of our own: a crossroads around one old tree, and a small terrace with a house on it ----
import io, contextlib
def ikset(n):
    with contextlib.redirect_stdout(io.StringIO()): return {k: v555(b) for k, b in ik.build(n).items()}
v5 = lambda n, i: [c[0] >> 3 | (c[1] >> 3) << 5 | (c[2] >> 3) << 10 for c in ik.pals(n)[i]]
S2, S8 = ikset(2), ikset(8)
for slot, p in zip(range(6, 13), (v5(8, 7), v5(8, 11), v5(8, 10), v5(2, 11), v5(2, 10), v5(0, 3), v5(8, 8))): PALS[slot] = p
R_ = lambda y0, y1, a, b: [(y, a, b) for y in range(y0, y1 + 1)]
rows = lambda r: {(x, y) for y, a, b in r for x in range(a, b + 1)}
BEH = {}
open_ = rows(R_(-5, -3, 11, 15) + R_(-2, 0, 11, 16) + [(1, 10, 17), (2, 10, 17), (3, 9, 19), (4, 3, 25), (5, 2, 25), (6, 1, 26), (7, 1, 26), (8, 0, 26), (9, 0, 26), (10, 1, 26),
    (11, 1, 25), (12, 2, 25), (13, 1, 24), (14, 0, 24), (15, -1, 24)] + R_(16, 17, -8, 25) + R_(18, 18, -8, 26) + [(19, -1, 26), (20, 1, 26), (21, 1, 26), (22, 0, 25), (23, 0, 25), (24, 1, 26), (25, 1, 25),
    (26, 2, 13), (27, 6, 13)] + R_(28, 32, 7, 12))
sand = rows(R_(-5, 0, 13, 14) + [(1, 12, 14), (2, 12, 14), (3, 12, 14), (4, 11, 13), (5, 11, 13), (6, 11, 13), (7, 10, 13), (8, 5, 13), (9, 5, 13), (10, 7, 13), (11, 7, 14), (12, 7, 14), (13, 7, 20), (14, 7, 20),
    (15, 6, 13), (16, -8, 13), (17, -8, 13), (18, 8, 12), (19, 9, 12), (20, 9, 11), (21, 9, 11), (22, 9, 11), (23, 9, 17), (24, 9, 23), (25, 9, 23), (26, 9, 10), (27, 9, 10)] + R_(28, 32, 9, 10)
    + [(9, 20, 22), (10, 18, 22), (11, 18, 22)])
TREE = (9, 11)                                                                    # the old tree's top left cell: 3 x 4, on a lawn of its own
isle = rows([(11, 10, 10), (12, 9, 11), (13, 9, 11), (14, 9, 11), (15, 9, 10)])
sand -= isle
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
# The terrace: a low wall of earth at its west and south, jumped down but not up, and four steps of stone.
high = rows(R_(3, 12, 16, 25)) & open_
STAIRS = [(18, 12), (19, 12)]
for x, y in sorted(high):
    if (x, y) in STAIRS: continue
    if y == 12: i, k = (400, 0x3B) if x == 16 else (379, 0x3B)
    elif x == 16: i, k = (384 if y == 3 else 392), 0x39
    else: continue
    put(cover, x, y, cut(gs(i))); solid.add((x, y)); done.add((x, y)); BEH[(x, y)] = k
ST = {'o': '#5a3929', 'd': '#8b6252', 'm': '#b4835a', 'l': '#e6cd8b', 'h': '#f6e6b4'}
step = ['oo' + 'h' * 28 + 'oo', 'ml' + 'l' * 28 + 'lm', 'ml' + 'l' * 28 + 'lm', 'od' + 'd' * 28 + 'do']
stairs = art(step * 4, ST, 16, 32)
for k, (x, y) in enumerate(STAIRS): put(cover, x, y, stairs[:, k * 16:k * 16 + 16]); done.add((x, y))
# Buildings. Green cottage with its flower boxes, thatched cottage, Center and Mart.
def piece(S, rs): return np.block([[S[i] if i else np.full((16, 16), T) for i in r] for r in rs])
def trim(a, *more):
    b = cut(a.copy(), BG | set(np.unique(GRASS))); return b
green = trim(piece(S2, [R(640, 5), R(648, 5), R(656, 5), R(664, 5), [672, 0, 674, 675, 676]]))
straw = trim(piece(S8, [[920, 921, 921, 921, 924], [928, 929, 929, 929, 932], R(936, 5), R(944, 5)]))
center, mart = cut(join(ikb, CENTER)), cut(join(ikb, MART))
GREEN, STRAW, CENT, SHOP = (20, 4), (19, 20), (13, 18), (4, 4)
obj(green, *GREEN, 2, 2); solid.discard((21, 8))
obj(straw, *STRAW, 1, 1); obj(center, *CENT, 2, 2); obj(mart, *SHOP, 1, 1)
shade(25, 6, 8); shade(24, 21, 23); shade(18, 20, 22); shade(8, 5, 7)
doors = [(21, 7), (20, 23), (15, 22), (6, 7)]
ground[at(21, 8)] = GRASS
# The old tree: crown over the player, trunk and roots in the way.
old = piece(S8, [[784, 785, 786], [765, 766, 767], [773, 774, 775], [781, 782, 783]])
print('halo', [(c, tuple(rgb(np.array(int(c)))), int(n)) for c, n in zip(*np.unique(S8[781], return_counts=True))])
old = cut(old, BG | set(np.unique(GRASS)) | set(np.unique(S8[784][:4])) | {int(S8[781][0, 0]), int(S8[765][0, 0]), int(S8[773][15, 0]), int(S8[781][15, 0])})
for r in range(4):
    for c in range(3):
        x, y = TREE[0] + c, TREE[1] + r; b = old[r * 16:r * 16 + 16, c * 16:c * 16 + 16]
        put(over if r < 2 else cover, x, y, b)
        if r >= 2: solid.add((x, y)); done.add((x, y))
#BENCH#
for bx, by in ((6, 15 + 5), (23, 11 - 0)):
    for c in (0, 1):
        put(over, bx + c, by - 1, bench[:16, c * 16:c * 16 + 16]); put(cover, bx + c, by, bench[16:, c * 16:c * 16 + 16]); solid.add((bx + c, by)); done.add((bx + c, by))
free = lambda x, y: (cover[at(x, y)] == T).all() and (x, y) not in solid and (x, y) not in done
def prop(i, x, y, S=ikb):
    if not free(x, y) or (x, y) in sand: print('no prop at', x, y); return
    put(cover, x, y, cut(S(i))); solid.add((x, y)); done.add((x, y))
# The kitchen garden, fenced, at the south west: the only thing this town makes.
FENCE = [(x, 20) for x in range(1, 5)]
for x, y in FENCE: put(cover, x, y, cut(ikb(828))); solid.add((x, y)); done.add((x, y))
CROPS = dict(r=[(1, 22, 0), (2, 22, 0), (4, 22, 0), (5, 22, 0)], w=[(1, 24, 0), (2, 24, 0), (3, 24, 0)], o=[(3, 22, 0), (5, 24, 0), (4, 24, 0)])
for k, l in CROPS.items():
    for x, y, v in l: put(cover, x, y, VAR[k][v]); done.add((x, y))
rnd = np.random.default_rng(6)
for x, y in sorted(gaps, key=lambda p: p[1]):
    if rnd.random() < .72: slim(x, y)
    else: put(cover, x, y, cut(ikb(50))); solid.add((x, y))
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
seen = reach((9, 26)); lake = set()
print('alcanza:', {n: p in seen for n, p in dict(norte=(13, 0), oeste=(0, 16), casa1=(21, 8), casa2=(20, 24), centro=(15, 23), tienda=(6, 8), terraza=(18, 10)).items()}, 'colinas', len(seen))
LILIES = set()
