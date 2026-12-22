#!/usr/bin/env python3
"""Sketch of the pause menu's wheel in motion (a GIF and a still). Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('m', 'tools/title_mock/pause_menu_mock.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D = 'tools/kuronia/tessera/menu_icons/'
OPTIONS = [('Pokédex', 'pokedex', 'Seen 212'), ('Pokémon', 'pokemon', '2 in team'), ('Bag', 'bag', '24 items'), ('PokéNav', 'town_map', ''), ('JOAQUIN', 'trainer_card', '8 badges')]
ACCENT = (60, 150, 230); CARD = (20, 24, 36); INK = (236, 240, 248); SOFT = (150, 160, 182); KEY = (70, 84, 112); GOLD = (250, 214, 90)
MONS = [m.MONS[0] + ('M', None, (112, 88, 216), (248, 208, 48), 0.62), m.MONS[1] + (None, 'PAR', (112, 88, 216), (150, 216, 216), 0.3)]
ICONS = {n: Image.open(D + n + '.png').convert('RGBA') for o in OPTIONS for n in (o[1], o[1] + '_selected')}
BG = Image.fromarray((np.asarray(m.world()).astype(float) * 0.45).astype(np.uint8))
CY = 70

def keycap(im, d, x, y, label):
    w = m.width(label, 'small') + 5; d.rounded_rectangle((x, y, x + w, y + 9), 3, fill=KEY); m.text(im, x + 3, y - 3, label, 'small', (255, 255, 255)); return x + w + 2

def lerp(a, b, t): return a + (b - a) * t

def wheel(im, pos):
    """pos: which option sits in the middle; fractions are the turn in between."""
    n = len(OPTIONS); lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    for i in range(n):
        o = (i - pos + n / 2) % n - n / 2; a = abs(o)
        if a > 1.9: continue
        k = min(a, 1); scale = lerp(2, 0.75, k); alpha = lerp(1, 0.85, k) * (1 if a <= 1 else max(0, 1.9 - a) / 0.9)
        size = int(32 * scale + 0.5); y = CY + o * lerp(50, 44, k); x = lerp(-3, 3, k)
        ic = ICONS[OPTIONS[i][1] + ('_selected' if a < 0.5 else '')].resize((size, size), Image.NEAREST)   # squeezed as the console would, no smoothing
        arr = np.asarray(ic).copy(); arr[..., 3] = (arr[..., 3] * alpha).astype(np.uint8); lay.alpha_composite(Image.fromarray(arr), (int(x), int(y - size / 2)))
        t = Image.new('RGBA', im.size, (0, 0, 0, 0)); td = ImageDraw.Draw(t); name = OPTIONS[i][0]
        if a < 0.5:      # the chosen one's name and its line of data, coming in from the side
            f = 1 - a * 2; tx = int(62 - 10 * (1 - f)); ty = int(y) - 16
            m.text(t, tx + 1, ty + 1, name, 'narrow', (10, 12, 20, 255)); m.text(t, tx, ty, name, 'narrow', (255, 255, 255, 255))
            td.line((tx, ty + 17, tx + max(m.width(name, 'narrow'), 36), ty + 17), fill=ACCENT + (255,))
            m.text(t, tx + 1, ty + 17, OPTIONS[i][2], 'small', (10, 12, 20, 255)); m.text(t, tx, ty + 16, OPTIONS[i][2], 'small', (170, 200, 240, 255))
        else:
            f = min(1, (a - 0.5) * 2) * (alpha / 0.85) * 0.9; tx = int(x) + size + 5; ty = int(y) - 8
            m.text(t, tx + 1, ty + 1, name, 'small', (10, 12, 20, 255)); m.text(t, tx, ty, name, 'small', SOFT + (255,))
        arr = np.asarray(t).copy(); arr[..., 3] = (arr[..., 3] * max(0, min(1, f))).astype(np.uint8); lay.alpha_composite(Image.fromarray(arr))
    im.paste(lay, (0, 0), lay)

def bar(im, d):
    d.rectangle((0, 140, 240, 160), fill=(16, 18, 28)); d.line((0, 140, 240, 140), fill=ACCENT)
    m.text(im, 6, 142, 'LITTLEROOT TOWN', 'narrow', INK)
    x = 116; x = keycap(im, d, x, 146, 'SEL'); x = m.text(im, x, 143, 'Save', 'small', SOFT) + 4
    x = keycap(im, d, x, 146, 'L'); x = m.text(im, x, 143, 'Opt.', 'small', SOFT) + 4
    x = keycap(im, d, x, 146, 'B'); m.text(im, x, 143, 'Close', 'small', SOFT)

def dark(c, k): return tuple(int(v * k) for v in c)

def team(im, d):
    """Each card: a header in the colors of its types with the name; below, the icon on a medallion, level, HP in numbers and bar, EXP."""
    for i in range(6):
        x = 106 + (i % 2) * 67; y = 2 + (i // 2) * 46; w = 64; h = 43
        if i >= len(MONS):
            d.rounded_rectangle((x, y, x + w, y + h), 6, outline=(50, 58, 80)); d.ellipse((x + w // 2 - 6, y + h // 2 - 6, x + w // 2 + 6, y + h // 2 + 6), outline=(50, 58, 80))
            d.line((x + w // 2 - 6, y + h // 2, x + w // 2 + 6, y + h // 2), fill=(50, 58, 80)); continue
        name, lv, cur, mx, ic, gender, status, t1, t2, exp = MONS[i]
        d.rounded_rectangle((x + 1, y + 2, x + w + 1, y + h + 2), 6, fill=(4, 6, 12))
        d.rounded_rectangle((x, y, x + w, y + h), 6, fill=CARD)
        # header: from the first type's color to the second's
        head = Image.new('RGB', (w + 1, 13)); hp = head.load()
        for xx in range(w + 1):
            c = tuple(int(lerp(dark(t1, 0.7)[j], dark(t2, 0.6)[j], xx / w)) for j in range(3))
            for yy in range(13): hp[xx, yy] = tuple(min(255, v + 26) for v in c) if yy == 0 else dark(c, 0.8) if yy == 12 else c
        mask = Image.new('L', (w + 1, 13), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, 24), 6, fill=255); im.paste(head, (x, y), mask)
        d.rounded_rectangle((x, y, x + w, y + h), 6, outline=(96, 112, 150) if i else (130, 200, 255))
        nx = m.text(im, x + 6, y - 2, name, 'small', (255, 255, 255), sh=None)
        if gender: c = (120, 190, 255); gx = x + 46; gy = y + 16; d.rectangle((gx, gy + 2, gx + 3, gy + 5), outline=c); d.line((gx + 3, gy + 2, gx + 5, gy), fill=c); d.line((gx + 3, gy, gx + 5, gy), fill=c); d.line((gx + 5, gy, gx + 5, gy + 2), fill=c)
        t = 'Lv%d' % lv; m.text(im, x + w - 4 - m.width(t), y - 2, t, 'small', GOLD)
        # the icon on its medallion
        d.ellipse((x + 4, y + 15, x + 30, y + 41), fill=(34, 42, 62), outline=(58, 70, 100)); d.pieslice((x + 4, y + 15, x + 30, y + 41), 0, 180, fill=(28, 34, 52), outline=(58, 70, 100))
        im.paste(ic, (x - 1, y + 7), ic)
        t = 'HP'; m.text(im, x + 34, y + 12, t, 'small', SOFT); t = '%d/%d' % (cur, mx); m.text(im, x + w - 3 - m.width(t), y + 21, t, 'small', INK)
        col = (64, 208, 112) if cur * 2 > mx else (240, 190, 50) if cur * 5 > mx else (232, 72, 64)
        bw = 26; d.rounded_rectangle((x + 33, y + 33, x + 35 + bw, y + 37), 2, fill=(8, 10, 16)); fill = max(1, bw * cur // mx)
        d.rectangle((x + 34, y + 34, x + 34 + fill, y + 36), fill=col); d.line((x + 34, y + 34, x + 34 + fill, y + 34), fill=tuple(min(255, c + 70) for c in col))
        d.line((x + 34, y + 39, x + 34 + bw, y + 39), fill=(8, 10, 16)); d.line((x + 34, y + 39, x + 34 + int(bw * exp), y + 39), fill=(80, 190, 250))
        if status: sw = m.width(status); d.rounded_rectangle((x + w - sw - 6, y + 15, x + w - 3, y + 23), 2, fill=(236, 190, 50)); m.text(im, x + w - sw - 4, y + 11, status, 'small', (40, 30, 6))

def frame(pos):
    im = BG.copy(); d = ImageDraw.Draw(im); wheel(im, pos); team(im, d); bar(im, d)
    return Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8))

def main():
    frame(2).resize((720, 480), Image.NEAREST).save('previews/menu/menu_pausa_ruleta_v8.png')
    frames = []; times = []
    for step in range(5):
        frames.append(frame(2 + step)); times.append(700)
        for k in range(1, 8):
            t = k / 8; e = 1 - (1 - t) ** 3; frames.append(frame(2 + step + e)); times.append(33)
    frames = [f.resize((480, 320), Image.NEAREST) for f in frames]
    frames[0].save('previews/menu/menu_pausa_ruleta_giro.gif', save_all=True, append_images=frames[1:], duration=times, loop=0)

if __name__ == '__main__':
    main()
