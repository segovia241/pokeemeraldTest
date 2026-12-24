"""What moves when the light tall grass of Littleroot and Route 101 is stepped on, cut from the grass itself."""
import os, sys; os.environ['ESTACION'] = 'verano'
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A]
import numpy as np
import route101_v7_sketch_2 as r
from PIL import Image
R = A + '/../../../'
c, t = (np.array(r.T(33, y))[..., :3].astype(int) for y in (51, 50))          # the middle of a patch, and its upper edge
hoja = lambda a: a[..., 2] > a[..., 0] + 14                                     # the blades are bluish, the lawn is not
def cuadro(dx, sube):
    o = np.zeros((16, 16, 4), np.uint8); e, d = np.roll(t, dx, 1), np.roll(c, dx, 1); m = hoja(e); y0 = int(np.argmax(m.any(1))); base = 8 - sube; lleno = np.zeros(16, bool)
    for y in range(base, 16):
        k = y0 + y - base; h = m[k] if k < 16 else np.ones(16, bool); lleno |= h                      # solid below the first blade of each column
        fila = np.where(h[:, None], e[k] if k < 16 else d[k - 16], d[k % 16]); o[y, lleno, :3] = fila[lleno]; o[y, lleno, 3] = 255
    return o
F = [cuadro(0, 0), cuadro(1, 2), cuadro(-1, 1), cuadro(1, 1), cuadro(-1, 0)]
a = np.concatenate(F, 1); u = np.unique(a[a[..., 3] > 0][:, :3], axis=0); assert len(u) <= 15, len(u)
I = np.zeros(a.shape[:2], np.uint8)
for i, v in enumerate(u): I[(a[..., :3] == v).all(-1) & (a[..., 3] > 0)] = i + 1
P = [(255, 0, 255)] + [tuple(map(int, v)) for v in u]; P += [(0, 0, 0)] * (16 - len(P))
i = Image.fromarray(I, 'P'); i.putpalette(sum(map(list, P), [])); i.save(R + 'graphics/field_effects/pics/tall_grass_light.png', bits=4)
open(R + 'graphics/field_effects/palettes/tall_grass_light.pal', 'w', newline='').write('\r\n'.join(['JASC-PAL', '0100', '16'] + ['%d %d %d' % v for v in P]) + '\r\n')
