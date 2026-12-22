#!/usr/bin/env python3
"""Sketch of the save screen after Black 2 / White 2's own (looked up: the message at the top, the report in the
middle with the party on a white band, hexagonal YES / NO at its right, the last save along the foot), fitted to
240x160. Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('k', 'tools/title_mock/pause_dock_mock.py'); k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
m = k.m
PANEL = (66, 66, 70); EDGE = (176, 176, 184); INK = (236, 236, 240); BULLET = (216, 96, 216); DARK = (40, 40, 44)

def hexagon(d, x, y, w, h, fill, edge):
    s = h // 2; pts = [(x + s, y), (x + w - s, y), (x + w, y + s), (x + w - s, y + h), (x + s, y + h), (x, y + s)]
    d.polygon(pts, fill=fill); d.line(pts + [pts[0]], fill=edge)

def line(im, d, x, y, text, font='small'):
    d.rectangle((x, y + 7, x + 2, y + 9), fill=BULLET); return m.text(im, x + 5, y, text, font, INK)

def frame(message, chosen=0, choices=True):
    im = Image.new('RGB', (240, 160), (44, 44, 48)); d = ImageDraw.Draw(im)
    for y in range(0, 160, 2): d.line((0, y, 240, y), fill=(52, 52, 56))
    # the message, at the top
    d.rectangle((3, 2, 236, 33), fill=(24, 24, 28)); d.rectangle((5, 4, 234, 31), fill=(250, 250, 250))
    for i, t in enumerate(message.split('\n')): m.text(im, 10, 4 + i * 13, t, 'narrow', (72, 72, 80))
    # the report
    d.rounded_rectangle((10, 40, 226, 138), 5, fill=PANEL, outline=EDGE)
    line(im, d, 16, 41, 'Day 12     3:17'); line(im, d, 16, 54, 'LITTLEROOT TOWN')
    d.rectangle((11, 72, 225, 103), fill=(248, 248, 248)); d.line((11, 103, 225, 103), fill=(200, 200, 206))
    for i, (name, pal, lv, hp, mx, state, t1, t2) in enumerate(k.TEAM):
        ic = m.mon_icon(name, pal); im.paste(ic, (18 + i * 33, 68), ic)
    line(im, d, 16, 106, 'Gym Badges: 0'); line(im, d, 120, 106, 'Pokédex: 2'); line(im, d, 16, 120, 'Time: 0:03')
    # the choices
    if choices:
        for i, t in enumerate(('YES', 'NO')):
            on = i == chosen
            hexagon(d, 178, 37 + i * 20, 60, 18, (24, 96, 152) if on else (48, 48, 76), (150, 220, 250) if on else (120, 124, 150))
            if on: hexagon(d, 177, 36 + i * 20, 62, 20, None, (255, 255, 255))
            m.text(im, 190, 37 + i * 20, t, 'narrow', (255, 255, 255))
    # the last save, along the foot
    for y in range(143, 160): d.line((0, y, 240, y), fill=tuple(int(34 * (1 - abs(y - 151) / 12.0)) for _ in range(3)))
    t = 'Last saved at 0:03 of play'; m.text(im, 120 - m.width(t) // 2, 144, t, 'small', INK)
    return Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8))

def main():
    a = frame('Would you like to save the game?').resize((720, 480), Image.NEAREST)
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(a, (8, 8))
    out.paste(frame("Saving…  Don't turn off the power.", choices=False), (736, 8)); out.paste(frame('JOAQUIN saved the game.', choices=False), (736, 176))
    out.save('previews/menu/guardar_bw2_boceto.png')

if __name__ == '__main__':
    main()
