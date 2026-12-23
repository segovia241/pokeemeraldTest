import sys, json, struct; sys.path[:0] = ['/home/claude/pokeemeraldTest/tools/kuronia']
import numpy as np
from PIL import Image, ImageDraw
from emerald_map import load_tileset
RP = '/home/claude/pokeemeraldTest/'; LAY = json.load(open(RP + 'data/layouts/layouts.json'))['layouts']
import re
def tsdir(sym):
    n = re.sub(r'(?<!^)([A-Z]|\d+)', r'_\1', sym.replace('gTileset_', '')).lower().replace('__', '_'); return n
def dr(blocks, p, q, frlg):
    nt, np_ = (640, 7) if frlg else (512, 6); (t1, p1, m1, _), (t2, p2, m2, _) = p, q; pals = p1[:np_] + p2[np_:13]; h, w = blocks.shape; o = np.zeros((h * 16, w * 16, 3), np.uint8); memo = {}
    def tile(i):
        s, i = (t1, i) if i < nt else (t2, i - nt); y, x = i // 16 * 8, i % 16 * 8
        return s[y:y + 8, x:x + 8] if y + 8 <= s.shape[0] else np.zeros((8, 8), np.uint8)
    for y in range(h):
        for x in range(w):
            mid = int(blocks[y, x]) & 1023
            if mid not in memo:
                b = np.zeros((16, 16, 3), np.uint8); m = m1[mid] if mid < nt and mid < len(m1) else m2[mid - nt] if 0 <= mid - nt < len(m2) else [0] * 8
                for i, r in enumerate(m):
                    r = int(r); px = tile(r & 1023); px = px[:, ::-1] if r & 1024 else px; px = px[::-1] if r & 2048 else px; Y, X = i % 4 // 2 * 8, i % 2 * 8; b[Y:Y + 8, X:X + 8] = np.where(px[..., None] % 16 > 0, np.array(pals[min(r >> 12, 12)])[px % 16], b[Y:Y + 8, X:X + 8])
                memo[mid] = b
            o[y * 16:y * 16 + 16, x * 16:x * 16 + 16] = memo[mid]
    return Image.fromarray(o)
def ts(sym, part, frlg):
    import os
    n = tsdir(sym); c = [n, n + '_frlg', n.replace('_frlg', '') + '_frlg']
    for k in (c[1:] + c[:1] if frlg else c):
        d = RP + f'data/tilesets/{part}/{k}'
        if os.path.isdir(d): return load_tileset(d)
    raise Exception(sym)
def town(name):
    l = [l for l in LAY if l.get('name') == name + '_Layout'][0]; f = l.get('layout_version') == 'frlg'
    g = np.frombuffer(open(RP + l['blockdata_filepath'], 'rb').read(), '<u2').reshape(l['height'], l['width'])
    return dr(g, ts(l['primary_tileset'], 'primary', f), ts(l['secondary_tileset'], 'secondary', f), f), g
