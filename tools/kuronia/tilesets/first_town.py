# ---- The first town of the new region, a plan of our own, with GS Chronicles' nature and Ikarus' buildings only (Noom, 28 Dec 2026:
# "ahora mismo estamos combinando muchos tiles, usa gs y ikarus"). The plan is first_town_sketch_6.py's, 40 x 32: six houses whose doors
# share no row and no column, trodden paths walked from door to door, a pond whose shore steps down, the way out at the north off the
# middle, an old tree where the street opens, and in a clearing of the wood to the north west a ring of old stones around a flat one.
# Coordinates here are the sketch's minus (8, 5).   mktown.py first_town.py 40x32 /tmp/ft/ft.pkl /tmp/ft/ft.py ; python3 /tmp/ft/ft.py /tmp/ft/out
import io, contextlib
from scipy import ndimage as nd
def ikset(n):
    with contextlib.redirect_stdout(io.StringIO()): return {k: v555(b) for k, b in ik.build(n).items()}
v5 = lambda n, i: [c[0] >> 3 | (c[1] >> 3) << 5 | (c[2] >> 3) << 10 for c in ik.pals(n)[i]]
S2, S8, S58 = ikset(2), ikset(8), ikset(58)
for slot, p in zip(range(6, 13), (v5(8, 7), v5(8, 11), v5(58, 12), v5(2, 11), v5(2, 10), v5(0, 3), v5(8, 8))): PALS[slot] = p
rows = lambda r: {(x, y) for y, a, b in r for x in range(a, b + 1)}
Q = lambda x, y: (x - 8, y - 5)                                       # from the sketch's cells to these
# kind of house, its door in the sketch's cells
HOMES = [('house', (4, 17)), ('house', (15, 12)), ('green', (23, 8)), ('straw', (34, 10)), ('straw', (8, 25)), ('green', (33, 26))]
front = lambda k, d: (d[0], d[1] + (2 if k == 'green' else 1))         # the green cottage has a porch under its door
FRONT = [front(k, d) for k, d in HOMES]
SENDAS = [[(28, 0), (28, 4), (27, 8), (25, 11)], [FRONT[2], (24, 11), (25, 11)], [FRONT[3], (31, 13), (28, 11), (25, 11)], [(25, 11), (21, 13), (18, 15)], [FRONT[1], (17, 14), (18, 15)],
          [(7, 8), (8, 11), (9, 14), (10, 17)], [FRONT[0], (7, 19), (10, 17), (14, 16), (18, 15)], [(18, 15), (17, 18), (18, 21)], [(18, 21), (15, 23), (12, 26), FRONT[4]],
          [(18, 21), (21, 24), (24, 27), (29, 28), FRONT[5]]]
def camino():
    """trodden ground between the doors (GUIA_MAPEO.md, 'Pueblos: lo que marco Noom'): two cells wide, three now and then, a cell aside now and then"""
    r = np.random.default_rng(7); c = np.zeros((H, W), bool)
    for senda in SENDAS:
        for (x0, y0), (x1, y1) in zip(senda, senda[1:]):
            n = max(abs(x1 - x0), abs(y1 - y0)); ancho = 2; lado = 0
            for i in range(n + 1):
                if i % 3 == 0: ancho = 2 + (r.random() < .12); lado = int(r.integers(-1, 1)) if 1 < i < n - 1 and r.random() < .6 else 0
                x = x0 + round((x1 - x0) * i / n); y = y0 + round((y1 - y0) * i / n); c[max(0, y + lado):y + lado + ancho, max(0, x + lado):x + lado + ancho] = True
    for x, y in FRONT: c[y:y + 2, x - 1:x + 2] = True
    return nd.binary_opening(c, np.ones((2, 2)))
WA = np.zeros((H, W), bool)
for (y0, y1), (x0, x1) in (((16, 17), (29, 32)), ((18, 19), (25, 33)), ((20, 21), (24, 31)), ((22, 23), (26, 29))): WA[y0:y1 + 1, x0:x1 + 1] = True
TREE = Q(21, 15)                                                       # the old tree's top left cell: 3 x 4, on a lawn of its own
OLD = np.zeros((H, W), bool); OLD[15:20, 20:25] = True
SIZE = dict(house=(5, 6), green=(5, 5), straw=(5, 4)); YARD = np.zeros((H, W), bool); BUILT = np.zeros((H, W), bool); PLACE = []
for k, (dx, dy) in HOMES:
    w, h = SIZE[k]; x0, y0 = dx - 1, dy - (h - 1 if k != 'green' else 3); PLACE.append((k, x0, y0)); BUILT[y0:y0 + h, x0:x0 + w] = True; YARD[y0 - 1:y0 + h + 1, x0 - 2:x0 + w + 2] = True
CLARO = np.zeros((H, W), bool); CLARO[2:9, 2:13] = True                # the clearing of the stones
CAM = camino() & ~nd.binary_dilation(WA, np.ones((3, 3)), 1) & ~BUILT & ~OLD; CAM = nd.binary_opening(CAM, np.ones((2, 2)))
OPEN = nd.binary_dilation(CAM, np.ones((3, 3)), 1) | YARD | nd.binary_dilation(WA, np.ones((3, 3)), 1) | CLARO | OLD
OPEN[:, :2] = False; OPEN[:, W - 2:] = False; OPEN[H - 3:] = False; OPEN[:2] &= nd.binary_dilation(CAM, np.ones((1, 3)))[:2]
cells_ = lambda M: {Q(x, y) for y, x in zip(*np.nonzero(M))}
open_ = cells_(OPEN) | {(x, y) for x in (20, 21) for y in range(-5, 0)}; sand = cells_(CAM); BEH = {}
area(sand, SAND, 103)
lake = cells_(WA)
for x, y in sorted(lake):
    w = lambda a, b: (x + a, y + b) in lake or (b > 0 and a == 0)
    n, e, o = w(0, -1), w(1, 0), w(-1, 0)
    i = 8 if not n and not o else 10 if not n and not e else 9 if not n else 16 if not o else 18 if not e else 32 if not w(-1, -1) else 25 if not w(1, -1) else 0
    ground[at(x, y)] = gs(17 if i or (x + 2 * y) % 3 == 0 else 238)
    if i: put(cover, x, y, shore(i))
    solid.add((x, y)); done.add((x, y)); water.add((x, y))
for x, y in sorted(lake):                                              # the near shore: a thin rim on the lawn below
    if (x, y + 1) in lake: continue
    g = ground[at(x, y + 1)]; c0, c1 = (3 if (x - 1, y) not in lake else 0), (13 if (x + 1, y) not in lake else 16)
    for k, col in enumerate(('#8b6252', '#b4835a', '#5ab494')): g[k, c0:c1] = hexv(col)
    done.add((x, y + 1))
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
def piece(S, rs): return np.block([[S[i] if i else np.full((16, 16), T) for i in r] for r in rs])
def trim(a, *more): return cut(a.copy(), BG | set(np.unique(GRASS)))
ART = dict(house=cut(join(ikb, [[662, 729 + 0, 730, 731, 662], R(736, 5), R(744, 5), R(752, 5), R(760, 5), R(768, 5)]), BG),
           green=trim(piece(S2, [R(640, 5), R(648, 5), R(656, 5), R(664, 5), [672, 0, 674, 675, 676]])),
           straw=trim(piece(S8, [[920, 921, 921, 921, 924], [928, 929, 929, 929, 932], R(936, 5), R(944, 5)])))
doors = []
for (k, x0, y0), (_, d) in zip(PLACE, HOMES):
    x, y = Q(x0, y0); obj(ART[k], x, y, 2 if k != 'straw' else 1, 2 if k != 'straw' else 1); doors.append(Q(*d)); shade(x + 5, y + 2, y + SIZE[k][1] - 1)
    if k == 'green': solid.discard((Q(*d)[0], Q(*d)[1] + 1))
old = piece(S8, [[784, 785, 786], [765, 766, 767], [773, 774, 775], [781, 782, 783]])
old = cut(old, BG | set(np.unique(GRASS)) | set(np.unique(S8[784][:4])) | {int(S8[781][0, 0]), int(S8[765][0, 0]), int(S8[773][15, 0]), int(S8[781][15, 0])})
for r in range(4):
    for c in range(3):
        x, y = TREE[0] + c, TREE[1] + r; b = old[r * 16:r * 16 + 16, c * 16:c * 16 + 16]
        put(over if r < 2 else cover, x, y, b)
        if r >= 2: solid.add((x, y)); done.add((x, y))
#BENCH#
free = lambda x, y: inside(x, y) and (cover[at(x, y)] == T).all() and (x, y) not in solid and (x, y) not in done and (x, y) not in sand and (x, y) in open_
def near(x, y, w=1, h=1, r=3):
    """the free spot nearest to the wished one, whole (GUIA_MAPEO.md: pieces are not placed blind)"""
    for d in range(r + 1):
        for dy in range(-d, d + 1):
            for dx in range(-d, d + 1):
                if max(abs(dx), abs(dy)) == d and all(free(x + dx + a, y + dy + b) for a in range(w) for b in range(-1, h)): return x + dx, y + dy
LOG = []
for sx, sy in ((21, 22), (20, 11), (30, 14)):                          # benches: by the pond, where the street opens, on the way to the straw cottage
    p = near(*Q(sx, sy), 2, 1)
    if not p: LOG.append(('banco', sx, sy)); continue
    for c in (0, 1): put(over, p[0] + c, p[1] - 1, bench[:16, c * 16:c * 16 + 16]); put(cover, p[0] + c, p[1], bench[16:, c * 16:c * 16 + 16]); solid.add((p[0] + c, p[1])); done.add((p[0] + c, p[1]))
def prop(i, sx, sy, S=ikb):
    p = near(*Q(sx, sy))
    if not p: LOG.append((i, sx, sy)); return
    put(cover, *p, cut(S(i))); solid.add(p); done.add(p)
SLIM_LOG = []; BUSH_LOG = []
_slim = slim
def slim(x, y): SLIM_LOG.append((x, y)); _slim(x, y)
rnd = np.random.default_rng(6)
for x, y in sorted(gaps, key=lambda p: p[1]):
    if rnd.random() < .72: slim(x, y)
    else: put(cover, x, y, cut(ikb(50))); solid.add((x, y)); BUSH_LOG.append((x, y))
for sx, sy in ((13, 10), (30, 8), (36, 13), (13, 19), (15, 27), (27, 25), (3, 12), (12, 6), (22, 6), (36, 20), (5, 22), (24, 13)):      # thin trees between the houses
    p = near(*Q(sx, sy), 1, 1, 2)
    if p: slim(*p); done.add(p)
for sx, sy in ((30, 3), (6, 19), (13, 14), (25, 10), (36, 12), (10, 27), (31, 29)):                                                # the way out's sign and one by each house
    p = near(*Q(sx, sy), 1, 1, 2)
    if p: obj(cut(join(ikb, [[67], [75]])), p[0], p[1] - 1, 1, 1); done.add(p)
    else: LOG.append(('cartel', sx, sy))
for sx, sy in ((4, 3), (10, 3), (3, 5), (11, 5), (7, 4)): prop(57, sx, sy)                                               # the ring of old stones and the flat ones in its middle
for sx, sy in ((12, 9), (22, 18), (26, 14), (16, 18), (35, 22), (3, 20), (20, 26), (33, 15)): prop(57, sx, sy)                       # rocks at the joints
for sx, sy in ((2, 14), (19, 10), (26, 6), (37, 9), (5, 24), (36, 26), (14, 12), (24, 16), (11, 21), (29, 13), (4, 5), (9, 5)): prop(50, sx, sy)      # bushes by the houses
FAM = [('r', 3, 4, 3, 1), ('o', 12, 15, 3, 1), ('b', 23, 18, 2, 1), ('r', 30, 15, 3, 1), ('o', 26, 26, 2, -1), ('w', 14, 24, 2, 1), ('b', 21, 9, 2, 1), ('r', 16, 9, 2, 1), ('o', 6, 20, 2, 1), ('w', 35, 12, 2, 1), ('b', 9, 3, 2, 1)]
for k, sx, sy, n, d in FAM:                                             # flowers in diagonal families of one color
    for i in range(n):
        p = Q(sx + i, sy + i * d)
        if free(*p) and (over[at(*p)] == T).all(): put(cover, *p, VAR[k][i % len(VAR[k])]); done.add(p)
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
seen = reach(Q(28, 1)); LILIES = set()
BEH = {**{d: 0x69 for d in doors}, (20, -5): NORTH_WARP, (21, -5): NORTH_WARP}
print('alcanza:', {k + str(i): Q(*f) in seen for i, ((k, _), f) in enumerate(zip(HOMES, FRONT))}, 'piedras', Q(7, 6) in seen, '| sin sitio', LOG)
if os.environ.get('EXPORTA'):                                           # Ikarus' pieces as pictures, for the other sketching system (tools/kuronia/valle)
    def guarda(n, a):
        a = np.asarray(a); o = np.zeros((*a.shape, 4), np.uint8); o[..., :3] = rgb(np.maximum(a, 0)); o[..., 3] = np.where(a == T, 0, 255)
        Image.fromarray(o, 'RGBA').save(f"{os.environ['EXPORTA']}/ik_{n}.png")
    for k, a in ART.items(): guarda(k, a)
    guarda('old_tree', old); guarda('bench', bench); guarda('sign', cut(join(ikb, [[67], [75]])))
