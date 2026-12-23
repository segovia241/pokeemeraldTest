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
K = 'tools/kuronia/tessera/'      # Tessera Kuronia's own HP pieces, the ones the battle screen uses

def white_parts(im):
    """The white letters of a piece, with a dark edge all around them."""
    a = np.asarray(im.convert('RGBA')); on = (a[..., 3] > 0) & (a[..., :3].sum(axis=2) > 600)
    out = np.zeros(a.shape, np.uint8); pad = np.pad(on, 1)
    near = np.zeros_like(on)
    for dy in (0, 1, 2):
        for dx in (0, 1, 2): near |= pad[dy:dy + on.shape[0], dx:dx + on.shape[1]]
    out[near] = (16, 16, 16, 255); out[on] = (246, 246, 246, 255); return Image.fromarray(out)

# Kuronia's slanted letters (hpbox_foe.png has "HP"); the S is drawn after them, for the Spanish "PS".
LETTERS = dict(H=['..##.##', '..#..#.', '.#####.', '.#..#..', '##.##..'], P=['..####.', '..#..##', '.####..', '.##....', '##.....'],
               S=['..####.', '.##....', '..###..', '....##.', '####...'])

def hp_label(text):
    out = Image.new('RGBA', (len(text) * 7 + 2, 7), (0, 0, 0, 0))
    for i, ch in enumerate(text):
        for y, row in enumerate(LETTERS[ch]):
            for x, c in enumerate(row):
                if c == '#': out.putpixel((1 + i * 7 + x, 1 + y), (246, 246, 246, 255))
    return white_parts(out)

def digits(text):
    src = Image.open(K + 'hp_digits.png').convert('RGBA'); out = Image.new('RGBA', (len(text) * 7 + 2, 8), (0, 0, 0, 0)); x = 0
    for ch in text:
        i = 10 if ch == '/' else int(ch); g = src.crop((i * 8, 0, i * 8 + 8, 8)); a = np.asarray(g); cols = np.nonzero((a[..., 3] > 0).any(0))[0]
        g = g.crop((cols.min(), 0, cols.max() + 1, 8)); out.alpha_composite(g, (x, 0)); x += g.width - 1
    return out.crop((0, 0, x + 1, 8))

def gauge(im, x, y, hp, mx):
    """Kuronia's gauge (50x5) with its fill: green, yellow under half, red under a fifth."""
    im.alpha_composite(Image.open(K + 'hp_gauge.png').convert('RGBA'), (x, y))
    if hp:
        fill = Image.open(K + 'hp_fill_%s.png' % ('green' if hp * 2 > mx else 'yellow' if hp * 5 > mx else 'red')).convert('RGBA'); cols = [fill.getpixel((0, 3 + r)) for r in range(3)]
        d = ImageDraw.Draw(im); f = max(1, 48 * hp // mx)
        for r in range(3): d.line((x + 1, y + 1 + r, x + f, y + 1 + r), fill=cols[r])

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
    if gender: im.alpha_composite(Image.open(K + 'gender_%s.png' % ('male' if gender == 'M' else 'female')).convert('RGBA'), (x + W - 14, y + 4))
    # Kuronia's HP: its slanted label, its gauge, its digits; the state as its own tag, in the level's place
    lab = hp_label(HP_TEXT); im.alpha_composite(lab, (x + 40, y + 17)); gauge(im, x + 40 + lab.width + 1, y + 18, hp, mx)
    if state: im.alpha_composite(Image.open(K + 'status/%s.png' % state.lower()).convert('RGBA'), (x + 5, y + 26))
    else: m.text(im, x + 6, y + 23, 'Lv.%d' % lv, 'small', (255, 255, 255), sh)
    num = digits('%d/%d' % (hp, mx)); im.alpha_composite(num, (x + W - 7 - num.width, y + 26))

HP_TEXT = 'HP'

def frame(chosen=0, team=TEAM, actions=None, action=0, message='Choose a Pokémon.', marked=None, cancel=False, spanish=False):
    global HP_TEXT
    HP_TEXT = 'PS' if spanish else 'HP'
    im = b.backdrop(); d = ImageDraw.Draw(im)
    for i in range(6):
        card(im, i, team[i] if i < len(team) else None, i == chosen and not cancel, marked == i)
    d = ImageDraw.Draw(im)
    # the foot: the message in its box, and Cancel as a plate of its own (the cursor can go to it)
    d.rounded_rectangle((3, 135, 172, 157), 4, fill=(8, 14, 26), outline=(72, 216, 240)); m.text(im, 10, 138, message, 'normal', (255, 255, 255), (0, 16, 32))
    plate(im, 176, 136, 61, 21, 'chosen' if cancel else 'normal', cut=4)
    m.text(im, 184, 138, 'Salir' if spanish else 'Cancel', 'small', (255, 255, 255), (0, 16, 32)); d = ImageDraw.Draw(im)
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
    out.paste(frame(5, message='Elige un Pokémon.', spanish=True), (736, 344))
    out.save('previews/menu/equipo_boceto.png')

if __name__ == '__main__':
    main()
