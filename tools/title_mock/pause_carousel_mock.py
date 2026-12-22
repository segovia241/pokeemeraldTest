#!/usr/bin/env python3
"""Sketch: the carousel of options at the foot with the team's cards as they are in the game, laid three across.
Run from the project's root (it takes the cards from a capture of the game, /tmp/et/m3/u00.png). A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('i', 'tools/title_mock/pause_ideas_mock.py'); i_ = importlib.util.module_from_spec(spec); spec.loader.exec_module(i_)
m = i_.m; OPTIONS = i_.OPTIONS

def frame(sel, team):
    im = i_.world(0.45); d = ImageDraw.Draw(im); n = len(OPTIONS)
    real = Image.open('/tmp/et/m3/u00.png').convert('RGB').resize((240, 160), Image.NEAREST)
    for c in range(team):
        card = real.crop((106 + (c % 2) * 68, (c // 2) * 48, 106 + (c % 2) * 68 + 64, (c // 2) * 48 + 42))
        im.paste(card, (20 + (c % 3) * 68, 3 + (c // 3) * 46))
    for off in (-1, 1, 0):
        name, icon, info = OPTIONS[(sel + off) % n]; chosen = off == 0
        w, h = (124, 40) if chosen else (104, 32); x = 120 - w // 2 + off * 126; y = 99 if chosen else 105
        shape = [(x, y), (x + w - 8, y), (x + w, y + 8), (x + w, y + h), (x + 8, y + h), (x, y + h - 8)]
        d.polygon([(p[0] + 1, p[1] + 2) for p in shape], fill=(6, 8, 12)); d.polygon(shape, fill=i_.LIT if chosen else i_.DARK)
        if chosen: d.polygon([(x, y), (x + w - 8, y), (x + w, y + 8), (x + w, y + 10), (x, y + 10)], fill=(40, 100, 160))
        d.line(shape + [shape[0]], fill=(140, 205, 255) if chosen else (64, 74, 100))
        sc = 1.25 if chosen else 1
        i_.icon_in(im, icon, chosen, (x - 1, y + h // 2 - int(16 * sc)), shape, scale=sc, alpha=1 if chosen else 0.7)
        if chosen:
            m.text(im, x + 48, y + 5, name, 'narrow', (255, 255, 255)); m.text(im, x + 48, y + 20, info, 'small', i_.INFO)
        else:
            m.text(im, x + 38, y + 8, name, 'small', i_.SOFT)
    d.polygon([(52, 119), (57, 114), (57, 124)], fill=(140, 205, 255)); d.polygon([(188, 119), (183, 114), (183, 124)], fill=(140, 205, 255))
    i_.foot(im, d)
    return Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(frame(2, 6).resize((720, 480), Image.NEAREST), (8, 8))
    out.paste(frame(3, 6), (736, 8)); out.paste(frame(1, 2), (736, 176))
    out.save('previews/menu/menu_pausa_carrusel.png')

if __name__ == '__main__':
    main()
