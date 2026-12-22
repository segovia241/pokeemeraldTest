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
    for k, yy in ((-1, cy - 58), (1, cy + 28)):
        ic = faded(OPTIONS[(sel + k) % len(OPTIONS)][1], 0.7); im.paste(ic, (-6, yy), ic)
    ic = faded(OPTIONS[sel][1] + '_selected', 1, 1.5); im.paste(ic, (-1, cy - 24), ic)
    name = OPTIONS[sel][0]; tw = m.width(name, 'narrow')
    m.text(im, 57, cy - 7, name, 'narrow', (10, 12, 20)); m.text(im, 56, cy - 8, name, 'narrow', (255, 255, 255))
    d.line((56, cy + 9, 56 + tw, cy + 9), fill=ACCENT)
    d.polygon([(34, cy - 44), (38, cy - 39), (30, cy - 39)], fill=(120, 200, 255)); d.polygon([(34, cy + 46), (38, cy + 41), (30, cy + 41)], fill=(120, 200, 255))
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

TYPES = [((112, 88, 216), (248, 208, 48)), ((112, 88, 216), (150, 216, 216))]

def team_rich_cards(im, d):
    """Two columns; each card: a band in the colors of its types, a lit panel behind the icon, the level on a tab, HP as bar and number."""
    for i in range(6):
        x = 126 + (i % 2) * 57; y = 3 + (i // 2) * 45; w = 54; h = 42
        if i >= len(MONS):
            d.rounded_rectangle((x, y, x + w, y + h), 5, outline=(52, 60, 82)); d.ellipse((x + w // 2 - 5, y + h // 2 - 5, x + w // 2 + 5, y + h // 2 + 5), outline=(52, 60, 82))
            d.line((x + w // 2 - 5, y + h // 2, x + w // 2 + 5, y + h // 2), fill=(52, 60, 82)); continue
        name, lv, cur, mx, ic, gender, status = MONS[i]; t1, t2 = TYPES[i]
        d.rounded_rectangle((x + 1, y + 2, x + w + 1, y + h + 2), 5, fill=(6, 8, 14))           # drop shadow
        d.rounded_rectangle((x, y, x + w, y + h), 5, fill=CARD, outline=(70, 84, 116) if i else ACCENT)
        d.polygon([(x + 4, y + 1), (x + 34, y + 1), (x + 24, y + 22), (x + 4, y + 22)], fill=(40, 48, 70))   # lit panel behind the icon
        d.rectangle((x + 1, y + 5, x + 3, y + 20), fill=t1); d.rectangle((x + 1, y + 21, x + 3, y + h - 5), fill=t2)  # the types' band
        im.paste(ic, (x + 1, y - 7), ic)
        t = 'Lv%d' % lv; tw = m.width(t); d.rounded_rectangle((x + w - tw - 5, y + 3, x + w - 2, y + 12), 3, fill=(14, 16, 26)); m.text(im, x + w - tw - 3, y, t, 'small', GOLD)
        if status: sw = m.width(status); d.rounded_rectangle((x + w - sw - 5, y + 14, x + w - 2, y + 22), 2, fill=(214, 170, 40)); m.text(im, x + w - sw - 3, y + 10, status, 'small', (30, 24, 8))
        m.text(im, x + 7, y + 20, name, 'small', INK)
        d.rounded_rectangle((x + 6, y + 34, x + w - 4, y + 38), 2, fill=(12, 14, 22)); fill = max(1, (w - 12) * cur // mx)
        col = (64, 208, 112) if cur * 2 > mx else (240, 190, 50) if cur * 5 > mx else (232, 72, 64)
        d.rectangle((x + 7, y + 35, x + 7 + fill, y + 37), fill=col); d.line((x + 7, y + 35, x + 7 + fill, y + 35), fill=tuple(min(255, c + 60) for c in col))

def team_wide_cards(im, d):
    """The rich cards grown into the free middle of the screen: HP in numbers, gender and an EXP line as well."""
    EXP = [0.62, 0.3]
    for i in range(6):
        x = 106 + (i % 2) * 67; y = 2 + (i // 2) * 46; w = 64; h = 43
        if i >= len(MONS):
            d.rounded_rectangle((x, y, x + w, y + h), 5, outline=(52, 60, 82)); d.ellipse((x + w // 2 - 6, y + h // 2 - 6, x + w // 2 + 6, y + h // 2 + 6), outline=(52, 60, 82))
            d.line((x + w // 2 - 6, y + h // 2, x + w // 2 + 6, y + h // 2), fill=(52, 60, 82)); continue
        name, lv, cur, mx, ic, gender, status = MONS[i]; t1, t2 = TYPES[i]
        d.rounded_rectangle((x + 1, y + 2, x + w + 1, y + h + 2), 5, fill=(6, 8, 14))
        d.rounded_rectangle((x, y, x + w, y + h), 5, fill=CARD, outline=(70, 84, 116) if i else ACCENT)
        d.polygon([(x + 4, y + 1), (x + 40, y + 1), (x + 29, y + 20), (x + 4, y + 20)], fill=(40, 48, 70))
        d.rectangle((x + 1, y + 5, x + 3, y + 20), fill=t1); d.rectangle((x + 1, y + 21, x + 3, y + h - 5), fill=t2)
        im.paste(ic, (x + 3, y - 9), ic)
        t = 'Lv%d' % lv; tw = m.width(t); d.rounded_rectangle((x + w - tw - 5, y + 3, x + w - 2, y + 12), 3, fill=(14, 16, 26)); m.text(im, x + w - tw - 3, y, t, 'small', GOLD)
        if status: sw = m.width(status); d.rounded_rectangle((x + w - sw - 5, y + 13, x + w - 2, y + 21), 2, fill=(214, 170, 40)); m.text(im, x + w - sw - 3, y + 9, status, 'small', (30, 24, 8))
        nx = m.text(im, x + 7, y + 18, name, 'small', INK)
        if gender: d.rectangle((nx + 2, y + 25, nx + 5, y + 28), outline=(90, 170, 255)); d.line((nx + 5, y + 25, nx + 7, y + 23), fill=(90, 170, 255)); d.line((nx + 5, y + 23, nx + 7, y + 23), fill=(90, 170, 255)); d.line((nx + 7, y + 23, nx + 7, y + 25), fill=(90, 170, 255))
        t = '%d/%d' % (cur, mx); tw = m.width(t); m.text(im, x + w - tw - 3, y + 27, t, 'small', SOFT)
        bw = w - tw - 13; d.rounded_rectangle((x + 6, y + 32, x + 8 + bw, y + 36), 2, fill=(12, 14, 22)); fill = max(1, bw * cur // mx)
        col = (64, 208, 112) if cur * 2 > mx else (240, 190, 50) if cur * 5 > mx else (232, 72, 64)
        d.rectangle((x + 7, y + 33, x + 7 + fill, y + 35), fill=col); d.line((x + 7, y + 33, x + 7 + fill, y + 33), fill=tuple(min(255, c + 60) for c in col))
        d.line((x + 7, y + 39, x + w - 4, y + 39), fill=(12, 14, 22)); d.line((x + 7, y + 39, x + 7 + int((w - 11) * EXP[i]), y + 39), fill=(80, 190, 250))

INFO = ['Seen 212', '2 in team', '24 items', 'Map', '8 badges']

def base_big(sel):
    """The wheel grown into the free left half: the chosen icon at twice its size with a line about it, the neighbors bigger and named."""
    im, d = base(sel, False)
    w = m.world(); bg = Image.fromarray((np.asarray(w).astype(float) * 0.45).astype(np.uint8)); im.paste(bg.crop((0, 0, 104, 140)), (0, 0)); d = ImageDraw.Draw(im)
    cy = 70
    for k, yy in ((-1, cy - 76), (1, cy + 28)):
        o = OPTIONS[(sel + k) % len(OPTIONS)]; ic = faded(o[1], 0.7, 1.5); im.paste(ic, (-12, yy), ic)
        ty = yy + 18 if k > 0 else yy + 22
        m.text(im, 41, ty + 1, o[0], 'small', (10, 12, 20)); m.text(im, 40, ty, o[0], 'small', (150, 160, 180))
    ic = faded(OPTIONS[sel][1] + '_selected', 1, 2); im.paste(ic, (-3, cy - 32), ic)
    name = OPTIONS[sel][0]; tw = m.width(name, 'narrow')
    m.text(im, 63, cy - 15, name, 'narrow', (10, 12, 20)); m.text(im, 62, cy - 16, name, 'narrow', (255, 255, 255))
    d.line((62, cy + 1, 62 + max(tw, 36), cy + 1), fill=ACCENT)
    m.text(im, 63, cy + 1, INFO[sel], 'small', (10, 12, 20)); m.text(im, 62, cy, INFO[sel], 'small', (170, 200, 240))
    d.polygon([(86, cy - 34), (90, cy - 29), (82, cy - 29)], fill=(120, 200, 255)); d.polygon([(86, cy + 34), (90, cy + 29), (82, cy + 29)], fill=(120, 200, 255))
    d.rectangle((0, 140, 104, 160), fill=(16, 18, 28)); d.line((0, 140, 240, 140), fill=ACCENT); m.text(im, 6, 142, 'LITTLEROOT TOWN', 'narrow', INK)
    return im, d

def main():
    pics = []
    for sel in (2, 3, 4):
        im, d = base_big(sel); team_wide_cards(im, d); pics.append(im)
        print(OPTIONS[sel][0], m.width(OPTIONS[sel][0], 'narrow'))
    big = Image.fromarray((np.asarray(pics[0]) >> 3 << 3).astype(np.uint8)).resize((720, 480), Image.NEAREST)
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(big, (8, 8))
    for i, im in enumerate(pics[1:]): out.paste(Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8)), (736, 8 + i * 168))
    out.save('previews/menu/menu_pausa_ruleta_v7.png')

if __name__ == '__main__':
    main()
