#!/usr/bin/env python3
"""Sketch of the party menu after Black 2's (whose pieces Tessera has, art/bw2/ui/party): six plates with cut corners
in two columns, the right one lower; on each the icon at the left, the name above, the HP bar in the middle, the
level under the icon and the HP in numbers at the lower right; the first plate with its own pattern; the chosen
one bright, the fainted red, the one marked to switch green, the empty places hatched; the message and Cancel at
the foot, and what to do with the chosen one as a column of plates at the right. Over the project's own backdrop.
Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('b', 'tools/title_mock/bag_mock.py'); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
m = b.m; T = b.T
_code = m.code
m.code = lambda ch: {'?': 0xAC, '♂': 0xB5, '♀': 0xB6}.get(ch) or _code(ch)
# name, level, hp, max, icon, palette, gender, state, holds an item
TEAM = [('Zekrom', 70, 181, 231, 'zekrom', 2, None, None, True), ('Kyurem', 68, 258, 258, 'kyurem', 0, None, None, False),
        ('Gardevoir', 45, 20, 124, 'gardevoir', 1, 'F', 'PAR', False), ('Mudkip', 5, 6, 21, 'mudkip', 0, 'M', None, False),
        ('Charizard', 100, 273, 273, 'charizard', 0, 'M', None, True), ('Snorlax', 33, 0, 109, 'snorlax', 3, 'M', 'FNT', False)]
STATE = dict(PAR=((232, 200, 40), (20, 22, 30)), FNT=((200, 40, 56), (255, 255, 255)), PSN=((160, 80, 200), (255, 255, 255)))
# base, band, edge, inner edge: Black 2's own plates' colors
LOOK = dict(normal=((0, 40, 64), (0, 24, 44), (72, 216, 240), (0, 16, 32)), chosen=((0, 136, 224), (8, 104, 152), (200, 255, 255), (0, 176, 248)),
            fainted=((120, 16, 20), (92, 24, 20), (248, 104, 152), (60, 8, 12)), marked=((8, 190, 160), (8, 128, 104), (232, 255, 248), (4, 100, 84)),
            fainted_chosen=((176, 32, 40), (136, 36, 32), (255, 200, 216), (224, 72, 96)))
W, H, CUT = 116, 38, 5

def octagon(x, y, w, h, c): return [(x + c, y), (x + w - 1 - c, y), (x + w - 1, y + c), (x + w - 1, y + h - 1 - c), (x + w - 1 - c, y + h - 1), (x + c, y + h - 1), (x, y + h - 1 - c), (x, y + c)]

def plate(im, x, y, w, h, look, leader=False, cut=CUT):
    """A plate with cut corners and Black 2's slanted bands (arrowheads on the first of the party)."""
    base, band, edge, inner = LOOK[look]
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rectangle((x, y, x + w, y + h), fill=base)
    if leader:
        for ox in (int(w * 0.22), int(w * 0.72)):       # two arrowheads pointing left
            mid = y + h // 2; d.polygon([(x + ox + h // 2, y), (x + ox + h // 2 + int(w * 0.3), y), (x + ox + int(w * 0.3), mid), (x + ox + h // 2 + int(w * 0.3), y + h), (x + ox + h // 2, y + h), (x + ox, mid)], fill=band)
    else:
        d.polygon([(x + int(w * 0.3) + h, y), (x + int(w * 0.72) + h, y), (x + int(w * 0.72), y + h), (x + int(w * 0.3), y + h)], fill=band)
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).polygon(octagon(x, y, w, h, cut), fill=255)
    shadow = Image.new('L', im.size, 0); ImageDraw.Draw(shadow).polygon(octagon(x + 1, y + 2, w, h, cut), fill=255)
    im.paste((2, 4, 8, 255), (0, 0), shadow); im.paste(layer, (0, 0), mask)
    d = ImageDraw.Draw(im); pts = octagon(x, y, w, h, cut); d.line(pts + [pts[0]], fill=edge)
    pts = octagon(x + 1, y + 1, w - 2, h - 2, cut - 1); d.line(pts + [pts[0]], fill=inner)

def place(i): return (3 + (i % 2) * 118, 3 + (i // 2) * 41 + (i % 2) * 6)

def card(im, i, mon, chosen, marked=False):
    x, y = place(i)
    if mon is None:     # an empty place: hatched, as Black 2 shows them
        d = ImageDraw.Draw(im); layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(layer)
        for yy in range(y + 1, y + H, 2): dl.line((x, yy, x + W, yy), fill=(16, 56, 84))
        mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).polygon(octagon(x, y, W, H, CUT + 3), fill=255); im.paste(layer, (0, 0), mask); return
    name, lv, hp, mx, icon, pal, gender, state, item = mon
    fainted = hp == 0
    look = 'marked' if marked else 'fainted_chosen' if fainted and chosen else 'chosen' if chosen else 'fainted' if fainted else 'normal'
    plate(im, x, y, W, H, look, leader=i == 0); d = ImageDraw.Draw(im)
    sh = (0, 16, 32) if look != 'fainted' else (40, 4, 8)
    im.alpha_composite(m.mon_icon(icon, pal), (x + 3, y - 3)); d = ImageDraw.Draw(im)
    if item: d.rectangle((x + 26, y + 18, x + 31, y + 25), fill=(120, 200, 96), outline=(16, 40, 24)); d.line((x + 28, y + 20, x + 29, y + 20), fill=(232, 255, 232))
    m.text(im, x + 39, y + 1, name, 'normal', (255, 255, 255), sh)
    if gender: m.text(im, x + W - 13, y + 1, '♂' if gender == 'M' else '♀', 'normal', (96, 176, 255) if gender == 'M' else (255, 120, 136), sh)
    # the HP bar: its green label and its track, as Black 2's piece
    bx, bw = x + 57, 50
    d.rounded_rectangle((x + 42, y + 17, bx + bw + 2, y + 24), 2, fill=(16, 24, 32))
    m.text(im, x + 44, y + 12, 'HP', 'small', (64, 232, 96))
    d.rectangle((bx, y + 19, bx + bw, y + 22), fill=(64, 72, 80))
    if hp:
        col, top = ((24, 200, 32), (112, 248, 120)) if hp * 2 > mx else ((224, 176, 16), (248, 224, 96)) if hp * 5 > mx else ((224, 56, 56), (248, 128, 120))
        f = max(1, bw * hp // mx); d.rectangle((bx, y + 19, bx + f, y + 22), fill=col); d.line((bx, y + 19, bx + f, y + 19), fill=top)
    # under the icon: the level, or the state in its place when it has one
    if state:
        bgc, fg = STATE[state]; d.rounded_rectangle((x + 5, y + 27, x + 5 + m.width(state) + 5, y + 34), 2, fill=bgc); m.text(im, x + 8, y + 23, state, 'small', fg)
    else:
        m.text(im, x + 6, y + 23, 'Lv.%d' % lv, 'small', (255, 255, 255), sh)
    t = '%d/%d' % (hp, mx); m.text(im, x + W - 7 - m.width(t), y + 23, t, 'small', (255, 255, 255), sh)

def frame(chosen=0, team=TEAM, actions=None, action=0, message='Choose a Pokémon.', marked=None, cancel=False):
    im = b.backdrop(); d = ImageDraw.Draw(im)
    for i in range(6):
        card(im, i, team[i] if i < len(team) else None, i == chosen and not cancel, marked == i)
    d = ImageDraw.Draw(im)
    # the foot: the message in its box, and Cancel as a plate of its own (the cursor can go to it)
    d.rounded_rectangle((3, 135, 172, 157), 4, fill=(8, 14, 26), outline=(72, 216, 240)); m.text(im, 10, 138, message, 'normal', (255, 255, 255), (0, 16, 32))
    plate(im, 176, 136, 61, 21, 'chosen' if cancel else 'normal', cut=4)
    m.text(im, 184, 138, 'Cancel', 'small', (255, 255, 255), (0, 16, 32)); d = ImageDraw.Draw(im)
    d.line((224, 142, 230, 150), fill=(240, 64, 48), width=2); d.line((230, 142, 224, 150), fill=(240, 64, 48), width=2)
    if actions:     # a column of plates at the right, the chosen one bright
        n = len(actions); top = 131 - n * 19
        dim = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(dim).rectangle((0, 0, 240, 133), fill=(0, 0, 0, 90)); im.alpha_composite(dim)
        for i, a_ in enumerate(actions):
            y = top + i * 19; on = i == action; plate(im, 150, y, 86, 17, 'chosen' if on else 'normal', cut=4)
            m.text(im, 160, y, a_, 'normal', (255, 255, 255), (0, 16, 32))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 + 8 + 240 + 16, 512), (18, 18, 22)); out.paste(frame(2).resize((720, 480), Image.NEAREST), (8, 8))
    out.paste(frame(2, actions=('Summary', 'Switch', 'Item', 'Cancel'), message='Do what with it?'), (736, 8))
    out.paste(frame(3, team=TEAM[:4], marked=0, message='Move to where?'), (736, 176))
    out.paste(frame(5), (736, 344))
    out.save('previews/menu/equipo_boceto.png')

if __name__ == '__main__':
    main()
