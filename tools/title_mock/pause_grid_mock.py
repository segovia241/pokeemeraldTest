#!/usr/bin/env python3
"""Sketch of the second pause menu with buttons as in Black 2 / White 2: each icon stands at its button's left
edge, which is what its own cut edge is made for. Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('k', 'tools/title_mock/pause_dock_mock.py'); k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
m = k.m; D = k.D
OPTIONS = [('Pokédex', 'pokedex'), ('Pokémon', 'pokemon'), ('Bag', 'bag'), ('PokéNav', 'town_map'), ('JOAQUIN', 'trainer_card'), ('Save', 'save'), ('Options', 'options')]
BW, BH, TAB = 114, 21, 4

def button(im, d, x, y, name, icon, chosen):
    fill = (28, 78, 130) if chosen else (30, 32, 40); top = (44, 104, 164) if chosen else (44, 47, 58); edge = (170, 220, 255) if chosen else (96, 100, 116)
    # the body, with a raised tab over its left part
    shape = [(x, y - TAB), (x + 40, y - TAB), (x + 46, y), (x + BW, y), (x + BW, y + BH), (x, y + BH)]
    d.polygon(shape, fill=fill); d.polygon([(x, y - TAB), (x + 40, y - TAB), (x + 46, y), (x + BW, y), (x + BW, y + 6), (x, y + 6)], fill=top)
    d.line(shape + [shape[0]], fill=edge)
    if chosen: d.line([(x - 1, y - TAB - 1), (x + 41, y - TAB - 1), (x + 47, y - 1), (x + BW + 1, y - 1), (x + BW + 1, y + BH + 1), (x - 1, y + BH + 1), (x - 1, y - TAB - 1)], fill=(120, 190, 255))
    ic = Image.open(D + icon + ('_selected' if chosen else '') + '.png').convert('RGBA')
    im.paste(ic.crop((1, 0, 32, 32)), (x + 1, y - 8), ic.crop((1, 0, 32, 32)))       # flush with the button's left edge
    m.text(im, x + 45, y + 2, name, 'narrow', (255, 255, 255) if chosen else (214, 218, 228))

def frame(sel):
    im = k.BG.copy(); d = ImageDraw.Draw(im); k.team_strip(im, d)
    for i, (name, icon) in enumerate(OPTIONS):
        button(im, d, 4 + (i % 2) * 118, 43 + (i // 2) * 26, name, icon, i == sel)
    d.rectangle((0, 144, 240, 160), fill=k.PANEL); d.line((0, 144, 240, 144), fill=k.ACCENT)
    m.text(im, 5, 143, 'LITTLEROOT TOWN', 'narrow', k.INK)
    x = 198; x = k.keycap(im, d, x, 148, 'B'); m.text(im, x, 145, 'Close', 'small', k.SOFT)
    return Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8))

def main():
    a = frame(1).resize((720, 480), Image.NEAREST)
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(a, (8, 8))
    for i, sel in enumerate((2, 5)): out.paste(frame(sel), (736, 8 + i * 168))
    out.save('previews/menu/menu_pausa_v2_botones.png')

if __name__ == '__main__':
    main()
