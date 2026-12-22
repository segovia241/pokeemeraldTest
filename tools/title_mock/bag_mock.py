#!/usr/bin/env python3
"""Sketch of the bag in the save screen's manner: the same backdrop and title, the pockets as a strip of cards
with Tessera Kuronia's pocket icons, the chosen item's picture and description at the left, the list at the right,
and what to do with an item as cards along the foot. Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('s', 'tools/title_mock/save_mock2.py'); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
m = s.m; T = s.THEMES['dark']; B = 'tools/kuronia/tessera/bag/'
POCKETS = [('Items', 'pocket_medicine'), ('Poké Balls', 'pocket_items'), ('TMs & HMs', 'pocket_tms_hms'), ('Berries', 'pocket_berries'), ('Key Items', 'pocket_key_items')]
ITEMS = [('Potion', 12, 'potion'), ('Full Heal', 3, 'full_heal'), ('Revive', 2, 'revive'), ('Repel', 8, 'repel'), ('Escape Rope', 1, 'escape_rope'), ('Rare Candy', 5, 'rare_candy')]
DESC = ['Restores the HP', 'of a Pokémon', 'by 20 points.']
PALS = {'full_heal': 'full_heal', 'escape_rope': 'escape_rope'}
LIT, BAND, EDGE_ON, EDGE = (26, 70, 120), (40, 100, 160), (140, 205, 255), (64, 74, 100)

def item_icon(name, pal=None):
    """The item's picture at its own size (24x24), with its own palette."""
    idx = np.asarray(Image.open('graphics/items/icons/%s.png' % name)); cols = m.jasc('../../items/icon_palettes/%s' % (pal or name)) if False else None
    rows = open('graphics/items/icon_palettes/%s.pal' % (pal or name)).read().split('\n')[3:19]; cols = [tuple(int(v) for v in x.split()) for x in rows]
    out = np.zeros((24, 24, 4), np.uint8)
    for y in range(24):
        for x in range(24):
            if idx[y, x] != 0: out[y, x] = cols[idx[y, x]] + (255,)
    return Image.fromarray(out)

def card(d, x, y, w, h, on, cut=6):
    shape = [(x, y), (x + w - cut, y), (x + w, y + cut), (x + w, y + h), (x, y + h)]
    d.polygon([(q[0] + 1, q[1] + 1) for q in shape], fill=(4, 6, 10)); d.polygon(shape, fill=LIT if on else (20, 24, 36))
    if on: d.polygon([(x, y), (x + w - cut, y), (x + w, y + cut), (x, y + cut)], fill=BAND)
    d.line(shape + [shape[0]], fill=EDGE_ON if on else EDGE)

def backdrop():
    im = Image.new('RGBA', (240, 160), T['back'] + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=T['grid'])
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=T['grid'])
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=T['back2']); d.line((168, 0, 104, 160), fill=T['slant'], width=2)
    mark = Image.open(B + 'emblem.png').convert('RGBA').resize((112, 112), Image.BILINEAR); a = np.asarray(mark).copy(); a[..., 3] = (a[..., 3] * 0.10).astype(np.uint8)
    im.alpha_composite(Image.fromarray(a), (150, 70)); return im

def frame(pocket=0, row=0, actions=None, action=0):
    im = backdrop(); d = ImageDraw.Draw(im)
    ic = Image.open('tools/kuronia/tessera/menu_icons/bag_selected.png').convert('RGBA').crop((1, 3, 32, 29)); im.alpha_composite(ic, (0, 0)); d = ImageDraw.Draw(im)
    m.text(im, 36, 4, 'Bag', 'narrow', T['ink']); t = '$3000'; m.text(im, 234 - m.width(t), 6, t, 'small', T['soft'])
    # the pockets: a strip of cards, the open one wide with its name
    x = 5
    for i, (name, icon) in enumerate(POCKETS):
        on = i == pocket; w = 92 if on else 30
        card(d, x, 26, w, 20, on); pi = Image.open(B + icon + '.png').convert('RGBA')
        if not on: a = np.asarray(pi).copy(); a[..., 3] = (a[..., 3] * 0.75).astype(np.uint8); pi = Image.fromarray(a)
        im.alpha_composite(pi, (x, 24)); d = ImageDraw.Draw(im)
        if on: m.text(im, x + 34, 28, name, 'small', (255, 255, 255))
        x += w + 4
    # the chosen item: its picture (at its own size) on a stand, its name and count, then what it does
    d.rounded_rectangle((5, 50, 92, 134), 5, fill=T['panel'], outline=T['edge']); d.rectangle((6, 53, 91, 80), fill=T['band'])
    slot = Image.open(s.S + 'k_ball_slot.png').convert('RGBA'); im.alpha_composite(slot, (11, 64))
    im.alpha_composite(item_icon(ITEMS[row][2], PALS.get(ITEMS[row][2])), (15, 52)); d = ImageDraw.Draw(im)
    q = 'x%d' % ITEMS[row][1]; m.text(im, 86 - m.width(q, 'narrow'), 58, q, 'narrow', (255, 255, 255))
    m.text(im, 11, 81, ITEMS[row][0], 'narrow', (255, 255, 255)); d.line((11, 97, 86, 97), fill=T['slant'])
    for i, line in enumerate(DESC): m.text(im, 11, 97 + i * 12, line, 'small', T['soft'])
    # the list: the chosen row is a card like the rest of the menus'
    d.rounded_rectangle((96, 50, 234, 134), 5, fill=T['panel'], outline=T['edge'])
    for i, (name, n, icon) in enumerate(ITEMS):
        y = 53 + i * 13; on = i == row
        if on:
            shape = [(98, y), (227, y), (232, y + 5), (232, y + 12), (98, y + 12)]
            d.polygon(shape, fill=LIT); d.polygon([(98, y), (227, y), (231, y + 4), (98, y + 4)], fill=BAND); d.line(shape + [shape[0]], fill=EDGE_ON); d.rectangle((98, y, 100, y + 12), fill=EDGE_ON)
        m.text(im, 105, y - 1, name, 'small', (255, 255, 255) if on else T['ink']); q = 'x%d' % n; m.text(im, 227 - m.width(q), y - 1, q, 'small', (200, 220, 250) if on else T['soft'])
    d.polygon([(165, 132), (169, 128), (161, 128)], fill=EDGE_ON)
    # what to do with it
    if actions:
        w = (232 - 4 * (len(actions) - 1)) // len(actions)
        for i, a_ in enumerate(actions):
            x = 4 + i * (w + 4); on = i == action; card(d, x, 138, w, 19, on)
            m.text(im, x + (w - m.width(a_, 'small')) // 2, 140, a_, 'small', (255, 255, 255) if on else (170, 178, 198))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(frame(0, 0, ('Use', 'Give', 'Toss', 'Cancel')).resize((720, 480), Image.NEAREST), (8, 8))
    out.paste(frame(0, 2), (736, 8)); out.paste(frame(3, 0), (736, 176))
    out.save('previews/menu/mochila_boceto.png')

if __name__ == '__main__':
    main()
