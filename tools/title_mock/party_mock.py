#!/usr/bin/env python3
"""Sketch of the party menu in the save screen's and the bag's manner: the same backdrop and title; the six as cards
in two columns, the right one a little lower, as Black 2 lays them; each card as the pause menu's (header in the
colors of the types with name and level, icon, HP), wider; what to do with the chosen one as cards one under
another at the right, as in the bag; the game's message and Cancel at the foot. Run from the project's root.
A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('b', 'tools/title_mock/bag_mock.py'); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
m = b.m; T = b.T; LIT, BAND, EDGE_ON, EDGE = b.LIT, b.BAND, b.EDGE_ON, b.EDGE
TYPE = dict(dragon=(112, 88, 216), electric=(232, 190, 40), ice=(120, 200, 200), psychic=(240, 88, 136), fairy=(232, 140, 170), water=(96, 136, 232),
            fire=(232, 120, 48), flying=(150, 136, 232), normal=(160, 160, 120))
dark = lambda c, k=0.62: tuple(int(v * k) for v in c)
# name, level, hp, max, icon, palette, types, gender, state, holds an item
TEAM = [('Zekrom', 70, 181, 231, 'zekrom', 2, ('dragon', 'electric'), None, None, True), ('Kyurem', 68, 258, 258, 'kyurem', 0, ('dragon', 'ice'), None, None, False),
        ('Gardevoir', 45, 20, 124, 'gardevoir', 1, ('psychic', 'fairy'), 'F', 'PAR', False), ('Mudkip', 5, 6, 21, 'mudkip', 0, ('water', 'water'), 'M', None, False),
        ('Charizard', 100, 273, 273, 'charizard', 0, ('fire', 'flying'), 'M', None, True), ('Snorlax', 33, 0, 109, 'snorlax', 3, ('normal', 'normal'), 'M', 'FNT', False)]
STATE = dict(PAR=((232, 200, 40), (20, 22, 30)), FNT=((150, 30, 40), (255, 255, 255)), PSN=((160, 80, 200), (255, 255, 255)))
W, H = 114, 33
_code = m.code
m.code = lambda ch: {'?': 0xAC, '♂': 0xB5, '♀': 0xB6}.get(ch) or _code(ch)

def place(i): return (4 + (i % 2) * 118, 29 + (i // 2) * 36 + (i % 2) * 4)

def card(im, i, mon, chosen, marked=False):
    d = ImageDraw.Draw(im); x, y = place(i)
    if mon is None:     # an empty place: only its outline, hatched, as Black 2 shows them
        for yy in range(y + 3, y + H - 2, 3): d.line((x + 4, yy, x + W - 5, yy), fill=(30, 44, 70))
        d.rounded_rectangle((x, y, x + W - 1, y + H - 1), 3, outline=(52, 64, 92)); return
    name, lv, hp, mx, icon, pal, types, gender, state, item = mon
    fainted = hp == 0
    edge = (120, 230, 190) if marked else EDGE_ON if chosen else (190, 80, 90) if fainted else EDGE
    body = (16, 60, 52) if marked else LIT if chosen else (52, 20, 26) if fainted else (24, 30, 46)
    d.rounded_rectangle((x + 1, y + 2, x + W, y + H), 3, fill=(4, 6, 10))
    d.rounded_rectangle((x, y, x + W - 1, y + H - 1), 3, fill=body, outline=edge)
    c1, c2 = dark(TYPE[types[0]]), dark(TYPE[types[1]], 0.56)
    d.rectangle((x + 1, y + 1, x + W - 2, y + 12), fill=c1)
    for yy in range(12): d.line((x + W - 30 - yy // 2, y + 1 + yy, x + W - 2, y + 1 + yy), fill=c2); d.point((x + W - 31 - yy // 2, y + 1 + yy), fill=edge)
    d.line((x + 1, y + 13, x + W - 2, y + 13), fill=(8, 10, 16))
    for cx, cy in ((x, y), (x + W - 1, y)): d.point((cx, cy), fill=T['back'])
    m.text(im, x + 36, y - 1, name, 'small', (255, 255, 255))
    t = 'Lv%d' % lv; m.text(im, x + W - 4 - m.width(t), y - 1, t, 'small', (250, 214, 90))
    # the icon on its stand, over the header's left end; a mark at its foot when it holds an item
    d.ellipse((x + 4, y + 20, x + 32, y + 31), fill=(40, 52, 78) if not fainted else (70, 34, 40))
    im.alpha_composite(m.mon_icon(icon, pal), (x + 2, y - 2)); d = ImageDraw.Draw(im)
    if item: d.rectangle((x + 26, y + 23, x + 32, y + 29), fill=(250, 214, 90), outline=(90, 70, 20)); d.line((x + 28, y + 26, x + 30, y + 26), fill=(90, 70, 20))
    # HP: label, bar in two tones as in battle, numbers; the state as a tag in its color
    bx, bw = x + 50, 58
    m.text(im, x + 37, y + 11, 'HP', 'small', (250, 214, 90))
    d.rectangle((bx - 1, y + 16, bx + bw + 1, y + 21), fill=(8, 10, 16))
    if hp:
        col, top = ((56, 214, 120), (130, 240, 170)) if hp * 2 > mx else ((250, 190, 40), (255, 224, 120)) if hp * 5 > mx else ((240, 70, 80), (255, 140, 140))
        f = max(1, bw * hp // mx); d.rectangle((bx, y + 17, bx + f, y + 20), fill=col); d.line((bx, y + 17, bx + f, y + 17), fill=top)
    t = '%d/%d' % (hp, mx); m.text(im, x + W - 4 - m.width(t), y + 19, t, 'small', (255, 255, 255) if not fainted else (230, 170, 175))
    gx = x + 37
    if state:
        bgc, fg = STATE[state]; d.rounded_rectangle((x + 37, y + 23, x + 37 + m.width(state) + 4, y + 30), 2, fill=bgc); m.text(im, x + 40, y + 19, state, 'small', fg); gx += m.width(state) + 8
    if gender: m.text(im, gx, y + 19, '♂' if gender == 'M' else '♀', 'small', (120, 190, 255) if gender == 'M' else (255, 130, 150))

def frame(chosen=0, team=TEAM, actions=None, action=0, message='Choose a Pokémon.', marked=None, cancel=False):
    im = b.backdrop(); d = ImageDraw.Draw(im)
    ic = Image.open('tools/kuronia/tessera/menu_icons/pokemon_selected.png').convert('RGBA').crop((1, 3, 32, 29)); im.alpha_composite(ic, (0, 1)); d = ImageDraw.Draw(im)
    m.text(im, 36, 5, 'Pokémon', 'normal', T['ink'])
    t = '%d / 6' % len([x for x in team if x]); m.text(im, 234 - m.width(t), 7, t, 'small', T['soft'])
    for i in range(6):
        mon = team[i] if i < len(team) else None
        card(im, i, mon, i == chosen and not cancel, marked == i)
    d = ImageDraw.Draw(im)
    # the foot: what the game says, and Cancel as a card of its own (the cursor can go to it, as in the original)
    d.rectangle((0, 143, 240, 160), fill=(8, 10, 18)); d.line((0, 143, 240, 143), fill=T['slant'])
    m.text(im, 6, 145, message, 'small', T['ink'])
    b.card(d, 178, 146, 56, 12, cancel, 4); m.text(im, 184, 145, 'Cancel', 'small', (255, 255, 255) if cancel else (170, 178, 198))
    if actions:
        n = len(actions); top = 137 - n * 15
        d.rounded_rectangle((151, top - 3, 231, 138), 4, fill=(6, 8, 14)); d.rounded_rectangle((150, top - 4, 230, 137), 4, fill=(12, 16, 26), outline=T['slant'])
        for i, a_ in enumerate(actions):
            y = top + i * 15; on = i == action; b.card(d, 154, y, 72, 12, on, 4)
            m.text(im, 160, y - 1, a_, 'small', (255, 255, 255) if on else (170, 178, 198))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 + 8 + 240 + 16, 512), (18, 18, 22)); out.paste(frame(2).resize((720, 480), Image.NEAREST), (8, 8))
    out.paste(frame(2, actions=('Summary', 'Switch', 'Item', 'Cancel'), message='Do what with Gardevoir?'), (736, 8))
    out.paste(frame(3, team=TEAM[:4], marked=0, message='Move to where?'), (736, 176))
    out.paste(frame(0, cancel=True), (736, 344))
    out.save('previews/menu/equipo_boceto.png')

if __name__ == '__main__':
    main()
