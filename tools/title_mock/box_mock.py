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

# --- a second design: order first. Every place of the box is a cell, so the grid reads even when half empty; the box
# has a color of its own (its wallpaper's) instead of a picture behind the icons; the Pokemon under the cursor has
# the summary's plate and stands in a region of its type's color; the party comes over that panel. ---------------

mix = sm.mix
PSY = (240, 88, 136); GROUND = (10, 14, 24); WHITE = (255, 255, 255)
NAMES = ['Zekrom', 'Kyurem', 'Gardevoir', 'Mudkip', 'Charizard', 'Snorlax']; LEVELS = [70, 68, 45, 5, 100, 33]

def head(im, box_color, name='BOX 1', mode=('MOVE', (90, 150, 255))):
    d = ImageDraw.Draw(im)
    # a small screen for the PC, its title, the cursor's mode as a chip of its color
    d.rounded_rectangle((5, 3, 19, 13), 2, fill=(20, 60, 90), outline=(120, 230, 230)); d.line((9, 15, 15, 15), fill=(120, 230, 230)); d.line((12, 13, 12, 15), fill=(120, 230, 230))
    m.text(im, 25, 1, 'PC', 'narrow', T['ink']); d = ImageDraw.Draw(im)
    w = m.width(mode[0]) + 8; d.rounded_rectangle((48, 4, 48 + w, 14), 3, fill=mix(GROUND, mode[1], 0.6), outline=mode[1]); m.text(im, 52, 2, mode[0], 'small', WHITE)
    # the box's name on a plate of the box's color, between arrows; which box of how many
    d = ImageDraw.Draw(im); x0, x1 = 112, 216
    b.capsule(d, x0, x1, 3, 12, mix(GROUND, box_color, 0.6), mix(box_color, WHITE, 0.5)); m.text(im, (x0 + x1) // 2 - m.width(name) // 2, 2, name, 'small', WHITE); d = ImageDraw.Draw(im)
    d.polygon([(98, 9), (104, 4), (104, 14)], fill=WHITE); d.polygon([(230, 9), (224, 4), (224, 14)], fill=WHITE)
    m.text(im, 0, 0, '', 'small', WHITE)

def grid(im, x, y, box_color, cursor=2, held=None):
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 3, y - 3, x + 146, y + 122), 5, fill=T['panel'], outline=mix(box_color, GROUND, 0.35))
    for i, mon in enumerate(BOX):
        cx = x + (i % 6) * 24; cy = y + (i // 6) * 24; on = i == cursor
        d.rounded_rectangle((cx + 1, cy + 1, cx + 22, cy + 22), 3, fill=mix(GROUND, box_color, 0.42 if on else 0.16 if mon else 0.07), outline=WHITE if on else mix(GROUND, box_color, 0.3))
    for i, mon in enumerate(BOX):
        cx = x + (i % 6) * 24; cy = y + (i // 6) * 24
        if mon and i != held: im.alpha_composite(icon(*mon), (cx - 4, cy - 8 - (3 if i == cursor else 0)))
    d = ImageDraw.Draw(im); cx = x + (cursor % 6) * 24; cy = y + (cursor // 6) * 24
    for (ax, ay, sx, sy) in ((cx, cy, 1, 1), (cx + 23, cy, -1, 1), (cx, cy + 23, 1, -1), (cx + 23, cy + 23, -1, -1)):      # corner marks around the chosen cell
        d.line((ax, ay, ax + 5 * sx, ay), fill=WHITE); d.line((ax, ay, ax, ay + 5 * sy), fill=WHITE)

def info2(im, x, y):
    """The summary's plate and region, small: the picture in a band of its type's color, then its data."""
    w, h = 84, 123; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y - 3, x + w, y + h - 1), 5, fill=T['panel'], outline=T['edge'])
    rect = [(x + 2, y), (x + w - 2, y), (x + w - 2, y + 66), (x + 2, y + 66)]; c = mix((8, 10, 18), PSY, 0.72)
    band = lambda t0, t1: dg.clip(dg.clip(rect, 1, 2, t0 + x + 2 * y, False), 1, 2, t1 + x + 2 * y, True)
    d.polygon(rect, fill=mix((8, 10, 18), PSY, 0.2)); d.polygon(band(58, 400), fill=c); d.polygon(band(58, 76), fill=mix(c, WHITE, 0.14)); d.polygon(band(150, 400), fill=mix(c, (8, 10, 18), 0.3))
    d.polygon(band(52, 59), fill=(4, 6, 10)); d.polygon(band(55, 57), fill=(232, 255, 255))
    im.alpha_composite(dg.outlined(dg.front('gardevoir'), mix(PSY, WHITE, 0.8)), (x + 9, y))
    d = ImageDraw.Draw(im); d.rectangle((x + 1, y + 67, x + w - 1, y + 80), fill=mix(GROUND, PSY, 0.45)); d.line((x + 1, y + 67, x + w - 1, y + 67), fill=mix(PSY, WHITE, 0.55))
    m.text(im, x + 5, y + 66, 'Gardevoir', 'small', WHITE, (0, 16, 32)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x + w - 12, y + 69))
    m.text(im, x + 5, y + 81, 'Lv.45', 'small', (250, 214, 90))
    for j, typ in enumerate(('psychic', 'fairy')): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + w - 38 + j * 17, y + 81))
    d = ImageDraw.Draw(im); d.line((x + 5, y + 96, x + w - 5, y + 96), fill=T['edge'])
    m.text(im, x + 5, y + 96, 'Leftovers', 'small', T['ink']); m.text(im, x + 5, y + 106, 'Naughty', 'small', T['soft'])

def party2(im, x, y, cursor=1):
    """The party over the info panel: one row each, as the bag's list."""
    w, h = 84, 123; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y - 3, x + w, y + h - 1), 5, fill=T['panel'], outline=T['slant'])
    m.text(im, x + 6, y - 3, 'Party', 'small', WHITE); d = ImageDraw.Draw(im); d.line((x + 5, y + 10, x + w - 5, y + 10), fill=T['slant'])
    for i, mon in enumerate(PARTY):
        ry = y + 13 + i * 18; on = i == cursor; d = ImageDraw.Draw(im)
        d.rounded_rectangle((x + 3, ry, x + w - 3, ry + 16), 3, fill=b.LIT if on else (18, 22, 34), outline=b.EDGE_ON if on else (18, 22, 34))
        im.alpha_composite(icon(*mon).crop((0, 6, 32, 28)), (x - 2, ry - 4)); m.text(im, x + 27, ry + 1, NAMES[i], 'small', WHITE if on else T['ink'])

def v2(state):
    im = b.backdrop(); color = (70, 150, 110)
    if state == 0:
        head(im, color, mode=('MENU', (255, 90, 90))); info2(im, 4, 21); grid(im, 93, 21, color, cursor=2)
        foot(im, (('SEL', 'Mode'), ('L R', 'Box'), ('START', 'Party'), ('B', 'Leave')))
    else:
        head(im, (150, 110, 200), name='FAVORITES', mode=('MOVE', (90, 150, 255))); party2(im, 4, 21); grid(im, 93, 21, (150, 110, 200), cursor=14, held=2)
        im.alpha_composite(icon('gardevoir', 1), (93 + 2 * 24 - 4, 21 + 2 * 24 - 16))       # carried: lifted over the cell it will go to
        foot(im, (('A', 'Put down'), ('L R', 'Box'), ('START', 'Box'), ('B', 'Back')))
    return finish(im)

# --- a third design, after how Black 2 / White 2 arrange it: the box at the right under a bar with its name between
# arrows; at the left what their upper screen shows (the Pokemon: picture, name, level, types, item, nature, marks)
# and, when "Party" is pressed, their tray instead: two columns of three places, the right one lower, with the
# Pokemon's short data under it; along the foot their buttons: the three cursors, Party, Box list, close. --------

def bw_box(im, x, y, color, name, cursor=None, held=None):
    d = ImageDraw.Draw(im); w = 144
    d.rounded_rectangle((x - 3, y - 19, x + w + 2, y + 122), 5, fill=T['panel'], outline=mix(color, GROUND, 0.35))
    # the bar: the box's color, its name in the middle, an arrow at each end
    d.rounded_rectangle((x - 1, y - 17, x + w, y - 4), 3, fill=mix(GROUND, color, 0.7), outline=mix(color, WHITE, 0.45)); d.line((x + 1, y - 15, x + w - 2, y - 15), fill=mix(color, WHITE, 0.25))
    m.text(im, x + w // 2 - m.width(name) // 2, y - 18, name, 'small', WHITE, (0, 16, 32)); d = ImageDraw.Draw(im)
    d.polygon([(x + 4, y - 11), (x + 9, y - 15), (x + 9, y - 7)], fill=WHITE); d.polygon([(x + w - 5, y - 11), (x + w - 10, y - 15), (x + w - 10, y - 7)], fill=WHITE)
    for i, mon in enumerate(BOX):
        cx = x + (i % 6) * 24; cy = y + (i // 6) * 24; on = i == cursor
        d.rounded_rectangle((cx + 1, cy + 1, cx + 22, cy + 22), 3, fill=mix(GROUND, color, 0.42 if on else 0.16 if mon else 0.07), outline=WHITE if on else mix(GROUND, color, 0.3))
    for i, mon in enumerate(BOX):
        cx = x + (i % 6) * 24; cy = y + (i // 6) * 24
        if mon and i != held: im.alpha_composite(icon(*mon), (cx - 4, cy - 8 - (3 if i == cursor else 0)))
    if cursor is not None: hand(im, x + (cursor % 6) * 24 + 19, y + (cursor // 6) * 24 + 6, (255, 90, 90) if held is None else (90, 150, 255))

def hand(im, x, y, color):
    """The cursor: a small pointing hand of the mode's color, over the place it points at."""
    d = ImageDraw.Draw(im); d.polygon([(x - 5, y - 9), (x + 5, y - 9), (x + 5, y - 3), (x, y + 2), (x - 5, y - 3)], fill=color, outline=(16, 16, 16)); d.line((x - 2, y - 7, x + 2, y - 7), fill=WHITE)

def bw_info(im, x, y):
    w, h = 84, 139; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + w, y + h - 3), 5, fill=T['panel'], outline=T['edge'])
    rect = [(x + 2, y + 2), (x + w - 2, y + 2), (x + w - 2, y + 66), (x + 2, y + 66)]; c = mix((8, 10, 18), PSY, 0.72)
    band = lambda t0, t1: dg.clip(dg.clip(rect, 1, 2, t0 + x + 2 * y, False), 1, 2, t1 + x + 2 * y, True)
    d.polygon(rect, fill=mix((8, 10, 18), PSY, 0.2)); d.polygon(band(62, 400), fill=c); d.polygon(band(62, 80), fill=mix(c, WHITE, 0.14)); d.polygon(band(154, 400), fill=mix(c, (8, 10, 18), 0.3))
    d.polygon(band(56, 63), fill=(4, 6, 10)); d.polygon(band(59, 61), fill=(232, 255, 255))
    im.alpha_composite(dg.outlined(dg.front('gardevoir'), mix(PSY, WHITE, 0.8)), (x + 9, y + 1))
    d = ImageDraw.Draw(im); d.rectangle((x + 1, y + 67, x + w - 1, y + 80), fill=mix(GROUND, PSY, 0.45)); d.line((x + 1, y + 67, x + w - 1, y + 67), fill=mix(PSY, WHITE, 0.55))
    m.text(im, x + 5, y + 66, 'Gardevoir', 'small', WHITE, (0, 16, 32)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x + w - 12, y + 69))
    m.text(im, x + 5, y + 81, 'Lv.45', 'small', (250, 214, 90)); m.text(im, x + w - 5 - m.width('No.282'), y + 81, 'No.282', 'small', T['soft'])
    for j, typ in enumerate(('psychic', 'fairy')): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + 5 + j * 17, y + 94))
    marks = Image.open(sm.S + 'markings/circle_on.png').convert('RGBA')
    for j, nm in enumerate(('circle_on', 'triangle_off', 'square_off', 'heart_on')):
        mk = Image.open(sm.S + 'markings/%s.png' % nm).convert('RGBA'); im.alpha_composite(mk, (x + 44 + j * 9, y + 98 + (8 - mk.height) // 2))
    d = ImageDraw.Draw(im); d.line((x + 5, y + 111, x + w - 5, y + 111), fill=T['edge'])
    m.text(im, x + 5, y + 110, 'Leftovers', 'small', T['ink']); m.text(im, x + 5, y + 121, 'Naughty', 'small', T['soft'])

def bw_tray(im, x, y, cursor=1):
    """Black 2's tray: two columns of three places, the right one lower; under it the pointed one's short data."""
    w = 84; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + w, y + 136), 5, fill=T['panel'], outline=T['slant'])
    d.rounded_rectangle((x + 2, y + 2, x + w - 2, y + 15), 3, fill=mix(GROUND, (60, 150, 230), 0.6), outline=(120, 190, 250)); m.text(im, x + w // 2 - m.width('Party') // 2, y + 1, 'Party', 'small', WHITE, (0, 16, 32))
    for i, mon in enumerate(PARTY):
        col, row = i % 2, i // 2; px = x + 4 + col * 39; py = y + 19 + row * 27 + col * 9; on = i == cursor; d = ImageDraw.Draw(im)
        d.rounded_rectangle((px, py, px + 36, py + 24), 4, fill=b.LIT if on else (18, 24, 38), outline=WHITE if on else (50, 66, 100))
        im.alpha_composite(icon(*mon), (px + 2, py - 7 - (2 if on else 0)))
    d = ImageDraw.Draw(im); yy = y + 111; d.line((x + 5, yy, x + w - 5, yy), fill=T['edge'])
    m.text(im, x + 5, yy, NAMES[cursor], 'small', WHITE); m.text(im, x + 5, yy + 11, 'Lv.%d' % LEVELS[cursor], 'small', (250, 214, 90))
    for j, typ in enumerate(('dragon', 'ice')): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + w - 38 + j * 17, yy + 10))
    hand(im, x + 4 + (cursor % 2) * 39 + 30, y + 19 + (cursor // 2) * 27 + (cursor % 2) * 9 + 6, (90, 150, 255))

def bw_foot(im, mode=0, party=False):
    """Their buttons, as keys: the three cursors (the one in use lit), Party, the list of boxes, close."""
    d = ImageDraw.Draw(im); d.rectangle((0, 143, 240, 160), fill=(8, 10, 18)); d.line((0, 143, 240, 143), fill=T['slant']); x = 6
    d.rounded_rectangle((x, 148, x + 20, 157), 3, fill=(60, 72, 100)); m.text(im, x + 3, 145, 'SEL', 'small', WHITE); x += 24; d = ImageDraw.Draw(im)
    for i, c in enumerate(((255, 90, 90), (90, 150, 255), (90, 210, 120))):
        on = i == mode; d.rounded_rectangle((x, 147, x + 11, 158), 2, fill=c if on else mix(GROUND, c, 0.35), outline=WHITE if on else mix(GROUND, c, 0.6)); x += 14
    x += 6
    for key, what, lit in (('START', 'Party', party), ('R+L', 'Boxes', False), ('B', 'Close', False)):
        w = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 148, x + w, 157), 3, fill=(60, 150, 230) if lit else (60, 72, 100)); m.text(im, x + 3, 145, key, 'small', WHITE); m.text(im, x + w + 3, 145, what, 'small', WHITE if lit else T['soft']); x += w + m.width(what) + 8

def v3(state):
    im = b.backdrop()
    if state == 0:
        bw_info(im, 4, 3); bw_box(im, 93, 21, (70, 150, 110), 'BOX 1', cursor=2); bw_foot(im, 0, False)
    else:
        bw_tray(im, 4, 3, cursor=1); bw_box(im, 93, 21, (150, 110, 200), 'FAVORITES', cursor=None, held=2); bw_foot(im, 1, True)
        im.alpha_composite(icon('gardevoir', 1), (4 + 4 + 39 - 8, 3 + 19 + 9 - 18))     # carried over the party's second place
    return finish(im)

# --- a fourth design: light, as Black 2's boxes are, and with two parts only: the box on its own wallpaper (Kuronia's
# art as it is: the name's plate and the ground of 6 by 5), and one panel at the left for the Pokemon under the
# cursor, which the party's tray takes the place of. ---------------------------------------------------------------

L_BACK = (222, 232, 244); L_GRID = (208, 221, 238); L_BACK2 = (204, 218, 240); L_LINE = (110, 160, 230); L_PANEL = (250, 252, 255); L_EDGE = (120, 160, 220)
L_INK = (40, 56, 96); L_SOFT = (104, 120, 150); L_BAR = (56, 92, 160)

def light_backdrop():
    im = Image.new('RGBA', (240, 160), L_BACK + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=L_GRID)
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=L_GRID)
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=L_BACK2); d.line((168, 0, 104, 160), fill=L_LINE, width=2); return im

def light_box(im, x, y, wall, name, cursor=None, held=None, mode=(232, 72, 72)):
    art = Image.open(W + 'wallpaper_%02d.png' % wall).convert('RGBA').crop((0, 11, 168, 153)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 2, y + 24, x + 169, y + 143), 4, fill=(60, 76, 110)); im.alpha_composite(art, (x, y)); d = ImageDraw.Draw(im)
    tw = m.width(name); d.rounded_rectangle((x + 84 - tw // 2 - 5, y + 5, x + 84 + tw // 2 + 5, y + 18), 3, fill=(255, 255, 255, 230), outline=L_EDGE); m.text(im, x + 84 - tw // 2, y + 4, name, 'small', L_INK)
    d = ImageDraw.Draw(im)
    for ax, sgn in ((x + 12, -1), (x + 156, 1)):
        d.ellipse((ax - 8, y + 4, ax + 8, y + 20), fill=L_PANEL, outline=L_EDGE); d.polygon([(ax + 4 * sgn, y + 12), (ax - 2 * sgn, y + 7), (ax - 2 * sgn, y + 17)], fill=L_BAR)
    gy = y + 22
    for i, mon in enumerate(BOX):
        cx = x + (i % 6) * 28; cy = gy + (i // 6) * 24
        if mon and i != held: im.alpha_composite(icon(*mon), (cx - 2, cy - 4 - (3 if i == cursor else 0)))
    if cursor is not None:
        cx = x + (cursor % 6) * 28; cy = gy + (cursor // 6) * 24; d = ImageDraw.Draw(im)
        for (ax, ay, sx, sy) in ((cx + 1, cy + 1, 1, 1), (cx + 26, cy + 1, -1, 1), (cx + 1, cy + 22, 1, -1), (cx + 26, cy + 22, -1, -1)):
            d.line((ax, ay, ax + 6 * sx, ay), fill=mode, width=2); d.line((ax, ay, ax, ay + 6 * sy), fill=mode, width=2)
        hand(im, cx + 22, cy + 4, mode)

def light_info(im, x, y):
    w = 62; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + w, y + 139), 5, fill=L_PANEL, outline=L_EDGE)
    d.rounded_rectangle((x + 2, y + 2, x + w - 2, y + 15), 3, fill=L_BAR); m.text(im, x + 6, y + 1, 'Gardevoir', 'small', (255, 255, 255))
    d = ImageDraw.Draw(im); d.rectangle((x + 1, y + 17, x + w - 1, y + 82), fill=mix(L_PANEL, PSY, 0.22)); d.ellipse((x + 8, y + 70, x + 54, y + 81), fill=mix(L_PANEL, PSY, 0.45))
    im.alpha_composite(dg.front('gardevoir'), (x - 1, y + 17))
    m.text(im, x + 5, y + 83, 'Lv.45', 'small', L_INK); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x + w - 12, y + 86))
    for j, typ in enumerate(('psychic', 'fairy')): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + 5 + j * 17, y + 96))
    d = ImageDraw.Draw(im); d.line((x + 5, y + 114, x + w - 5, y + 114), fill=L_GRID)
    m.text(im, x + 5, y + 113, 'Leftovers', 'small', L_INK); m.text(im, x + 5, y + 124, 'Naughty', 'small', L_SOFT)

def light_tray(im, x, y, cursor=1):
    w = 62; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + w, y + 139), 5, fill=L_PANEL, outline=L_LINE)
    d.rounded_rectangle((x + 2, y + 2, x + w - 2, y + 15), 3, fill=L_BAR); m.text(im, x + w // 2 - m.width('Party') // 2, y + 1, 'Party', 'small', (255, 255, 255))
    for i, mon in enumerate(PARTY):
        col, row = i % 2, i // 2; px = x + 3 + col * 29; py = y + 20 + row * 30 + col * 10; on = i == cursor; d = ImageDraw.Draw(im)
        d.rounded_rectangle((px, py, px + 27, py + 25), 4, fill=(190, 222, 255) if on else (228, 236, 248), outline=L_BAR if on else (170, 190, 220))
        im.alpha_composite(icon(*mon), (px - 2, py - 6 - (2 if on else 0)))
    d = ImageDraw.Draw(im); yy = y + 118; d.line((x + 5, yy - 2, x + w - 5, yy - 2), fill=L_GRID); m.text(im, x + 5, yy - 3, NAMES[cursor], 'small', L_INK); m.text(im, x + 5, yy + 8, 'Lv.%d' % LEVELS[cursor], 'small', L_SOFT)

def light_foot(im, mode=0, party=False):
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 240, 160), fill=L_BAR); d.line((0, 146, 240, 146), fill=(160, 200, 250)); x = 6
    for i, c in enumerate(((232, 72, 72), (72, 132, 240), (60, 180, 100))):
        on = i == mode; d.rounded_rectangle((x, 149, x + 10, 158), 2, fill=c if on else mix(L_BAR, c, 0.45), outline=(255, 255, 255) if on else mix(L_BAR, c, 0.7)); x += 13
    x += 4
    for key, what, lit in (('SEL', 'Cursor', False), ('START', 'Party', party), ('B', 'Close', False)):
        w = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 149, x + w, 158), 3, fill=(255, 255, 255) if lit else (110, 150, 215)); m.text(im, x + 3, 146, key, 'small', L_BAR if lit else (255, 255, 255)); m.text(im, x + w + 3, 146, what, 'small', (255, 255, 255)); x += w + m.width(what) + 9

def v4(state):
    im = light_backdrop()
    if state == 0: light_info(im, 3, 3); light_box(im, 69, 2, 0, 'BOX 1', cursor=2); light_foot(im, 0, False)
    else:
        light_tray(im, 3, 3, cursor=1); light_box(im, 69, 2, 12, 'FAVORITES', cursor=None, held=2); light_foot(im, 1, True)
        im.alpha_composite(icon('gardevoir', 1), (3 + 3 + 29 + 4, 3 + 20 + 10 - 16)); hand(im, 3 + 3 + 29 + 24, 3 + 20 + 10 + 2, (72, 132, 240))
    return finish(im)

# --- a fifth: the fourth with the color taken down (the wallpapers washed toward the screen's grey-blue, one accent,
# the Pokemon the only strong colors) and Black 2's kind of cursor: a gloved hand over the place, edged in the
# mode's color, that closes when it carries something (the game's own hand's shapes, in white). ------------------

def glove(frame, color):
    src = Image.open('graphics/pokemon_storage/hand_cursor.png').convert('RGBA').crop((0, frame * 32, 32, frame * 32 + 32)); a = np.asarray(src).copy(); bg = tuple(a[0, 0])
    out = np.zeros_like(a)
    for y in range(32):
        for x in range(32):
            c = tuple(a[y, x])
            if c == bg: continue
            lum = (int(c[0]) + int(c[1]) + int(c[2])) / 3
            out[y, x] = (tuple(int(v * 0.55) for v in color) if lum < 110 else (214, 220, 232) if lum < 190 else (255, 255, 255)) + (255,)
    return Image.fromarray(out)

def muted(wall, keep=0.42):
    art = Image.open(W + 'wallpaper_%02d.png' % wall).convert('RGBA').crop((0, 11, 168, 153)); a = np.asarray(art).astype(float)
    g = a[..., :3].mean(axis=2, keepdims=True); a[..., :3] = (a[..., :3] * 0.5 + g * 0.5) * keep + np.array([214, 224, 238]) * (1 - keep); return Image.fromarray(a.astype(np.uint8))

def calm_box(im, x, y, wall, name, cursor=None, held=None, mode=(232, 72, 72)):
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 2, y + 24, x + 169, y + 143), 4, fill=(120, 136, 168)); im.alpha_composite(muted(wall), (x, y)); d = ImageDraw.Draw(im)
    tw = m.width(name); d.rounded_rectangle((x + 84 - tw // 2 - 6, y + 5, x + 84 + tw // 2 + 6, y + 18), 3, fill=(250, 252, 255), outline=(140, 160, 200)); m.text(im, x + 84 - tw // 2, y + 4, name, 'small', L_INK)
    d = ImageDraw.Draw(im)
    for ax, sgn in ((x + 12, -1), (x + 156, 1)): d.polygon([(ax + 5 * sgn, y + 12), (ax - 3 * sgn, y + 6), (ax - 3 * sgn, y + 18)], fill=(250, 252, 255), outline=(90, 110, 150))
    gy = y + 22
    for i, mon in enumerate(BOX):
        cx = x + (i % 6) * 28; cy = gy + (i // 6) * 24
        if mon and i != held: im.alpha_composite(icon(*mon), (cx - 2, cy - 4))
    if cursor is not None:
        cx = x + (cursor % 6) * 28; cy = gy + (cursor // 6) * 24; im.alpha_composite(glove(0, mode), (cx + 6, cy - 14))

def calm_info(im, x, y, folder='gardevoir', name='Gardevoir', level='Lv.45', types=('psychic', 'fairy')):
    w = 62; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + w, y + 139), 5, fill=L_PANEL, outline=(150, 168, 204))
    m.text(im, x + 5, y + 1, name, 'small', L_INK); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x + w - 11, y + 4)); d = ImageDraw.Draw(im)
    d.rectangle((x + 1, y + 16, x + w - 1, y + 82), fill=(232, 238, 247)); d.polygon([(x + 40, y + 16), (x + w - 1, y + 16), (x + w - 1, y + 82), (x + 8, y + 82)], fill=(222, 230, 243)); d.ellipse((x + 8, y + 70, x + 54, y + 81), fill=(204, 214, 232))
    im.alpha_composite(dg.front(folder), (x - 1, y + 17))
    m.text(im, x + 5, y + 83, level, 'small', L_INK)
    for j, typ in enumerate(types): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + 5 + j * 17, y + 96))
    d = ImageDraw.Draw(im); d.line((x + 5, y + 114, x + w - 5, y + 114), fill=L_GRID); m.text(im, x + 5, y + 113, 'Leftovers', 'small', L_INK); m.text(im, x + 5, y + 124, 'Naughty', 'small', L_SOFT)

def calm_tray(im, x, y, cursor=1):
    w = 62; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + w, y + 139), 5, fill=L_PANEL, outline=(150, 168, 204)); m.text(im, x + w // 2 - m.width('Party') // 2, y + 1, 'Party', 'small', L_INK)
    d = ImageDraw.Draw(im); d.line((x + 5, y + 15, x + w - 5, y + 15), fill=L_GRID)
    for i, mon in enumerate(PARTY):
        col, row = i % 2, i // 2; px = x + 3 + col * 29; py = y + 20 + row * 30 + col * 10; on = i == cursor; d = ImageDraw.Draw(im)
        d.rounded_rectangle((px, py, px + 27, py + 25), 4, fill=(214, 226, 244) if on else (236, 241, 249), outline=(90, 120, 180) if on else (196, 208, 228))
        im.alpha_composite(icon(*mon), (px - 2, py - 6))
    d = ImageDraw.Draw(im); yy = y + 118; d.line((x + 5, yy - 2, x + w - 5, yy - 2), fill=L_GRID); m.text(im, x + 5, yy - 3, NAMES[cursor], 'small', L_INK); m.text(im, x + 5, yy + 8, 'Lv.%d' % LEVELS[cursor], 'small', L_SOFT)

def calm_foot(im, mode=0, party=False):
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 240, 160), fill=(44, 58, 92)); d.line((0, 146, 240, 146), fill=(150, 168, 204)); x = 6
    for i, c in enumerate(((232, 72, 72), (72, 132, 240), (60, 180, 100))):
        on = i == mode; d.rounded_rectangle((x, 149, x + 10, 158), 2, fill=c if on else mix((44, 58, 92), c, 0.4), outline=(255, 255, 255) if on else mix((44, 58, 92), c, 0.65))
        x += 13
    x += 4
    for key, what, lit in (('SEL', 'Cursor', False), ('START', 'Party', party), ('B', 'Close', False)):
        w = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 149, x + w, 158), 3, fill=(255, 255, 255) if lit else (92, 108, 148)); m.text(im, x + 3, 146, key, 'small', (44, 58, 92) if lit else (255, 255, 255)); m.text(im, x + w + 3, 146, what, 'small', (226, 232, 244)); x += w + m.width(what) + 9

def calm_backdrop():
    im = Image.new('RGBA', (240, 160), (226, 232, 242, 255)); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=(216, 224, 237))
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=(216, 224, 237))
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=(214, 222, 237)); d.line((168, 0, 104, 160), fill=(170, 190, 224), width=2); return im

ARROW = (".........CC",
         "........CCC",
         "....CC.CCC.",
         "....CCCCC..",
         "...CCCCC...",
         "...CCCCCC..",
         "..CCCCCCC..",
         "..CCCCC....",
         ".CCCC......",
         ".CC........",
         "C..........")

def arrow(color):
    """The cursor after Black 2's: a flat arrow with a long sharp head that comes down from the right and puts its point
    on the place's upper corner, in the mode's color, edged in white. One 16x16 sprite: the point is its lower left corner (1, 14)."""
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); on = {(x + 1, y + 4) for y, row in enumerate(ARROW) for x, ch in enumerate(row) if ch == 'C'}
    for (x, y) in on:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1): im.putpixel((x + dx, y + dy), (255, 255, 255, 255))
    for q in on: im.putpixel(q, color + (255,))
    return im

def v5(state):
    im = Image.new('RGBA', (240, 160), (232, 236, 242, 255)); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=(224, 229, 237))
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=(224, 229, 237))
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=(224, 229, 238)); d.line((168, 0, 104, 160), fill=(190, 200, 220), width=2)
    mode = ((192, 0, 0), (0, 88, 208))[state]; bx, by = 69, 2
    # the left panel: the Pokemon under the cursor, or the party's tray
    if state == 0: calm_info(im, 3, 3, 'eevee', 'Eevee', 'Lv.20', ('normal',))
    else: calm_tray(im, 3, 3, cursor=1)
    # the box: its wallpaper hardly more than a shade of the screen's grey
    wall, name, cursor, held = ((0, 'BOX 1', 8, None), (12, 'FAVORITES', None, 2))[state]
    d = ImageDraw.Draw(im); d.rounded_rectangle((bx - 2, by + 24, bx + 169, by + 143), 4, fill=(150, 160, 182)); im.alpha_composite(muted(wall, 0.16), (bx, by)); d = ImageDraw.Draw(im)
    tw = m.width(name); d.rounded_rectangle((bx + 84 - tw // 2 - 6, by + 5, bx + 84 + tw // 2 + 6, by + 18), 3, fill=(250, 252, 255), outline=(150, 162, 190)); m.text(im, bx + 84 - tw // 2, by + 4, name, 'small', L_INK)
    d = ImageDraw.Draw(im)
    for ax, sgn in ((bx + 12, -1), (bx + 156, 1)): d.polygon([(ax + 5 * sgn, by + 12), (ax - 3 * sgn, by + 6), (ax - 3 * sgn, by + 18)], fill=(250, 252, 255), outline=(90, 104, 136))
    gy = by + 22
    for i, mon in enumerate(BOX):
        cx = bx + (i % 6) * 28; cy = gy + (i // 6) * 24
        if mon and i != held: im.alpha_composite(icon(*mon), (cx - 2, cy - 4))
    if cursor is not None:
        cx = bx + (cursor % 6) * 28; cy = gy + (cursor // 6) * 24; im.alpha_composite(arrow(mode), (cx + 10, cy - 11))
    else:
        px, py = 3 + 3 + 29, 3 + 20 + 10; im.alpha_composite(icon('gardevoir', 1), (px - 2, py - 14)); im.alpha_composite(arrow(mode), (px + 10, py - 21))
    # the foot: one bar, grey as the rest; the cursor's color is the arrow's own
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 240, 160), fill=(70, 80, 104)); d.line((0, 146, 240, 146), fill=(170, 180, 204)); x = 6
    im.alpha_composite(arrow(mode), (x - 2, 144)); x += 16
    for key, what, lit in (('SEL', ('Menu', 'Move')[state], False), ('START', 'Party', state == 1), ('L R', 'Box', False), ('B', 'Close', False)):
        w = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 149, x + w, 158), 3, fill=(255, 255, 255) if lit else (112, 122, 148)); m.text(im, x + 3, 146, key, 'small', (60, 70, 96) if lit else (255, 255, 255)); m.text(im, x + w + 3, 146, what, 'small', (232, 236, 244)); x += w + m.width(what) + 8
    return finish(im)

# --- a sixth: three ways of it in a darker key (the fifth read as too pale) ------------------------------------------

def toned(wall, keep, tint, gain=1.0):
    art = Image.open(W + 'wallpaper_%02d.png' % wall).convert('RGBA').crop((0, 11, 168, 153)); a = np.asarray(art).astype(float)
    a[..., :3] = np.clip((a[..., :3] * keep + np.array(tint) * (1 - keep)) * gain, 0, 255); return Image.fromarray(a.astype(np.uint8))

THEMES = {
    # slate: everything a blue-grey a step under the middle; the wallpaper keeps half its color, dimmed
    'slate': dict(back=(52, 60, 82), grid=(58, 67, 91), cut=(46, 53, 74), line=(96, 110, 148), frame=(28, 33, 48), wall=(0.55, (60, 70, 96), 0.78),
                  panel=(38, 44, 62), edge=(104, 118, 156), well=(52, 60, 84), well2=(46, 53, 75), ground=(34, 40, 57), ink=(236, 240, 248), soft=(160, 172, 200), rule=(70, 80, 108),
                  plate=(236, 240, 248), plate_ink=(38, 44, 62), foot=(26, 31, 45), key=(84, 96, 130), cell=(48, 56, 78), cell_on=(74, 92, 140)),
    # after Black 2: charcoal with its dots, the box framed in near-black with its wallpaper in full color, the cards pale
    'bw2': dict(back=(72, 72, 76), grid=(64, 64, 68), cut=(72, 72, 76), line=(72, 72, 76), frame=(36, 36, 40), wall=(1.0, (0, 0, 0), 0.88),
                panel=(228, 230, 234), edge=(36, 36, 40), well=(206, 209, 215), well2=(196, 200, 207), ground=(176, 181, 190), ink=(52, 54, 60), soft=(112, 116, 126), rule=(196, 200, 207),
                plate=(36, 36, 40), plate_ink=(240, 240, 244), foot=(24, 24, 28), key=(84, 84, 90), cell=(210, 213, 219), cell_on=(150, 190, 236)),
    # night: this hack's own navy with its slanted cut; the wallpaper in two tones of that navy, the icons alone in color
    'night': dict(back=(24, 30, 52), grid=(29, 36, 61), cut=(32, 42, 74), line=(86, 122, 210), frame=(14, 18, 33), wall=(0.22, (44, 58, 104), 0.9),
                  panel=(20, 25, 44), edge=(86, 122, 210), well=(34, 44, 78), well2=(28, 36, 65), ground=(18, 23, 41), ink=(238, 242, 252), soft=(140, 158, 208), rule=(48, 60, 100),
                  plate=(86, 122, 210), plate_ink=(255, 255, 255), foot=(12, 15, 28), key=(56, 72, 124), cell=(30, 38, 68), cell_on=(60, 86, 160)),
}

def v6(theme, state, flip=False):
    t = THEMES[theme]; im = Image.new('RGBA', (240, 160), t['back'] + (255,)); d = ImageDraw.Draw(im)
    if theme == 'bw2':
        for y in range(0, 146, 2):
            for x in range(y % 4 // 2, 240, 2): im.putpixel((x, y), t['grid'] + (255,))
    else:
        for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=t['grid'])
        for y in range(0, 160, 6): d.line((0, y, 240, y), fill=t['grid'])
        d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=t['cut']); d.line((168, 0, 104, 160), fill=t['line'], width=2)
    mode = ((192, 0, 0), (0, 88, 208))[state]; bx, by = (3, 2) if flip else (69, 2); sx = 175 if flip else 3; sy = 3; w = 62
    # the side panel: the Pokemon under the cursor, or the party's tray
    d = ImageDraw.Draw(im); d.rounded_rectangle((sx, sy, sx + w, sy + 139), 5 if theme != 'bw2' else 2, fill=t['panel'], outline=t['edge'])
    if state == 0:
        m.text(im, sx + 5, sy + 1, 'Eevee', 'small', t['ink']); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (sx + w - 11, sy + 4)); d = ImageDraw.Draw(im)
        d.rectangle((sx + 1, sy + 16, sx + w - 1, sy + 82), fill=t['well']); d.polygon([(sx + 40, sy + 16), (sx + w - 1, sy + 16), (sx + w - 1, sy + 82), (sx + 8, sy + 82)], fill=t['well2']); d.ellipse((sx + 8, sy + 70, sx + 54, sy + 81), fill=t['ground'])
        im.alpha_composite(dg.front('eevee'), (sx - 1, sy + 17)); m.text(im, sx + 5, sy + 83, 'Lv.20', 'small', t['ink']); im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (sx + 5, sy + 96))
        d = ImageDraw.Draw(im); d.line((sx + 5, sy + 114, sx + w - 5, sy + 114), fill=t['rule']); m.text(im, sx + 5, sy + 113, 'Leftovers', 'small', t['ink']); m.text(im, sx + 5, sy + 124, 'Naughty', 'small', t['soft'])
    else:
        m.text(im, sx + w // 2 - m.width('Party') // 2, sy + 1, 'Party', 'small', t['ink']); d = ImageDraw.Draw(im); d.line((sx + 5, sy + 15, sx + w - 5, sy + 15), fill=t['rule'])
        for i, mon in enumerate(PARTY):
            col, row = i % 2, i // 2; px = sx + 3 + col * 29; py = sy + 20 + row * 30 + col * 10; on = i == 1; d = ImageDraw.Draw(im)
            d.rounded_rectangle((px, py, px + 27, py + 25), 4, fill=t['cell_on'] if on else t['cell'], outline=t['edge'] if on else t['rule']); im.alpha_composite(icon(*mon), (px - 2, py - 6))
        d = ImageDraw.Draw(im); yy = sy + 118; d.line((sx + 5, yy - 2, sx + w - 5, yy - 2), fill=t['rule']); m.text(im, sx + 5, yy - 3, NAMES[1], 'small', t['ink']); m.text(im, sx + 5, yy + 8, 'Lv.%d' % LEVELS[1], 'small', t['soft'])
    # the box
    wall, name, cursor, held = ((0, 'BOX 1', 8, None), (12, 'FAVORITES', None, 2))[state]
    d = ImageDraw.Draw(im); d.rounded_rectangle((bx - 2, by - 1, bx + 169, by + 143), 3, fill=t['frame']); im.alpha_composite(toned(wall, *t['wall']), (bx, by + 1)); d = ImageDraw.Draw(im)
    tw = m.width(name); d.rounded_rectangle((bx + 84 - tw // 2 - 6, by + 5, bx + 84 + tw // 2 + 6, by + 18), 3, fill=t['plate'], outline=t['frame']); m.text(im, bx + 84 - tw // 2, by + 4, name, 'small', t['plate_ink'])
    d = ImageDraw.Draw(im)
    for ax, sgn in ((bx + 12, -1), (bx + 156, 1)): d.polygon([(ax + 5 * sgn, by + 12), (ax - 3 * sgn, by + 6), (ax - 3 * sgn, by + 18)], fill=(250, 252, 255), outline=t['frame'])
    gy = by + 22
    for i, mon in enumerate(BOX):
        cx = bx + (i % 6) * 28; cy = gy + (i // 6) * 24
        if mon and i != held: im.alpha_composite(icon(*mon), (cx - 2, cy - 4))
    if cursor is not None:
        cx = bx + (cursor % 6) * 28; cy = gy + (cursor // 6) * 24; im.alpha_composite(arrow(mode), (cx + 10, cy - 11))
    else:
        px, py = sx + 3 + 29, sy + 20 + 10; im.alpha_composite(icon('gardevoir', 1), (px - 2, py - 14)); im.alpha_composite(arrow(mode), (px + 10, py - 21))
    # the foot
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 240, 160), fill=t['foot']); d.line((0, 146, 240, 146), fill=t['edge'] if theme != 'bw2' else (110, 110, 116)); x = 6
    im.alpha_composite(arrow(mode), (x - 2, 144)); x += 16
    for key, what, lit in (('SEL', ('Menu', 'Move')[state], False), ('START', 'Party', state == 1), ('L R', 'Box', False), ('B', 'Close', False)):
        kw = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 149, x + kw, 158), 3, fill=(255, 255, 255) if lit else t['key']); m.text(im, x + 3, 146, key, 'small', t['foot'] if lit else (255, 255, 255)); m.text(im, x + kw + 3, 146, what, 'small', (228, 232, 242)); x += kw + m.width(what) + 8
    return finish(im)

# --- more of them ----------------------------------------------------------------------------------------------------
THEMES['graphite'] = dict(back=(44, 44, 50), grid=(50, 50, 57), cut=(38, 38, 44), line=(120, 120, 132), frame=(22, 22, 26), wall=(0.85, (40, 40, 46), 0.74),
                          panel=(32, 32, 38), edge=(120, 120, 132), well=(48, 48, 56), well2=(42, 42, 49), ground=(26, 26, 31), ink=(238, 238, 242), soft=(156, 156, 168), rule=(62, 62, 72),
                          plate=(22, 22, 26), plate_ink=(238, 238, 242), foot=(20, 20, 24), key=(78, 78, 90), cell=(44, 44, 52), cell_on=(86, 86, 102))
THEMES['terminal'] = dict(back=(18, 44, 46), grid=(22, 52, 54), cut=(16, 38, 40), line=(64, 200, 176), frame=(8, 22, 24), wall=(0.3, (30, 92, 88), 0.85),
                          panel=(12, 32, 34), edge=(64, 200, 176), well=(22, 58, 60), well2=(18, 50, 52), ground=(10, 28, 30), ink=(222, 250, 240), soft=(112, 190, 174), rule=(34, 80, 80),
                          plate=(64, 200, 176), plate_ink=(8, 22, 24), foot=(8, 22, 24), key=(36, 96, 92), cell=(20, 54, 56), cell_on=(40, 120, 110))

def v7(state):
    """Another arrangement, in the slate: the party always at the left as six rows, and what the cursor is on told in the foot."""
    t = THEMES['slate']; im = Image.new('RGBA', (240, 160), t['back'] + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=t['grid'])
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=t['grid'])
    mode = ((192, 0, 0), (0, 88, 208))[state]; bx, by, sx, sy, w = 69, 2, 3, 2, 62
    d.rounded_rectangle((sx, sy, sx + w, sy + 141), 4, fill=t['panel'], outline=t['edge']); m.text(im, sx + w // 2 - m.width('Party') // 2, sy - 1, 'Party', 'small', t['ink'])
    for i, mon in enumerate(PARTY):
        py = sy + 15 + i * 21; on = state == 1 and i == 1; d = ImageDraw.Draw(im); d.rounded_rectangle((sx + 3, py, sx + w - 3, py + 18), 3, fill=t['cell_on'] if on else t['cell'], outline=t['edge'] if on else t['rule'])
        im.alpha_composite(icon(*mon).crop((0, 4, 32, 28)), (sx + 1, py - 5)); m.text(im, sx + 32, py - 3, 'Lv%d' % LEVELS[i], 'small', t['ink']); d = ImageDraw.Draw(im)
        d.rectangle((sx + 32, py + 12, sx + 55, py + 14), fill=t['ground']); d.rectangle((sx + 32, py + 12, sx + 32 + (23, 6, 9, 17, 12, 20)[i], py + 14), fill=((96, 208, 120), (224, 80, 72), (232, 192, 72), (96, 208, 120), (232, 192, 72), (96, 208, 120))[i])
    wall, name, cursor, held = ((0, 'BOX 1', 8, None), (12, 'FAVORITES', None, 2))[state]
    d = ImageDraw.Draw(im); d.rounded_rectangle((bx - 2, by - 1, bx + 169, by + 143), 3, fill=t['frame']); im.alpha_composite(toned(wall, *t['wall']), (bx, by + 1)); d = ImageDraw.Draw(im)
    tw = m.width(name); d.rounded_rectangle((bx + 84 - tw // 2 - 6, by + 5, bx + 84 + tw // 2 + 6, by + 18), 3, fill=t['plate'], outline=t['frame']); m.text(im, bx + 84 - tw // 2, by + 4, name, 'small', t['plate_ink'])
    d = ImageDraw.Draw(im)
    for ax, sgn in ((bx + 12, -1), (bx + 156, 1)): d.polygon([(ax + 5 * sgn, by + 12), (ax - 3 * sgn, by + 6), (ax - 3 * sgn, by + 18)], fill=(250, 252, 255), outline=t['frame'])
    gy = by + 22
    for i, mon in enumerate(BOX):
        cx = bx + (i % 6) * 28; cy = gy + (i // 6) * 24
        if mon and i != held: im.alpha_composite(icon(*mon), (cx - 2, cy - 4))
    if cursor is not None:
        cx = bx + (cursor % 6) * 28; cy = gy + (cursor // 6) * 24; im.alpha_composite(arrow(mode), (cx + 10, cy - 11))
    else:
        py = sy + 15 + 21; im.alpha_composite(icon('gardevoir', 1), (sx + 20, py - 16)); im.alpha_composite(arrow(mode), (sx + 32, py - 23))
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 240, 160), fill=t['foot']); d.line((0, 146, 240, 146), fill=t['edge']); im.alpha_composite(arrow(mode), (4, 144))
    who, lv, item = (('Eevee', 'Lv.20', 'Leftovers'), ('Gardevoir', 'Lv.45', 'Leftovers'))[state]; x = 22
    m.text(im, x, 146, who, 'small', (255, 255, 255)); x += m.width(who) + 4; im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x, 150)); x += 12
    m.text(im, x, 146, lv, 'small', t['soft']); x += m.width(lv) + 8; im.alpha_composite(Image.open(K + 'type_icons/%s.png' % ('normal', 'psychic')[state]).convert('RGBA'), (x, 147)); x += 20; m.text(im, x, 146, item, 'small', (228, 232, 242))
    return finish(im)

# --- the fourth of those (graphite, panel at the left) worked over -------------------------------------------------

def v8(state):
    t = THEMES['graphite']; im = Image.new('RGBA', (240, 160), t['back'] + (255,))
    for y in range(0, 146, 2):
        for x in range(y % 4 // 2, 240, 2): im.putpixel((x, y), t['grid'] + (255,))
    modes = ((200, 0, 0), (0, 96, 216), (216, 164, 0)); mode = modes[state]; bx, by, sx, sy, w = 68, 2, 2, 2, 61; d = ImageDraw.Draw(im)
    # the side panel: a head, the picture's well, and rows that alternate as Black 2's cards do
    d.rounded_rectangle((sx, sy, sx + w, sy + 141), 3, fill=t['panel'], outline=(96, 96, 108)); d.rectangle((sx + 1, sy + 1, sx + w - 1, sy + 13), fill=(58, 58, 68))
    def rows(lines, top):
        for j, (text, color) in enumerate(lines):
            yy = top + j * 11; dd = ImageDraw.Draw(im)
            if j % 2 == 0: dd.rectangle((sx + 1, yy + 3, sx + w - 1, yy + 13), fill=(40, 40, 47))
            m.text(im, sx + 5, yy, text, 'small', color)
    if state == 0:
        m.text(im, sx + 5, sy - 1, 'Eevee', 'small', (255, 255, 255)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (sx + w - 11, sy + 3)); d = ImageDraw.Draw(im)
        d.rectangle((sx + 1, sy + 14, sx + w - 1, sy + 79), fill=t['well']); d.polygon([(sx + 38, sy + 14), (sx + w - 1, sy + 14), (sx + w - 1, sy + 79), (sx + 6, sy + 79)], fill=(56, 56, 66)); d.ellipse((sx + 8, sy + 66, sx + 53, sy + 77), fill=t['ground'])
        im.alpha_composite(dg.front('eevee'), (sx - 1, sy + 14)); im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (sx + 3, sy + 16)); d = ImageDraw.Draw(im); d.line((sx + 1, sy + 80, sx + w - 1, sy + 80), fill=(96, 96, 108))
        rows((('Lv.20', t['ink']), ('Leftovers', t['ink']), ('Naughty', t['soft']), ('Run Away', t['soft']), ('OT Kuro', t['soft'])), sy + 81)
    else:
        m.text(im, sx + w // 2 - m.width('Party') // 2, sy - 1, 'Party', 'small', (255, 255, 255))
        for i, mon in enumerate(PARTY):
            col, row = i % 2, i // 2; px = sx + 3 + col * 29; py = sy + 18 + row * 29 + col * 8; on = i == 1; d = ImageDraw.Draw(im)
            d.rounded_rectangle((px, py, px + 26, py + 24), 4, fill=(70, 78, 104) if on else t['cell'], outline=(255, 255, 255) if on else t['rule']); im.alpha_composite(icon(*mon), (px - 3, py - 7))
        d = ImageDraw.Draw(im); d.line((sx + 1, sy + 113, sx + w - 1, sy + 113), fill=(96, 96, 108)); rows(((NAMES[1], t['ink']), ('Lv.%d' % LEVELS[1], t['soft'])), sy + 114)
    # the box: a frame that holds every icon, a place's shade under each of them, a brighter one under the cursor
    wall, name, cursor, held, count = ((0, 'BOX 1', 8, None, '1/14'), (12, 'FAVORITES', None, 2, '2/14'))[state]
    d = ImageDraw.Draw(im); d.rounded_rectangle((bx - 3, by - 1, bx + 170, by + 143), 3, fill=t['frame'], outline=(96, 96, 108)); im.alpha_composite(toned(wall, *t['wall']), (bx, by + 1))
    gy = by + 22; over = Image.new('RGBA', (240, 160), (0, 0, 0, 0)); do = ImageDraw.Draw(over)
    do.rectangle((bx, by + 1, bx + 167, by + 21), fill=(22, 22, 26, 150))
    for i in range(30):
        cx = bx + (i % 6) * 28; cy = gy + (i // 6) * 24
        if i == cursor: do.rounded_rectangle((cx + 1, cy + 1, cx + 26, cy + 23), 4, fill=(255, 255, 255, 70), outline=(255, 255, 255, 200))
    im.alpha_composite(over); d = ImageDraw.Draw(im)
    for ax, ch in ((bx + 2, -1), (bx + 150, 1)):
        d.rounded_rectangle((ax, by + 4, ax + 15, by + 18), 2, fill=t['frame'], outline=(120, 120, 132))
        for k in (0, 5):
            x0, x1 = (ax + 7 + k, ax + 4 + k) if ch < 0 else (ax + 4 + k, ax + 7 + k)
            for o in (0, 1): d.line([(x0 + o, by + 8), (x1 + o, by + 11), (x0 + o, by + 14)], fill=(255, 255, 255))
    tw = m.width(name); m.text(im, bx + 84 - tw // 2, by + 3, name, 'small', (255, 255, 255))
    for i, mon in enumerate(BOX):
        cx = bx + (i % 6) * 28; cy = gy + (i // 6) * 24
        if mon and i != held: im.alpha_composite(icon(*mon), (cx - 2, cy - 4))
    if cursor is not None:
        cx = bx + (cursor % 6) * 28; cy = gy + (cursor // 6) * 24; im.alpha_composite(arrow(mode), (cx + 12, cy - 10))
    else:
        px, py = sx + 3 + 29, sy + 18 + 8; im.alpha_composite(icon('gardevoir', 1), (px - 3, py - 15)); im.alpha_composite(arrow(mode), (px + 11, py - 21))
    # the foot: the three ways of the cursor as Black 2 has them over its box, then the keys
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 240, 160), fill=t['foot']); d.line((0, 146, 240, 146), fill=(96, 96, 108)); x = 4
    for i, c in enumerate(modes):
        on = i == state; d.rounded_rectangle((x, 149, x + 12, 158), 2, fill=c if on else mix(t['foot'], c, 0.35), outline=(255, 255, 255) if on else mix(t['foot'], c, 0.6)); x += 15
    x += 3
    for key, what, lit in (('SEL', 'Mode', False), ('START', 'Party', state == 1), ('L R', 'Box', False), ('B', 'Close', False)):
        kw = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 149, x + kw, 158), 3, fill=(255, 255, 255) if lit else t['key']); m.text(im, x + 3, 146, key, 'small', t['foot'] if lit else (255, 255, 255)); m.text(im, x + kw + 3, 146, what, 'small', (228, 228, 236)); x += kw + m.width(what) + 6
    return finish(im)

# --- the box thought again, as the party's menu was: slanted shelves instead of a grid on a picture ------------------
# The box is five shelves cut on the party menu's slant; the one the cursor is on widens a little and lights. At the
# left, a field in the color of the pointed Pokemon's type holds its front picture and a plate. The boxes are tabs
# along the top (the neighbors peek at both sides) and the party sits always in a strip over the foot.

KTYPE = {'normal': ((168, 168, 120), (120, 120, 84)), 'psychic': ((248, 88, 136), (176, 56, 96)), 'dragon': ((112, 88, 248), (72, 56, 168))}
THEME = {0: ((60, 132, 84), (46, 108, 68)), 12: ((56, 128, 176), (44, 104, 148))}       # a box's color, where its picture was

def v9(state):
    im = Image.new('RGBA', (240, 160), (20, 24, 40, 255)); d = ImageDraw.Draw(im); mode = ((200, 0, 0), (0, 96, 216))[state]
    wall, name, prev, nxt, cursor, held = ((0, 'BOX 1', 'BOX 14', 'BOX 2', 8, None), (12, 'FAVORITES', 'BOX 1', 'BOX 3', 21, 2))[state]
    who, folder, typ, level, item = (('Eevee', 'eevee', 'normal', 20, 'Leftovers'), ('Gardevoir', 'gardevoir', 'psychic', 45, 'Leftovers'))[state]
    top, pitch, sh = 18, 22, 4; edge = lambda y: 96 - (y - top) * sh // pitch       # the cut between field and shelves
    # the field, in the type's two tones, cut again on the same slant
    a, b = KTYPE[typ]
    for y in range(top, 128):
        d.line((0, y, edge(y) - 1, y), fill=b); d.line((0, y, max(0, edge(y) - 40), y), fill=a)
    im.alpha_composite(dg.front(folder), (6, 24)); d = ImageDraw.Draw(im)
    d.polygon([(0, 92), (edge(92) - 6, 92), (edge(127) - 6, 127), (0, 127)], fill=(20, 24, 40)); d.line((0, 92, edge(92) - 6, 92), fill=(255, 255, 255))
    m.text(im, 4, 90, who, 'small', (255, 255, 255)); m.text(im, 4, 101, 'Lv.%d' % level, 'small', (248, 208, 72)); m.text(im, 4, 112, item, 'small', (170, 182, 214))
    im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (edge(96) - 20, 95))
    # the shelves
    c1, c2 = THEME[wall]; crow = cursor // 6
    for r in range(5):
        y0 = top + r * pitch; on = r == crow; d = ImageDraw.Draw(im)
        for y in range(y0, y0 + pitch):
            col = c1 if r % 2 == 0 else c2
            if on: col = tuple(min(255, v + 34) for v in col)
            d.line((edge(y), y, 239, y), fill=col)
        d.line((edge(y0), y0, 239, y0), fill=tuple(int(v * 0.7) for v in c2))
    for y in range(top, 128): d.point((edge(y), y), fill=(255, 255, 255)); d.point((edge(y) + 1, y), fill=(20, 24, 40))
    for i, mon in enumerate(BOX):
        r, c = i // 6, i % 6; x = 97 - r * sh + c * 22; y = top + r * pitch - 7
        if mon and i != held: im.alpha_composite(icon(*mon), (x, y))
    r, c = cursor // 6, cursor % 6; cx = 97 - r * sh + c * 22; cy = top + r * pitch - 7
    if state == 1: im.alpha_composite(icon('gardevoir', 1), (cx, cy - 8)); im.alpha_composite(arrow(mode), (cx + 16, cy - 16))
    else: im.alpha_composite(arrow(mode), (cx + 16, cy - 6))
    # the boxes as tabs
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, top - 1), fill=(12, 15, 28))
    def tab(x0, x1, text, on):
        d = ImageDraw.Draw(im); d.polygon([(x0 + 6, 1), (x1, 1), (x1 - 6, top - 1), (x0, top - 1)], fill=c1 if on else (36, 44, 72), outline=(255, 255, 255) if on else (70, 84, 128))
        m.text(im, (x0 + x1) // 2 - m.width(text) // 2, 0, text, 'small', (255, 255, 255) if on else (140, 152, 190))
    tab(-20, 58, prev, False); tab(62, 178, name, True); tab(182, 262, nxt, False)
    # the party, always there
    d = ImageDraw.Draw(im); d.rectangle((0, 128, 239, 145), fill=(12, 15, 28)); d.line((0, 128, 239, 128), fill=(70, 84, 128))
    for i, mon in enumerate(PARTY):
        x0 = 6 + i * 39; d = ImageDraw.Draw(im); d.polygon([(x0 + 5, 130), (x0 + 36, 130), (x0 + 31, 145), (x0, 145)], fill=(36, 44, 72), outline=(70, 84, 128)); im.alpha_composite(icon(*mon).crop((0, 6, 32, 24)), (x0 + 2, 128))
    # the foot
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 239, 159), fill=(8, 10, 20)); x = 4; im.alpha_composite(arrow(mode), (x - 2, 144)); x += 16
    for key, what in (('SEL', 'Mode'), ('START', 'Party'), ('L R', 'Box'), ('B', 'Close')):
        kw = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 149, x + kw, 158), 3, fill=(56, 68, 112)); m.text(im, x + 3, 146, key, 'small', (255, 255, 255)); m.text(im, x + kw + 3, 146, what, 'small', (214, 222, 244)); x += kw + m.width(what) + 8
    return finish(im)

# --- another structure altogether: the box as a belt across the whole screen ------------------------------------------
# Measured from what has to fit (240x160; an icon is a 32x32 sprite whose drawing is about 24x24; a front picture is
# 64x64; a line of small text is 11 high):
#   0..61    the stage: front picture (64 wide), a plate of five lines (100 wide), the party as 2x3 (56 wide)
#   62..75   the boxes' bar: the neighbors at its ends, this box's name in the middle
#   76..147  the box: 10 columns x 3 rows of 24x24 places = 240x72, edge to edge, the game's own pitch
#   148..159 the keys
# The 30 places keep their order (place = row * 10 + column).

def v10(state):
    im = Image.new('RGBA', (240, 160), (20, 24, 40, 255)); d = ImageDraw.Draw(im); mode = ((200, 0, 0), (0, 96, 216))[state]
    wall, name, prev, nxt, cursor, held = ((0, 'BOX 1', 'BOX 14', 'BOX 2', 13, None), (12, 'FAVORITES', 'BOX 1', 'BOX 3', None, 2))[state]
    who, folder, typ, types, level, item, nature, ability = (('Eevee', 'eevee', 'normal', ('normal',), 20, 'Leftovers', 'Naughty', 'Run Away'), ('Gardevoir', 'gardevoir', 'psychic', ('psychic', 'fairy'), 45, 'Leftovers', 'Modest', 'Synchronize'))[state]
    # the stage
    a, b = KTYPE[typ]
    for y in range(0, 62):
        d.line((0, y, 86 - y // 3, y), fill=b); d.line((0, y, 58 - y // 3, y), fill=a); d.point((87 - y // 3, y), fill=(255, 255, 255))
    im.alpha_composite(dg.front(folder).crop((0, 2, 64, 64)), (2, 0))
    m.text(im, 92, 0, who, 'small', (255, 255, 255)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (92 + m.width(who) + 4, 4))
    m.text(im, 92, 11, 'Lv.%d' % level, 'small', (248, 208, 72))
    for j, t in enumerate(types): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % t).convert('RGBA'), (132 + j * 17, 13))
    m.text(im, 92, 23, item, 'small', (226, 232, 248)); m.text(im, 92, 34, nature, 'small', (160, 172, 206)); m.text(im, 92, 45, ability, 'small', (160, 172, 206))
    d = ImageDraw.Draw(im); d.line((174, 4, 174, 57), fill=(52, 62, 100))
    for i, mon in enumerate(PARTY):
        col, row = i % 2, i // 2; x = 180 + col * 29; y = 2 + row * 20; on = state == 1 and i == 1; d = ImageDraw.Draw(im)
        d.rounded_rectangle((x, y, x + 26, y + 17), 3, fill=(60, 86, 160) if on else (34, 42, 70), outline=(255, 255, 255) if on else (58, 70, 112)); im.alpha_composite(icon(*mon).crop((0, 6, 32, 26)), (x - 3, y - 2))
    # the boxes' bar
    c1, c2 = THEME[wall]; d = ImageDraw.Draw(im); d.rectangle((0, 62, 239, 75), fill=(12, 15, 28))
    d.polygon([(64, 62), (176, 62), (170, 75), (58, 75)], fill=c1); m.text(im, 117 - m.width(name) // 2, 60, name, 'small', (255, 255, 255))
    m.text(im, 14, 60, prev, 'small', (130, 144, 186)); m.text(im, 226 - m.width(nxt), 60, nxt, 'small', (130, 144, 186)); d = ImageDraw.Draw(im)
    for ax, sg in ((6, -1), (233, 1)): d.polygon([(ax + 3 * sg, 68), (ax - 2 * sg, 64), (ax - 2 * sg, 72)], fill=(255, 255, 255))
    # the box, edge to edge
    for r in range(3):
        for c in range(10):
            x, y = c * 24, 76 + r * 24; i = r * 10 + c; on = i == cursor
            d.rectangle((x, y, x + 23, y + 23), fill=c1 if (r + c) % 2 == 0 else c2)
            if on: d.rectangle((x, y, x + 23, y + 23), fill=tuple(min(255, v + 44) for v in c1), outline=(255, 255, 255))
    for i, mon in enumerate(BOX):
        if mon and i != held: im.alpha_composite(icon(*mon), (i % 10 * 24 - 4, 76 + i // 10 * 24 - 6))
    if cursor is not None: im.alpha_composite(arrow(mode), (cursor % 10 * 24 + 12, 76 + cursor // 10 * 24 - 10))
    else:
        x, y = 180 + 29, 2; im.alpha_composite(icon('gardevoir', 1), (x - 3, y - 12)); im.alpha_composite(arrow(mode), (x + 12, y - 18 + 8))
    # the keys
    d = ImageDraw.Draw(im); d.rectangle((0, 148, 239, 159), fill=(8, 10, 20)); x = 4
    for i, c in enumerate(((200, 0, 0), (0, 96, 216))): d.rounded_rectangle((x, 150, x + 10, 157), 2, fill=c if i == state else tuple(v // 3 for v in c), outline=(255, 255, 255) if i == state else None); x += 13
    x += 3
    for key, what in (('SEL', 'Mode'), ('L R', 'Box'), ('A', 'Pick'), ('B', 'Close')):
        kw = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 149, x + kw, 158), 3, fill=(56, 68, 112)); m.text(im, x + 3, 146, key, 'small', (255, 255, 255)); m.text(im, x + kw + 3, 146, what, 'small', (214, 222, 244)); x += kw + m.width(what) + 8
    return finish(im)

# --- the belt again, with every piece inside its own box: icons set by their drawing's bounds, nothing overlapping ---
#   0..61    stage: picture 64 wide | three lines of data (y 1, 13, 25) over the party's row (six places 28x24, y 37..60)
#   62..74   the boxes' bar          75..146  the box, 10x3 places of 24x24          147..159  keys

def seat(im, mon, x, y, w=24, h=24):
    """An icon in the place whose corner is (x, y): its drawing centered, standing on the place's floor."""
    ic = icon(*mon); l, t, r, b = ic.getbbox(); im.alpha_composite(ic, (x + (w - (r - l)) // 2 - l, y + h - 1 - b)); return ic

def v11(state):
    im = Image.new('RGBA', (240, 160), (20, 24, 40, 255)); d = ImageDraw.Draw(im); mode = ((200, 0, 0), (0, 96, 216))[state]
    wall, name, prev, nxt, cursor, held = ((0, 'BOX 1', 'BOX 14', 'BOX 2', 13, None), (12, 'FAVORITES', 'BOX 1', 'BOX 3', None, 2))[state]
    who, folder, typ, types, level, item, nature, ability = (('Eevee', 'eevee', 'normal', ('normal',), 20, 'Leftovers', 'Naughty', 'Run Away'), ('Gardevoir', 'gardevoir', 'psychic', ('psychic', 'fairy'), 45, 'Leftovers', 'Modest', 'Synchronize'))[state]
    a, b = KTYPE[typ]
    for y in range(0, 62): d.line((0, y, 63, y), fill=a if y < 44 else b)
    d.polygon([(40, 0), (63, 0), (63, 61), (20, 61)], fill=b); im.alpha_composite(dg.front(folder).crop((0, 2, 64, 64)), (0, 0)); d = ImageDraw.Draw(im); d.line((64, 0, 64, 61), fill=(255, 255, 255))
    # three lines of data, in two columns
    m.text(im, 70, 0, who, 'small', (255, 255, 255)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (70 + m.width(who) + 3, 4))
    lv = 'Lv.%d' % level; m.text(im, 234 - m.width(lv), 0, lv, 'small', (248, 208, 72))
    for j, t in enumerate(types): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % t).convert('RGBA'), (70 + j * 17, 14))
    m.text(im, 234 - m.width(item), 12, item, 'small', (226, 232, 248))
    m.text(im, 70, 23, nature, 'small', (160, 172, 206)); m.text(im, 234 - m.width(ability), 23, ability, 'small', (160, 172, 206))
    # the party's row
    for i, mon in enumerate(PARTY):
        x, y = 68 + i * 28, 37; on = state == 1 and i == 1; d = ImageDraw.Draw(im)
        d.rounded_rectangle((x + 1, y, x + 26, y + 23), 3, fill=(60, 86, 160) if on else (34, 42, 70), outline=(255, 255, 255) if on else (58, 70, 112)); seat(im, mon, x + 2, y, 24, 23)
    # the boxes' bar
    c1, c2 = THEME[wall]; d = ImageDraw.Draw(im); d.rectangle((0, 62, 239, 74), fill=(12, 15, 28))
    d.polygon([(66, 62), (180, 62), (174, 74), (60, 74)], fill=c1); m.text(im, 120 - m.width(name) // 2, 59, name, 'small', (255, 255, 255))
    m.text(im, 14, 59, prev, 'small', (130, 144, 186)); m.text(im, 226 - m.width(nxt), 59, nxt, 'small', (130, 144, 186)); d = ImageDraw.Draw(im)
    for ax, sg in ((6, -1), (233, 1)): d.polygon([(ax + 3 * sg, 68), (ax - 2 * sg, 64), (ax - 2 * sg, 72)], fill=(255, 255, 255))
    # the box
    for r in range(3):
        for c in range(10):
            x, y = c * 24, 75 + r * 24; on = r * 10 + c == cursor
            d.rectangle((x, y, x + 23, y + 23), fill=c1 if (r + c) % 2 == 0 else c2)
            if on: d.rectangle((x, y, x + 23, y + 23), fill=tuple(min(255, v + 44) for v in c1), outline=(255, 255, 255))
    for i, mon in enumerate(BOX):
        if mon and i != held: seat(im, mon, i % 10 * 24, 75 + i // 10 * 24)
    if cursor is not None: im.alpha_composite(arrow(mode), (cursor % 10 * 24 + 14, 75 + cursor // 10 * 24 - 10))
    else:
        x, y = 68 + 28, 37; seat(im, ('gardevoir', 1), x + 2, y - 10, 24, 23); im.alpha_composite(arrow(mode), (x + 16, y - 20))
    # the keys
    d = ImageDraw.Draw(im); d.rectangle((0, 147, 239, 159), fill=(8, 10, 20)); x = 4
    for i, c in enumerate(((200, 0, 0), (0, 96, 216))): d.rounded_rectangle((x, 150, x + 10, 157), 2, fill=c if i == state else tuple(v // 3 for v in c), outline=(255, 255, 255) if i == state else None); x += 13
    x += 3
    for key, what in (('SEL', 'Mode'), ('L R', 'Box'), ('A', 'Pick'), ('B', 'Close')):
        kw = m.width(key) + 6; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 149, x + kw, 158), 3, fill=(56, 68, 112)); m.text(im, x + 3, 146, key, 'small', (255, 255, 255)); m.text(im, x + kw + 3, 146, what, 'small', (214, 222, 244)); x += kw + m.width(what) + 8
    return finish(im)

# --- without a place of its own for the party: it comes over the screen when wanted, and goes ---------------------
#   0..63    stage: the front picture whole (64x64) | the box's name (y 0..12) | four lines of data (y 14, 26, 38, 50)
#   64..159  the box: 8 columns x 4 rows of 28x24 places = 224x96 (8 px at each side); 30 places, so the last row
#            has six and the room of the other two holds the cursor's two ways
#   the party: six places of 28x28 over the data's lines (168 of the 174 there), only while it is open

def v12(state):
    im = Image.new('RGBA', (240, 160), (20, 24, 40, 255)); d = ImageDraw.Draw(im); mode = ((200, 0, 0), (0, 96, 216))[state]
    wall, name, cursor, held = ((0, 'BOX 1', 8, None), (12, 'FAVORITES', None, 2))[state]
    who, folder, typ, types, level, item, nature, ability = (('Eevee', 'eevee', 'normal', ('normal',), 20, 'Leftovers', 'Naughty', 'Run Away'), ('Gardevoir', 'gardevoir', 'psychic', ('psychic', 'fairy'), 45, 'Leftovers', 'Modest', 'Synchronize'))[state]
    a, b = KTYPE[typ]; c1, c2 = THEME[wall]
    d.rectangle((0, 0, 63, 63), fill=a); d.polygon([(40, 0), (63, 0), (63, 63), (18, 63)], fill=b); im.alpha_composite(dg.front(folder), (0, 0)); d = ImageDraw.Draw(im); d.line((64, 0, 64, 63), fill=(255, 255, 255))
    # the box's name, over the data
    d.rectangle((65, 0, 239, 12), fill=(12, 15, 28)); d.polygon([(100, 0), (210, 0), (204, 12), (94, 12)], fill=c1); m.text(im, 152 - m.width(name) // 2, -2, name, 'small', (255, 255, 255)); d = ImageDraw.Draw(im)
    for ax, sg in ((74, -1), (230, 1)): d.polygon([(ax + 3 * sg, 6), (ax - 2 * sg, 2), (ax - 2 * sg, 10)], fill=(255, 255, 255))
    if state == 0:
        m.text(im, 70, 13, who, 'small', (255, 255, 255)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (70 + m.width(who) + 3, 17))
        lv = 'Lv.%d' % level; m.text(im, 234 - m.width(lv), 13, lv, 'small', (248, 208, 72))
        for j, t in enumerate(types): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % t).convert('RGBA'), (70 + j * 17, 28))
        m.text(im, 234 - m.width(item), 25, item, 'small', (226, 232, 248)); m.text(im, 70, 37, nature, 'small', (160, 172, 206)); m.text(im, 234 - m.width(ability), 37, ability, 'small', (160, 172, 206))
        m.text(im, 70, 49, 'OT Kuro', 'small', (160, 172, 206))
    else:
        # the party, come over the data: its six places, the pointed one lit, the held Pokemon over it
        d.rounded_rectangle((67, 15, 237, 61), 3, fill=(30, 38, 66), outline=(120, 140, 200)); m.text(im, 72, 13, 'Party', 'small', (255, 255, 255)); m.text(im, 232 - m.width(who + '  Lv.45'), 13, who + '  Lv.45', 'small', (200, 210, 236))
        for i, mon in enumerate(PARTY):
            x, y = 69 + i * 28, 31; on = i == 1; d = ImageDraw.Draw(im)
            d.rounded_rectangle((x + 1, y, x + 26, y + 27), 3, fill=(60, 86, 160) if on else (40, 50, 84), outline=(255, 255, 255) if on else (64, 78, 124)); seat(im, mon, x + 2, y, 24, 27)
        x, y = 69 + 28, 31; seat(im, ('gardevoir', 1), x + 2, y - 12, 24, 27); im.alpha_composite(arrow(mode), (x + 16, y - 24))
    # the box
    d = ImageDraw.Draw(im); d.rectangle((0, 64, 239, 159), fill=tuple(int(v * 0.62) for v in c2))
    for i in range(30):
        r, c = i // 8, i % 8; x, y = 8 + c * 28, 64 + r * 24; on = i == cursor
        d.rectangle((x, y, x + 27, y + 23), fill=c1 if (r + c) % 2 == 0 else c2)
        if on: d.rectangle((x, y, x + 27, y + 23), fill=tuple(min(255, v + 44) for v in c1), outline=(255, 255, 255))
    for i, mon in enumerate(BOX):
        if mon and i != held: seat(im, mon, 8 + i % 8 * 28, 64 + i // 8 * 24, 28, 24)
    if cursor is not None: im.alpha_composite(arrow(mode), (8 + cursor % 8 * 28 + 17, 64 + cursor // 8 * 24 - 10))
    # where the last two places would be: the cursor's two ways
    x = 180
    for i, c in enumerate(((200, 0, 0), (0, 96, 216))):
        on = i == state; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 140, x + 22, 155), 3, fill=c if on else tuple(v // 3 for v in c), outline=(255, 255, 255) if on else tuple(v // 2 for v in c)); im.alpha_composite(arrow((255, 255, 255) if on else tuple(v // 2 + 40 for v in c)).crop((0, 3, 13, 16)), (x + 5, 141)); x += 26
    return finish(im)

# --- four ways of storing, one screen each ------------------------------------------------------------------------
NAVY, DEEP, LINE, SOFTC = (20, 24, 40), (12, 15, 28), (58, 70, 112), (160, 172, 206)
BOXNAMES = ['Eevee', 'Zubat', 'Raichu', 'Gengar', 'Umbreon', 'Masquer.', 'Bulbasaur', 'Pikachu', 'Eevee']

def tabbar(im, name, color, extra=None):
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 14), fill=DEEP); d.polygon([(70, 0), (176, 0), (170, 14), (64, 14)], fill=color); m.text(im, 120 - m.width(name) // 2, -1, name, 'small', (255, 255, 255)); d = ImageDraw.Draw(im)
    for ax, sg in ((8, -1), (231, 1)): d.polygon([(ax + 3 * sg, 7), (ax - 2 * sg, 3), (ax - 2 * sg, 11)], fill=(255, 255, 255))
    if extra: m.text(im, 222 - m.width(extra), -1, extra, 'small', SOFTC)

def alt_slant():
    """The 6x5 box sheared on the party menu's slant: each row six pixels left of the one above; the picture in the wedge."""
    im = Image.new('RGBA', (240, 160), NAVY + (255,)); c1, c2 = THEME[0]; a, b = KTYPE['normal']; d = ImageDraw.Draw(im)
    for y in range(15, 160): e = 70 - (y - 40) // 4; d.line((0, y, e, y), fill=a); d.line((max(0, e - 22), y, e, y), fill=b); d.point((e + 1, y), fill=(255, 255, 255))
    d.rectangle((0, 15, 239, 39), fill=DEEP); m.text(im, 6, 14, 'Eevee', 'small', (255, 255, 255)); m.text(im, 6, 25, 'Lv.20', 'small', (248, 208, 72)); im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (44, 27))
    m.text(im, 234 - m.width('Leftovers'), 14, 'Leftovers', 'small', (226, 232, 248)); m.text(im, 234 - m.width('Naughty  Run Away'), 25, 'Naughty  Run Away', 'small', SOFTC)
    for r in range(5):
        for c in range(6):
            x, y = 72 - r * 6 + c * 28, 40 + r * 24; d = ImageDraw.Draw(im); d.polygon([(x, y), (x + 27, y), (x + 21, y + 23), (x - 6, y + 23)], fill=c1 if (r + c) % 2 == 0 else c2, outline=(255, 255, 255) if r * 6 + c == 8 else None)
    im.alpha_composite(dg.front('eevee'), (0, 62))
    for i, mon in enumerate(BOX):
        if mon: seat(im, mon, 72 - (i // 6) * 6 + (i % 6) * 28 - 3, 40 + (i // 6) * 24, 28, 24)
    im.alpha_composite(arrow((200, 0, 0)), (72 - 6 + 2 * 28 + 14, 40 + 24 - 10)); tabbar(im, 'BOX 1', c1); return finish(im)

def alt_list():
    """A list instead of a grid: ten to a page in two columns, each with its name and level; three pages to a box."""
    im = Image.new('RGBA', (240, 160), NAVY + (255,)); c1, c2 = THEME[0]; a, b = KTYPE['normal']; d = ImageDraw.Draw(im)
    d.rectangle((0, 15, 63, 159), fill=DEEP); d.rectangle((0, 15, 63, 79), fill=a); d.polygon([(40, 15), (63, 15), (63, 79), (18, 79)], fill=b); im.alpha_composite(dg.front('eevee'), (0, 15))
    im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (4, 84))
    for j, (t, col) in enumerate((('Leftovers', (226, 232, 248)), ('Naughty', SOFTC), ('Run Away', SOFTC), ('OT Kuro', SOFTC))): m.text(im, 4, 97 + j * 11 if j else 97, t, 'small', col)
    mons = [q for q in BOX if q][:10]; levels = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55]
    for i in range(10):
        col, row = i // 5, i % 5; x, y = 66 + col * 87, 17 + row * 28; on = i == 2; d = ImageDraw.Draw(im)
        d.rounded_rectangle((x, y, x + 85, y + 26), 4, fill=tuple(min(255, v + 30) for v in c1) if on else (c1 if row % 2 == 0 else c2), outline=(255, 255, 255) if on else None)
        if i < len(mons): seat(im, mons[i], x + 1, y + 1, 28, 24); m.text(im, x + 31, y - 1, BOXNAMES[i % 9], 'small', (255, 255, 255)); m.text(im, x + 31, y + 10, 'Lv.%d' % levels[i], 'small', (224, 236, 214))
    im.alpha_composite(arrow((200, 0, 0)), (66 + 14, 17 + 2 * 28 - 9)); tabbar(im, 'BOX 1', c1, '1/3'); return finish(im)

def alt_cards():
    """Cards: fifteen to a page (5x3), each 46x44 with the icon and its level; the pointed one's data in a line at the foot."""
    im = Image.new('RGBA', (240, 160), NAVY + (255,)); c1, c2 = THEME[0]; mons = [q for q in BOX if q][:13]; d = ImageDraw.Draw(im)
    for i in range(15):
        col, row = i % 5, i // 5; x, y = 3 + col * 47, 17 + row * 43; on = i == 7; d = ImageDraw.Draw(im)
        d.rounded_rectangle((x, y, x + 45, y + 41), 5, fill=tuple(min(255, v + 34) for v in c1) if on else (c1 if (col + row) % 2 == 0 else c2), outline=(255, 255, 255) if on else tuple(int(v * 0.7) for v in c2))
        if i < len(mons):
            seat(im, mons[i], x + 9, y + 2, 28, 26); lv = 'Lv.%d' % (10 + i * 5); d = ImageDraw.Draw(im); d.rounded_rectangle((x + 4, y + 30, x + 41, y + 39), 3, fill=(20, 24, 40)); m.text(im, x + 23 - m.width(lv) // 2, y + 27, lv, 'small', (255, 255, 255))
    im.alpha_composite(arrow((200, 0, 0)), (3 + 2 * 47 + 30, 17 + 43 - 8)); d = ImageDraw.Draw(im); d.rectangle((0, 146, 239, 159), fill=DEEP)
    m.text(im, 4, 145, 'Eevee', 'small', (255, 255, 255)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (4 + m.width('Eevee') + 3, 149)); im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (52, 146))
    m.text(im, 74, 145, 'Leftovers', 'small', (226, 232, 248)); m.text(im, 236 - m.width('Naughty  Run Away'), 145, 'Naughty  Run Away', 'small', SOFTC); tabbar(im, 'BOX 1', c1, '1/2'); return finish(im)

def alt_overview():
    """Every box at once: fourteen tiles, each with its name and its thirty places as dots (lit where a Pokemon is); A opens one."""
    im = Image.new('RGBA', (240, 160), NAVY + (255,)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 14), fill=DEEP); m.text(im, 6, -1, 'PC', 'small', (255, 255, 255)); m.text(im, 234 - m.width('BOX 2   14/30'), -1, 'BOX 2   14/30', 'small', SOFTC)
    colors = [THEME[0], THEME[12], ((176, 120, 56), (148, 98, 44)), ((150, 80, 170), (120, 60, 140)), ((170, 70, 70), (140, 54, 54)), ((90, 100, 120), (70, 80, 100))]; import random; rnd = random.Random(4)
    for i in range(14):
        col, row = i % 5, i // 5; x, y = 3 + col * 47, 18 + row * 47; c1, c2 = colors[i % 6]; on = i == 1; d = ImageDraw.Draw(im)
        d.rounded_rectangle((x, y, x + 45, y + 44), 5, fill=c2, outline=(255, 255, 255) if on else tuple(int(v * 0.7) for v in c2)); d.rectangle((x + 1, y + 1, x + 44, y + 12), fill=c1)
        nm = 'BOX %d' % (i + 1); m.text(im, x + 23 - m.width(nm) // 2, y - 1, nm, 'small', (255, 255, 255)); d = ImageDraw.Draw(im); fill = rnd.random() * (0.9 if i < 6 else 0.15)
        for q in range(30):
            px, py = x + 6 + q % 6 * 6, y + 16 + q // 6 * 5; d.rectangle((px, py, px + 3, py + 2), fill=(255, 255, 255) if rnd.random() < fill else tuple(int(v * 0.6) for v in c2))
    im.alpha_composite(arrow((200, 0, 0)), (3 + 47 + 32, 18 - 6)); return finish(im)

# --- four more ---------------------------------------------------------------------------------------------------------

def alt_iso():
    """A field seen from a corner: the 6x5 places as diamonds (32x16), the Pokemon standing on them; the four corners
    the diamond leaves free hold the picture, the data and the box."""
    im = Image.new('RGBA', (240, 160), NAVY + (255,)); c1, c2 = THEME[0]; a, b = KTYPE['normal']; d = ImageDraw.Draw(im)
    d.polygon([(0, 15), (92, 15), (0, 84)], fill=a); d.polygon([(60, 15), (92, 15), (0, 84), (0, 60)], fill=b)
    pos = lambda c, r: (124 + (c - r) * 16, 44 + (c + r) * 8)
    for r in range(5):
        for c in range(6):
            x, y = pos(c, r); on = r * 6 + c == 8; d.polygon([(x, y - 8), (x + 16, y), (x, y + 8), (x - 16, y)], fill=tuple(min(255, v + 44) for v in c1) if on else (c1 if (r + c) % 2 == 0 else c2), outline=(255, 255, 255) if on else None)
    d.polygon([(pos(0, 4)[0] - 16, pos(0, 4)[1]), (pos(5, 4)[0], pos(5, 4)[1] + 8), (pos(5, 4)[0], pos(5, 4)[1] + 14), (pos(0, 4)[0] - 16, pos(0, 4)[1] + 6)], fill=tuple(int(v * 0.55) for v in c2))
    d.polygon([(pos(5, 4)[0], pos(5, 4)[1] + 8), (pos(5, 0)[0] + 16, pos(5, 0)[1]), (pos(5, 0)[0] + 16, pos(5, 0)[1] + 6), (pos(5, 4)[0], pos(5, 4)[1] + 14)], fill=tuple(int(v * 0.4) for v in c2))
    im.alpha_composite(dg.front('eevee').resize((48, 48), Image.NEAREST), (2, 16))
    for i, mon in sorted(enumerate(BOX), key=lambda q: q[0] // 6 + q[0] % 6):
        if mon: x, y = pos(i % 6, i // 6); seat(im, mon, x - 14, y - 21, 28, 24)
    x, y = pos(2, 1); im.alpha_composite(arrow((200, 0, 0)), (x + 2, y - 34))
    m.text(im, 4, 124, 'Eevee', 'small', (255, 255, 255)); m.text(im, 4, 135, 'Lv.20', 'small', (248, 208, 72)); im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (44, 137))
    m.text(im, 236 - m.width('Leftovers'), 124, 'Leftovers', 'small', (226, 232, 248)); m.text(im, 236 - m.width('Naughty'), 135, 'Naughty', 'small', SOFTC); m.text(im, 236 - m.width('Run Away'), 146, 'Run Away', 'small', SOFTC)
    tabbar(im, 'BOX 1', c1); return finish(im)

def alt_strip():
    """As the pause menu's carousel: the pointed Pokemon large in the middle, its neighbors in a strip, and the box as a
    small map of thirty dots that says where in it one is."""
    im = Image.new('RGBA', (240, 160), NAVY + (255,)); c1, c2 = THEME[0]; a, b = KTYPE['normal']; d = ImageDraw.Draw(im); mons = [q for q in BOX if q]
    d.polygon([(70, 15), (170, 15), (150, 95), (50, 95)], fill=a); d.polygon([(130, 15), (170, 15), (150, 95), (110, 95)], fill=b); im.alpha_composite(dg.front('eevee'), (78, 22))
    m.text(im, 6, 16, 'Eevee', 'small', (255, 255, 255)); m.text(im, 6, 27, 'Lv.20', 'small', (248, 208, 72)); im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (6, 42))
    for j, t in enumerate(('Leftovers', 'Naughty', 'Run Away', 'OT Kuro')): m.text(im, 234 - m.width(t), 16 + j * 11, t, 'small', (226, 232, 248) if j == 0 else SOFTC)
    d = ImageDraw.Draw(im); d.rectangle((0, 96, 239, 127), fill=c2)
    for k in range(-4, 5):
        x = 104 + k * 30; on = k == 0; d = ImageDraw.Draw(im)
        if on: d.rounded_rectangle((x - 2, 94, x + 33, 129), 5, fill=tuple(min(255, v + 44) for v in c1), outline=(255, 255, 255))
        else: d.rounded_rectangle((x, 98, x + 29, 125), 4, fill=c1)
        seat(im, mons[(8 + k) % len(mons)], x + 1, 98, 28, 26)
    im.alpha_composite(arrow((200, 0, 0)), (104 + 20, 84))
    for q in range(30):
        x, y = 96 + q % 6 * 8, 132 + q // 6 * 5; d.rectangle((x, y, x + 5, y + 3), fill=(255, 255, 255) if q == 8 else (tuple(min(255, v + 60) for v in c1) if BOX[q] else (44, 54, 88)))
    m.text(im, 6, 136, '9/30', 'small', SOFTC); tabbar(im, 'BOX 1', c1); return finish(im)

def alt_two():
    """Two boxes side by side (5x6 each, 24x24 places): moving between boxes without changing box. The pointed one's
    data in a plate that follows the cursor."""
    im = Image.new('RGBA', (240, 160), NAVY + (255,)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=DEEP)
    for side, (wall, name) in enumerate(((0, 'BOX 1'), (12, 'FAVORITES'))):
        c1, c2 = THEME[wall]; x0 = side * 120; d = ImageDraw.Draw(im); d.polygon([(x0 + 22, 0), (x0 + 104, 0), (x0 + 98, 15), (x0 + 16, 15)], fill=c1); m.text(im, x0 + 60 - m.width(name) // 2, 0, name, 'small', (255, 255, 255)); d = ImageDraw.Draw(im)
        for ax, sg in ((x0 + 7, -1), (x0 + 113, 1)): d.polygon([(ax + 3 * sg, 8), (ax - 2 * sg, 4), (ax - 2 * sg, 12)], fill=(255, 255, 255))
        for i in range(30):
            x, y = x0 + i % 5 * 24, 16 + i // 5 * 24; on = side == 0 and i == 7; d.rectangle((x, y, x + 23, y + 23), fill=tuple(min(255, v + 44) for v in c1) if on else (c1 if (i % 5 + i // 5) % 2 == 0 else c2), outline=(255, 255, 255) if on else None)
        for i, mon in enumerate(BOX if side == 0 else BOX[12:] + BOX[:12]):
            if mon and (side == 0 or i % 3 == 0): seat(im, mon, x0 + i % 5 * 24, 16 + i // 5 * 24)
    d = ImageDraw.Draw(im); d.line((119, 0, 119, 159), fill=(255, 255, 255)); im.alpha_composite(arrow((200, 0, 0)), (2 * 24 + 14, 16 + 24 - 10))
    d.rounded_rectangle((24, 66, 116, 92), 4, fill=(12, 15, 28), outline=(255, 255, 255)); m.text(im, 29, 65, 'Eevee', 'small', (255, 255, 255)); m.text(im, 112 - m.width('Lv.20'), 65, 'Lv.20', 'small', (248, 208, 72)); m.text(im, 29, 77, 'Leftovers', 'small', SOFTC)
    return finish(im)

def alt_brick():
    """The 6x5 box with every other row half a place over, as bricks: the rows read apart, and a wide icon has the gap
    of the row above to grow into."""
    im = Image.new('RGBA', (240, 160), NAVY + (255,)); c1, c2 = THEME[0]; a, b = KTYPE['normal']; d = ImageDraw.Draw(im)
    d.rectangle((0, 15, 51, 159), fill=a); d.polygon([(30, 15), (51, 15), (51, 159), (10, 159)], fill=b); im.alpha_composite(dg.front('eevee').crop((6, 0, 58, 64)), (0, 20))
    d = ImageDraw.Draw(im); d.rectangle((0, 100, 51, 159), fill=DEEP)
    for j, (t, col) in enumerate((('Eevee', (255, 255, 255)), ('Lv.20', (248, 208, 72)), ('Leftov.', (226, 232, 248)), ('Naughty', SOFTC), ('Run Aw.', SOFTC))): m.text(im, 3, 99 + j * 11, t, 'small', col)
    for i in range(30):
        r, c = i // 6, i % 6; x, y = 56 + c * 28 + (r % 2) * 14, 18 + r * 28; on = i == 8; d = ImageDraw.Draw(im)
        d.rounded_rectangle((x, y, x + 26, y + 26), 6, fill=tuple(min(255, v + 44) for v in c1) if on else (c1 if r % 2 == 0 else c2), outline=(255, 255, 255) if on else None)
        if BOX[i]: seat(im, BOX[i], x, y, 27, 26)
    im.alpha_composite(arrow((200, 0, 0)), (56 + 2 * 28 + 14 + 16, 18 + 28 - 9)); tabbar(im, 'BOX 1', c1); return finish(im)

# --- the box first: all thirty seen well, full; data only of the pointed one; the party a 2x3 that comes and goes ----
_some = [q for q in BOX if q]; FULL = [_some[(i * 7) % len(_some)] for i in range(30)]

def pads(im, x0, y0, cw, ch, cursor, colors, mons=FULL, gap=1, r=4):
    c1, c2 = colors
    for i in range(30):
        x, y = x0 + i % 6 * cw, y0 + i // 6 * ch; on = i == cursor; d = ImageDraw.Draw(im)
        d.rounded_rectangle((x + gap, y + gap, x + cw - 1 - gap, y + ch - 1 - gap), r, fill=tuple(min(255, v + 50) for v in c1) if on else c1, outline=(255, 255, 255) if on else None)
        if mons[i]: seat(im, mons[i], x, y - 1, cw, ch)
    if cursor is not None: im.alpha_composite(arrow((200, 0, 0)), (x0 + cursor % 6 * cw + cw // 2 + 4, y0 + cursor // 6 * ch - 9))

def dataline(im, x0, x1, y, compact=False):
    m.text(im, x0, y, 'Eevee', 'small', (255, 255, 255)); x = x0 + m.width('Eevee') + 3; im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x, y + 4)); x += 12
    m.text(im, x, y, 'Lv.20', 'small', (248, 208, 72)); x += m.width('Lv.20') + 5; im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (x, y + 1))
    if not compact: m.text(im, x1 - m.width('Leftovers'), y, 'Leftovers', 'small', (226, 232, 248))

def party_over(im, x, y):
    """The party as X and Y have it: two columns of three that come over the box's edge, and go."""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + 67, y + 97), 5, fill=(12, 15, 28), outline=(255, 255, 255)); m.text(im, x + 34 - m.width('Party') // 2, y, 'Party', 'small', (255, 255, 255))
    for i, mon in enumerate(PARTY):
        cx, cy = x + 3 + i % 2 * 31, y + 15 + i // 2 * 27; on = i == 1; d = ImageDraw.Draw(im)
        d.rounded_rectangle((cx, cy, cx + 29, cy + 25), 4, fill=(60, 86, 160) if on else (34, 42, 70), outline=(255, 255, 255) if on else (58, 70, 112)); seat(im, mon, cx + 1, cy, 28, 25)

def box_a():
    """The box edge to edge: 6x5 places of 40x26 (240x130); its name above (16), the pointed one's data in a line below (14)."""
    im = Image.new('RGBA', (240, 160), tuple(int(v * 0.55) for v in THEME[0][1]) + (255,)); pads(im, 0, 16, 40, 26, 8, THEME[0]); tabbar(im, 'BOX 1', THEME[0][0])
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 239, 159), fill=DEEP); dataline(im, 4, 236, 145); return finish(im)

def box_b():
    """Name and data share the head (18): the box takes all the rest, 6x5 places of 40x28 (240x140), down to the edge."""
    im = Image.new('RGBA', (240, 160), tuple(int(v * 0.55) for v in THEME[0][1]) + (255,)); pads(im, 0, 20, 40, 28, 8, THEME[0]); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 18), fill=DEEP)
    d.polygon([(14, 0), (84, 0), (78, 18), (8, 18)], fill=THEME[0][0]); m.text(im, 46 - m.width('BOX 1') // 2, 1, 'BOX 1', 'small', (255, 255, 255)); d = ImageDraw.Draw(im)
    for ax, sg in ((5, -1), (90, 1)): d.polygon([(ax + 3 * sg, 9), (ax - 2 * sg, 5), (ax - 2 * sg, 13)], fill=(255, 255, 255))
    dataline(im, 100, 236, 1); return finish(im)

def box_c():
    """Squarer places, 32x28 (192x140), and what is left at the right (48) for the pointed one: its picture's middle, its data down."""
    im = Image.new('RGBA', (240, 160), tuple(int(v * 0.55) for v in THEME[0][1]) + (255,)); pads(im, 0, 20, 32, 28, 8, THEME[0]); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 18), fill=DEEP)
    d.polygon([(52, 0), (146, 0), (140, 18), (46, 18)], fill=THEME[0][0]); m.text(im, 96 - m.width('BOX 1') // 2, 1, 'BOX 1', 'small', (255, 255, 255)); d = ImageDraw.Draw(im)
    for ax, sg in ((8, -1), (184, 1)): d.polygon([(ax + 3 * sg, 9), (ax - 2 * sg, 5), (ax - 2 * sg, 13)], fill=(255, 255, 255))
    a, b = KTYPE['normal']; d.rectangle((193, 0, 239, 159), fill=DEEP); d.rectangle((193, 0, 239, 63), fill=a); d.polygon([(222, 0), (239, 0), (239, 63), (204, 63)], fill=b); d.line((192, 0, 192, 159), fill=(255, 255, 255))
    im.alpha_composite(dg.front('eevee').crop((8, 0, 55, 64)), (193, 0)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (228, 68))
    for j, (t, col) in enumerate((('Eevee', (255, 255, 255)), ('Lv.20', (248, 208, 72)))): m.text(im, 196, 64 + j * 11, t, 'small', col)
    im.alpha_composite(Image.open(K + 'type_icons/normal.png').convert('RGBA'), (196, 90)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA').resize((1, 1)), (0, 0))
    m.text(im, 196, 106, 'Leftov.', 'small', (226, 232, 248)); return finish(im)

def box_d():
    """The first of these with the party open: it comes over the box's right edge (68x98), the held Pokemon under the arrow."""
    im = Image.new('RGBA', (240, 160), tuple(int(v * 0.55) for v in THEME[12][1]) + (255,)); mons = list(FULL); mons[8] = None; pads(im, 0, 16, 40, 26, None, THEME[12], mons); tabbar(im, 'FAVORITES', THEME[12][0])
    party_over(im, 168, 30); x, y = 168 + 3 + 31, 30 + 15; seat(im, ('gardevoir', 1), x + 1, y - 12, 28, 25); im.alpha_composite(arrow((0, 96, 216)), (x + 16, y - 24))
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 239, 159), fill=DEEP); m.text(im, 4, 145, 'Gardevoir', 'small', (255, 255, 255)); m.text(im, 70, 145, 'Lv.45', 'small', (248, 208, 72)); m.text(im, 236 - m.width('Leftovers'), 145, 'Leftovers', 'small', (226, 232, 248)); return finish(im)

# --- not the grid of always: other shapes for the same thirty, the box still the whole screen -----------------------
import math

def frame_of(wall, name):
    c1, c2 = THEME[wall]; im = Image.new('RGBA', (240, 160), tuple(int(v * 0.5) for v in c2) + (255,)); return im, c1, c2

def close(im, name, c1):
    tabbar(im, name, c1); d = ImageDraw.Draw(im); d.rectangle((0, 146, 239, 159), fill=DEEP); dataline(im, 4, 236, 145)

def shape_comb():
    """A honeycomb: rows of 8, 7, 8, 7 six-sided places (30 wide, 40 high) fill the screen's width exactly."""
    im, c1, c2 = frame_of(0, 'BOX 1'); i = 0
    for r in range(4):
        n = 8 if r % 2 == 0 else 7
        for c in range(n):
            cx, cy = (15 if n == 8 else 30) + c * 30, 36 + r * 30; on = i == 9; d = ImageDraw.Draw(im)
            d.polygon([(cx, cy - 19), (cx + 14, cy - 10), (cx + 14, cy + 10), (cx, cy + 19), (cx - 14, cy + 10), (cx - 14, cy - 10)], fill=tuple(min(255, v + 50) for v in c1) if on else (c1 if r % 2 == 0 else c2), outline=(255, 255, 255) if on else None)
            seat(im, FULL[i], cx - 14, cy - 14, 28, 26)
            if on: im.alpha_composite(arrow((200, 0, 0)), (cx + 3, cy - 24))
            i += 1
    close(im, 'BOX 1', c1); return finish(im)

def shape_hex():
    """One large hexagon, as the summary's chart: rows of 3, 4, 5, 6, 5, 4, 3. Its corners stay free for the party and the rest."""
    im, c1, c2 = frame_of(0, 'BOX 1'); i = 0; d = ImageDraw.Draw(im)
    d.polygon([(120, 14), (212, 48), (212, 114), (120, 148), (28, 114), (28, 48)], fill=tuple(int(v * 0.78) for v in c2))
    for r, n in enumerate((3, 4, 5, 6, 5, 4, 3)):
        for c in range(n):
            cx, cy = int(120 + (c - (n - 1) / 2) * 29), 25 + r * 19; on = i == 9; d = ImageDraw.Draw(im)
            d.polygon([(cx, cy - 12), (cx + 13, cy - 6), (cx + 13, cy + 6), (cx, cy + 12), (cx - 13, cy + 6), (cx - 13, cy - 6)], fill=tuple(min(255, v + 50) for v in c1) if on else c1, outline=(255, 255, 255) if on else None)
            i += 1
    i = 0
    for r, n in enumerate((3, 4, 5, 6, 5, 4, 3)):
        for c in range(n):
            cx, cy = int(120 + (c - (n - 1) / 2) * 29), 25 + r * 19; seat(im, FULL[i], cx - 14, cy - 15, 28, 26)
            if i == 9: im.alpha_composite(arrow((200, 0, 0)), (cx + 3, cy - 24))
            i += 1
    close(im, 'BOX 1', c1); return finish(im)

def shape_orbit():
    """Two orbits, 18 outside and 12 inside, around the pointed one's data: left and right go round, up and down change orbit."""
    im, c1, c2 = frame_of(0, 'BOX 1'); d = ImageDraw.Draw(im); d.ellipse((14, 22, 226, 140), outline=c1, width=1); d.ellipse((56, 46, 184, 116), outline=c1, width=1); i = 0
    spots = [(120 + 104 * math.sin(k * math.tau / 18), 81 - 56 * math.cos(k * math.tau / 18)) for k in range(18)] + [(120 + 62 * math.sin(k * math.tau / 12), 81 - 32 * math.cos(k * math.tau / 12)) for k in range(12)]
    for i, (x, y) in sorted(enumerate(spots), key=lambda q: q[1][1]):
        cx, cy = int(x), int(y); on = i == 2; d = ImageDraw.Draw(im); d.ellipse((cx - 13, cy - 11, cx + 13, cy + 11), fill=tuple(min(255, v + 50) for v in c1) if on else c1, outline=(255, 255, 255) if on else None); seat(im, FULL[i], cx - 14, cy - 15, 28, 26)
        if on: im.alpha_composite(arrow((200, 0, 0)), (cx + 4, cy - 24))
    tabbar(im, 'BOX 1', c1); m.text(im, 120 - m.width('Eevee') // 2, 68, 'Eevee', 'small', (255, 255, 255)); m.text(im, 120 - m.width('Lv.20') // 2, 79, 'Lv.20', 'small', (248, 208, 72)); return finish(im)

def shape_slant():
    """The 6x5 box cut on the party menu's slant, edge to edge: places 34 wide, each row 8 to the left of the one above."""
    im, c1, c2 = frame_of(0, 'BOX 1')
    for i in range(30):
        r, c = i // 6, i % 6; x, y = 34 - r * 8 + c * 34, 17 + r * 26; on = i == 9; d = ImageDraw.Draw(im)
        d.polygon([(x + 1, y), (x + 32, y), (x + 24, y + 24), (x - 7, y + 24)], fill=tuple(min(255, v + 50) for v in c1) if on else (c1 if (r + c) % 2 == 0 else c2), outline=(255, 255, 255) if on else None); seat(im, FULL[i], x - 1, y - 1, 28, 26)
        if on: im.alpha_composite(arrow((200, 0, 0)), (x + 16, y - 9))
    close(im, 'BOX 1', c1); return finish(im)

# --- the honeycomb taken further: no line of data and no foot - the box is the screen ---------------------------------
#   0..15    the boxes' ribbon: this one's name in the middle, its neighbors' at the ends
#   16..159  8+7+8+7 places, six-sided, 30 wide and 44 high (rows 33 apart): 240x144, edge to edge and down to the edge
#   the pointed place grows and carries its own plate (name, level, type, item) beside it, wherever it is
#   the party: six places of the same shape in two staggered columns on a slanted panel that comes in from the right

def hexagon(d, cx, cy, grow, fill, outline=None):
    w, h = 14 + grow, 22 + grow; d.polygon([(cx, cy - h), (cx + w, cy - h // 2), (cx + w, cy + h // 2), (cx, cy + h), (cx - w, cy + h // 2), (cx - w, cy - h // 2)], fill=fill, outline=outline)

def plate(im, x, y, name, level, typ, item, tail_left=True):
    w = max(m.width(name) + 14 + m.width(level) + 10, 18 + m.width(item) + 8) + 8; d = ImageDraw.Draw(im)
    if not tail_left: x -= w
    d.polygon([(x + 5, y), (x + w, y), (x + w - 5, y + 25), (x, y + 25)], fill=(12, 15, 28), outline=(255, 255, 255))
    m.text(im, x + 9, y - 1, name, 'small', (255, 255, 255)); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x + 9 + m.width(name) + 3, y + 3)); m.text(im, x + w - 8 - m.width(level), y - 1, level, 'small', (248, 208, 72))
    im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + 6, y + 12)); m.text(im, x + 24, y + 10, item, 'small', (200, 210, 236))

def v13(state):
    wall, name, prev, nxt = ((0, 'BOX 1', 'BOX 14', 'BOX 2'), (12, 'FAVORITES', 'BOX 1', 'BOX 3'))[state]; c1, c2 = THEME[wall]; cursor = (9, None)[state]; held = (None, 17)[state]
    im = Image.new('RGBA', (240, 160), tuple(int(v * 0.45) for v in c2) + (255,)); spots = []
    for r in range(4):
        n = 8 if r % 2 == 0 else 7
        for c in range(n): spots.append(((15 if n == 8 else 30) + c * 30, 38 + r * 33, r))
    for i, (cx, cy, r) in enumerate(spots):
        d = ImageDraw.Draw(im); hexagon(d, cx, cy, 0, c1 if r % 2 == 0 else c2)
        if i != held and i != cursor: seat(im, FULL[i], cx - 14, cy - 13, 28, 26)
    # the ribbon
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=DEEP); d.polygon([(72, 0), (174, 0), (166, 15), (64, 15)], fill=c1); m.text(im, 119 - m.width(name) // 2, 0, name, 'small', (255, 255, 255))
    m.text(im, 14, 0, prev, 'small', (120, 134, 176)); m.text(im, 226 - m.width(nxt), 0, nxt, 'small', (120, 134, 176)); d = ImageDraw.Draw(im)
    for ax, sg in ((6, -1), (233, 1)): d.polygon([(ax + 3 * sg, 8), (ax - 2 * sg, 4), (ax - 2 * sg, 12)], fill=(255, 255, 255))
    if state == 0:
        cx, cy, r = spots[cursor]; d = ImageDraw.Draw(im); hexagon(d, cx, cy, 3, tuple(min(255, v + 56) for v in c1), (255, 255, 255)); seat(im, FULL[cursor], cx - 14, cy - 14, 28, 26)
        im.alpha_composite(arrow((200, 0, 0)), (cx + 4, cy - 27)); plate(im, cx + 19, cy - 2, 'Eevee', 'Lv.20', 'normal', 'Leftovers')
    else:
        # the party's panel, come in from the right
        d = ImageDraw.Draw(im); d.polygon([(176, 20), (240, 20), (240, 140), (160, 140)], fill=(12, 15, 28)); d.line([(176, 20), (160, 140)], fill=(255, 255, 255)); d.line((176, 20, 240, 20), fill=(255, 255, 255)); d.line((160, 140, 240, 140), fill=(255, 255, 255))
        for i, mon in enumerate(PARTY):
            col, row = i % 2, i // 2; cx, cy = 193 - row * 4 + col * 30, 48 + row * 34 + col * 12; on = i == 1; d = ImageDraw.Draw(im)
            hexagon(d, cx, cy, 0 if not on else 1, (60, 86, 160) if on else (34, 42, 70), (255, 255, 255) if on else (64, 78, 124)); seat(im, mon, cx - 14, cy - 13, 28, 26)
        cx, cy = 193 + 30, 48 + 12; seat(im, ('gardevoir', 1), cx - 14, cy - 26, 28, 26); im.alpha_composite(arrow((0, 96, 216)), (cx + 4, cy - 40))
        plate(im, 160, 141 - 26 - 118, 'Gardevoir', 'Lv.45', 'psychic', 'Leftovers', tail_left=False) if False else None
        plate(im, 70, 132, 'Gardevoir', 'Lv.45', 'psychic', 'Leftovers')
    return finish(im)

if __name__ == '__main__':
    sheet = Image.new('RGB', (2 * 484 + 4, 324 + 4), (20, 20, 20))
    for i in range(2): sheet.paste(v13(i).resize((480, 320), Image.NEAREST), (4 + i * 484, 4))
    sheet.save('previews/menu/cajas_panal_boceto.png')
