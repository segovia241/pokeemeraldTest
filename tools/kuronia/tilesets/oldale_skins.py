# skins.py : Oldale's layout (o6.pkl) drawn at pixel level with every nature and every family of buildings at hand.
import sys, pickle, io, contextlib, json
sys.path[:0] = ['/tmp/kt', '/home/claude/pokeemeraldTest/tools/kuronia']
import numpy as np, ik
from PIL import Image, ImageDraw, ImageFont
from emerald_map import load_tileset, read_blocks, draw as emdraw
P = '/tmp/dl/pack/GBA-Tileset-Patches/'; REPO = '/home/claude/pokeemeraldTest/'
SETS = dict(HG='HGSS Graphics Style Patch', MM='PokeMMO Updated Graphics Patch 2.6 (HGSS Tiles)', B8='PokeMMO 8-Bit Edition', GS='GS Chronicles Tilesets')
rgba = lambda im: im.convert('RGBA')
def cells(im, x, y, w=1, h=1): return rgba(im).crop((x * 16, y * 16, (x + w) * 16, (y + h) * 16))
class Sheet:
    def __init__(s, im): s.im = rgba(im)
    def __call__(s, i): return cells(s.im, i % 8, i // 8)
    def join(s, rows):
        o = Image.new('RGBA', (16 * max(map(len, rows)), 16 * len(rows)))
        for y, r in enumerate(rows):
            for x, i in enumerate(r):
                if i is not None: o.paste(s(i), (x * 16, y * 16))
        return o
def key(im, *grounds, extra=()):
    """im without its ground: what the outside reaches through colours found in the ground samples."""
    a = np.array(rgba(im)); cols = {tuple(c[:3]) for g in grounds for c in np.array(rgba(g)).reshape(-1, 4)} | set(extra); h, w = a.shape[:2]
    same = np.array([[tuple(a[y, x, :3]) in cols for x in range(w)] for y in range(h)]); out = np.zeros((h, w), bool)
    todo = [(y, x) for y in range(h) for x in range(w) if (y in (0, h - 1) or x in (0, w - 1)) and same[y, x]]
    for p in todo: out[p] = True
    while todo:
        y, x = todo.pop()
        for b, c in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= b < h and 0 <= c < w and same[b, c] and not out[b, c]: out[b, c] = True; todo.append((b, c))
    a[out] = 0; return Image.fromarray(a)
rim = lambda im: {tuple(np.array(im)[y, x, :3]) for y in (0, 1, 14, 15) for x in (0, 1, 14, 15) if np.array(im)[y, x, :3].min() > 170}
S = {k: Sheet(Image.open(P + v + '/blocks/General.png')) for k, v in SETS.items()}
def ikset(n):
    with contextlib.redirect_stdout(io.StringIO()): B = ik.build(n)
    im = Image.new('RGB', (128, (max(B) // 8 + 1) * 16))
    for i, b in B.items(): im.paste(b, (i % 8 * 16, i // 8 * 16))
    return Sheet(im)
FR = Sheet(Image.open('/tmp/kt/fr_g.png')); EM = Sheet(Image.open('/tmp/kt/em_g.png'))
O = pickle.load(open('/tmp/kt/o6.pkl', 'rb')); TREES = sorted(O['corners_']); H, W = O['grid'].shape; OX, OY = 8, 5
# --- ground --------------------------------------------------------------
def auto(sh, ids, full, grass):
    f, g = (np.array(sh(i))[..., :3].reshape(-1, 3).mean(0) for i in (full, grass)); tab = {}
    for i in ids:
        a = np.array(sh(i))[..., :3].astype(float); k = tuple(bool(np.abs(a[y:y + 4, x:x + 4].reshape(-1, 3).mean(0) - f).sum() < np.abs(a[y:y + 4, x:x + 4].reshape(-1, 3).mean(0) - g).sum()) for y, x in ((0, 0), (0, 12), (12, 0), (12, 12))); tab.setdefault(k, i)
    tab[(True,) * 4] = full
    def tile(k):
        if k in tab: return sh(tab[k])
        o = Image.new('RGBA', (16, 16))                     # quarter by quarter, from the piece that agrees best there
        for q in range(4):
            best = max(tab, key=lambda t: 4 * (t[q] == k[q]) + 2 * (t[q ^ 1] == k[q ^ 1]) + 2 * (t[q ^ 2] == k[q ^ 2]) + (t[q ^ 3] == k[q ^ 3])); x, y = q % 2 * 8, q // 2 * 8; o.paste(sh(tab[best]).crop((x, y, x + 8, y + 8)), (x, y))
        return o
    return tile
sand = O['sand']; on = lambda x, y: (x, y) in sand or not (-OX <= x < W - OX and -OY <= y < H - OY)
def ground(grass, tile, tufts):
    im = Image.new('RGBA', (W * 16, H * 16)); r = np.random.default_rng(9); vert = lambda x, y: all(on(x + a, y + b) for a in (-1, 0) for b in (-1, 0))
    for y in range(-OY, H - OY):
        for x in range(-OX, W - OX):
            p = ((x + OX) * 16, (y + OY) * 16); im.paste(grass(x, y), p); k = tuple(vert(x + a, y + b) for b in (0, 1) for a in (0, 1)); v = r.random()
            if any(k): im.alpha_composite(tile(k), p)
            elif tufts and (x, y) in O['open_'] and v < .45: im.alpha_composite(tufts[int(v * 100) % len(tufts)], p)
    return im
NOOM = '/home/claude/segovia241/NoomEngine/_templates/project_base/graphics/tiles3d/teselia/'; tes = lambda n: rgba(Image.open(NOOM + n + '.png'))
# --- natures: ground, tree (picture, pixels it rises above its 2 cells), thin tree, bush, rock, sign, flowers ---
def mmtree(sh, g):
    top = key(sh.join([[20, 21]]), g, sh(36), sh(37)); t = key(sh.join([[20, 21], [28, 29], [36, 37]]), g); t.paste(top.crop((0, 0, 32, 9)), (0, 0)); return t
def ring(sh, r3):                                      # a path of whole cells: the piece by its four sides
    def tile(x, y):
        n, s_, w, e = on(x, y - 1), on(x, y + 1), on(x - 1, y), on(x + 1, y); return sh(r3[0 if not n else 2 if not s_ else 1][0 if not w else 2 if not e else 1])
    return tile
KZ = rgba(Image.open('/tmp/kt/kz.png'))                  # the sheet the user sent on 23 December
def kz(x, y, w, h, shadow=0):
    c = KZ.crop((x - shadow, y, x + w + shadow, y + h + shadow)); a = np.array(c)
    if not shadow: a[a[..., 3] < 200] = 0
    return Image.fromarray(a)
class KS:
    def __call__(s, i): return KZ.crop((i % 140 * 16, i // 140 * 16, i % 140 * 16 + 16, i // 140 * 16 + 16))
KTREE = dict(K1=(22, 3, 36, 41), K2=(884, 3, 40, 44), K3=(1628, 107, 40, 53)); KBIG = dict(K1=(1172, 67, 56, 60), K2=(21, 64, 53, 62), K3=(1628, 107, 40, 53))
LAWN = None; VR = {}; OVR = {}; EXTRA = []
def rounded(im, c, q, r_out=7, r_in=6):
    """Teselia's path with its corners rounded: the shape cut by circles, the border drawn again from its own five colours."""
    from scipy.ndimage import distance_transform_edt as dist
    a = np.array(im); M = np.zeros((H * 16, W * 16), bool); C = np.zeros_like(M); t = np.arange(16) + .5; YY, XX = np.meshgrid(t, t, indexing='ij')
    for y in range(-OY, H - OY):
        for x in range(-OX, W - OX): M[(y + OY) * 16:(y + OY) * 16 + 16, (x + OX) * 16:(x + OX) * 16 + 16] = on(x, y)
    for y in range(-OY, H - OY):
        for x in range(-OX, W - OX):
            py_, px_ = (y + OY) * 16, (x + OX) * 16
            for dx in (-1, 1):
                for dy in (-1, 1):
                    s_, u, v, w = on(x, y), on(x + dx, y), on(x, y + dy), on(x + dx, y + dy); X = XX if dx < 0 else 16 - XX; Y = YY if dy < 0 else 16 - YY
                    if s_ and not u and not v: r = r_out
                    elif not s_ and u and v and w: r = r_in
                    else: continue
                    M[py_:py_ + 16, px_:px_ + 16][(X < r) & (Y < r) & ((X - r) ** 2 + (Y - r) ** 2 > r * r)] = not s_
                    cx, cy = px_ + (0 if dx < 0 else 16), py_ + (0 if dy < 0 else 16); C[max(cy - 12, 0):cy + 12, max(cx - 12, 0):cx + 12] = True
    d = np.ceil(dist(np.pad(M, 1, mode='edge'))[1:-1, 1:-1] - .5).astype(int); d[M] = np.maximum(d[M], 1); prof = [(140, 206, 107), (123, 181, 107), (198, 181, 107), (206, 189, 123), (231, 214, 140)]
    sand_ = np.tile(np.array(c)[..., :3], (H, W, 1)); lawn = np.zeros_like(sand_)
    for y in range(H):
        for x in range(W): lawn[y * 16:y * 16 + 16, x * 16:x * 16 + 16] = np.array(rgba(q(x, y)))[..., :3]
    for k in range(0, 7): m = C & (d == k if k < 6 else d >= 6); a[m, :3] = lawn[m] if k == 0 else prof[k - 1] if k < 6 else sand_[m]
    return Image.fromarray(a)
def kground(v):
    """The lawns of the user's sheet: (edge, tufts, colour change)."""
    edge, tf, tone = v; ks = KS(); i = lambda x, y: y * 140 + x; sand_ = ks(i(2, 16))
    class Over:                                              # rings with a hole: the sand goes under
        def __call__(s, k): c = sand_.copy(); c.alpha_composite(ks(k)); return c
    if edge == 'tes': N = nature('TE'); g_ = blob47(*N[0]); return rounded(g_, N[0][1], N[0][0]) if tf == 'red' else g_
    x0, gi = dict(liso=(1, i(1, 20)), roto=(7, i(1, 20)), oliva=(10, i(15, 20)))[edge]; sh = Over()
    T = auto(sh, [i(x, y) for y in (15, 16, 17) for x in range(x0, x0 + 3) if (x, y) != (x0 + 1, 16)] + [i(x, y) for y in (18, 19) for x in (x0, x0 + 1)], i(2, 16), gi); g = ks(gi)
    TF = dict(no=[], mata=[(20, 22), (5, 21), (20, 22), (20, 22)], trebol=[(10, 20), (10, 21), (20, 22)], oliva=[(13, 20), (13, 20), (7, 23), (14, 20)])[tf]
    im = ground(lambda x, y: g, T, [ks(i(*q)) for q in TF])
    if tone:
        a = np.array(im).astype(float); m = (a[..., 1] > a[..., 0] + 8) & (a[..., 1] > a[..., 2] + 8); a[m, :3] = np.clip(a[m, :3] * tone[0] + tone[1], 0, 255); im = Image.fromarray(a.astype(np.uint8))
    return im
def vr_trees():
    """Littleroot's own trees, as remaster.py cuts them: the big one (alone / with another below it) and the thin one."""
    gs = S['GS']; g = gs(1); dark = [Image.new('RGB', (16, 16), c) for c in ('#5acd83', '#4ab47b', '#41a462', '#31945a', '#297b5a')]
    grass = {tuple(c[:3]) for c in np.array(g).reshape(-1, 4)}; I = ikset(1)
    def one(below):
        o = Image.new('RGBA', (64, 48)); o.paste(key(gs.join([[19, 20], [27, 28]]), g), (16, 0)); foot = gs.join([[52, 44]] if below else [[35, 36]])
        if below: a = np.array(foot); m = np.array([[tuple(v[:3]) in grass for v in q] for q in a]); a[m] = (49, 148, 90, 255); foot = Image.fromarray(a)
        else: foot = key(foot, g, *dark)
        o.paste(foot, (16, 32)); o.paste(key(gs(12), g), (0, 16)); o.paste(key(gs(11), g), (48, 16)); return o
    def soft(im):                                            # the foot's teal shadow, in the green of Teselia's lawn
        a = np.array(im); q = a.astype(int); m = (q[..., 3] > 0) & (q[..., 2] > q[..., 0] + 40) & (q[..., 1] > 95); m[:28] = False; a[m, :3] = (104, 176, 92); return Image.fromarray(a)
    return soft(one(False)), one(True), key(I.join([[19], [27], [35]]), g, I(0), I(1))
def nature(n):
    if n == 'KV': N = list(nature('K3')); N[1], VR['below'], N[2] = vr_trees(); I = ikset(1); N[4] = key(I(57), I(0), I(1)); return tuple(N)
    if n[0] == 'K':
        sh = KS(); i = lambda x, y: y * 140 + x; T = auto(sh, [i(x, y) for y in (15, 16, 17) for x in (1, 2, 3)] + [i(x, y) for y in (18, 19) for x in (1, 2)], i(2, 16), i(1, 20)); g = sh(i(1, 20))
        thin = kz(1743, 124, 16, 36, 2) if n == 'K3' else kz(241, 194, 14, 30, 2)
        gd = kground(LAWN) if LAWN else ground(lambda x, y: g, T, [])
        return gd, kz(*KTREE[n], 5), thin, kz(48, 320, 16, 16), kz(896, 1008, 16, 16), kz(1409, 880, 14, 15), 'kz'
    if n == 'FR':
        sh = FR; g = sh(1); T = auto(sh, [211, 212, 213, 219, 220, 221, 227, 228, 229], 220, 1); e = (sh(1), sh(8), sh(9))
        return ground(lambda x, y: g, T, []), key(sh.join([[14, 15], [30, 31], [38, 39]]), *e), key(sh.join([[18], [34]]), *e), key(sh(5), *e), key(sh(159), *e, sh(220)), key(sh(3), *e), 'fr'
    if n == 'HG':
        sh = S['HG']; g = sh(1); T = auto(sh, [69, 70, 71, 77, 78, 79, 85, 86, 87, 60, 68, 76, 84], 78, 1)
        return ground(lambda x, y: g, T, []), key(sh.join([[14, 15], [30, 31], [38, 39]]), g, sh(1), sh(9) if 0 else g), key(S['MM'].join([[27], [35]]), S['MM'](1), g), key(S['MM'](5), S['MM'](1), g), key(sh(56), g, extra=rim(sh(56))), key(sh(3), g), 'hg'
    if n == 'MM':
        sh = S['MM']; g = sh(1); T = auto(sh, [211, 212, 213, 219, 220, 221, 227, 228, 229], 220, 1)
        return ground(lambda x, y: g, T, []), mmtree(sh, g), key(sh.join([[27], [35]]), g), key(sh(5), g), key(S['HG'](56), g, extra=rim(S['HG'](56))), key(sh(3), g), 'mm'
    if n == 'EM':
        sh = EM; g = sh(1); e = (sh(1), sh(2)); t_ = ring(sh, [[280, 281, 282], [288, 289, 290], [296, 297, 298]])
        return ground(lambda x, y: t_(x, y) if on(x, y) else g, lambda k: Image.new('RGBA', (16, 16)), []), key(sh.join([[30, 31], [38, 39]]), *e), key(sh(37), *e), key(sh(37), *e), key(FR(159), FR(1), FR(8), FR(220)), key(sh(3), *e), 'em'
    if n in ('TE', 'TP'):
        w_ = 'camino' if n == 'TE' else 'camino_de_piedra'; b = tes(w_ + '_borde47'); c = tes(w_)
        gr = tes('hierba'); q = lambda x, y: gr.crop((x % 4 * 16, y % 4 * 16, x % 4 * 16 + 16, y % 4 * 16 + 16))
        t = tes('arbol'); r = tes('roca_grande').resize((18, 18), Image.LANCZOS)
        rk = Image.new('RGBA', (16, 16)); rr = tes('roca_grande').resize((16, 16), 0); rk.alpha_composite(rr)
        bu = tes('arbusto').resize((18, 18), 0).crop((1, 1, 17, 17)); return (q, c, b), t, tes('pino'), bu, rk, tes('cartel').resize((16, 16), 0), 'te'
    if n == 'B8':
        sh = S['B8']; g = sh(8); lit = cells(Image.open(P + SETS['B8'] + '/previews/ViridianCity.png'), 40, 20)
        return ground(lambda x, y: lit if (x, y) in O['open_'] and (x, y) in sand or on(x, y) else g, lambda k: Image.new('RGBA', (16, 16)), []), sh(18), sh(18), sh(18), key(sh(18), g), key(sh(2), g), 'b8'
def blob47(q, c, b):
    """Teselia's path: 47-piece border sheet, 8 to a row of 16 pixels; the piece is chosen by its own transparent corners and sides."""
    im = Image.new('RGBA', (W * 16, H * 16)); P_ = [b.crop((x * 16, y * 16, x * 16 + 16, y * 16 + 16)) for y in range(6) for x in range(8)]
    probe = [(0, 0), (8, 0), (15, 0), (0, 8), (15, 8), (0, 15), (8, 15), (15, 15)]; sig = []
    for p in P_:
        a = np.array(p).astype(int); sig.append(tuple(bool(a[y, x, 3] < 128 or a[y, x, 0] >= a[y, x, 1]) for x, y in probe))
    for y in range(-OY, H - OY):
        for x in range(-OX, W - OX):
            at = ((x + OX) * 16, (y + OY) * 16); im.paste(q(x + OX, y + OY), at)
            if on(x, y):
                n = lambda a, d: on(x + a, y + d); k = (n(-1, 0) and n(0, -1) and n(-1, -1), n(0, -1), n(1, 0) and n(0, -1) and n(1, -1), n(-1, 0), n(1, 0), n(-1, 0) and n(0, 1) and n(-1, 1), n(0, 1), n(1, 0) and n(0, 1) and n(1, 1))
                best = max(range(48), key=lambda i: sum(u == v for u, v in zip(sig[i], k))); im.paste(c, at); im.alpha_composite(P_[best], at)
    return im
# --- families of buildings: picture, door column, for green cottage / ochre cottage / Center / Mart ---
HV, HM, V8 = (rgba(Image.open(P + SETS[a] + '/previews/' + b + '.png')) for a, b in (('HG', 'ViridianCity'), ('HG', 'VermilionCity'), ('B8', 'ViridianCity')))
og = Image.open(REPO + 'data/layouts/layouts.json') if 0 else None
blk = np.frombuffer(open('/tmp/kt/old_em.bin', 'rb').read(), '<u2').reshape(20, 20); OL = rgba(emdraw(blk, load_tileset(REPO + 'data/tilesets/primary/general'), load_tileset(REPO + 'data/tilesets/secondary/petalburg')))
R = lambda a, n: list(range(a, a + n))
def family(n):
    if n == 'FR':
        T = lambda f: rgba(Image.open(f'/tmp/kt/tn_{f}.png')); v, a = T('ViridianCity'), T('PalletTown'); g = (FR(1), FR(8), cells(v, 30, 20), cells(v, 31, 21), cells(v, 23, 24), cells(v, 29, 24), cells(a, 4, 5), cells(a, 3, 3), cells(v, 25, 19), cells(v, 23, 17), FR(204), FR(203), FR(196), FR(198), FR(212), FR(210), FR(359), FR(366))
        return [(key(cells(v, 24, 15, 5, 5), *g), 1), (key(cells(a, 5, 3, 5, 5), *g), 1), (key(cells(v, 24, 22, 5, 5), *g), 2), (key(cells(v, 34, 16, 4, 4), *g), 2)]
    if n in ('HG', 'HV'):
        g = S['HG'](1); br = [cells(HM, x, y) for x, y in ((12, 22), (13, 22), (14, 23), (15, 20), (10, 23), (11, 8), (10, 8))]
        o1 = key(cells(HM, 9, 2, 4, 5), *br); gr = key(cells(HV, 41, 16, 4, 5), g); c = key(cells(HV, 38, 32, 5, 7), g, S['HG'](78), S['HG'](69), S['HG'](70), S['HG'](77), *[cells(HV, x, y) for x in (36, 37, 43) for y in range(31, 40)]); m = key(cells(HV, 49, 24, 4, 6), g)
        return [(o1, 1), (o1, 1), (c, 2), (m, 1)] if n == 'HG' else [(gr, 1), (gr, 1), (c, 2), (m, 1)]
    if n in ('HP', 'HF', 'HC', 'HW', 'HL'):                 # other towns of the HGSS pack; Center and Mart are the same everywhere
        T = lambda f: rgba(Image.open(P + SETS['HG'] + '/previews/' + f + '.png')); g = S['HG'](1); _, _, c, m = family('HG'); k = lambda im, b, *gr: key(cells(im, *b), g, *[cells(im, *q) for q in gr])
        if n == 'HP':
            im = T('PalletTown'); a = np.array(cells(im, 5, 5, 7, 8)); a[96:, :16] = np.array(cells(im, 5, 13).resize((16, 32), 0)); a = Image.fromarray(a); h = key(a, g, cells(im, 5, 5), cells(im, 4, 9), cells(im, 11, 5), cells(im, 12, 9), cells(im, 5, 13), cells(im, 12, 11), cells(im, 12, 12), cells(im, 12, 6), cells(im, 12, 7)); h1 = h2 = (h, 2)
        if n == 'HF': im = T('FuchsiaCity'); w = [(45, 34), (44, 33), (40, 33), (45, 33), (36, 34), (45, 35)]; h1 = (k(im, (41, 34, 4, 6), *w), 1); h2 = (k(im, (37, 34, 4, 6), *w), 1)
        if n == 'HF':                                       # the walls' shadow on the grass goes too, and the ledge behind the cream house
            sh_ = lambda x, y: {tuple(np.array(im)[y * 16 + j, x * 16 + i, :3]) for i in (0, 1) for j in range(16)}
            z = np.array(cells(im, 37, 34, 4, 6)); z[:16, 38:] = np.array(g)[0, 0]; G = [cells(im, *q) for q in w]
            h1 = (key(cells(im, 41, 34, 4, 6), g, *G, extra=sh_(41, 38) | sh_(41, 39)), 1); h2 = (key(Image.fromarray(z), g, *G, extra=sh_(41, 38) | sh_(41, 39)), 1)
        if n == 'HC': im = T('CeruleanCity'); h1 = h2 = (k(im, (38, 20, 4, 6), (37, 22), (37, 24)), 1)
        if n == 'HW': im = T('PewterCity'); h1 = h2 = (k(im, (41, 13, 4, 6), (39, 12), (40, 13), (45, 13), (45, 14), (40, 14), (40, 15), (45, 15), (45, 16), (45, 17), (45, 18), (43, 19), (41, 12), (42, 12)), 1)
        if n == 'HL': im = T('LavenderTown'); h1 = h2 = (k(im, (10, 14, 4, 5), (9, 14), (9, 15), (9, 16), (9, 17), (14, 14), (14, 16), (14, 18), (14, 17), (12, 13)), 1)
        return [h1, h2, c, m]
    if n[0] == 'K':                                          # box on the sheet, door from the left
        c1, m1 = ((561, 1090, 78, 94), 38), ((660, 1104, 66, 80), 19); c2, m2 = ((929, 1112, 78, 72), 39), ((1024, 1113, 64, 71), 24); c3, m3 = ((1280, 1103, 80, 84), 39), ((1377, 1124, 62, 63), 26)
        l = dict(KA=[((548, 1245, 70, 83), 17), ((548, 1389, 70, 83), 17), c1, m1], KB=[((765, 1246, 70, 82), 27), ((961, 1253, 62, 75), 22), c1, m1], KC=[((1152, 1230, 64, 98), 24), ((1232, 1241, 64, 86), 24), c2, m2], KD=[((1481, 1236, 78, 92), 29), ((1760, 1393, 64, 81), 24), c3, m3], KE=[((548, 1245, 70, 83), 17), ((548, 1389, 70, 83), 17), c3, m3])[n]
        return [(kz(*b), ('c', d)) for b, d in l]
    if n in ('BO', 'BE'):                                    # Black 2 / White 2, from NoomEngine's models; the shop is the house with the open front
        import bwh
        def B(m, d, box):
            b = bwh.render([m]); x0, y0, x1, y1 = box
            if d: q = bwh.render([d]).resize((x1 - x0, y1 - y0), Image.LANCZOS); b.alpha_composite(q, (x0, y0))
            return b, ('c', (x0 + x1) // 2)
        pc = B('mobiliario/pc_01', 'puertas/door_pc', (32, 59, 51, 77)); shop = B('compartidos/t06_house_04', None, (16, 50, 42, 66))
        if n == 'BO': return [B('compartidos/t06_house_01', 'puertas/door_normal02', (20, 58, 34, 72)), B('compartidos/t06_house_02', 'puertas/door_normal02', (23, 40, 38, 52)), pc, shop]
        return [B('aspertia_city/c12_build_01', 'puertas/door_c12_01', (14, 57, 28, 70)), B('aspertia_city/c12_house_01', 'puertas/door_normal01', (25, 69, 39, 83)), pc, shop]
    if n in ('EM', 'EV'):
        e = (EM(1), EM(2)); T = lambda f: rgba(Image.open(f'/tmp/kt/tn_{f}.png')); pb, vt = T('PetalburgCity'), T('VerdanturfTown'); pale = [cells(OL, x, y) for x, y in ((10, 11), (9, 12), (11, 12), (12, 17), (9, 9))]
        c = lambda x, y: key(cells(OL, x, y, 4, 4), *e, *pale); pc, mt = (c(5, 13), 1), (c(13, 3), 1)
        if n == 'EM': return [(key(cells(pb, 5, 2, 5, 4), *e, *pale), 2), (key(cells(pb, 9, 16, 4, 4), *e, *pale), 1), pc, mt]
        vg = [cells(vt, x, y) for x, y in ((5, 10), (6, 15), (7, 9), (13, 12), (14, 13), (3, 10), (9, 15), (2, 15))]
        return [(key(cells(vt, 8, 11, 5, 4), *vg), 2), (key(cells(vt, 0, 11, 4, 4), *vg), 1), pc, mt]
    if n == 'B8':
        lit = cells(V8, 40, 20); g = S['B8'](8); k = lambda x, y, w, h: cells(V8, x, y, w, h); return [(k(24, 9, 5, 3), 1), (k(24, 16, 5, 3), 1), (k(24, 23, 5, 4), 3), (k(34, 17, 4, 3), 2)]
DOOR = [(15, 5), (2, 16), (15, 14), (5, 5)]          # door column, last row of each building's slot
PLAN = open('/tmp/kt/oldale.py').read(); ns = {}; exec(PLAN[:PLAN.index('# ---- Oldale Town')], ns)
ids = lambda k: ns['PROPS'][k]
def from555(b): return Image.fromarray(np.stack([(b & 31) * 255 // 31, (b >> 5 & 31) * 255 // 31, (b >> 10 & 31) * 255 // 31, (b != -1) * 255], -1).astype(np.uint8))
O['bench_'] = from555(O['benchraw']); O['bush_'] = O['bushes_'] + [p for p in ids(50) if p in O['solid']]
def flower_set(kind):
    if kind == 'gs':
        g = S['GS'](1); return {k: None for k in 'obrw'}
    if kind in ('hg', 'mm'): sh = S['HG']; f = key(sh(413), sh(1)); w = key(S['MM'](4), S['MM'](1)); return dict(o=w, b=w, r=w, w=w) if kind == 'mm' else dict(o=f, b=f, r=f, w=f)
    if kind == 'kz': f = kz(176, 336, 16, 16); q = kz(192, 336, 16, 16); v = kz(192, 352, 16, 16); return dict(w=f, o=q, r=q, b=v)
    if kind == 'fr': f = key(FR(4), FR(1), FR(8)); return dict(o=f, b=f, r=f, w=f)
    if kind == 'em': f = key(EM(4), EM(1)); return dict(o=f, b=f, r=f, w=f)
    if kind == 'te': f = tes('flores_capa0').crop((0, 0, 16, 16)); p = tes('flores_rosas').resize((16, 16), Image.LANCZOS); q = tes('flores_rosas').resize((16, 16), 0); return dict(o=f, w=f, b=q, r=q)
    f = S['B8'](4); return dict(o=f, b=f, r=f, w=f)
T_ = -1
def town(nat, fam, people=False):
    N = nature(nat); gd, tree, thin, bush, rock, sign, fk = N; im = blob47(*gd) if nat in ('TE', 'TP') else gd; L = []; tn = OVR.get('tone', {}); idn = lambda b: b
    if tn: im = tn['ground'](im); tree, thin, bush = tn['tree'](tree), tn['tree'](thin), tn['bush'](bush); VR['below'] = tn['tree'](VR['below']); px = lambda x: (x + OX) * 16; py = lambda y: (y + OY) * 16
    corner = {(x, y) for x, y in O['wood'] if (x + 1, y) in O['wood'] and (x + 1, y + 1) in O['wood']}
    trees = [p for p in TREES]
    if nat == 'B8':
        for x, y in O['wood']: L.append((y, 0, thin, px(x), py(y)))
    else:
        for x, y in trees: L.append((y + 1, 0, OVR['tree'].get((x, y))) + (px(x) + 16 - 24, py(y + 2) - 48)) if (x, y) in OVR.get('tree', ()) else L.append((y + 1, 0, VR['below'] if nat == 'KV' and (x, y + 2) in TREES else tree, px(x) + 16 - tree.width // 2, py(y + 2) - tree.height + (4 if nat in ('TE', 'TP') or nat[0] == 'K' and nat != 'KV' else 0)))
    for x, y in [p for p in O['slims_'] if p not in OVR.get('clear', ())] + OVR.get('slims', []): L.append((y, 1, thin, px(x) + 8 - thin.width // 2, py(y + 1) - thin.height))
    for x, y in [p for p in O['bush_'] if p not in OVR.get('clear', ())]: L.append((y, 1, bush, px(x), py(y)))
    for x, y in [p for p in ids(57) if p not in OVR.get('clear', ())]: L.append((y, 1, rock, px(x), py(y))) if (x, y) in O['solid'] else None
    for x, y in OVR.get('signs', ns['SIGNS']): L.append((y, 1, sign, px(x), py(y + 1) - sign.height))
    fs = {k: tn.get('flower', idn)(v) for k, v in flower_set(fk).items()}
    for k, l in ns['BEDS'].items():
        for x, y, v in l:
            if (x, y) in O['solid'] or (x, y) in sand or (x, y) in OVR.get('clear', ()): continue
            if fk == 'gs':
                b = O['cover'][py(y):py(y) + 16, px(x):px(x) + 16]
                if (b == T_).all(): continue
                f = np.zeros((16, 16, 4), np.uint8); f[..., 0] = (b & 31) * 255 // 31; f[..., 1] = (b >> 5 & 31) * 255 // 31; f[..., 2] = (b >> 10 & 31) * 255 // 31; f[..., 3] = (b != T_) * 255; im.alpha_composite(Image.fromarray(f), (px(x), py(y)))
            else: im.alpha_composite(fs[k], (px(x), py(y)))
    for (b, dc), (x, y) in zip(family(fam), DOOR):
        if tn: im = tn['shadow'](im, b, px(x) + 8 - dc[1], py(y + 1) - b.height)
        L.append((y, 2, b, px(x) + 8 - dc[1] if isinstance(dc, tuple) else px(x - dc), py(y + 1) - b.height))
    if nat == 'B8': old = S['B8'].join([[18, 18, 18], [18, 18, 18]])
    else: old = kz(*KBIG[nat], 5) if nat[0] == 'K' and nat != 'KV' else tree
    old = OVR.get('amber', old)
    L.append((11, 1, old, px(8) + 24 - old.width // 2, py(12) - old.height))
    t2 = OVR['amber'] if 'amber' in OVR else KZ.crop((1456, 0, 1504, 48)) if nat[0] == 'K' and nat != 'KV' else tree
    if nat != 'B8': L.append((4, 1, t2, px(7) + 24 - t2.width // 2, py(5) - t2.height))
    bench = KZ.crop((80, 210, 112, 226)) if nat[0] == 'K' else O['bench_']
    if nat != 'B8':
        for x, y in OVR.get('logs', ((2, 9), (15, 9))[:1 if fam in ('KA', 'KB') else 2]): L.append((y, 1, bench, px(x), py(y + 1) - (32 if nat[0] != 'K' else bench.height)))
    for b, x, y in OVR.get('props', ()): L.append((y, 1, b, px(x), py(y + 1) - b.height))
    for k, x, y in OVR.get('beds', ()): im.alpha_composite(bush if k == 'f' else fs[k], (px(x), py(y)))
    L += [(y, 1.5, b, px(x) + 8 - b.width // 2, py(y + 1) - b.height - 1) for b, x, y in EXTRA]
    for _, _, b, x, y in sorted(L, key=lambda q: (q[0], q[1])):
        c = Image.new('RGBA', im.size); c.paste(b, (x, y)); im = Image.alpha_composite(im, c)
    return im.convert('RGB').crop((5 * 16, 2 * 16, 30 * 16, 27 * 16))
