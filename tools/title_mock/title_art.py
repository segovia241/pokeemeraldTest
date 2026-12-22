"""The game's own title art, read from graphics/title_screen."""
import os
import numpy as np
from PIL import Image

T = None


def use(root):
    global T
    T = os.path.join(root, 'graphics/title_screen')


def jasc(f):
    l = open(os.path.join(T, f)).read().split('\n'); n = int(l[2])
    return [tuple(int(v) for v in x.split()) for x in l[3:3 + n]]


# ---- the game's own title art -------------------------------------------------
def rayquaza_mask():
    t = np.array(Image.open(os.path.join(T, 'rayquaza.png')))
    m = np.frombuffer(open(os.path.join(T, 'rayquaza.bin'), 'rb').read(), '<u2').reshape(32, 32)
    idx = np.zeros((256, 256), np.uint8)
    for y in range(32):
        for x in range(32):
            e = int(m[y, x]); ti = e & 0x3FF
            px = t[(ti // 16) * 8:(ti // 16) * 8 + 8, (ti % 16) * 8:(ti % 16) * 8 + 8]
            if e & 0x400: px = px[:, ::-1]
            if e & 0x800: px = px[::-1]
            idx[y * 8:y * 8 + 8, x * 8:x * 8 + 8] = px
    idx = idx[:160, :240]
    body = idx == idx[100, 50]                    # the outline's one flat color
    # holes of the outline: flood the outside; a small hole is an eye
    outside = np.zeros_like(body); todo = [(0, 0)]; outside[0, 0] = True
    while todo:
        y, x = todo.pop()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < 160 and 0 <= nx < 240 and not body[ny, nx] and not outside[ny, nx]:
                outside[ny, nx] = True; todo.append((ny, nx))
    holes = ~body & ~outside; eyes = np.zeros_like(body); seen = np.zeros_like(body)
    for y, x in zip(*np.nonzero(holes)):
        if seen[y, x]: continue
        comp, todo = [], [(y, x)]; seen[y, x] = True
        while todo:
            cy, cx = todo.pop(); comp.append((cy, cx))
            for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                if 0 <= ny < 160 and 0 <= nx < 240 and holes[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True; todo.append((ny, nx))
        if len(comp) < 40 and comp[0][0] > 118:      # the eyes are low in the picture, on the head
            for cy, cx in comp: eyes[cy, cx] = True
    return body | eyes, eyes


def logo():
    t = np.array(Image.open(os.path.join(T, 'pokemon_logo.png'))); p = jasc('pokemon_logo.pal')
    m = np.frombuffer(open(os.path.join(T, 'pokemon_logo.bin'), 'rb').read(), 'u1').reshape(32, 32)
    a = np.zeros((256, 256, 4), np.uint8)
    for y in range(32):
        for x in range(32):
            ti = int(m[y, x]); px = t[(ti // 32) * 8:(ti // 32) * 8 + 8, (ti % 32) * 8:(ti % 32) * 8 + 8]
            sel = px > 0
            for ch in range(3): a[y * 8:y * 8 + 8, x * 8:x * 8 + 8, ch][sel] = np.array([p[int(c) % len(p)][ch] for c in px[sel]])
            a[y * 8:y * 8 + 8, x * 8:x * 8 + 8, 3][sel] = 255
    im = Image.fromarray(a); return im.crop(im.getbbox())


def keyed(path):
    a = np.array(Image.open(path).convert('RGBA')); a[(a[..., :3] == a[0, 0][:3]).all(-1)] = 0
    im = Image.fromarray(a); return im.crop(im.getbbox())
