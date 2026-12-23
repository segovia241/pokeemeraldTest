SLIMS = [(13, 13), (4, 9), (4, 10), (7, 6), (12, 9), (16, 7), (9, 19), (17, 17), (17, 10), (13, 3), (10, 28), (16, 28), (17, 29), (7, 3), (12, 15), (24, 21 - 1), (20, 15), (7, 28), (16, 23)]
PROPS = {57: [(12, 14), (17, 14), (6, 6), (12, 8), (12, 21 + 7), (3, 21 + 1), (17, 24), (16, 20)], 50: [(6, 4), (15, 4), (11, 17), (9, 28), (19, 11), (16, 18), (17, 26), (22, 21)]}
LILIES = [(20, 18), (22, 19)]
BEDS = dict(o=[(12, 7, 5), (6, 21, 1), (10, 24, 0), (12, 2, 0), (11, 16, 3), (17, 16, 1), (5, 20, 0), (17, 27, 3), (8, 10, 2)], b=[(12, 3, 3), (17, 15, 0), (4, 20, 4), (15, 13 - 1, 1), (8, 26, 0), (5, 8, 0)], r=[(7, 4, 0), (18, 15, 3), (16, 25, 0), (11, 27, 2), (17, 12, 0), (15, 23, 3)], w=[(5, 5, 0), (12, 26, 3), (14, 14, 4), (16, 9 + 3, 5), (15, 20, 0)])
# ---- Route 101, a plan of our own: up through the grass at the left, straight back down over the ledge ----
BW = '/home/claude/segovia241/NoomEngine/_templates/project_base/graphics/bw2_campo/'
def bw2_grass(cells):
    """Black 2's tall grass (shadow, dark plant, light plant two pixels up), over the lawn, in fifteen colours."""
    lawn = Image.fromarray(np.tile(rgb(GRASS), (H, W, 1))).convert('RGBA'); im = lawn.copy()
    parts_ = [Image.open(BW + f'mapas/texturas/aspertia_city/kusa_ec{k}.png').convert('RGBA') for k in (3, 2, 1)]
    for x, y in sorted(cells, key=lambda p: (p[1], p[0])):
        for k, q in enumerate(parts_): im.alpha_composite(q, ((x + OX) * 16, (y + OY) * 16 - (2 if k == 2 else 0)))
    a, l = np.array(im)[..., :3], np.array(lawn)[..., :3]; v = v555(a); mine = (a != l).any(-1)
    c, n = np.unique(v[mine], return_counts=True); c = [int(q) for q in c]; n = dict(zip(c, n))
    while len(c) > 15:                                              # the two nearest become the commoner of them
        d, i, j = min((np.abs(rgb(np.array(p)).astype(int) - rgb(np.array(q)).astype(int)).sum() * min(n[p], n[q]) ** .3, p, q) for k, p in enumerate(c) for q in c[k + 1:])
        a_, b_ = (i, j) if n[i] >= n[j] else (j, i); v[mine & (v == b_)] = a_; n[a_] += n[b_]; c.remove(b_)
    PALS[10] = [0] + c + [0] * (15 - len(c)); print('grass colours', len(c))
    for x, y in {(x, y + e) for x, y in cells for e in (0, -1)}:
        s = at(x, y)
        if (x, y) not in cells and ((cover[s] != T).any() or (x, y) in solid): continue
        cover[s] = np.where(mine[s], v[s], T)
rows = lambda r: {(x, y) for y, a, b in r for x in range(a, b + 1)}
R_ = lambda y0, y1, a, b: [(y, a, b) for y in range(y0, y1 + 1)]
open_ = rows(R_(-5, -3, 7, 10) + R_(-2, -1, 7, 11) + [(0, 8, 12), (1, 8, 13), (2, 7, 14), (3, 6, 14), (4, 5, 16), (5, 4, 18), (6, 4, 20), (7, 3, 21), (8, 3, 22), (9, 3, 22), (10, 4, 22), (11, 4, 20),
    (12, 3, 19), (13, 3, 19), (14, 2, 19), (15, 2, 21), (16, 2, 23), (17, 3, 24), (18, 3, 24), (19, 4, 24), (20, 5, 24), (21, 5, 23), (22, 5, 20), (23, 4, 17), (24, 3, 17), (25, 3, 17),
    (26, 2, 17), (27, 3, 17), (28, 5, 17), (29, 11, 17), (30, 13, 17), (31, 13, 16), (32, 11, 16)] + R_(33, 38, 11, 15))
sand = rows(R_(-5, -4, 8, 9) + R_(-3, -2, 8, 10) + R_(-1, 2, 9, 10) + R_(3, 4, 9, 11) + R_(5, 6, 10, 13) + [(7, 6, 14), (8, 5, 15), (9, 5, 7), (10, 5, 7), (9, 13, 16), (10, 14, 16), (11, 14, 16),
    (15, 14, 16), (16, 14, 16), (17, 13, 15), (18, 12, 15), (19, 12, 14), (18, 6, 8), (19, 6, 8), (20, 6, 14), (21, 7, 14), (22, 11, 14), (23, 11, 13), (24, 11, 13), (25, 12, 14), (26, 12, 15), (27, 13, 15)] + R_(28, 31, 14, 15) + R_(32, 33, 12, 15) + R_(34, 38, 12, 13))
area(sand, SAND, 103)
lake = rows([(16, 20, 21), (17, 18, 21), (18, 18, 23), (19, 18, 23), (20, 19, 23)])
#RIM#
# The raised north: its edge drops to the south (and to the west, where the slope begins).
high = rows([(10, 9, 19), (11, 9, 19), (12, 9, 19), (13, 14, 19)]); BEH = {}
for x, y in sorted(high):
    b, l, r = (x, y + 1) not in high, x == 9, False
    if y == 13 and x == 14: i, k = 400, 0x3B
    elif b and l: i, k = 400, 0x3B
    elif b: i, k = 379, 0x3B
    elif l: i, k = (384 if y == 10 else 392), 0x39
    else: continue
    put(cover, x, y, cut(gs(i))); solid.add((x, y)); done.add((x, y)); BEH[(x, y)] = k
# Trees two by two, each row starting at the clearing's own edge: a border that follows the ground, a wood without gaps.
wood = set(); gaps = set()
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
#SLIM#
put_ = lambda b, x, y: (cover[at(x, y)] == T).all() and (x, y) not in solid and (x, y) not in done
def prop(i, x, y):
    if not put_(i, x, y): print('no prop at', x, y); return
    put(cover, x, y, cut(ikb(i))); solid.add((x, y)); done.add((x, y))
SCENE = [(x, 26) for x in range(4, 9)] + [(x, y) for y in range(22, 28) for x in range(8, 12)] + [(x, y) for x in (14, 15) for y in range(26, 31)] + [(10, 24), (11, 25)]
TALLS = rows([(11, 4, 6), (11, 8, 8), (12, 3, 8), (13, 3, 8), (14, 3, 6), (14, 8, 10), (15, 2, 6), (15, 8, 9), (16, 3, 9), (17, 4, 8), (18, 3, 5), (19, 4, 5),
    (10, 10, 13), (11, 10, 12), (5, 16, 18), (6, 17, 20), (7, 16, 17), (7, 19, 21), (8, 18, 22), (9, 18, 20), (9, 22, 22), (10, 20, 21),
    (22, 5, 6), (23, 5, 8), (24, 3, 6), (24, 8, 9), (25, 3, 5), (25, 7, 8), (26, 3, 4), (26, 6, 6), (27, 4, 7), (17, 23, 24), (22, 16, 20), (21, 16, 17), (16, 23, 23)])
rnd = np.random.default_rng(4)
for x, y in sorted(gaps, key=lambda p: p[1]):
    if rnd.random() < .72: slim(x, y)
    else: put(cover, x, y, cut(ikb(50))); solid.add((x, y))
for x, y in SLIMS: slim(x, y)
SIGNS = [(8, 5), (10, 18)]
assert all(p in open_ for p in SLIMS), [p for p in SLIMS if p not in open_]
for x, y in SIGNS: obj(cut(join(ikb, [[67], [75]])), x, y - 1, 1, 1); done.add((x, y))
for i, l in PROPS.items():
    for x, y in l: prop(i, x, y)
for x, y in LILIES: ground[at(x, y)] = gs(238); cover[at(x, y)] = lily
for k, l in BEDS.items():
    for x, y, v in l:
        t = at(x, y)
        if (x, y) in solid or (x, y) in done or (cover[t] != T).any() or (over[t] != T).any() or (x, y) in TALLS: print('no bed at', x, y); continue
        put(cover, x, y, VAR[k][v]); done.add((x, y))
for x, y in sorted(TALLS):
    t = at(x, y)
    if (x, y) in solid or (x, y) in done or (cover[t] != T).any(): TALLS.discard((x, y)); continue
    BEH[(x, y)] = TALL
bw2_grass(TALLS)
#CROWN#
_r = np.random.default_rng(9)
for y in range(-OY, H - OY):
    for x in range(-OX, W - OX):
        t = at(x, y); v = _r.random()
        if (x, y) in open_ and (x, y) not in done and (x, y) not in solid and (cover[t] == T).all() and (ground[t] == GRASS).all() and v < .55: ground[t] = gs(2 if v < .38 else 3)
doors = []
def reach(start, wall=()):
    seen = {start}; todo = [start]
    while todo:
        x, y = todo.pop()
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if inside(*n) and n not in seen and n not in solid and n not in wall: seen.add(n); todo.append(n)
    return seen
seen = reach((14, 28)); land = [p for p in seen if p in open_]
print('arriba andando', (9, 0) in seen, '| sin hierba', (9, 0) in reach((14, 28), TALLS), '| hierba %.0f%%' % (100 * len(TALLS) / len(land)))
left = set(TALLS); fill = []
for p in parts(np.array([[(x, y) in TALLS for x in range(28)] for y in range(34)])):
    ys, xs = [a for a, _ in p], [b for _, b in p]; fill.append((len(p), len(p) / ((max(ys) - min(ys) + 1) * (max(xs) - min(xs) + 1))))
print('manchas', [(n, round(100 * f)) for n, f in fill], 'media', round(100 * np.mean([f for n, f in fill if n > 5])))
# ---- edges of the map proper, warps, ledges with somewhere to land ----
for y in range(-OY, H - OY):
    for x in range(-OX, W - OX):
        if y < 0 or y > 30: solid.add((x, y))
NW, SW = [(9, 0), (10, 0)], [(14, 30), (15, 30)]
solid |= {(x, 0) for x in range(-OX, W - OX) if (x, 0) not in NW}
for p in NW: BEH[p] = 0x64
for p in SW: BEH[p] = 0x65
for (x, y), k in list(BEH.items()):
    dx, dy = {0x3B: (0, 1), 0x39: (-1, 0)}.get(k, (0, 0))
    if (dx or dy) and (x + dx, y + dy) in solid: del BEH[(x, y)]; print('ledge without landing', (x, y))
assert not any(p in solid for p in NW + SW + SCENE), [p for p in SCENE if p in solid]
seen = reach((14, 28)); print('north on foot', (9, 0) in seen)
