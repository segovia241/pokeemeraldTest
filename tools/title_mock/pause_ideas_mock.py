#!/usr/bin/env python3
"""Three sketches of an own pause menu (not Black 2's): in each, the options' icons are cut by a shape of the
menu itself. Run from the project's root. Sketches only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageChops
spec = importlib.util.spec_from_file_location('g', 'tools/title_mock/pause_grid_mock.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
k = g.k; m = g.m; D = g.D
OPTIONS = [('Pokédex', 'pokedex', 'Seen 212'), ('Pokémon', 'pokemon', '6 in team'), ('Bag', 'bag', '24 items'), ('PokéNav', 'town_map', ''), ('JOAQUIN', 'trainer_card', '8 badges')]
ACCENT = (60, 150, 230); DARK = (18, 21, 32); LIT = (26, 70, 120); INK = (236, 240, 248); SOFT = (150, 160, 182); INFO = (150, 200, 250)

def world(level): return Image.fromarray((np.asarray(m.world()).astype(float) * level).astype(np.uint8))

def icon_in(im, name, chosen, at, shape, scale=1, alpha=1.0):
    """The icon drawn only inside `shape` (a polygon): the shape is what cuts it."""
    ic = Image.open(D + name + ('_selected' if chosen else '') + '.png').convert('RGBA')
    if scale != 1: ic = ic.resize((int(32 * scale), int(32 * scale)), Image.NEAREST)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); lay.paste(ic, at)
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).polygon(shape, fill=255)
    a = ImageChops.multiply(lay.split()[3], mask).point(lambda v: int(v * alpha)); im.paste(lay, (0, 0), a)

def foot(im, d, keys=True):
    d.rectangle((0, 144, 240, 160), fill=(14, 16, 24)); d.line((0, 144, 240, 144), fill=ACCENT)
    m.text(im, 5, 143, 'LITTLEROOT TOWN', 'narrow', INK)
    x = 122; x = k.keycap(im, d, x, 148, 'SEL'); x = m.text(im, x, 145, 'Save', 'small', SOFT) + 4
    x = k.keycap(im, d, x, 148, 'L'); x = m.text(im, x, 145, 'Opt.', 'small', SOFT) + 4
    x = k.keycap(im, d, x, 148, 'B'); m.text(im, x, 145, 'Close', 'small', SOFT)

def tabs(sel):
    """A: tabs that come out of the left edge, all in view; the chosen one comes out further with its name."""
    im = world(0.45); d = ImageDraw.Draw(im)
    try:        # the team's cards as they are in the game today
        real = Image.open('/tmp/et/m3/u00.png').convert('RGB').resize((240, 160), Image.NEAREST); im.paste(real.crop((104, 0, 240, 140)), (104, 0))
    except FileNotFoundError: pass
    d = ImageDraw.Draw(im)
    for i, (name, icon, info) in enumerate(OPTIONS):
        y = 4 + i * 27; chosen = i == sel; w = 98 if chosen else 34
        shape = [(0, y), (w, y), (w + 8, y + 12), (w, y + 24), (0, y + 24)]
        d.polygon([(p[0] + 1, p[1] + 2) for p in shape], fill=(6, 8, 12)); d.polygon(shape, fill=LIT if chosen else DARK)
        if chosen: d.polygon([(0, y), (w, y), (w + 4, y + 6), (0, y + 6)], fill=(40, 100, 160))
        d.line(shape[:4] + [shape[4]], fill=(140, 205, 255) if chosen else (64, 74, 100))
        icon_in(im, icon, chosen, (-1, y - 4), shape, alpha=1 if chosen else 0.85)
        if chosen:
            m.text(im, 37, y, name, 'narrow', (255, 255, 255)); m.text(im, 37, y + 11, info, 'small', INFO)
    foot(im, d); return im

def chips(sel):
    """B: slanted chips along the foot, all in view; each chip's slanted edge cuts its icon, the chosen chip is wide."""
    im = world(0.6); d = ImageDraw.Draw(im); g.team(im, d)
    x = 6
    for i, (name, icon, info) in enumerate(OPTIONS):
        chosen = i == sel; w = 104 if chosen else 28; top = 100 if chosen else 106; bot = 140; s = 10
        shape = [(x + s, top), (x + w + s, top), (x + w, bot), (x, bot)]
        d.polygon([(p[0] + 1, p[1] + 2) for p in shape], fill=(6, 8, 12)); d.polygon(shape, fill=LIT if chosen else DARK)
        if chosen: d.polygon([(x + s, top), (x + w + s, top), (x + w + s - 2, top + 8), (x + s - 2, top + 8)], fill=(40, 100, 160))
        d.line(shape + [shape[0]], fill=(140, 205, 255) if chosen else (64, 74, 100))
        icon_in(im, icon, chosen, (x + 2, top + (bot - top) // 2 - 16), shape, alpha=1 if chosen else 0.85)
        if chosen:
            m.text(im, x + 40, top + 8, name, 'narrow', (255, 255, 255)); m.text(im, x + 40, top + 20, info, 'small', INFO)
        x += w + 5
    foot(im, d); return im

def carousel(sel):
    """C: one big card at the foot with its neighbors peeking in from the sides; each card's left edge cuts its icon."""
    im = world(0.6); d = ImageDraw.Draw(im); g.team(im, d); n = len(OPTIONS)
    for off in (-1, 1, 0):
        name, icon, info = OPTIONS[(sel + off) % n]; chosen = off == 0
        w, h = (124, 40) if chosen else (104, 32); x = 120 - w // 2 + off * 126; y = 98 if chosen else 104
        shape = [(x, y), (x + w - 8, y), (x + w, y + 8), (x + w, y + h), (x + 8, y + h), (x, y + h - 8)]
        d.polygon([(p[0] + 1, p[1] + 2) for p in shape], fill=(6, 8, 12)); d.polygon(shape, fill=LIT if chosen else DARK)
        if chosen: d.polygon([(x, y), (x + w - 8, y), (x + w, y + 8), (x + w, y + 10), (x, y + 10)], fill=(40, 100, 160))
        d.line(shape + [shape[0]], fill=(140, 205, 255) if chosen else (64, 74, 100))
        sc = 1.25 if chosen else 1
        icon_in(im, icon, chosen, (x - 1, y + h // 2 - int(16 * sc)), shape, scale=sc, alpha=1 if chosen else 0.7)
        if chosen:
            m.text(im, x + 48, y + 5, name, 'narrow', (255, 255, 255)); m.text(im, x + 48, y + 20, info, 'small', INFO)
        else:
            m.text(im, x + 38, y + 8, name, 'small', SOFT)
    d.polygon([(52, 118), (57, 113), (57, 123)], fill=(140, 205, 255)); d.polygon([(188, 118), (183, 113), (183, 123)], fill=(140, 205, 255))
    foot(im, d); return im

def main():
    pics = [('A: pestañas que salen del borde izquierdo', tabs(2)), ('B: fichas inclinadas al pie', chips(2)), ('C: carrusel de tarjetas al pie', carousel(2))]
    out = Image.new('RGB', (3 * 488 + 8, 356), (18, 18, 22)); dd = ImageDraw.Draw(out)
    for i, (n, im) in enumerate(pics):
        im = Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8)); dd.text((8 + i * 488, 6), n, fill=(240, 240, 240)); out.paste(im.resize((480, 320), Image.NEAREST), (8 + i * 488, 28))
    out.save('previews/menu/menu_pausa_ideas.png')

if __name__ == '__main__':
    main()
