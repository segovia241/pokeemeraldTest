#!/usr/bin/env python3
"""Sketch of the options menu, after the bag's and the save screen's look (their backdrop, the menu's own icon and
title in the corner, panels, the list with pointed rows, the foot): at the right the options, each with its value;
at the left the chosen one's name, its choices one under another and what it does. Run from the project's root."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('b', 'tools/title_mock/bag_mock.py'); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
m = b.m; T = b.T
ROWS = [('Text Speed', ['Slow', 'Mid', 'Fast'], 1, ['How fast the', 'letters of a', 'message appear.']),
        ('Battle Scene', ['On', 'Off'], 0, ['Whether moves', 'show their', 'animations.']),
        ('Battle Style', ['Shift', 'Set'], 0, ['Shift: change', 'Pokémon when a', 'foe faints.']),
        ('Sound', ['Mono', 'Stereo'], 1, ['How music and', 'sounds are', 'played.']),
        ('Button Mode', ['Normal', 'LR', 'L as A'], 0, ['What the L and R', 'buttons do.']),
        ('Frame', ['Type 1'], 0, ['The frame of', 'message boxes.']),
        ('Language', ['English', 'Spanish'], 1, ['The language of', 'the menus.'])]

def screen(chosen):
    im = b.backdrop(); d = ImageDraw.Draw(im)
    # the corner: the menu's own icon and its title, as the bag and the save screen have theirs; the clock as the save screen's
    ic = Image.open('tools/kuronia/tessera/menu_icons/options_selected.png').convert('RGBA').crop((1, 3, 32, 29)); im.alpha_composite(ic, (0, 1))
    m.text(im, 36, 5, 'Options', 'narrow', T['ink']); m.text(im, 234 - m.width('17:46'), 7, '17:46', 'small', T['soft']); d = ImageDraw.Draw(im)
    name, choices, value, desc = ROWS[chosen]
    # the chosen option: its name, its choices one under another (the one in use lit, arrows at its sides), what it does
    d.rounded_rectangle((5, 32, 92, 140), 5, fill=T['panel'], outline=T['edge']); d.rectangle((6, 35, 91, 50), fill=T['band'])
    m.text(im, 11, 34, name, 'small', (255, 255, 255)); d = ImageDraw.Draw(im); d.line((11, 52, 86, 52), fill=T['slant'])
    for j, ch in enumerate(choices):
        y = 56 + j * 14; on = j == value; b.card(d, 14, y, 68, 11, on, 4); m.text(im, 48 - m.width(ch) // 2, y - 2, ch, 'small', (255, 255, 255) if on else (170, 178, 198)); d = ImageDraw.Draw(im)
        if on: d.polygon([(8, y + 5), (11, y + 2), (11, y + 8)], fill=(255, 255, 255)); d.polygon([(88, y + 5), (85, y + 2), (85, y + 8)], fill=(255, 255, 255))
    y0 = 56 + 3 * 14 + 2; d.line((11, y0, 86, y0), fill=T['edge'])
    for i, line in enumerate(desc): m.text(im, 11, y0 + 2 + i * 11, line, 'small', T['soft'])
    # the list: each option and its value now
    d = ImageDraw.Draw(im); d.rounded_rectangle((96, 32, 234, 140), 5, fill=T['panel'], outline=T['edge'])
    rows = [(r[0], r[1][r[2]]) for r in ROWS] + [('Save and leave', None)]
    for i, (n, v) in enumerate(rows):
        y = 35 + i * 13; on = i == chosen
        if on:
            b.capsule(d, 99, 230, y, 11, b.LIT, b.EDGE_ON); d.line((105, y + 1, 224, y + 1), fill=b.BAND); d.line((104, y + 2, 225, y + 2), fill=b.BAND)
            d.polygon([(105, y + 3), (109, y + 5), (105, y + 8)], fill=(255, 255, 255))
        else:
            b.capsule(d, 99, 230, y, 11, (18, 22, 34), (18, 22, 34))
        m.text(im, 113, y - 2, n, 'small', (255, 255, 255) if on else T['ink'] if v else T['soft'])
        if v: m.text(im, 224 - m.width(v), y - 2, v, 'small', (160, 200, 250) if on else (110, 150, 205))
        d = ImageDraw.Draw(im)
    # the foot, as the bag's: what the keys do
    d.rectangle((0, 143, 240, 160), fill=(8, 10, 18)); d.line((0, 143, 240, 143), fill=T['slant']); x = 10
    for key, what in (('< >', 'Change'), ('B', 'Save and leave'), ('START', 'Defaults')):
        w = (m.width(key) if key != '< >' else 12) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 148, x + w, 157), 3, fill=(60, 72, 100)); m.text(im, x + 3, 145, key, 'small', (255, 255, 255)); m.text(im, x + w + 4, 145, what, 'small', T['soft'])
        if key == '< >': d = ImageDraw.Draw(im); d.polygon([(x + 3, 152), (x + 7, 149), (x + 7, 155)], fill=(255, 255, 255)); d.polygon([(x + w - 3, 152), (x + w - 7, 149), (x + w - 7, 155)], fill=(255, 255, 255))
        x += w + m.width(what) + 14
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

if __name__ == '__main__':
    sheet = Image.new('RGB', (2 * 484 + 4, 324 + 4), (30, 30, 30))
    for i, ch in enumerate((0, 4)): sheet.paste(screen(ch).resize((480, 320), Image.NEAREST), (4 + i * 484, 4))
    sheet.save('previews/menu/opciones_boceto.png')
