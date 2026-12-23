#!/usr/bin/env python3
"""Sketch of another party menu: the six as slanted strips across the whole screen, each with the Pokémon's front
picture; the chosen one's strip opens wide and shows its picture whole with its name, level and HP, the others
stay narrow with their picture cut by the strip, their level and a small HP bar. The slant is the backdrop's own.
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

def strip_poly(x0, x1):
    s = int(HC * SLANT); return [(x0, 0), (x1, 0), (x1 - s, HC), (x0 - s, HC)]

def frame(chosen=2, actions=None, action=0, message='Choose a Pokémon.', marked=None, cancel=False, team=TEAM):
    im = Image.new('RGBA', (240, 160), (10, 14, 24, 255)); x = int(HC * SLANT) // 2       # so that the strips are centered at mid height
    wide = TOTAL - NARROW * 5
    for i in range(6):
        w = wide if i == chosen and not cancel else NARROW if not cancel else TOTAL // 6
        mon = team[i] if i < len(team) else None; on = i == chosen and not cancel
        poly = strip_poly(x if i else -60, x + w if i < 5 else 300)        # the first and the last reach the screen's edges
        mask = Image.new('L', (240, 160), 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
        layer = Image.new('RGBA', (240, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        cx = lambda y, f=0.5: int(x + w * f - y * SLANT)        # a point of the strip at that height
        if mon is None:
            d.rectangle((0, 0, 240, 160), fill=(14, 20, 34))
            for yy in range(2, HC, 3): d.line((0, yy, 240, yy), fill=(20, 34, 56))
        else:
            name, lv, hp, mx, folder, types, gender, state = mon; fainted = hp == 0
            c1, c2 = TYPE[types[0]], TYPE[types[1]]
            base = mix((10, 14, 24), c1, 0.62 if on else 0.30); band = mix((10, 14, 24), c2, 0.66 if on else 0.34)
            if fainted: base, band = ((120, 20, 26), (92, 24, 22)) if on else ((62, 14, 18), (48, 14, 16))
            if marked == i: base, band = (8, 150, 128), (8, 108, 90)
            d.rectangle((0, 0, 240, 160), fill=base)
            d.polygon([(cx(0, 0.55), 0), (x + w + 2, 0), (x + w + 2 - int(HC * SLANT), HC), (cx(HC, 0.55) + 30, HC)], fill=band)        # the second type, toward the right
            pic = front(folder)
            if on:
                d.ellipse((cx(86) - 36, 78, cx(86) + 36, 96), fill=mix(base, (0, 0, 0), 0.35))
                layer.alpha_composite(pic, (cx(58) - 32, 26))
            else:
                a = np.asarray(pic).astype(float)
                if fainted: g = a[..., :3].mean(axis=2, keepdims=True); a[..., :3] = g * 0.55
                else: a[..., :3] *= 0.72
                layer.alpha_composite(Image.fromarray(a.astype(np.uint8)), (cx(62) - 32, 30))
            d = ImageDraw.Draw(layer)
            if on:      # the whole of it: name, level, gender, HP, state
                m.text(layer, cx(4, 0) + 8, 4, name, 'normal', (255, 255, 255), (0, 16, 32))
                if gender: layer.alpha_composite(Image.open(K + 'gender_%s.png' % ('male' if gender == 'M' else 'female')).convert('RGBA'), (cx(8, 1) - 16, 7))
                yb = 100; d.polygon([(cx(yb, 0) + 2, yb), (cx(yb, 1) - 2, yb), (cx(HC, 1) - 2, HC), (cx(HC, 0) + 2, HC)], fill=mix(base, (0, 0, 0), 0.55))
                m.text(layer, cx(104, 0) + 10, 100, 'Lv.%d' % lv, 'small', (250, 214, 90), (0, 16, 32))
                if state: layer.alpha_composite(Image.open(K + 'status/%s.png' % state.lower()).convert('RGBA'), (cx(106, 1) - 40, 104))
                lab = p.hp_label('HP'); layer.alpha_composite(lab, (cx(118, 0) + 8, 115)); p.gauge(layer, cx(118, 0) + 8 + lab.width + 1, 116, hp, mx)
                num = p.digits('%d/%d' % (hp, mx)); layer.alpha_composite(num, (cx(128, 0) + 8 + lab.width + 51 - num.width, 126))
            else:       # the least: level, a small HP bar, the state as a dot of its color
                d.polygon([(cx(112, 0), 112), (cx(112, 1), 112), (cx(HC, 1), HC), (cx(HC, 0), HC)], fill=mix(base, (0, 0, 0), 0.55))
                t = '%d' % lv; m.text(layer, cx(120) - m.width(t) // 2, 111, t, 'small', (250, 214, 90), (0, 16, 32))
                bx = cx(131) - 11; d.rectangle((bx - 1, 129, bx + 23, 133), fill=(16, 16, 16)); d.rectangle((bx, 130, bx + 22, 132), fill=(150, 146, 152))
                if hp:
                    col = (0, 220, 70) if hp * 2 > mx else (240, 200, 0) if hp * 5 > mx else (240, 50, 60); d.rectangle((bx, 130, bx + max(1, 22 * hp // mx), 132), fill=col)
                if state: d.rectangle((cx(104) - 3, 102, cx(104) + 3, 108), fill={'PAR': (232, 200, 40), 'FNT': (200, 40, 56)}[state], outline=(16, 16, 16))
        im.paste(layer, (0, 0), mask); d = ImageDraw.Draw(im)
        edge = (200, 255, 255) if on else (120, 230, 190) if marked == i else (40, 70, 100)
        d.line([poly[0], poly[3]], fill=(6, 8, 14), width=3); d.line([poly[0], poly[3]], fill=edge)
        if on: d.line([poly[1], poly[2]], fill=(6, 8, 14), width=3); d.line([(poly[1][0] - 1, 0), (poly[2][0] - 1, HC)], fill=edge)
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
    out = Image.new('RGB', (720 + 8 + 240 + 16, 512), (18, 18, 22)); out.paste(frame(2).resize((720, 480), Image.NEAREST), (8, 8))
    out.paste(frame(0), (736, 8)); out.paste(frame(5), (736, 176)); out.paste(frame(2, actions=('Summary', 'Switch', 'Item', 'Cancel'), message='Do what with it?'), (736, 344))
    out.save('previews/menu/equipo_diagonal_boceto.png')

if __name__ == '__main__':
    main()
