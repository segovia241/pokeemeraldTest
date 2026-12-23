#!/usr/bin/env python3
"""Sketch of the summary screen, with what Tessera Kuronia's shows (its four pages: info, stats, moves, training)
laid out for 240x160, in two looks: dark with the party menu's diagonals and the type's color, and Kuronia's own
light one. Run from the project's root. A sketch only."""
import importlib.util, math
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('d', 'tools/title_mock/party_diag_mock.py'); dg = importlib.util.module_from_spec(spec); spec.loader.exec_module(dg)
p = dg.p; m = dg.m; K = dg.K; mix = dg.mix
S = '/home/claude/segovia241/tessera/addons/tessera_pokebw2/art/bw2/ui/summary/'
PSY = (240, 88, 136)
THEMES = dict(
    dark=dict(back=(8, 10, 18), bar=(8, 10, 18), line=(60, 150, 230), row=(18, 24, 38), row2=(12, 16, 28), label=(150, 190, 235), value=(246, 246, 246), shade=(0, 16, 32),
              head=mix((10, 14, 24), PSY, 0.45), accent=mix(PSY, (255, 255, 255), 0.55), panel=(10, 14, 24), dim=(110, 124, 150), title=(246, 246, 246)),
    light=dict(back=(214, 222, 232), bar=(40, 56, 88), line=(250, 200, 60), row=(246, 248, 250), row2=(226, 232, 240), label=(60, 84, 124), value=(32, 36, 48), shade=None,
               head=(56, 92, 160), accent=(250, 200, 60), panel=(246, 248, 250), dim=(120, 130, 146), title=(246, 246, 246)))
PAGES = ['INFO', 'STATS', 'MOVES', 'TRAINING']
MOVES = [('psychic', 'Psychic', 10, 10, 'special', 90, 100), ('fairy', 'Moonblast', 12, 15, 'special', 95, 100), ('electric', 'Thunderbolt', 15, 15, 'special', 90, 100), ('psychic', 'Calm Mind', 20, 20, 'status', None, None)]

def paste(im, path, at):
    s = Image.open(path).convert('RGBA'); im.alpha_composite(s, at); return s.size

def base(T, dark, page):
    im = Image.new('RGBA', (240, 160), T['back'] + (255,)); d = ImageDraw.Draw(im)
    if dark:        # the party menu's cuts: the Pokemon stands in a band of its type's color
        rect = [(0, 14), (240, 14), (240, 146), (0, 146)]; band = lambda t0, t1: dg.clip(dg.clip(rect, 1, 2, t0 + 28, False), 1, 2, t1 + 28, True)
        for t0, t1, c in ((286, 420, mix(T['back'], PSY, 0.72)), (420, 470, mix(T['back'], PSY, 0.5)), (470, 600, mix(T['back'], PSY, 0.34)), (286, 310, mix(mix(T['back'], PSY, 0.72), (255, 255, 255), 0.14))):
            d.polygon(band(t0, t1), fill=c)
        for t, c, w in ((280, (4, 6, 10), 9), (282, (232, 255, 255), 1), (290, mix(PSY, (255, 255, 255), 0.45), 1), (420, (4, 6, 10), 5), (421, (40, 58, 86), 1), (470, (4, 6, 10), 5), (471, (40, 58, 86), 1)):
            d.polygon(band(t, t + w + 1), fill=c)
    else:
        d.polygon([(168, 14), (240, 14), (240, 146), (120, 146)], fill=(196, 206, 220))
    # the title bar: the page's name, a dot per page, which of the party
    d.rectangle((0, 0, 239, 13), fill=T['bar']); d.line((0, 13, 239, 13), fill=T['line'])
    d.polygon([(0, 0), (10, 0), (4, 13), (0, 13)], fill=T['line'])
    m.text(im, 16, 0, PAGES[page], 'small', T['title'], (0, 16, 32))
    for i in range(4):
        x = 150 + i * 10; d.rectangle((x, 4, x + 6, 9), fill=T['line'] if i == page else mix(T['bar'], (255, 255, 255), 0.25))
    m.text(im, 214, 0, '3/6', 'small', T['title'], (0, 16, 32))
    # the foot: what the buttons do
    d = ImageDraw.Draw(im); d.rectangle((0, 146, 239, 159), fill=T['bar']); d.line((0, 146, 239, 146), fill=T['line'])
    hints = ['L/R Page', 'Up/Down Pokémon', ('A Moves' if page in (1, 2) else 'A Marks'), 'B Back'] if page != 3 else ['L/R Page', 'Up/Down Pokémon', 'START IVs/EVs', 'B Back']
    x = 6
    for h in hints: m.text(im, x, 147, h, 'small', (220, 228, 240), (0, 16, 32)); x += m.width(h, 'small') + 10
    return im

def side(im, T, dark):
    """The right side: the plate (ball, name, gender, level), the picture, the marks and the held item."""
    d = ImageDraw.Draw(im); x0 = 152
    shape = p.octagon(x0, 17, 86, 27, 4); d.polygon(shape, fill=T['panel']); d.polygon(p.octagon(x0, 17, 86, 14, 4)[:4] + [(x0 + 85, 30), (x0, 30)], fill=T['head'])
    d.line(shape + [shape[0]], fill=T['accent'])
    paste(im, S + 'balls/pokeball.png', (x0 + 2, 17)) if False else d.ellipse((x0 + 4, 20, x0 + 12, 28), fill=(232, 48, 48), outline=(16, 16, 16))
    d.line((x0 + 4, 24, x0 + 12, 24), fill=(16, 16, 16)); d.rectangle((x0 + 5, 25, x0 + 11, 27), fill=(246, 246, 246)); d.ellipse((x0 + 4, 20, x0 + 12, 28), outline=(16, 16, 16))
    m.text(im, x0 + 16, 17, 'Gardevoir', 'small', (255, 255, 255), (0, 16, 32))
    im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x0 + 74, 19))
    m.text(im, x0 + 6, 30, 'Lv.45', 'small', (250, 214, 90) if dark else (200, 120, 0), T['shade'])
    im.alpha_composite(Image.open(K + 'status/par.png').convert('RGBA'), (x0 + 40, 34))
    pic = dg.outlined(dg.front('gardevoir'), mix(PSY, (255, 255, 255), 0.8) if dark else (255, 255, 255))
    d = ImageDraw.Draw(im); d.ellipse((x0 + 12, 104, x0 + 76, 116), fill=mix(T['back'] if not dark else mix((8, 10, 18), PSY, 0.72), (0, 0, 0), 0.45))
    im.alpha_composite(pic, (x0 + 11, 44))
    # marks and the held item
    d = ImageDraw.Draw(im); d.rectangle((x0, 118, x0 + 85, 129), fill=T['panel'], outline=T['dim'])
    for i, name in enumerate(('circle_on', 'triangle_off', 'square_off', 'heart_on', 'star_off', 'diamond_off')):
        s = Image.open(S + 'markings/%s.png' % name).convert('RGBA'); im.alpha_composite(s, (x0 + 5 + i * 13, 119 + (10 - s.height) // 2))
    d = ImageDraw.Draw(im); d.rectangle((x0, 131, x0 + 85, 143), fill=T['panel'], outline=T['dim'])
    m.text(im, x0 + 4, 130, 'Item', 'small', T['label'], T['shade']); m.text(im, x0 + 30, 130, 'Leftovers', 'small', T['value'], T['shade'])

def row(im, T, y, label, value, i=0, w=144, value_color=None, right=True):
    d = ImageDraw.Draw(im); d.rectangle((4, y, 4 + w, y + 12), fill=T['row'] if i % 2 == 0 else T['row2']); d.rectangle((4, y, 6, y + 12), fill=T['line'])
    m.text(im, 10, y - 1, label, 'small', T['label'], T['shade'])
    if value is not None: m.text(im, (4 + w - 4 - m.width(value, 'small')) if right else 62, y - 1, value, 'small', value_color or T['value'], T['shade'])

def page_info(im, T, dark):
    row(im, T, 17, 'No.', '282', 0); row(im, T, 30, 'Species', 'Gardevoir', 1); row(im, T, 43, 'Type', None, 0)
    for x, typ, name in ((58, 'psychic', 'Psychic'), (106, 'fairy', 'Fairy')):
        im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x, 41)); m.text(im, x + 17, 42, name, 'small', T['value'], T['shade'])
    row(im, T, 56, 'OT', 'JOAQUIN', 1, value_color=(80, 150, 255) if dark else (30, 80, 200)); row(im, T, 69, 'ID No.', '00000', 0)
    row(im, T, 82, 'Exp. Points', '91125', 1); row(im, T, 95, 'To Next Lv.', '6211', 0)
    d = ImageDraw.Draw(im); d.rectangle((60, 109, 148, 113), fill=(16, 16, 16)); d.rectangle((61, 110, 147, 112), fill=(90, 96, 110)); d.rectangle((61, 110, 61 + 52, 112), fill=(64, 200, 248))
    m.text(im, 40, 105, 'EXP', 'small', T['label'], T['shade'])
    d = ImageDraw.Draw(im); d.rectangle((4, 117, 148, 143), fill=T['panel'], outline=T['dim'])
    m.text(im, 8, 117, 'Gentle', 'small', (255, 110, 110) if dark else (200, 40, 40), T['shade']); m.text(im, 8 + m.width('Gentle ', 'small'), 117, 'nature.', 'small', T['value'], T['shade'])
    m.text(im, 8, 129, 'Met at Lv.45 in LITTLEROOT TOWN.', 'small', T['value'], T['shade'])

def page_stats(im, T, dark):
    up = (255, 120, 120) if dark else (200, 40, 40); down = (110, 170, 255) if dark else (30, 80, 200)
    row(im, T, 17, 'HP', None, 0); num = p.digits('30/122'); 
    if dark: im.alpha_composite(num, (148 - 4 - num.width, 20))
    else: m.text(im, 148 - 4 - m.width('30/122', 'small'), 16, '30/122', 'small', T['value'])
    d = ImageDraw.Draw(im); d.rectangle((40, 21, 96, 25), fill=(16, 16, 16)); d.rectangle((41, 22, 95, 24), fill=(156, 148, 156)); d.rectangle((41, 22, 41 + 13, 24), fill=(172, 131, 0)); d.line((41, 23, 54, 23), fill=(255, 213, 0))
    for i, (name, v, c) in enumerate((('Attack', '85', None), ('Defense', '78', down), ('Sp. Atk', '141', None), ('Sp. Def', '132', up), ('Speed', '96', None))):
        row(im, T, 30 + i * 13, name, v, i + 1)
        if c: m.text(im, 10, 29 + i * 13, name, 'small', c, T['shade'])
    d = ImageDraw.Draw(im); d.rectangle((4, 97, 148, 143), fill=T['panel'], outline=T['dim']); d.rectangle((4, 97, 148, 109), fill=T['head'])
    m.text(im, 8, 96, 'Ability', 'small', (220, 228, 240), (0, 16, 32)); m.text(im, 60, 96, 'Synchronize', 'small', (255, 255, 255), (0, 16, 32))
    m.text(im, 8, 110, 'Passes on a burn or poison', 'small', T['value'], T['shade']); m.text(im, 8, 121, 'or a paralysis to the foe.', 'small', T['value'], T['shade'])

def page_moves(im, T, dark, chosen=1):
    for i, (typ, name, pp, mx, cat, power, acc) in enumerate(MOVES):
        y = 17 + i * 17; d = ImageDraw.Draw(im); on = i == chosen
        shape = p.octagon(4, y, 145, 15, 3); d.polygon(shape, fill=mix(T['row'], dg.TYPE.get(typ, PSY), 0.35 if on else 0.12)); d.line(shape + [shape[0]], fill=(232, 255, 255) if on and dark else T['accent'] if on else T['dim'])
        im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (6, y))
        m.text(im, 26, y, name, 'small', T['value'], T['shade']); t = 'PP %d/%d' % (pp, mx); m.text(im, 145 - m.width(t, 'small'), y, t, 'small', T['label'], T['shade'])
    typ, name, pp, mx, cat, power, acc = MOVES[chosen]; d = ImageDraw.Draw(im); d.rectangle((4, 87, 148, 143), fill=T['panel'], outline=T['dim'])
    im.alpha_composite(Image.open(K + 'categories/%s.png' % cat).convert('RGBA'), (8, 90))
    m.text(im, 42, 89, 'Power', 'small', T['label'], T['shade']); m.text(im, 72, 89, str(power or '---'), 'small', T['value'], T['shade'])
    m.text(im, 96, 89, 'Acc.', 'small', T['label'], T['shade']); m.text(im, 120, 89, str(acc or '---'), 'small', T['value'], T['shade'])
    d = ImageDraw.Draw(im); d.line((8, 104, 144, 104), fill=T['dim'])
    for j, line in enumerate(('The user attacks with the', 'power of the moon. It may', 'lower the Sp. Atk of the foe.')): m.text(im, 8, 105 + j * 12, line, 'small', T['value'], T['shade'])

def page_training(im, T, dark):
    d = ImageDraw.Draw(im); d.rectangle((4, 17, 148, 143), fill=T['panel'], outline=T['dim']); cx, cy, r = 76, 80, 34
    names = [('HP', 31), ('Atk', 12), ('Def', 25), ('Spe', 31), ('SpD', 20), ('SpA', 29)]
    pt = lambda i, f: (cx + r * f * math.sin(i * math.pi / 3), cy - r * f * math.cos(i * math.pi / 3))
    d.polygon([pt(i, 1) for i in range(6)], fill=T['row2'], outline=T['dim']); d.polygon([pt(i, 0.5) for i in range(6)], outline=T['dim'])
    for i in range(6): d.line([(cx, cy), pt(i, 1)], fill=T['dim'])
    area = [pt(i, max(0.08, v / 31)) for i, (n, v) in enumerate(names)]; d.polygon(area, fill=(46, 168, 240), outline=(200, 240, 255) if dark else (29, 95, 158))
    for i, (n, v) in enumerate(names):
        x, y = pt(i, 1.32); t = '%s %d' % (n, v); m.text(im, int(x - m.width(t, 'small') / 2), int(y - 7), t, 'small', (250, 214, 90) if v == 31 and dark else (200, 120, 0) if v == 31 else T['value'], T['shade'])
    d = ImageDraw.Draw(im); d.rectangle((4, 17, 40, 29), fill=T['head']); m.text(im, 8, 16, 'IVs', 'small', (255, 255, 255), (0, 16, 32))
    m.text(im, 8, 130, 'Tera', 'small', T['label'], T['shade']); im.alpha_composite(Image.open(K + 'type_icons/fairy.png').convert('RGBA'), (32, 128)); m.text(im, 50, 130, 'Fairy', 'small', T['value'], T['shade'])

def screen(theme, page):
    T = THEMES[theme]; dark = theme == 'dark'; im = base(T, dark, page); side(im, T, dark)
    (page_info, page_stats, page_moves, page_training)[page](im, T, dark)
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

# --- the second version: the party menu's own pieces (leaning tabs at the head, plates with cut corners and a head
# of the type's color, Kuronia's HP), stat bars, and more room for each thing --------------------------------------

DARK = (8, 10, 18); GROUND = (10, 14, 24); WHITE = (255, 255, 255); INK = (0, 16, 32)
ACC = mix(PSY, WHITE, 0.55); HEAD = mix(GROUND, PSY, 0.45); INNER = mix(GROUND, PSY, 0.35); LABEL = mix(PSY, WHITE, 0.7); SOFT = (150, 160, 184)
TABS = ['INFO', 'STATS', 'MOVES', 'TRAIN']; TABW = 44

def card(im, x, y, w, h, head=None, cut=4, head_h=13):
    """A plate with cut corners, edged in the type's color; `head` is a title on a band of that color."""
    d = ImageDraw.Draw(im); shape = p.octagon(x, y, w, h, cut); d.polygon(p.octagon(x + 1, y + 2, w, h, cut), fill=(2, 4, 8)); d.polygon(shape, fill=GROUND)
    if head is not None:
        d.polygon(p.octagon(x, y, w, head_h, cut)[:4] + [(x + w - 1, y + head_h - 1), (x, y + head_h - 1)], fill=HEAD); d.line((x + 1, y + head_h, x + w - 2, y + head_h), fill=ACC)
    d.line(shape + [shape[0]], fill=ACC)
    if head: m.text(im, x + 6, y - 1, head, 'small', WHITE, INK)

def lines(im, x, y, w, rows, pitch=12, value_x=None):
    """Label and value rows inside a card, with a thin line between them."""
    for i, (label, value, color) in enumerate(rows):
        yy = y + i * pitch; d = ImageDraw.Draw(im)
        if i: d.line((x + 3, yy, x + w - 4, yy), fill=(26, 32, 48))
        m.text(im, x + 6, yy - 1, label, 'small', LABEL, INK)
        if value: m.text(im, x + w - 6 - m.width(value, 'small') if value_x is None else value_x, yy - 1, value, 'small', color or (246, 246, 246), INK)

def base2(page):
    im = Image.new('RGBA', (240, 160), DARK + (255,)); d = ImageDraw.Draw(im); top, foot = 18, 144
    rect = [(0, top), (240, top), (240, foot), (0, foot)]; band = lambda t0, t1: dg.clip(dg.clip(rect, 1, 2, t0 + 2 * top, False), 1, 2, t1 + 2 * top, True)
    # the field: the party menu's regions, the Pokemon's own wide and bright, a dim one at each side
    c = mix(DARK, PSY, 0.72); left = mix(DARK, PSY, 0.2)
    d.polygon(band(-10, 268), fill=left); d.polygon(band(60, 268), fill=mix(left, DARK, 0.3)); dg.dither(im, band(40, 60), mix(left, DARK, 0.3)); d = ImageDraw.Draw(im)
    d.polygon(band(268, 600), fill=c); d.polygon(band(268, 296), fill=mix(c, WHITE, 0.14)); d.polygon(band(400, 600), fill=mix(c, DARK, 0.26)); dg.dither(im, band(384, 400), mix(c, DARK, 0.26)); d = ImageDraw.Draw(im)
    d.polygon(band(452, 600), fill=mix(c, DARK, 0.46)); dg.dither(im, band(440, 452), mix(c, DARK, 0.46)); d = ImageDraw.Draw(im)
    for t in (308, 316): d.polygon(band(t, t + 2), fill=mix(c, WHITE, 0.26))
    d.polygon(band(262, 273), fill=(4, 6, 10)); d.polygon(band(266, 268), fill=(232, 255, 255)); d.polygon(band(274, 276), fill=mix(PSY, WHITE, 0.45))
    # the head: a leaning tab per page, the chosen one lit; which of the party at the right
    d.rectangle((0, 0, 239, top - 1), fill=DARK); d.line((0, top - 1, 239, top - 1), fill=(60, 150, 230))
    for i, name in enumerate(TABS):
        x = 6 + i * TABW; on = i == page; poly = [(x + 6, 2), (x + TABW, 2), (x + TABW - 6, top - 4), (x, top - 4)]
        d.polygon(poly, fill=mix(DARK, PSY, 0.75) if on else (16, 22, 36)); d.line(poly + [poly[0]], fill=(232, 255, 255) if on else (40, 58, 86))
        m.text(im, x + TABW // 2 - m.width(name, 'small') // 2, 1, name, 'small', WHITE if on else SOFT, INK); d = ImageDraw.Draw(im)
        if on: d.polygon([(x + TABW // 2 - 4, top - 3), (x + TABW // 2 + 4, top - 3), (x + TABW // 2, top + 1)], fill=(232, 255, 255))
    icon = m.mon_icon('gardevoir', 1).crop((0, 6, 32, 24)); im.alpha_composite(icon, (186, -1)); m.text(im, 218, 2, '3/6', 'small', WHITE, INK)
    # the foot, as the party menu's
    d = ImageDraw.Draw(im); d.rectangle((0, foot, 239, 159), fill=DARK); d.line((0, foot, 239, foot), fill=(60, 150, 230))
    d.polygon([(0, foot + 1), (12, foot + 1), (5, 159), (0, 159)], fill=(60, 150, 230)); d.polygon([(15, foot + 1), (18, foot + 1), (11, 159), (8, 159)], fill=(30, 80, 130))
    hints = [('L/R', 'Page'), ('U/D', 'Pokémon'), (('A', 'Moves') if page in (1, 2) else ('START', 'IVs/EVs') if page == 3 else ('A', 'Marks')), ('B', 'Back')]; x = 24
    if len(TABS) == 3 and page == 1: hints = [('L/R', 'Page'), ('U/D', 'Pokémon'), ('START', 'View'), ('B', 'Back')]
    for key, what in hints:
        w = m.width(key, 'small') + 6; d = ImageDraw.Draw(im); shape = p.octagon(x, foot + 3, w, 11, 2); d.polygon(shape, fill=(0, 40, 64)); d.line(shape + [shape[0]], fill=(72, 216, 240))
        m.text(im, x + 3, foot + 1, key, 'small', WHITE, INK); m.text(im, x + w + 3, foot + 1, what, 'small', (220, 228, 240), INK); x += w + m.width(what, 'small') + 6
    return im

def side2(im):
    """The right side: the party menu's plate (name, gender, level, state, types, Kuronia's HP), the picture on its
    shadow, and one plate with the ball, the marks and the held item."""
    x0, y0, w = 150, 21, 88; card(im, x0, y0, w, 46, head=''); d = ImageDraw.Draw(im)
    m.text(im, x0 + 6, y0 - 1, 'Gardevoir', 'small', WHITE, INK); im.alpha_composite(Image.open(K + 'gender_female.png').convert('RGBA'), (x0 + w - 13, y0 + 2))
    m.text(im, x0 + 6, y0 + 13, 'Lv.45', 'small', (250, 214, 90), INK); im.alpha_composite(Image.open(K + 'status/par.png').convert('RGBA'), (x0 + 31, y0 + 17))
    for j, typ in enumerate(('psychic', 'fairy')): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x0 + w - 37 + j * 17, y0 + 13))
    lab = p.hp_label('HP'); im.alpha_composite(lab, (x0 + 5, y0 + 29)); d = ImageDraw.Draw(im); bx = x0 + 6 + lab.width; bw = w - 14 - lab.width
    d.rectangle((bx, y0 + 30, bx + bw + 1, y0 + 34), fill=(16, 16, 16)); d.rectangle((bx + 1, y0 + 31, bx + bw, y0 + 33), fill=(156, 148, 156)); d.line((bx + 1, y0 + 32, bx + bw, y0 + 32), fill=(246, 246, 246))
    fw = bw * 30 // 122; d.rectangle((bx + 1, y0 + 31, bx + fw, y0 + 33), fill=(172, 131, 0)); d.line((bx + 1, y0 + 32, bx + fw, y0 + 32), fill=(255, 213, 0))
    num = p.digits('30/122'); im.alpha_composite(num, (x0 + w - 5 - num.width, y0 + 36))
    d = ImageDraw.Draw(im); c = mix(DARK, PSY, 0.72); d.ellipse((x0 + 8, 110, x0 + 80, 125), fill=mix(c, DARK, 0.45)); d.ellipse((x0 + 16, 113, x0 + 72, 123), fill=mix(c, DARK, 0.7))
    im.alpha_composite(dg.outlined(dg.front('gardevoir'), mix(PSY, WHITE, 0.8)), (x0 + 11, 59))
    card(im, x0, 127, w, 14, cut=3); d = ImageDraw.Draw(im)
    d.ellipse((x0 + 4, 129, x0 + 12, 137), fill=(232, 48, 48), outline=(16, 16, 16)); d.rectangle((x0 + 5, 134, x0 + 11, 136), fill=(246, 246, 246)); d.line((x0 + 4, 133, x0 + 12, 133), fill=(16, 16, 16)); d.ellipse((x0 + 4, 129, x0 + 12, 137), outline=(16, 16, 16))
    for i, name in enumerate(('circle_on', 'triangle_off', 'square_off', 'heart_on', 'star_off', 'diamond_off')):
        s2 = Image.open(S + 'markings/%s.png' % name).convert('RGBA'); a = np.asarray(s2).copy()
        if name.endswith('on'): a[..., :3] = np.where(a[..., 3:] > 0, np.array(ACC, np.uint8), a[..., :3])
        im.alpha_composite(Image.fromarray(a), (x0 + 16 + i * 9, 129 + (9 - s2.height) // 2))
    d = ImageDraw.Draw(im); d.rectangle((x0 + 73, 129, x0 + 82, 137), fill=(0, 139, 41), outline=(16, 16, 16)); d.line((x0 + 76, 131, x0 + 79, 131), fill=WHITE)

def info2(im):
    card(im, 4, 21, 142, 62, head='PROFILE')
    lines(im, 4, 35, 142, [('No.', '282', None), ('Species', 'Gardevoir', None), ('OT', 'JOAQUIN', (110, 170, 255)), ('ID No.', '00000', None)])
    card(im, 4, 86, 142, 31); lines(im, 4, 87, 142, [('Exp. Points', '91125', None), ('To Next Lv.', '6211', None)])
    d = ImageDraw.Draw(im); d.rectangle((9, 110, 140, 114), fill=(16, 16, 16)); d.rectangle((10, 111, 139, 113), fill=(40, 46, 62)); d.rectangle((10, 111, 10 + 76, 113), fill=(64, 200, 248)); d.line((10, 112, 86, 112), fill=(160, 232, 255))
    card(im, 4, 120, 142, 21)
    m.text(im, 10, 118, 'Gentle', 'small', (255, 120, 120), INK); m.text(im, 10 + m.width('Gentle ', 'small'), 118, 'nature. Met at Lv.45', 'small', (246, 246, 246), INK)
    m.text(im, 10, 128, 'in LITTLEROOT TOWN.', 'small', (246, 246, 246), INK)

def stats2(im):
    card(im, 4, 21, 142, 82, head='STATS'); up, down = (255, 120, 120), (110, 170, 255)
    stats = [('HP', 122, None), ('Attack', 85, None), ('Defense', 78, down), ('Sp. Atk', 141, None), ('Sp. Def', 132, up), ('Speed', 96, None)]
    for i, (name, v, c) in enumerate(stats):
        y = 35 + i * 11; d = ImageDraw.Draw(im)
        if i: d.line((7, y, 142, y), fill=(26, 32, 48))
        m.text(im, 10, y - 2, name, 'small', c or LABEL, INK)
        if c: m.text(im, 10 + m.width(name, 'small') + 2, y - 2, '+' if c == up else '-', 'small', c, INK)
        t = '30/122' if i == 0 else str(v); m.text(im, 142 - m.width(t, 'small'), y - 2, t, 'small', (246, 246, 246), INK)
        d = ImageDraw.Draw(im); bx, bw = 58, 44; d.rectangle((bx, y + 3, bx + bw + 1, y + 7), fill=(16, 16, 16)); d.rectangle((bx + 1, y + 4, bx + bw, y + 6), fill=(40, 46, 62))
        fw = int(bw * min(1, v / 160)); col = (172, 131, 0) if i == 0 else mix(PSY, DARK, 0.25); hi = (255, 213, 0) if i == 0 else mix(PSY, WHITE, 0.4)
        if i == 0: fw = int(bw * 30 / 122)
        d.rectangle((bx + 1, y + 4, bx + fw, y + 6), fill=col); d.line((bx + 1, y + 5, bx + fw, y + 5), fill=hi)
    card(im, 4, 106, 142, 35, head=''); m.text(im, 10, 105, 'ABILITY', 'small', LABEL, INK); m.text(im, 140 - m.width('Synchronize', 'small'), 105, 'Synchronize', 'small', WHITE, INK)
    m.text(im, 10, 118, 'Passes on a burn or poison', 'small', (246, 246, 246), INK); m.text(im, 10, 128, 'or a paralysis to the foe.', 'small', (246, 246, 246), INK)

def moves2(im, chosen=1):
    for i, (typ, name, pp, mx, cat, power, acc) in enumerate(MOVES):
        y = 21 + i * 17; on = i == chosen; tc = dg.TYPE.get(typ, PSY); d = ImageDraw.Draw(im); x = 8 if on else 4; shape = p.octagon(x, y, 138, 15, 4)
        d.polygon(p.octagon(x + 1, y + 2, 138, 15, 4), fill=(2, 4, 8)); d.polygon(shape, fill=mix(GROUND, tc, 0.55 if on else 0.22))
        d.polygon([(x + 96, y + 1), (x + 137, y + 1), (x + 137, y + 13), (x + 90, y + 13)], fill=mix(GROUND, tc, 0.3 if on else 0.1)); d.line(shape + [shape[0]], fill=(232, 255, 255) if on else mix(tc, DARK, 0.3))
        im.alpha_composite(Image.open(K + 'type_icons/%s.png' % typ).convert('RGBA'), (x + 3, y)); m.text(im, x + 22, y, name, 'small', WHITE if on else (214, 220, 232), INK)
        t = '%d/%d' % (pp, mx); m.text(im, x + 134 - m.width(t, 'small'), y, t, 'small', WHITE, INK); m.text(im, x + 98, y, 'PP', 'small', mix(tc, WHITE, 0.6), INK)
    typ, name, pp, mx, cat, power, acc = MOVES[chosen]; card(im, 4, 91, 142, 50, head='')
    im.alpha_composite(Image.open(K + 'categories/%s.png' % cat).convert('RGBA'), (8, 91))
    m.text(im, 42, 90, 'Power', 'small', LABEL, INK); m.text(im, 72, 90, str(power or '---'), 'small', WHITE, INK); m.text(im, 96, 90, 'Acc.', 'small', LABEL, INK); m.text(im, 120, 90, str(acc or '---'), 'small', WHITE, INK)
    for j, line in enumerate(('The user attacks with the', 'power of the moon. It may', 'lower the Sp. Atk of the foe.')): m.text(im, 10, 104 + j * 11, line, 'small', (246, 246, 246), INK)

def train2(im, view=1):
    card(im, 4, 21, 142, 120, head=''); d = ImageDraw.Draw(im)
    for i, name in enumerate(('Stats', 'IVs', 'EVs')):     # the three views, the shown one lit
        x = 10 + i * 34; on = i == view; m.text(im, x, 20, name, 'small', WHITE if on else mix(HEAD, WHITE, 0.45), INK); d = ImageDraw.Draw(im)
        if on: d.line((x - 1, 32, x + m.width(name, 'small'), 32), fill=(232, 255, 255))
    im.alpha_composite(Image.open(K + 'type_icons/fairy.png').convert('RGBA'), (126, 19)); m.text(im, 104, 20, 'Tera', 'small', mix(HEAD, WHITE, 0.6), INK); d = ImageDraw.Draw(im)
    cx, cy, r = 75, 88, 30; names = [('HP', 31), ('Atk', 12), ('Def', 25), ('Spe', 31), ('SpD', 20), ('SpA', 29)]
    pt = lambda i, f: (cx + r * f * math.sin(i * math.pi / 3), cy - r * f * math.cos(i * math.pi / 3))
    d.polygon([pt(i, 1) for i in range(6)], fill=(18, 24, 38), outline=SOFT)
    for f in (0.33, 0.66): d.polygon([pt(i, f) for i in range(6)], outline=(44, 54, 76))
    for i in range(6): d.line([(cx, cy), pt(i, 1)], fill=(44, 54, 76))
    area = [pt(i, max(0.08, v / 31)) for i, (n, v) in enumerate(names)]; layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(layer).polygon(area, fill=mix(PSY, WHITE, 0.15) + (200,)); im.alpha_composite(layer)
    d = ImageDraw.Draw(im); d.line(area + [area[0]], fill=mix(PSY, WHITE, 0.75))
    for q in area: d.rectangle((q[0] - 1, q[1] - 1, q[0] + 1, q[1] + 1), fill=WHITE)
    for i, (n, v) in enumerate(names):
        x, y = pt(i, 1.5 if i % 3 else 1.3); best = v == 31; t = '%s %d' % (n, v); tx = int(x - m.width(t, 'small') / 2); m.text(im, tx, int(y - 7), n, 'small', LABEL, INK); m.text(im, tx + m.width(n + ' ', 'small'), int(y - 7), str(v), 'small', (250, 214, 90) if best else WHITE, INK)

def screen2(page):
    im = base2(page); side2(im); (info2, stats2, moves2, train2)[page](im)
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

# --- one stats page: the chart for the stats, the IVs and the EVs; where does the ability go? ----------------------

def chart(im, cx, cy, r, spread=1.4):
    names = [('HP', 122), ('Atk', 85), ('Def', 78), ('Spe', 96), ('SpD', 132), ('SpA', 141)]; top = max(v for n, v in names); d = ImageDraw.Draw(im)
    pt = lambda i, f: (cx + r * f * math.sin(i * math.pi / 3), cy - r * f * math.cos(i * math.pi / 3))
    d.polygon([pt(i, 1) for i in range(6)], fill=(18, 24, 38), outline=SOFT); d.polygon([pt(i, 0.5) for i in range(6)], outline=(44, 54, 76))
    for i in range(6): d.line([(cx, cy), pt(i, 1)], fill=(44, 54, 76))
    area = [pt(i, max(0.08, v / top)) for i, (n, v) in enumerate(names)]; layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(layer).polygon(area, fill=mix(PSY, WHITE, 0.15) + (200,)); im.alpha_composite(layer)
    d = ImageDraw.Draw(im); d.line(area + [area[0]], fill=mix(PSY, WHITE, 0.75))
    for q in area: d.rectangle((q[0] - 1, q[1] - 1, q[0] + 1, q[1] + 1), fill=WHITE)
    return pt, names

def chart_labels(im, pt, names, spread):
    for i, (n, v) in enumerate(names):
        x, y = pt(i, spread + (0.35 if i % 3 else 0)); t = '%s %d' % (n, v); tx = int(x - m.width(t, 'small') / 2)
        m.text(im, tx, int(y - 7), n, 'small', (255, 120, 120) if n == 'SpD' else (110, 170, 255) if n == 'Def' else LABEL, INK); m.text(im, tx + m.width(n + ' ', 'small'), int(y - 7), str(v), 'small', WHITE, INK)

def views(im, x, y, view=0):
    for i, name in enumerate(('Stats', 'IVs', 'EVs')):
        on = i == view; m.text(im, x, y, name, 'small', WHITE if on else mix(HEAD, WHITE, 0.45), INK); d = ImageDraw.Draw(im)
        if on: d.line((x - 1, y + 12, x + m.width(name, 'small'), y + 12), fill=(232, 255, 255))
        x += m.width(name, 'small') + 8
    im.alpha_composite(Image.open(K + 'type_icons/fairy.png').convert('RGBA'), (126, y - 1)); m.text(im, 104, y, 'Tera', 'small', mix(HEAD, WHITE, 0.6), INK)

def ability_card(im, y):
    card(im, 4, y, 142, 141 - y, head=''); m.text(im, 10, y - 1, 'ABILITY', 'small', LABEL, INK); m.text(im, 140 - m.width('Synchronize', 'small'), y - 1, 'Synchronize', 'small', WHITE, INK)
    m.text(im, 10, y + 12, 'Passes on a burn or poison', 'small', (246, 246, 246), INK); m.text(im, 10, y + 21, 'or a paralysis to the foe.', 'small', (246, 246, 246), INK)

def alt_a(im):
    """The chart above, the ability's card under it."""
    card(im, 4, 21, 142, 82, head=''); views(im, 10, 20); pt, names = chart(im, 75, 70, 20); chart_labels(im, pt, names, 1.22); ability_card(im, 106)

def alt_b(im):
    """The chart large; the ability's name where the marks were, its text along the chart's foot."""
    card(im, 4, 21, 142, 120, head=''); views(im, 10, 20); pt, names = chart(im, 75, 80, 28); chart_labels(im, pt, names, 1.3)
    d = ImageDraw.Draw(im); d.line((6, 127, 143, 127), fill=ACC); m.text(im, 10, 127, 'Passes on a burn or poison...', 'small', (246, 246, 246), INK)
    card(im, 150, 127, 88, 14, cut=3); m.text(im, 155, 126, 'Synchronize', 'small', WHITE, INK)

def alt_c(im):
    """The chart at the left with the numbers in a column beside it; the ability in a card under both."""
    card(im, 4, 21, 142, 82, head=''); views(im, 10, 20); chart(im, 42, 69, 30)
    for i, (n, v, c) in enumerate((('HP', '30/122', None), ('Attack', '85', None), ('Defense', '78', (110, 170, 255)), ('Sp. Atk', '141', None), ('Sp. Def', '132', (255, 120, 120)), ('Speed', '96', None))):
        y = 34 + i * 11; m.text(im, 80, y, n, 'small', c or LABEL, INK); m.text(im, 141 - m.width(v, 'small'), y, v, 'small', WHITE, INK)
    ability_card(im, 106)

def alternatives():
    global TABS, TABW
    old = TABS, TABW; TABS, TABW = ['INFO', 'STATS', 'MOVES'], 58
    sheet = Image.new('RGB', (3 * 484 + 4, 324 + 4), (30, 30, 30))
    for i, alt in enumerate((alt_a, alt_b, alt_c)):
        im = base2(1); side2(im); alt(im)
        sheet.paste(Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8)).resize((480, 320), Image.NEAREST), (4 + i * 484, 4))
    sheet.save('previews/menu/resumen_stats_alternativas.png'); TABS, TABW = old

def main():
    for theme in ('dark', 'light'):
        sheet = Image.new('RGB', (2 * 484 + 4, 2 * 324 + 4), (30, 30, 30))
        for i in range(4): sheet.paste(screen(theme, i).resize((480, 320), Image.NEAREST), (4 + (i % 2) * 484, 4 + (i // 2) * 324))
        sheet.save('previews/menu/resumen_boceto_%s.png' % ('v1' if theme == 'dark' else 'claro'))
    sheet = Image.new('RGB', (2 * 484 + 4, 2 * 324 + 4), (30, 30, 30))
    for i in range(4): sheet.paste(screen2(i).resize((480, 320), Image.NEAREST), (4 + (i % 2) * 484, 4 + (i // 2) * 324))
    sheet.save('previews/menu/resumen_boceto_v2.png')
    alternatives()

if __name__ == '__main__':
    main()
