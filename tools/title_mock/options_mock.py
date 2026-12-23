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

def corner(im, clock=True):
    ic = Image.open('tools/kuronia/tessera/menu_icons/options_selected.png').convert('RGBA').crop((1, 3, 32, 29)); im.alpha_composite(ic, (0, 1))
    m.text(im, 36, 5, 'Options', 'narrow', T['ink'])
    if clock: m.text(im, 234 - m.width('17:46'), 7, '17:46', 'small', T['soft'])

def foot(im, hints):
    d = ImageDraw.Draw(im); d.rectangle((0, 143, 240, 160), fill=(8, 10, 18)); d.line((0, 143, 240, 143), fill=T['slant']); x = 10
    for key, what in hints:
        w = (m.width(key) if key != '< >' else 12) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 148, x + w, 157), 3, fill=(60, 72, 100)); m.text(im, x + 3, 145, key, 'small', (255, 255, 255)); m.text(im, x + w + 4, 145, what, 'small', T['soft'])
        if key == '< >': d = ImageDraw.Draw(im); d.polygon([(x + 3, 152), (x + 7, 149), (x + 7, 155)], fill=(255, 255, 255)); d.polygon([(x + w - 3, 152), (x + w - 7, 149), (x + w - 7, 155)], fill=(255, 255, 255))
        x += w + m.width(what) + 14

def finish(im): return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def alt_b(chosen=0):
    """As the save screen: a box saying what the chosen option does, one wide panel with every option and all its
    choices in a row (the one in use in a pill), and the save screen's two buttons."""
    im = b.backdrop(); corner(im); d = ImageDraw.Draw(im)
    d.rounded_rectangle((5, 27, 234, 43), 3, fill=(10, 14, 24), outline=T['slant']); m.text(im, 11, 28, ' '.join(ROWS[chosen][3]), 'small', (255, 255, 255))
    d = ImageDraw.Draw(im); d.rounded_rectangle((5, 47, 234, 124), 4, fill=T['panel'], outline=T['edge'])
    for i, (name, choices, value, desc) in enumerate(ROWS):
        y = 50 + i * 10 + i // 1; on = i == chosen; y = 49 + i * 10 + (i * 5) // 7
        if on: b.capsule(d, 8, 231, y, 10, b.LIT, b.EDGE_ON)
        m.text(im, 16, y - 2, name, 'small', (255, 255, 255) if on else T['ink']); x = 100
        for j, ch in enumerate(choices):
            lit = j == value; d = ImageDraw.Draw(im)
            if lit: d.rounded_rectangle((x - 4, y + 1, x + m.width(ch) + 3, y + 9), 3, fill=T['slant'] if on else (44, 70, 110))
            m.text(im, x, y - 2, ch, 'small', (255, 255, 255) if lit else T['soft']); x += m.width(ch) + 12
        d = ImageDraw.Draw(im)
    b.card(d, 5, 127, 112, 13, True, 5); m.text(im, 61 - m.width('Save changes') // 2, 126, 'Save changes', 'small', (255, 255, 255)); d = ImageDraw.Draw(im)
    b.card(d, 122, 127, 112, 13, False, 5); m.text(im, 178 - m.width('Back without saving') // 2, 126, 'Back without saving', 'small', (170, 178, 198))
    foot(im, (('< >', 'Change'), ('A', 'Choose'), ('B', 'Back'))); return finish(im)

def alt_c(chosen=0, tab=0):
    """As the bag: the options in three pockets (game, battle, system) at the top right; the list has only the
    open one's, so each row has room for its choices; the chosen one's name and what it does at the left."""
    im = b.backdrop(); corner(im, clock=False); d = ImageDraw.Draw(im)
    tabs = [('Game', [0, 4, 6]), ('Battle', [1, 2]), ('System', [3, 5])]
    for i, (name, rows) in enumerate(tabs):
        on = i == tab; x = 100 + i * 46; b.card(d, x, 4, 43, 17, on, 5); m.text(im, x + 21 - m.width(name) // 2, 4, name, 'small', (255, 255, 255) if on else (120, 150, 200)); d = ImageDraw.Draw(im)
        d.rectangle((x + 19, 25, x + 22, 26), fill=b.EDGE_ON if on else (50, 58, 80))
    rows = [ROWS[k] for k in tabs[tab][1]]; name, choices, value, desc = rows[chosen]
    d.rounded_rectangle((5, 32, 92, 140), 5, fill=T['panel'], outline=T['edge']); d.rectangle((6, 35, 91, 62), fill=T['band'])
    big = Image.open('tools/kuronia/tessera/menu_icons/options.png').convert('RGBA'); im.alpha_composite(big, (32, 33)); m.text(im, 11, 63, name, 'small', (255, 255, 255))
    d = ImageDraw.Draw(im); d.line((11, 79, 86, 79), fill=T['slant'])
    for i, line in enumerate(desc): m.text(im, 11, 80 + i * 12, line, 'small', T['soft'])
    d = ImageDraw.Draw(im); d.rounded_rectangle((96, 32, 234, 140), 5, fill=T['panel'], outline=T['edge'])
    for i, (n, ch, v, de) in enumerate(rows):
        y = 36 + i * 30; on = i == chosen; d = ImageDraw.Draw(im)
        if on: b.capsule(d, 99, 230, y, 11, b.LIT, b.EDGE_ON); d.polygon([(105, y + 3), (109, y + 5), (105, y + 8)], fill=(255, 255, 255))
        m.text(im, 113, y - 2, n, 'small', (255, 255, 255) if on else T['ink']); x = 106
        for j, c in enumerate(ch):
            lit = j == v; w = max(30, m.width(c) + 10); d = ImageDraw.Draw(im); b.card(d, x, y + 14, w, 11, lit, 4); m.text(im, x + w // 2 - m.width(c) // 2, y + 12, c, 'small', (255, 255, 255) if lit else (150, 158, 178)); x += w + 4
    d = ImageDraw.Draw(im); d.rectangle((0, 143, 240, 160), fill=(8, 10, 18)); d.line((0, 143, 240, 143), fill=T['slant'])
    nm = tabs[tab][0]; w = m.width(nm, 'narrow'); cx = 44; m.text(im, cx - w // 2, 143, nm, 'narrow', T['ink']); d = ImageDraw.Draw(im)
    for sx in (cx - w // 2 - 13, cx - w // 2 - 8): d.line((sx + 3, 148, sx, 152), fill=b.EDGE_ON); d.line((sx, 152, sx + 3, 156), fill=b.EDGE_ON)
    for sx in (cx + w // 2 + 5, cx + w // 2 + 10): d.line((sx, 148, sx + 3, 152), fill=b.EDGE_ON); d.line((sx + 3, 152, sx, 156), fill=b.EDGE_ON)
    x = 96
    for key, what in (('L R', 'Section'), ('B', 'Save and leave')):
        w = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 148, x + w, 157), 3, fill=(60, 72, 100)); m.text(im, x + 3, 145, key, 'small', (255, 255, 255)); m.text(im, x + w + 4, 145, what, 'small', T['soft']); x += w + m.width(what) + 12
    return finish(im)

def alt_d(chosen=0):
    """Cards in two columns, each an option with its value; the chosen card lit, with arrows; a box under them says
    what it does."""
    im = b.backdrop(); corner(im); d = ImageDraw.Draw(im)
    for i, (name, choices, value, desc) in enumerate(ROWS + [('Save and leave', [''], 0, [])]):
        x = 6 + (i % 2) * 116; y = 30 + (i // 2) * 22; on = i == chosen; d = ImageDraw.Draw(im); b.card(d, x, y, 112, 19, on, 6)
        m.text(im, x + 6, y - 1, name, 'small', (255, 255, 255) if on else (170, 178, 198)); v = choices[value]
        m.text(im, x + 106 - m.width(v) - (8 if on else 0), y + 8, v, 'small', (160, 220, 255) if on else (110, 150, 205)); d = ImageDraw.Draw(im)
        if on and v: d.polygon([(x + 104, y + 13), (x + 101, y + 10), (x + 101, y + 16)], fill=(255, 255, 255)); d.polygon([(x + 106 - m.width(v) - 14, y + 13), (x + 106 - m.width(v) - 11, y + 10), (x + 106 - m.width(v) - 11, y + 16)], fill=(255, 255, 255))
    d.rounded_rectangle((5, 120, 234, 139), 3, fill=(10, 14, 24), outline=T['slant']); m.text(im, 11, 122, ' '.join(ROWS[chosen][3]), 'small', (255, 255, 255))
    foot(im, (('< >', 'Change'), ('B', 'Save and leave'), ('START', 'Defaults'))); return finish(im)

if __name__ == '__main__':
    sheet = Image.new('RGB', (2 * 484 + 4, 2 * 324 + 4), (30, 30, 30))
    for i, im in enumerate((screen(0), alt_b(0), alt_c(0), alt_d(0))): sheet.paste(im.resize((480, 320), Image.NEAREST), (4 + (i % 2) * 484, 4 + (i // 2) * 324))
    sheet.save('previews/menu/opciones_alternativas.png')
