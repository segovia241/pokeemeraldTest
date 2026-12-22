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

KEYS = [('Mach Bike', 0, 'mach_bike'), ('Old Rod', 0, 'old_rod'), ('Town Map', 0, 'town_map')]
KEY_DESC = ['A folding bicycle', 'that doubles your', 'speed or better.']

def capsule(d, x0, x1, y, h, fill, edge):
    """A row with pointed ends, as Black 2's list has them."""
    s_ = h // 2; pts = [(x0 + s_, y), (x1 - s_, y), (x1, y + s_), (x1 - s_, y + h), (x0 + s_, y + h), (x0, y + s_)]
    d.polygon(pts, fill=fill); d.line(pts + [pts[0]], fill=edge)

def frame(pocket=0, row=0, actions=None, action=0, items=None, desc=None, registered=None, pocket_name=None, money='3000'):
    items = items or ITEMS; desc = desc or DESC
    im = backdrop(); d = ImageDraw.Draw(im)
    # first row: the bag's icon and title (nothing else comes into that corner), and the pockets at the right
    ic = Image.open('tools/kuronia/tessera/menu_icons/bag_selected.png').convert('RGBA').crop((1, 3, 32, 29)); im.alpha_composite(ic, (0, 1)); d = ImageDraw.Draw(im)
    m.text(im, 36, 5, 'Bag', 'narrow', T['ink'])
    for i, (name, icon) in enumerate(POCKETS):
        on = i == pocket; x = 100 + i * 27
        card(d, x, 3, 24, 19, on, 5); pi = Image.open(B + icon + '.png').convert('RGBA')
        if not on:      # as in Black 2: the closed pockets all in blue, only the open one in its colors
            a = np.asarray(pi).astype(float); g = a[..., :3].mean(axis=2, keepdims=True) / 255.0
            a[..., :3] = np.array([30, 60, 110]) + g * np.array([110, 150, 145]); pi = Image.fromarray(a.astype(np.uint8))
        im.alpha_composite(pi.crop((4, 2, 28, 22)), (x, 2)); d = ImageDraw.Draw(im)
        d.rectangle((x + 10, 26, x + 13, 27), fill=EDGE_ON if on else (50, 58, 80))
    # the chosen item: its picture at its own size on a stand, its count, its name; then what it does, or, once
    # it has been picked, what to do with it: one card under another
    d.rounded_rectangle((5, 32, 92, 140), 5, fill=T['panel'], outline=T['edge']); d.rectangle((6, 35, 91, 62), fill=T['band'])
    slot = Image.open(s.S + 'k_ball_slot.png').convert('RGBA'); im.alpha_composite(slot, (11, 46))
    im.alpha_composite(item_icon(items[row][2], PALS.get(items[row][2])), (15, 34)); d = ImageDraw.Draw(im)
    if items[row][1]: q = 'x%d' % items[row][1]; m.text(im, 86 - m.width(q, 'narrow'), 40, q, 'narrow', (255, 255, 255))
    m.text(im, 11, 63, items[row][0], 'narrow', (255, 255, 255)); d.line((11, 79, 86, 79), fill=T['slant'])
    if actions:     # as the original says it
        m.text(im, 11, 80, items[row][0], 'small', T['ink']); m.text(im, 11, 92, 'is selected.', 'small', T['soft'])
    else:
        for i, line in enumerate(desc): m.text(im, 11, 80 + i * 12, line, 'small', T['soft'])
    # the list: rows with pointed ends, the chosen one lit; a box before each key item says whether SELECT uses
    # it; a bar at the right says where in the list one is
    d.rounded_rectangle((96, 32, 234, 140), 5, fill=T['panel'], outline=T['edge'])
    rows = list(items) + [('Close bag', 0, None)]; left = 109 if registered is not None else 99
    for i, (name, n, icon) in enumerate(rows):
        y = 35 + i * 13; on = i == row
        if registered is not None and icon:
            d.rectangle((99, y + 2, 106, y + 9), fill=(10, 12, 20), outline=EDGE_ON if i == registered else EDGE)
            if i == registered: d.line((101, y + 5, 102, y + 7), fill=(255, 255, 255)); d.line((102, y + 7, 105, y + 3), fill=(255, 255, 255))
        if on:
            capsule(d, left, 226, y, 11, LIT, EDGE_ON); d.line((left + 6, y + 1, 220, y + 1), fill=BAND); d.line((left + 5, y + 2, 221, y + 2), fill=BAND)
            d.polygon([(left + 6, y + 3), (left + 10, y + 5), (left + 6, y + 8)], fill=(255, 255, 255))      # the original's cursor
        else:
            capsule(d, left, 226, y, 11, (18, 22, 34), (18, 22, 34))
        m.text(im, left + 14, y - 2, name, 'small', (255, 255, 255) if on else T['ink'] if icon else T['soft'])
        if n:       # the count in two columns, as the original has it: the sign, then the number against the right
            q = '%d' % n; m.text(im, 219 - m.width(q), y - 2, q, 'small', (255, 255, 255) if on else T['ink']); m.text(im, 200, y - 2, 'x', 'small', (160, 200, 250) if on else T['soft'])
    total = len(rows); shown = min(total, 8); d.rectangle((229, 36, 231, 136), fill=(10, 12, 20)); d.rectangle((229, 36, 231, 36 + 100 * shown // max(total, 8)), fill=T['slant'])
    # what to do with the picked item: one card under another, at the right, over the list's lower rows
    if actions:
        n = len(actions); top = 137 - n * 15
        d.rounded_rectangle((151, top - 3, 231, 138), 4, fill=(6, 8, 14)); d.rounded_rectangle((150, top - 4, 230, 137), 4, fill=(12, 16, 26), outline=T['slant'])
        for i, a_ in enumerate(actions):
            y = top + i * 15; on = i == action; card(d, 154, y, 72, 12, on, 4)
            m.text(im, 160, y - 1, a_, 'small', (255, 255, 255) if on else (170, 178, 198))
    # the foot, after Black 2's: the open pocket's name between arrows (left and right change it), then what the
    # other keys do, then the money. Each has its own stretch of the bar.
    d.rectangle((0, 143, 240, 160), fill=(8, 10, 18)); d.line((0, 143, 240, 143), fill=T['slant'])
    name = pocket_name or POCKETS[pocket][0]; w = m.width(name, 'narrow'); cx = 54
    m.text(im, cx - w // 2, 143, name, 'narrow', T['ink'])
    for sx in (cx - w // 2 - 13, cx - w // 2 - 8):
        d.line((sx + 3, 148, sx, 152), fill=EDGE_ON); d.line((sx, 152, sx + 3, 156), fill=EDGE_ON)
    for sx in (cx + w // 2 + 5, cx + w // 2 + 10):
        d.line((sx, 148, sx + 3, 152), fill=EDGE_ON); d.line((sx + 3, 152, sx, 156), fill=EDGE_ON)
    kx = 112; d.rounded_rectangle((kx, 148, kx + 17, 157), 3, fill=(60, 72, 100)); m.text(im, kx + 3, 145, 'SEL', 'small', (255, 255, 255)); m.text(im, kx + 21, 145, 'Move', 'small', T['soft'])
    m.text(im, 234 - m.width(money), 145, money, 'small', T['ink']); d.ellipse((234 - m.width(money) - 11, 148, 234 - m.width(money) - 3, 156), outline=(250, 214, 90)); d.line((234 - m.width(money) - 7, 150, 234 - m.width(money) - 7, 154), fill=(250, 214, 90))
    print('foot:', name, 'name', cx - w // 2 - 13, 'to', cx + w // 2 + 13, '| keys 112 to', kx + 21 + m.width('Move'), '| money starts', 234 - m.width(money) - 11)
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(frame(0, 0, ('Use', 'Give', 'Toss', 'Cancel')).resize((720, 480), Image.NEAREST), (8, 8))
    out.paste(frame(4, 0, ('Use', 'Register', 'Cancel'), items=KEYS, desc=KEY_DESC, registered=1), (736, 8))
    out.paste(frame(4, 1, items=KEYS, desc=KEY_DESC, registered=1, pocket_name='Objetos clave', money='999999'), (736, 176))     # the longest labels
    out.save('previews/menu/mochila_boceto.png')

if __name__ == '__main__':
    main()
