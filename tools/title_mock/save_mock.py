#!/usr/bin/env python3
"""Sketch of the save screen in the manner of Black 2 / White 2, with Tessera's own pieces for it
(tools/kuronia/tessera/save: the report's panel, the message's frame, the choices' frame, the cursor).
Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('k', 'tools/title_mock/pause_dock_mock.py'); k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
m = k.m; S = 'tools/kuronia/tessera/save/'

def nine(name, w, h, l, t, r, b):
    """A frame of that size from a piece cut in nine, as Tessera draws it."""
    src = Image.open(S + name).convert('RGBA'); sw, sh = src.size; out = Image.new('RGBA', (w, h))
    xs = [(0, l, 0, l), (l, sw - r, l, w - r), (sw - r, sw, w - r, w)]; ys = [(0, t, 0, t), (t, sh - b, t, h - b), (sh - b, sh, h - b, h)]
    for sx0, sx1, dx0, dx1 in xs:
        for sy0, sy1, dy0, dy1 in ys:
            if dx1 > dx0 and dy1 > dy0: out.paste(src.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), Image.NEAREST), (dx0, dy0))
    return out

def frame(message, choices=None, chosen=0):
    im = Image.fromarray((np.asarray(m.world()).astype(float) * 0.8).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
    # the report
    p = nine('bw2_panel.png', 172, 100, 6, 28, 6, 44); im.alpha_composite(p, (4, 4)); d = ImageDraw.Draw(im)
    m.text(im, 11, 6, 'JOAQUIN', 'narrow', (255, 255, 255)); t = 'LITTLEROOT TOWN'; m.text(im, 170 - m.width(t), 9, t, 'small', (190, 196, 210))
    rows = [('Badges', '0'), ('Pokédex', '2'), ('Time', '0:03')]
    for i, (a, b) in enumerate(rows):
        x = 12 + i * 55; m.text(im, x, 27, a, 'small', (150, 156, 170)); m.text(im, x, 39, b, 'narrow', (255, 255, 255))
    for i, (name, pal, lv, hp, mx, state, t1, t2) in enumerate(k.TEAM):
        ic = m.mon_icon(name, pal); im.alpha_composite(ic, (8 + i * 27, 64))
    # the message
    im.alpha_composite(nine('bw2_dialog_frame.png', 232, 40, 8, 8, 8, 8), (4, 116))
    for i, line in enumerate(message.split('\n')): m.text(im, 14, 120 + i * 14, line, 'narrow', (40, 44, 56))
    # the choices
    if choices:
        im.alpha_composite(nine('bw2_window_frame.png', 54, 44, 8, 8, 8, 8), (182, 68))
        for i, c in enumerate(choices):
            m.text(im, 200, 73 + i * 16, c, 'narrow', (40, 44, 56))
            if i == chosen:
                cur = Image.open(S + 'bw2_cursor.png').convert('RGBA'); im.alpha_composite(cur, (189, 73 + i * 16))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    a = frame('Would you like to save the game?', ('Yes', 'No')).resize((720, 480), Image.NEAREST)
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(a, (8, 8))
    out.paste(frame("Saving…\nDon't turn off the power."), (736, 8)); out.paste(frame('JOAQUIN saved the game.'), (736, 176))
    out.save('previews/menu/guardar_bw2_boceto.png')

if __name__ == '__main__':
    main()
