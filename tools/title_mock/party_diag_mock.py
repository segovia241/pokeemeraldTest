#!/usr/bin/env python3
"""Sketch of another party menu: the six as slanted strips across the whole screen, each with the Pokémon's front
picture; the chosen one's strip opens wide and shows its picture whole with its name, level and HP, the others
stay narrow with nothing but their picture, cut by the strip. The slant is the backdrop's own.
Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('p', 'tools/title_mock/party_mock.py'); p = importlib.util.module_from_spec(spec); spec.loader.exec_module(p)
m = p.m; K = p.K
TYPE = dict(dragon=(112, 88, 216), electric=(232, 190, 40), ice=(120, 200, 200), psychic=(240, 88, 136), fairy=(232, 140, 170), water=(96, 136, 232),
            fire=(232, 120, 48), flying=(150, 136, 232), normal=(160, 160, 120))
# name, level, hp, max, folder, types, gender, state
TEAM = [('Zekrom', 70, 181, 231, 'zekrom', ('dragon', 'electric'), None, None), ('Kyurem', 68, 258, 258, 'kyurem', ('dragon', 'ice'), None, None),
        ('Gardevoir', 45, 20, 124, 'gardevoir', ('psychic', 'fairy'), 'F', 'PAR'), ('Mudkip', 5, 6, 21, 'mudkip', ('water', 'water'), 'M', None),
        ('Charizard', 100, 273, 273, 'charizard', ('fire', 'flying'), 'M', None), ('Snorlax', 33, 0, 109, 'snorlax', ('normal', 'normal'), 'M', 'FNT')]
SLANT = 0.4; HC = 142; NARROW = 30; TOTAL = 240
mix = lambda a, b, t: tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))

def front(folder):
    """The front picture (64x64) in its own colors."""
    im = Image.open('graphics/pokemon/%s/anim_front.png' % folder) if False else None
    for name in ('anim_front.png', 'front.png'):
        try: im = Image.open('graphics/pokemon/%s/%s' % (folder, name)); break
        except FileNotFoundError: pass
    a = np.asarray(im.convert('P'))[:64, :64]; rows = open('graphics/pokemon/%s/normal.pal' % folder).read().split('\n')[3:19]; pal = [tuple(int(v) for v in r.split()) for r in rows]
    out = np.zeros((64, 64, 4), np.uint8)
    for y in range(64):
        for x in range(64):
            if a[y, x] != 0: out[y, x] = pal[a[y, x]] + (255,)
    return Image.fromarray(out)

def strip_poly(x0, x1, slant=SLANT):
    s = int(HC * slant); return [(x0, 0), (x1, 0), (x1 - s, HC), (x0 - s, HC)]

def frame(chosen=2, actions=None, action=0, message='Choose a Pokémon.', marked=None, cancel=False, team=TEAM, slant=SLANT, tilt=0.0):
    """`slant`: how far the strips lean; `tilt`: how far the bands across a strip (name, panel, shading) lean the other way."""
    im = Image.new('RGBA', (240, 160), (10, 14, 24, 255)); x = int(HC * slant) // 2       # so that the strips are centered at mid height
    wide = TOTAL - NARROW * 5
    for i in range(6):
        w = wide if i == chosen and not cancel else NARROW if not cancel else TOTAL // 6
        mon = team[i] if i < len(team) else None; on = i == chosen and not cancel
        poly = strip_poly(x if i else -60, x + w if i < 5 else 420, slant)        # the first and the last reach the screen's edges
        mask = Image.new('L', (240, 160), 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
        layer = Image.new('RGBA', (240, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        cx = lambda y, f=0.5: int(x + w * f - y * slant)        # a point of the strip at that height
        def across(y0, y1, fill, line=None):
            """A band across the strip from height y0 to y1 at its middle, leaning by `tilt`."""
            e = lambda y, xx: y - tilt * (xx - cx(max(0, min(HC, y))))        # each edge leans about the strip's middle at its own height
            d.polygon([(-200, e(y0, -200)), (440, e(y0, 440)), (440, e(y1, 440)), (-200, e(y1, -200))], fill=fill)
            if line: d.line([(-200, e(line[0], -200)), (440, e(line[0], 440))], fill=line[1])
        if mon is None:
            d.rectangle((0, 0, 240, 160), fill=(14, 20, 34))
            for yy in range(2, HC, 3): d.line((0, yy, 240, yy), fill=(20, 34, 56))
        else:
            name, lv, hp, mx, folder, types, gender, state = mon; fainted = hp == 0
            c1 = TYPE[types[0]]; dark = (8, 10, 18)        # only the first type's color
            base = mix(dark, c1, 0.70 if on else 0.36)
            if fainted: base = (150, 28, 34) if on else (70, 16, 20)
            if marked == i: base = (8, 150, 128)
            light = mix(base, (255, 255, 255), 0.16); deep = mix(base, dark, 0.38); deeper = mix(base, dark, 0.62)
            # the strip darkens toward its foot in three steps, each cut along the slant's own cross direction
            d.rectangle((0, 0, 240, 160), fill=base)
            t0 = tilt; tilt_ = tilt
            across(-200, 26, light); across(88, 400, deep); across(116, 400, deeper)
            if on:      # fine lines along the slant, as a plate's sheen
                for k in (0.16, 0.20, 0.86): d.line([(cx(0, k), 0), (cx(HC, k), HC)], fill=mix(base, (255, 255, 255), 0.22))
            pic = front(folder)
            if on:
                d.ellipse((cx(88) - 38, 80, cx(88) + 38, 98), fill=mix(base, dark, 0.55))
                layer.alpha_composite(pic, (cx(60) - 32, 28))
            else:
                a = np.asarray(pic).astype(float)
                if fainted: g = a[..., :3].mean(axis=2, keepdims=True); a[..., :3] = g * 0.55
                else: a[..., :3] *= 0.66
                layer.alpha_composite(Image.fromarray(a.astype(np.uint8)), (cx(62) - 32, 30))
            d = ImageDraw.Draw(layer)
            if on:      # the whole of it: the name on a band at the head, and a panel at the foot with level, state and HP
                accent = mix(c1, (255, 255, 255), 0.55) if not fainted else (255, 170, 180)
                across(-200, 18, mix(dark, base, 0.25), (18, accent))
                m.text(layer, cx(4, 0) + 8, 1, name, 'normal', (255, 255, 255), (0, 16, 32))
                if gender: layer.alpha_composite(Image.open(K + 'gender_%s.png' % ('male' if gender == 'M' else 'female')).convert('RGBA'), (cx(8, 1) - 15, 4))
                d = ImageDraw.Draw(layer); yb = 102
                across(yb, 400, mix(dark, base, 0.22), (yb, accent))
                m.text(layer, cx(yb + 4, 0) + 9, yb + 1, 'Lv.%d' % lv, 'small', (250, 214, 90), (0, 16, 32))
                if state: layer.alpha_composite(Image.open(K + 'status/%s.png' % state.lower()).convert('RGBA'), (cx(yb + 6, 1) - 40, yb + 5))
                lab = p.hp_label('HP'); gx = cx(yb + 18, 0) + 8
                layer.alpha_composite(lab, (gx, yb + 16)); p.gauge(layer, gx + lab.width + 1, yb + 17, hp, mx)
                num = p.digits('%d/%d' % (hp, mx)); layer.alpha_composite(num, (gx - 3 + lab.width + 51 - num.width, yb + 27))
            # one that is not the chosen shows nothing but its picture (and its strip in red if it has fainted)
        im.paste(layer, (0, 0), mask); d = ImageDraw.Draw(im)
        # between strips a dark gap with a thin line; the chosen one's two edges bright
        edge = (232, 255, 255) if on else (120, 230, 190) if marked == i else (36, 52, 78)
        if i: d.line([poly[0], poly[3]], fill=(4, 6, 10), width=3); d.line([poly[0], poly[3]], fill=edge)
        if on and i < 5: d.line([poly[1], poly[2]], fill=(4, 6, 10), width=3); d.line([(poly[1][0] - 1, 0), (poly[2][0] - 1, HC)], fill=edge)
        x += w
    d = ImageDraw.Draw(im)
    d.rectangle((0, HC, 240, 160), fill=(8, 10, 18)); d.line((0, HC, 240, HC), fill=(60, 150, 230))
    m.text(im, 8, 144, message, 'small', (236, 240, 248))
    p.plate(im, 178, 145, 58, 14, 'chosen' if cancel else 'normal', cut=4); m.text(im, 190, 144, 'Cancel', 'small', (255, 255, 255), (0, 16, 32))
    if actions:
        n = len(actions); top = 138 - n * 19
        for i, a_ in enumerate(actions):
            y = top + i * 19; p.plate(im, 150, y, 86, 17, 'chosen' if i == action else 'normal', cut=4); m.text(im, 160, y, a_, 'normal', (255, 255, 255), (0, 16, 32))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    # two readings of "diagonal": (A) the same strips with everything across them leaning too; (B) the strips
    # themselves leaning much more, at 45 degrees
    out = Image.new('RGB', (720 * 2 + 24, 480 + 16 + 168), (18, 18, 22))
    out.paste(frame(2, tilt=0.35).resize((720, 480), Image.NEAREST), (8, 8)); out.paste(frame(2, slant=1.0, tilt=0.5).resize((720, 480), Image.NEAREST), (736, 8))
    for i, sel in enumerate((0, 5)): out.paste(frame(sel, tilt=0.35), (8 + i * 248, 496)); out.paste(frame(sel, slant=1.0, tilt=0.5), (736 + i * 248, 496))
    out.paste(frame(2, tilt=0.35, actions=('Summary', 'Switch', 'Item', 'Cancel'), message='Do what with it?'), (8 + 496, 496))
    out.paste(frame(2, slant=1.0, tilt=0.5, actions=('Summary', 'Switch', 'Item', 'Cancel'), message='Do what with it?'), (736 + 496, 496))
    out.save('previews/menu/equipo_diagonal_boceto.png')

if __name__ == '__main__':
    main()
