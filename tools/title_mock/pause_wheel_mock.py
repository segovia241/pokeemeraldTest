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

def faded(name, alpha, scale=1):
    ic = Image.open(D + name + '.png').convert('RGBA')
    if scale != 1: ic = ic.resize((int(32 * scale), int(32 * scale)), Image.NEAREST)
    a = np.asarray(ic).copy(); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); return Image.fromarray(a)

def base(sel, arc):
    w = m.world(); im = Image.fromarray((np.asarray(w).astype(float) * 0.45).astype(np.uint8)); d = ImageDraw.Draw(im)
    cy = 68
    # no disc: the icons float over the map and turn around a point beyond the left edge
    if arc:
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.ellipse((-150, cy - 100, 50, cy + 100), outline=(150, 200, 255, 110)); im.paste(ov, (0, 0), ov)
    for k, yy in ((-1, cy - 58), (1, cy + 34)):
        ic = faded(OPTIONS[(sel + k) % len(OPTIONS)][1], 0.4, 0.75); im.paste(ic, (-4, yy), ic)
    ic = faded(OPTIONS[sel][1] + '_selected', 1, 1.5); im.paste(ic, (-1, cy - 24), ic)
    name = OPTIONS[sel][0]; tw = m.width(name, 'narrow')
    m.text(im, 53, cy - 7, name, 'narrow', (10, 12, 20)); m.text(im, 52, cy - 8, name, 'narrow', (255, 255, 255))
    d.line((52, cy + 9, 52 + tw, cy + 9), fill=ACCENT)
    d.polygon([(14, cy - 64), (18, cy - 59), (10, cy - 59)], fill=(120, 200, 255)); d.polygon([(14, cy + 66), (18, cy + 61), (10, cy + 61)], fill=(120, 200, 255))
    # a taller bar: the place's name in the bigger font, whole
    d.rectangle((0, 140, 240, 160), fill=(16, 18, 28)); d.line((0, 140, 240, 140), fill=ACCENT)
    m.text(im, 6, 142, 'LITTLEROOT TOWN', 'narrow', INK)
    x = 116; x = keycap(im, d, x, 146, 'SEL'); x = m.text(im, x, 143, 'Save', 'small', SOFT) + 4
    x = keycap(im, d, x, 146, 'L'); x = m.text(im, x, 143, 'Opt.', 'small', SOFT) + 4
    x = keycap(im, d, x, 146, 'B'); m.text(im, x, 143, 'Close', 'small', SOFT)
    return im, d

def team_two_columns(im, d):
    for i in range(6):
        x = 128 + (i % 2) * 56; y = 4 + (i // 2) * 44
        if i < len(MONS):
            name, lv, cur, mx, ic, gender, status = MONS[i]
            d.rounded_rectangle((x, y, x + 52, y + 40), 5, fill=CARD)
            im.paste(ic, (x, y - 6), ic); t = 'Lv%d' % lv; m.text(im, x + 50 - m.width(t), y + 2, t, 'small', GOLD)
            m.text(im, x + 5, y + 18, name, 'small', INK); m.hp(d, x + 5, y + 34, 42, cur, mx, (70, 74, 90))
        else:
            d.rounded_rectangle((x, y, x + 52, y + 40), 5, outline=(60, 68, 90))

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
    for title, arc in (('A: sin fondo, solo iconos', False), ('B: sin fondo, con un arco fino', True)):
        im, d = base(2, arc); team_two_columns(im, d); pics.append((title, im))
    out = Image.new('RGB', (len(pics) * 488 + 8, 356), (18, 18, 22)); dd = ImageDraw.Draw(out)
    for i, (n, im) in enumerate(pics):
        im = Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8)); dd.text((8 + i * 488, 6), n, fill=(240, 240, 240)); out.paste(im.resize((480, 320), Image.NEAREST), (8 + i * 488, 28))
    out.save('previews/menu/menu_pausa_ruleta_v4.png')

if __name__ == '__main__':
    main()
