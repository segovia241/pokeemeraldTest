#!/usr/bin/env python3
"""Sketches of the PC's boxes in the bag's and the save screen's look, with what Tessera Kuronia's box screen
shows (the box of 6 by 5 on its wallpaper with its name and arrows, the Pokemon under the cursor in a panel, the
party). Two arrangements. Run from the project's root. Sketches only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('s', 'tools/title_mock/summary_mock.py'); sm = importlib.util.module_from_spec(spec); spec.loader.exec_module(sm)
dg = sm.dg; p = sm.p; m = sm.m; K = sm.K; b = p.b; T = b.T
W = '/home/claude/segovia241/tessera/addons/tessera_pokebw2/art/bw2/ui/box/'
BOX = [('zekrom', 2), ('kyurem', 0), ('gardevoir', 1), ('mudkip', 0), ('charizard', 0), ('snorlax', 3), ('pikachu', 2), ('squirtle', 0), ('eevee', 2), ('lucario', 2),
       ('dragonite', 2), ('gengar', 2), None, ('umbreon', 2), ('masquerain', 0), None, ('bulbasaur', 1), None, None, ('pikachu', 2), None, None, None, None, ('eevee', 2), None, None, None, None, None]
PARTY = BOX[:6]

def icon(name, pal):
    try: return m.mon_icon(name, pal)
    except Exception: return m.mon_icon('mudkip', 0)

def info(im, x, y, w, h):
    """The Pokemon under the cursor: picture, name, level, gender, types, item."""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + w, y + h), 5, fill=T['panel'], outline=T['edge']); d.rectangle((x + 1, y + 3, x + w - 1, y + 66), fill=T['band'])
    pic = dg.front('gardevoir'); im.alpha_composite(pic, (x + (w - 64) // 2, y + 3))
    m.text(im, x + 5, y + 67, 'Gardevoir', 'small', (255, 255, 255)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x + w - 12, y + 70))
    d = ImageDraw.Draw(im); d.line((x + 5, y + 81, x + w - 5, y + 81), fill=T['slant'])
    m.text(im, x + 5, y + 81, 'Lv.45', 'small', (250, 214, 90))
    for j, typ in enumerate(('psychic', 'fairy')): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + w - 38 + j * 17, y + 80))
    m.text(im, x + 5, y + 94, 'Leftovers', 'small', T['soft'])

def box(im, x, y, pitch=24, cursor=2, name='BOX 1', wall=3):
    """The box: its name between arrows on a head, 6 by 5 on its wallpaper, the cursor's frame."""
    d = ImageDraw.Draw(im); w = 6 * pitch; h = 5 * pitch
    d.rounded_rectangle((x - 3, y - 17, x + w + 2, y + h + 2), 5, fill=T['panel'], outline=T['edge'])
    wp = Image.open(W + 'wallpaper_%02d.png' % wall).convert('RGBA').crop((12, 24, 12 + w, 24 + h)); a = np.asarray(wp).astype(float); a[..., :3] = a[..., :3] * 0.55 + np.array([8, 12, 24]) * 0.45
    im.alpha_composite(Image.fromarray(a.astype(np.uint8)), (x, y)); d = ImageDraw.Draw(im)
    b.capsule(d, x + 22, x + w - 22, y - 15, 11, b.LIT, b.EDGE_ON); m.text(im, x + w // 2 - m.width(name) // 2, y - 17, name, 'small', (255, 255, 255)); d = ImageDraw.Draw(im)
    d.polygon([(x + 6, y - 10), (x + 11, y - 14), (x + 11, y - 6)], fill=(255, 255, 255)); d.polygon([(x + w - 7, y - 10), (x + w - 12, y - 14), (x + w - 12, y - 6)], fill=(255, 255, 255))
    for i, mon in enumerate(BOX):
        cx = x + (i % 6) * pitch; cy = y + (i // 6) * pitch
        if mon: im.alpha_composite(icon(*mon), (cx + pitch // 2 - 16, cy + pitch // 2 - 20))
    cx = x + (cursor % 6) * pitch; cy = y + (cursor // 6) * pitch; d = ImageDraw.Draw(im)
    for q in range(2): d.rectangle((cx + q, cy + q, cx + pitch - 1 - q, cy + pitch - 1 - q), outline=(255, 90, 90) if q == 0 else (255, 200, 200))

def foot(im, hints):
    d = ImageDraw.Draw(im); d.rectangle((0, 143, 240, 160), fill=(8, 10, 18)); d.line((0, 143, 240, 143), fill=T['slant']); x = 8
    for key, what in hints:
        w = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 148, x + w, 157), 3, fill=(60, 72, 100)); m.text(im, x + 3, 145, key, 'small', (255, 255, 255)); m.text(im, x + w + 3, 145, what, 'small', T['soft']); x += w + m.width(what) + 9

def finish(im): return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def alt_a():
    """As Emerald's own arrangement: the Pokemon under the cursor at the left, the box at the right; the party
    comes over the left panel when asked for."""
    im = b.backdrop(); info(im, 4, 4, 84, 136); box(im, 93, 21)
    foot(im, (('SEL', 'Mode'), ('L R', 'Box'), ('START', 'Party'), ('B', 'Leave'))); return finish(im)

def alt_b():
    """As Kuronia's: the party in a column at the left, the box in the middle, the Pokemon under the cursor at
    the right."""
    im = b.backdrop(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 4, 29, 140), 4, fill=T['panel'], outline=T['edge'])
    for i, mon in enumerate(PARTY): im.alpha_composite(icon(*mon), (0, 2 + i * 22))
    box(im, 35, 21, pitch=22)
    x = 172; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 4, 237, 140), 5, fill=T['panel'], outline=T['edge']); d.rectangle((x + 1, 7, 236, 70), fill=T['band'])
    im.alpha_composite(dg.front('gardevoir'), (x + 1, 6)); m.text(im, x + 4, 70, 'Gardevoir', 'small', (255, 255, 255)); d = ImageDraw.Draw(im); d.line((x + 4, 84, 233, 84), fill=T['slant'])
    m.text(im, x + 4, 84, 'Lv.45', 'small', (250, 214, 90)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x + 54, 87))
    for j, typ in enumerate(('psychic', 'fairy')): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + 4 + j * 17, 97))
    m.text(im, x + 4, 113, 'Leftovers', 'small', T['soft']); m.text(im, x + 4, 124, 'Naughty', 'small', T['soft'])
    foot(im, (('SEL', 'Mode'), ('L R', 'Box'), ('START', 'All boxes'), ('B', 'Leave'))); return finish(im)

if __name__ == '__main__':
    sheet = Image.new('RGB', (2 * 484 + 4, 324 + 4), (30, 30, 30))
    for i, im in enumerate((alt_a(), alt_b())): sheet.paste(im.resize((480, 320), Image.NEAREST), (4 + i * 484, 4))
    sheet.save('previews/menu/cajas_boceto.png')
