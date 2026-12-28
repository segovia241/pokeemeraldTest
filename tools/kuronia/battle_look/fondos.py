"""Battle backgrounds for the GBA out of the Platinum sheet Noom sent (ripped by Sunday-Domeko; the bases also in Tsuka's HGSS sheet).

fondo(name, hour) gives the 240x128 picture above the message band with both bases, brought to what the game can show:
15-bit colours, and three palettes of 15 of which each 8x8 tile uses one."""
import os
import numpy as np
from scipy import ndimage as nd
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)) + '/'
S = Image.open(AQUI + 'platinum_backgrounds.png').convert('RGB')
FILAS = ('campo', 'mar', 'ciudad', 'bosque', 'roca', 'nieve', 'interior', 'cueva', 'aaron', 'lucian', 'torre', 'castillo')     # rows of the sheet; three columns each
BASES = ('hierba', 'agua', 'camino', 'hielo', 'rocas', 'nieve', 'arena', 'barro', 'charcos', 'cueva')                       # day, afternoon, night; from 'cueva' on, three different ones
ARRIBA, RIVAL, MIO = 24, (176, 64), 62                       # the row the picture starts at, the centre of the foe's base, that of the player's
def cielo(n, h): x, y = 256 * h, 16 + 168 * FILAS.index(n); return S.crop((x + 8, y + ARRIBA, x + 248, y + ARRIBA + 128))
def base(n, h):
    """the two bases with their paper cut out"""
    x, y = 768 + 256 * h, 96 * BASES.index(n); out = []
    for c in ((x, y + 17, x + 256, y + 62), (x, y + 62, x + 256, y + 96)):
        a = np.array(S.crop(c)); m = (a > 250).all(2); L, k = nd.label(m); borde = set(L[0]) | set(L[:, 0]) | set(L[:, -1]) - {0}
        fuera = np.isin(L, list(borde - {0}));
        ys, xs = np.where(~fuera); q = np.dstack([a, np.where(fuera, 0, 255).astype(np.uint8)]); out.append(Image.fromarray(q[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA'))
    return out
def km(c, w, k, r, n=12):
    """weighted k-means of colours"""
    u, i = np.unique(c, axis=0, return_inverse=True); ww = np.bincount(i.ravel(), w); u = u.astype(float)
    if len(u) <= k: return u
    m = [u[ww.argmax()]]
    for _ in range(k - 1): d = ((u[:, None] - np.array(m)[None]) ** 2).sum(2).min(1); m.append(u[(d * np.sqrt(ww)).argmax()])
    m = np.array(m)
    for _ in range(n):
        q = ((u[:, None] - m[None]) ** 2).sum(2).argmin(1)
        for j in range(k):
            if (q == j).any(): m[j] = np.average(u[q == j], axis=0, weights=ww[q == j])
    return m
def ajusta(im, pals=3):
    """im -> (tiles of indices from 1, palette of each tile, the palettes in 5 bits): the best of three starts"""
    a = np.array(im.convert('RGB')) >> 3; H, W = a.shape[0] // 8, a.shape[1] // 8; t = a.reshape(H, 8, W, 8, 3).swapaxes(1, 2).reshape(-1, 64, 3); r = np.random.default_rng(1); best = None
    for sem in range(3):
        g = np.minimum((np.arange(len(t)) // W * pals) // H, pals - 1) if sem == 0 else km(t.mean(1).round().astype(int), np.ones(len(t)), pals, r)
        if sem: g = ((t.mean(1)[:, None] - g[None]) ** 2).sum(2).argmin(1)
        for _ in range(8):
            P = [np.round(km(t[g == j].reshape(-1, 3), np.ones((g == j).sum() * 64), 15, r)) if (g == j).any() else np.zeros((1, 3)) for j in range(pals)]
            D = np.stack([((t[:, :, None].astype(float) - p[None, None]) ** 2).sum(3).min(2).sum(1) for p in P], 1); g2 = D.argmin(1)
            if (g2 == g).all(): break
            g = g2
        e = D.min(1).sum()
        if best is None or e < best[0]: best = (e, g, P)
    e, g, P = best; o = np.stack([((t[i][:, None] - P[j][None]) ** 2).sum(2).argmin(1) + 1 for i, j in enumerate(g)]).reshape(-1, 8, 8).astype(np.uint8); ajusta.error = np.sqrt(e / a[..., 0].size) * 8
    return o, g, P
def gba(im):
    """im -> (picture as the game shows it, mean error)"""
    o, g, P = ajusta(im); H, W = im.height // 8, im.width // 8; q = np.stack([P[j][o[i] - 1] for i, j in enumerate(g)]).reshape(H, W, 8, 8, 3).swapaxes(1, 2).reshape(H * 8, W * 8, 3).astype(np.uint8)
    return Image.fromarray(q << 3 | q >> 2), ajusta.error
def fondo(n, b, h=0, hb=None, real=True):
    im = cielo(n, h).convert('RGBA'); f, m = base(b, h if hb is None else hb); im.alpha_composite(f, (RIVAL[0] - f.width // 2, RIVAL[1] - f.height // 2)); x = MIO - m.width // 2; q = Image.new('RGBA', (240, 128)); q.paste(m, (x, 128 - m.height)); im.alpha_composite(q)
    return gba(im) if real else (im.convert('RGB'), 0)
def izquierda(n, b, h, hb):
    """the 48 pixels to the left of the picture, seen only while the player slides in: the sky back to front and the rest of the base"""
    q = Image.new('RGBA', (288, 128)); s = cielo(n, h).convert('RGBA'); q.paste(s, (48, 0)); q.paste(s.crop((0, 0, 48, 128)).transpose(0), (0, 0)); m = base(b, hb)[1]; q.alpha_composite(m, (48 + MIO - m.width // 2, 128 - m.height)); return q.crop((0, 0, 48, 128))
