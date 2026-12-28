#!/usr/bin/env python3
"""The toggle of every battle mechanic the move menu can start, in the place and shape of the Mega Evolution one
(src/kuronia_battle_mega.c; sketch of that one: mega_toggle_mock.py): Tessera's bar (art/pbs/ui/mech_bar.png) stretched from its
ends, 14 tall from y 3 and centered above the plates, the words, and an item's icon on its right end. Off it is grey; on it takes
the tint Tessera's theme gives each mechanic (battle/scene/battle_theme.tres, pbs_mech_*) and a ring around it.
Over a capture of the game's move menu. Run from the project's root: previews/menu/combate_mecanicas_boceto.png"""
import sys
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, 'tools/title_mock'); import ui_kit as k
D = 'tools/title_mock/battle_info/'
# From src/kuronia_battle_mega.c: the window is 128x24 at tile column 7 of the page's first row (screen x 56 to 183, y 0 to 23), the bar
# 14 tall from BAR_Y 3 and centered in it (so around x 120), at most 122 wide. The plates below are the capture's own and are not touched.
BAR_Y, BAR_H, WINDOW = 3, 14, 128
OFF = (.72, .72, .72)
# words, tint while on (Tessera's), item whose icon stands on the bar, how the icon is fitted
MECHS = {
    'mega':    ('Megaevolucionar', (.5, 1, 1),    'charizardite_x',   'crop'),      # in the ROM today
    'z':       ('Movimiento Z',    (.75, 1, .5),  'firium_z',         'wide'),
    'ultra':   ('Ultraexplosión',  (.5, 1, 1),    'ultranecrozium_z', 'wide'),      # Tessera: the Mega toggle with other words
    'dynamax': ('Dinamax',         (1, .5, .5),   'dynamax_band',     'shrink'),
    'tera':    ('Tera Eléctrico',  (.8, .65, 1),  'tera_orb',         'shrink'),    # Tessera: "Tera {type}"; the longest type name
}

def item(name, how):
    """An item's icon in its own colors. crop: the 14x14 in the middle (every Mega Stone); wide: its drawing as it is (a Z-Crystal
    is 24x13); shrink: its drawing made 14 tall, which loses detail (it would have to be drawn again at that size)."""
    i = Image.open(f'graphics/items/icons/{name}.png'); a = np.array(i); p = np.array(i.getpalette()[:48]).reshape(-1, 3)
    o = Image.fromarray(np.dstack([p[a], (a > 0) * 255]).astype(np.uint8), 'RGBA')
    if how == 'crop': return o.crop((5, 5, 19, 19))
    o = o.crop(o.getbbox())
    if how == 'shrink': o = o.resize((max(1, round(o.width * 14 / o.height)), 14), Image.LANCZOS); a = np.array(o); a[..., 3] = (a[..., 3] > 110) * 255; o = Image.fromarray(a)
    return o

def toggle(im, mech, on):
    words, tint, stone, how = MECHS[mech]; ic = item(stone, how)
    w = 12 + k.m.width(words, 'normal') + 6 + ic.width; x0 = (240 - w) // 2
    if w > WINDOW - 6: print('BAR TOO WIDE by', w - (WINDOW - 6), ':', words)
    b = Image.open(D + 'mech_bar.png').convert('RGBA'); bw, bh = b.size; o = Image.new('RGBA', (w, BAR_H))
    for (sx0, sx1, dx0, dx1) in ((0, 11, 0, 11), (11, bw - 11, 11, w - 11), (bw - 11, bw, w - 11, w)):
        for (sy0, sy1, dy0, dy1) in ((0, 3, 0, 3), (3, bh - 3, 3, BAR_H - 3), (bh - 3, bh, BAR_H - 3, BAR_H)): o.paste(b.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), 0), (dx0, dy0))
    a = np.array(o).astype(float); a[..., :3] *= tint if on else OFF
    layer = Image.new('RGBA', im.size); layer.alpha_composite(Image.fromarray(a.astype(np.uint8)), (x0, BAR_Y)); layer.alpha_composite(ic, (x0 + w - ic.width - 1, BAR_Y + (BAR_H - ic.height) // 2))
    if on:      # one of the three rings the game lights in turn, in the mechanic's color
        m0 = Image.fromarray(((np.array(layer)[..., 3] > 0) * 255).astype(np.uint8)); grow = lambda r: np.array(m0.filter(ImageFilter.MaxFilter(2 * r + 1))) > 0
        halo = np.zeros(im.size[::-1] + (4,), np.uint8); col = tuple(int(155 + 100 * c) if c == 1 else int(255 * c * .9) for c in tint)
        halo[grow(1) & ~(np.array(m0) > 0)] = col + (255,); halo[grow(2) & ~grow(1)] = tuple(c * 2 // 3 for c in col) + (255,); im.alpha_composite(Image.fromarray(halo))
    im.alpha_composite(layer); k.m.text(im, x0 + 12, BAR_Y - 1, words, 'normal', k.W, (10, 10, 10)); return w

def screen(mech=None, on=False):
    im = Image.open(D + 'moves_rom.png').convert('RGBA')        # a capture of the ROM's move menu: the plates' height is the ROM's, a constant, with or without the toggle
    if mech: w = toggle(im, mech, on); print(f'{MECHS[mech][0]:16} bar {w:3} px of {WINDOW - 6}', 'ON' if on else 'off')
    return im

L = []
for mech, name, note in (('mega', 'Mega', 'ya en la ROM'), ('z', 'Movimiento Z', 'cristal Z'), ('ultra', 'Ultraexplosión', 'cristal'),
                         ('dynamax', 'Dinamax', 'muñequera'), ('tera', 'Tera', 'orbe reducido')):
    L.append((f'{name}: apagado ({note})', screen(mech))); L.append((f'{name}: START, encendido', screen(mech, True)))
L.append(('HOY: las demás, sin botón', screen()))
k.sheet('combate_mecanicas', L, cols=2, z=2)
if k.MISSING: print('MISSING SIGNS:', k.MISSING)
