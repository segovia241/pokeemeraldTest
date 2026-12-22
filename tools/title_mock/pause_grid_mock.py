#!/usr/bin/env python3
"""Sketch of the second pause menu with buttons as in Black 2 / White 2: big buttons, each icon standing at its
button's left edge (what its own cut edge is made for). Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('k', 'tools/title_mock/pause_dock_mock.py'); k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
m = k.m; D = k.D
OPTIONS = [('Pokémon', 'pokemon'), ('Pokédex', 'pokedex'), ('Bag', 'bag'), ('JOAQUIN', 'trainer_card'), ('PokéNav', 'town_map'), ('Save', 'save')]
BW, BH, TAB = 113, 29, 5

def backdrop(over_map):
    if over_map:
        return Image.fromarray((np.asarray(m.world()).astype(float) * 0.32).astype(np.uint8))
    im = Image.new('RGB', (240, 160), (38, 40, 46)); d = ImageDraw.Draw(im)
    for x in range(0, 240, 8): d.line((x, 0, x, 160), fill=(44, 46, 53))
    for y in range(0, 160, 8): d.line((0, y, 240, y), fill=(44, 46, 53))
    return im

def button(im, d, x, y, name, icon, chosen):
    lo = (22, 64, 112) if chosen else (24, 25, 30); hi = (40, 98, 158) if chosen else (46, 48, 56); edge = (176, 224, 255) if chosen else (112, 116, 128)
    shape = [(x, y - TAB), (x + 38, y - TAB), (x + 45, y), (x + BW, y), (x + BW, y + BH), (x, y + BH)]
    d.polygon([(p[0] + 1, p[1] + 2) for p in shape], fill=(8, 9, 12))                      # its shadow
    d.polygon(shape, fill=lo)
    d.polygon([(x, y - TAB), (x + 38, y - TAB), (x + 45, y), (x + BW, y), (x + BW, y + 11), (x, y + 11)], fill=hi)      # the lit upper band
    d.line((x + 1, y + BH - 1, x + BW - 1, y + BH - 1), fill=tuple(max(0, c - 10) for c in lo))
    d.line(shape + [shape[0]], fill=edge)
    if chosen:
        d.line([(x - 1, y - TAB - 1), (x + 39, y - TAB - 1), (x + 46, y - 1), (x + BW + 1, y - 1), (x + BW + 1, y + BH + 1), (x - 1, y + BH + 1), (x - 1, y - TAB - 1)], fill=(96, 176, 250))
    ic = Image.open(D + icon + ('_selected' if chosen else '') + '.png').convert('RGBA').crop((1, 0, 32, 32))
    im.paste(ic, (x + 1, y - 3), ic)                                                       # flush with the button's left edge
    m.text(im, x + 47, y + 7, name, 'narrow', (10, 12, 18)); m.text(im, x + 46, y + 6, name, 'narrow', (255, 255, 255) if chosen else (222, 225, 232))

def team(im, d):
    d.rectangle((0, 0, 240, 29), fill=(16, 17, 22)); d.line((0, 29, 240, 29), fill=(96, 100, 112))
    for i, (name, pal, lv, hp, mx, state, t1, t2) in enumerate(k.TEAM):
        x = i * 40
        if i: d.line((x, 4, x, 25), fill=(40, 42, 50))
        ic = m.mon_icon(name, pal)
        if hp == 0: a = np.asarray(ic).copy(); a[..., :3] = (a[..., :3] * 0.4).astype(np.uint8); ic = Image.fromarray(a)
        im.paste(ic, (x + 4, -7), ic)
        if hp:
            col, edge = k.HP['g' if hp * 2 > mx else 'y' if hp * 5 > mx else 'r']; f = max(1, 30 * hp // mx)
            d.rectangle((x + 5, 23, x + 35, 25), fill=(4, 5, 8)); d.rectangle((x + 5, 23, x + 5 + f, 25), fill=edge); d.line((x + 5, 24, x + 5 + f, 24), fill=col)
        if state: sw = m.width(state); d.rounded_rectangle((x + 38 - sw - 3, 13, x + 38, 21), 2, fill=k.STATE[state]); m.text(im, x + 38 - sw - 1, 9, state, 'small', (255, 255, 255) if state == 'FNT' else (20, 16, 4))

def frame(sel, over_map):
    im = backdrop(over_map); d = ImageDraw.Draw(im); team(im, d)
    for i, (name, icon) in enumerate(OPTIONS):
        button(im, d, 5 + (i % 2) * 118, 41 + (i // 2) * 36, name, icon, i == sel)
    d.rectangle((0, 146, 240, 160), fill=(16, 17, 22)); d.line((0, 146, 240, 146), fill=(96, 100, 112))
    m.text(im, 5, 144, 'LITTLEROOT TOWN', 'small', (222, 225, 232))
    x = 146; x = k.keycap(im, d, x, 149, 'L'); x = m.text(im, x, 146, 'Options', 'small', k.SOFT) + 5
    x = k.keycap(im, d, x, 149, 'B'); m.text(im, x, 146, 'Close', 'small', k.SOFT)
    return Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 * 2 + 24, 480 + 40), (18, 18, 22)); dd = ImageDraw.Draw(out)
    dd.text((8, 6), 'A: fondo propio, como BW2', fill=(240, 240, 240)); dd.text((736, 6), 'B: sobre el mapa oscurecido', fill=(240, 240, 240))
    out.paste(frame(0, False).resize((720, 480), Image.NEAREST), (8, 28)); out.paste(frame(2, True).resize((720, 480), Image.NEAREST), (736, 28))
    out.save('previews/menu/menu_pausa_v2_botones.png')

if __name__ == '__main__':
    main()
