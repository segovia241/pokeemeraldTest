#!/usr/bin/env python3
"""Professor Birch in the people's Black 2 / White 2 style, made from Tessera's own Poké Fan sheet: his hair is darker, and he
gets a beard, an open lab coat over a green shirt and brown shorts. Writes tools/kuronia/tessera/characters/birch.png."""
import numpy as np
from PIL import Image
D = 'tools/kuronia/tessera/characters/'
a = np.array(Image.open(D + 'pokefan_m.png').convert('RGBA'))
HAIR, LIGHT, DARK = (115, 74, 41), (148, 98, 57), (74, 49, 33)
COAT, SHADE, EDGE = (246, 246, 255), (197, 197, 222), (74, 74, 106)
SHIRT, SHIRT2, SHORTS, SHORTS2 = (123, 172, 82), (82, 131, 57), (123, 98, 57), (82, 65, 41)
old = {(131, 90, 41): HAIR, (156, 115, 74): LIGHT, (82, 65, 49): DARK, (131, 172, 180): COAT, (74, 123, 131): SHADE}
out = a.copy()
for r in range(3):
    for c in range(3):
        up = 1 if c else 0                                              # the steps are a pixel higher
        f, s = out[r * 32:r * 32 + 32, c * 32:c * 32 + 32], a[r * 32:r * 32 + 32, c * 32:c * 32 + 32]
        for y in range(32):
            for x in range(32):
                if s[y, x, 3] < 128: continue
                p = tuple(int(v) for v in s[y, x, :3]); yy = y + up
                if p in old: f[y, x, :3] = old[p]
                if p == (131, 90, 41) and yy > 22: f[y, x, :3] = SHORTS2
                if p in ((49, 49, 57), (90, 98, 123)): f[y, x, :3] = EDGE if yy < 25 else SHORTS
                if p == (32, 41, 41) and yy > 25: f[y, x, :3] = SHORTS2
                skin = p in ((255, 213, 189), (222, 156, 115), (123, 74, 49))
                if r == 0:
                    if 14 <= x <= 17 and 20 <= yy <= 25 and p in ((131, 172, 180), (74, 123, 131)): f[y, x, :3] = SHIRT if yy > 20 and x in (15, 16) else SHIRT2
                    if skin and (yy == 18 or yy == 17 and x not in (15, 16) or yy == 16 and not 13 <= x <= 18 or yy == 15 and x in (10, 21)): f[y, x, :3] = HAIR if yy < 18 else DARK
                if r == 2 and skin and (yy == 16 and x < 17 or yy == 15 and x in (12, 13, 14) or yy == 15 and 14 < x < 17): f[y, x, :3] = HAIR
                if r == 2 and x < 13 and 19 <= yy <= 24 and p == (131, 172, 180) and s[y, x - 1, :3].max() == 0: f[y, x, :3] = SHIRT
for c in range(3): out[96:128, c * 32:c * 32 + 32] = out[64:96, c * 32:c * 32 + 32][:, ::-1]
Image.fromarray(out).save(D + 'birch.png')
