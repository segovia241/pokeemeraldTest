#!/usr/bin/env python3
"""One frame of the title film per option, to choose with: the neutral palette,
and who stands in front of the sun. The figures are outlines taken from the
game's own pictures (the title's Rayquaza, battle sprites of other legendaries),
or no creature at all.
Usage: title_options.py <pokeemerald dir> <out.png>"""
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage

root, out = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], root, '/tmp']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import animate_fmv as M

S, W, H = M.S, M.W, M.H


def from_sprite(name, height=118):
    """The outline of a battle sprite, enlarged and its steps smoothed away."""
    im = Image.open(os.path.join(root, f'graphics/pokemon/{name}/anim_front.png')).convert('P')
    a = np.asarray(im)[:64]; m = (a != a[0, 0]).astype(float)
    ys, xs = np.nonzero(m); m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    k = height * S / m.shape[0]
    big = ndimage.zoom(m, k, order=1); big = np.clip(ndimage.gaussian_filter(big, 2.2 * k / 4) * 2 - 0.5, 0, 1)
    canvas = np.zeros((H * S + 80, W * S)); y0 = 318 - big.shape[0]; x0 = (W * S - big.shape[1]) // 2   # its feet at the water
    canvas[y0:y0 + big.shape[0], x0:x0 + big.shape[1]] = big[:, :W * S]
    canvas = canvas[:H * S]
    return canvas


def disc():
    yy, xx = np.mgrid[0:H * S, 0:W * S]
    return np.clip((60 - np.hypot(xx - W * S / 2, yy - 118 * S)) / 2, 0, 1).astype(float)


RAY, EYES = M.SIL, M.EYE_SHARP
options = [('A. Rayquaza', RAY, EYES), ('B. Lugia', from_sprite('lugia'), None), ('C. Mewtwo', from_sprite('mewtwo', 112), None),
           ('D. Deoxys', from_sprite('deoxys', 112), None), ('E. Sin criatura: eclipse', disc(), None)]
M.GRADE = 'neutral'
from PIL import ImageDraw
sheet = Image.new('RGB', (3 * (W * 2 + 8) + 8, 2 * (H * 2 + 26) + 8), (16, 16, 24))
d = ImageDraw.Draw(sheet)
for i, (name, sil, eyes) in enumerate(options):
    M.SIL = sil; M.EYE_SHARP = eyes if eyes is not None else np.zeros_like(sil)
    frame = Image.fromarray(M.dithered(M.small(M.film(8.1))))          # just before the logo comes, so the figure is in full view
    a = np.asarray(frame).astype(int); frame = Image.fromarray(((a >> 3) * 255 // 31).astype(np.uint8))
    x, y = 8 + (i % 3) * (W * 2 + 8), 8 + (i // 3) * (H * 2 + 26)
    sheet.paste(frame.resize((W * 2, H * 2), Image.NEAREST), (x, y)); d.text((x + 4, y + H * 2 + 4), name, fill=(230, 230, 240))
sheet.save(out)
