"""Read a pokeemerald layout and draw it with its tilesets (for reference pictures)."""
import struct, os
import numpy as np
from PIL import Image

def _pal(path):
    l = open(path).read().split('\n')[3:19]
    return [tuple(int(v) for v in x.split()) for x in l]

def load_tileset(d):
    tiles = np.array(Image.open(os.path.join(d, 'tiles.png')))
    pals = [_pal(os.path.join(d, 'palettes', f'{i:02d}.pal')) for i in range(16)]
    meta = np.frombuffer(open(os.path.join(d, 'metatiles.bin'), 'rb').read(), '<u2').reshape(-1, 8)
    attr = np.frombuffer(open(os.path.join(d, 'metatile_attributes.bin'), 'rb').read(), '<u2')
    return tiles, pals, meta, attr

def read_blocks(path, w, h):
    return np.frombuffer(open(path, 'rb').read(), '<u2').reshape(h, w)

def draw(blocks, primary, secondary):
    (t1, p1, m1, _), (t2, p2, m2, _) = primary, secondary
    pals = p1[:6] + p2[6:13]
    def tile(i):
        src, i = (t1, i) if i < 512 else (t2, i - 512)
        y, x = (i // 16) * 8, (i % 16) * 8
        if y + 8 > src.shape[0]: return np.zeros((8, 8), np.uint8)
        return src[y:y + 8, x:x + 8]
    h, w = blocks.shape
    out = np.zeros((h * 16, w * 16, 3), np.uint8)
    for y in range(h):
        for x in range(w):
            mid = int(blocks[y, x]) & 0x3FF
            m = m1[mid] if mid < 512 else m2[mid - 512]
            for i, ref in enumerate(m):
                px = tile(int(ref) & 0x3FF)
                if ref & 0x400: px = px[:, ::-1]
                if ref & 0x800: px = px[::-1]
                pal = pals[(int(ref) >> 12) % 13]
                oy, ox = y * 16 + ((i % 4) // 2) * 8, x * 16 + (i % 2) * 8
                for r in range(8):
                    for c in range(8):
                        if px[r, c]: out[oy + r, ox + c] = pal[px[r, c]]
    return Image.fromarray(out)
