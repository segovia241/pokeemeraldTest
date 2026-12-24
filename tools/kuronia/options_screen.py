#!/usr/bin/env python3
"""Builds the options menu's backdrop (src/kuronia_options.c): the save screen's, with the boxes that never change
(the one that says what the chosen option does, the options' panel) and the foot. Its palette is the save
screen's. Run from the project's root."""
import importlib.util, os
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('ss', 'tools/kuronia/save_screen.py'); ss = importlib.util.module_from_spec(spec); spec.loader.exec_module(ss)
OUT = 'graphics/kuronia/options/'; SHADOW = 15

def backdrop():
    im = Image.new('P', (240, 160), ss.BACK); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=ss.GRID)
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=ss.GRID)
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=ss.BACK2); d.line((168, 0, 104, 160), fill=ss.SLANT, width=2)
    mark = np.asarray(Image.open(ss.S + 'k_watermark.png').convert('RGBA').resize((112, 112), Image.BILINEAR))[..., 3] > 110
    a = np.asarray(im).copy()
    for y in range(112):
        for x in range(112):
            px, py = 150 + x, 70 + y
            if mark[y, x] and px < 240 and py < 160 and a[py, px] != ss.SLANT: a[py, px] = ss.MARK_B if a[py, px] == ss.BACK2 else ss.MARK_A
    out = Image.fromarray(a, 'P'); d = ImageDraw.Draw(out)
    ss.box(d, 5, 27, 230, 17, ss.BOX, ss.SLANT); ss.box(d, 5, 46, 230, 80, ss.PANEL, ss.EDGE)
    d.rectangle((0, 144, 239, 159), fill=SHADOW); d.line((0, 144, 239, 144), fill=ss.SLANT)      # the bar (include/kuronia_gfx.h)
    cols = [tuple(v * 255 // 31 for v in c) for c in ss.PAL5]
    out.putpalette([v for c in cols for v in c]); out.save(OUT + 'backdrop.png')

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); backdrop()
