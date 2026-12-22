#!/usr/bin/env python3
"""Sketches of the pause menu as a wheel over the map (240x160). Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('m', 'tools/title_mock/pause_menu_mock.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D = 'tools/kuronia/tessera/menu_icons/'
OPTIONS = [('Pokédex', 'pokedex'), ('Pokémon', 'pokemon'), ('Bag', 'bag'), ('PokéNav', 'town_map'), ('JOAQUIN', 'trainer_card')]
ACCENT = (60, 150, 230); CARD = (26, 30, 42); INK = (226, 232, 244); SOFT = (140, 150, 170); SEL = (34, 104, 170); KEY = (70, 84, 112); GOLD = (250, 214, 90)
MONS = [m.MONS[0] + ('M', None), m.MONS[1] + (None, 'PAR')]

def keycap(im, d, x, y, label):
    w = m.width(label, 'small') + 5; d.rounded_rectangle((x, y, x + w, y + 9), 3, fill=KEY); m.text(im, x + 3, y - 3, label, 'small', (255, 255, 255)); return x + w + 2

def base(sel):
    w = m.world(); im = Image.fromarray((np.asarray(w).astype(float) * 0.5).astype(np.uint8)); d = ImageDraw.Draw(im)
    cx, cy, r = -46, 73, 98
    d.ellipse((cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), fill=(58, 68, 94)); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CARD)
    d.ellipse((cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16), outline=(44, 52, 72))
    # the chosen option: a lit band across the wheel that goes on as a tag with its name
    name = OPTIONS[sel][0]; tw = m.width(name, 'narrow')
    # no fill behind it: the chosen one is the bright one, with its name on a dark tag beside the wheel
    d.polygon([(cx + r + 1, cy - 9), (cx + r + tw + 12, cy - 9), (cx + r + tw + 18, cy), (cx + r + tw + 12, cy + 9), (cx + r + 1, cy + 9)], fill=CARD)
    d.line((cx + r + 4, cy + 9, cx + r + tw + 12, cy + 9), fill=ACCENT)
    ic = Image.open(D + OPTIONS[sel][1] + '_selected.png').convert('RGBA'); im.paste(ic, (-1, cy - 16), ic)
    m.text(im, cx + r + 6, cy - 8, name, 'narrow', (255, 255, 255))
    # the one before and the one after: on the wheel, half seen through
    for k, yy in ((-1, cy - 56), (1, cy + 24)):
        ic = Image.open(D + OPTIONS[(sel + k) % len(OPTIONS)][1] + '.png').convert('RGBA')
        a = np.asarray(ic).copy(); a[..., 3] = (a[..., 3] * 0.45).astype(np.uint8); ic = Image.fromarray(a)
        im.paste(ic, (-3, yy), ic)
    d.polygon([(40, cy - 31), (44, cy - 26), (36, cy - 26)], fill=(120, 200, 255)); d.polygon([(40, cy + 31), (44, cy + 26), (36, cy + 26)], fill=(120, 200, 255))
    d.rectangle((0, 146, 240, 160), fill=(16, 18, 28)); d.line((0, 146, 240, 146), fill=ACCENT)
    m.text(im, 5, 144, 'LITTLEROOT TOWN', 'small', INK)
    x = 104; x = keycap(im, d, x, 149, 'SEL'); x = m.text(im, x, 146, 'Save', 'small', SOFT) + 5
    x = keycap(im, d, x, 149, 'L'); x = m.text(im, x, 146, 'Option', 'small', SOFT) + 5
    x = keycap(im, d, x, 149, 'B'); m.text(im, x, 146, 'Close', 'small', SOFT)
    return im, d

def team_two_columns(im, d):
    for i in range(6):
        x = 128 + (i % 2) * 56; y = 5 + (i // 2) * 46
        if i < len(MONS):
            name, lv, cur, mx, ic, gender, status = MONS[i]
            d.rounded_rectangle((x, y, x + 52, y + 42), 5, fill=CARD)
            im.paste(ic, (x, y - 6), ic); t = 'Lv%d' % lv; m.text(im, x + 50 - m.width(t), y + 2, t, 'small', GOLD)
            m.text(im, x + 5, y + 19, name, 'small', INK); m.hp(d, x + 5, y + 36, 42, cur, mx, (70, 74, 90))
        else:
            d.rounded_rectangle((x, y, x + 52, y + 42), 5, outline=(60, 68, 90))

def team_big_cards(im, d):
    for i in range(6):
        x = 132; y = 3 + i * 24
        if i < len(MONS):
            name, lv, cur, mx, ic, gender, status = MONS[i]
            d.rounded_rectangle((x, y, x + 104, y + 21), 5, fill=CARD)
            im.paste(ic, (x - 2, y - 10), ic); nx = m.text(im, x + 30, y - 3, name, 'narrow', INK)
            if gender: d.rectangle((nx + 2, y + 3, nx + 6, y + 7), outline=(90, 170, 255)); d.line((nx + 6, y + 3, nx + 8, y + 1), fill=(90, 170, 255))
            t = 'Lv%d' % lv; m.text(im, x + 102 - m.width(t), y - 3, t, 'small', GOLD)
            m.hp(d, x + 31, y + 14, 26, cur, mx, (70, 74, 90)); t = '%d/%d' % (cur, mx); m.text(im, x + 102 - m.width(t), y + 8, t, 'small', SOFT)
            if status: d.rounded_rectangle((x + 4, y + 13, x + 26, y + 20), 2, fill=(214, 170, 40)); m.text(im, x + 6, y + 9, status, 'small', (30, 24, 8))
        else:
            d.rounded_rectangle((x, y, x + 104, y + 21), 5, outline=(60, 68, 90))

def main():
    pics = []
    for title, team in (('Equipo en 2 columnas anchas, sin fondo azul en la ruleta', team_two_columns),):
        im, d = base(2); team(im, d); pics.append((title, im))
    out = Image.new('RGB', (len(pics) * 488 + 8, 356), (18, 18, 22)); dd = ImageDraw.Draw(out)
    for i, (n, im) in enumerate(pics):
        im = Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8)); dd.text((8 + i * 488, 6), n, fill=(240, 240, 240)); out.paste(im.resize((480, 320), Image.NEAREST), (8 + i * 488, 28))
    out.save('previews/menu/menu_pausa_ruleta_v3.png')

if __name__ == '__main__':
    main()
