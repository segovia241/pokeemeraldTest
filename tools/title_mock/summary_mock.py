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

def main():
    for theme in ('dark', 'light'):
        sheet = Image.new('RGB', (2 * 484 + 4, 2 * 324 + 4), (30, 30, 30))
        for i in range(4): sheet.paste(screen(theme, i).resize((480, 320), Image.NEAREST), (4 + (i % 2) * 484, 4 + (i // 2) * 324))
        sheet.save('previews/menu/resumen_boceto_%s.png' % ('oscuro' if theme == 'dark' else 'claro'))

if __name__ == '__main__':
    main()
