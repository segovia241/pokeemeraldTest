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

def frame(chosen=2, actions=None, action=0, message='Choose a Pokémon.', marked=None, cancel=False, team=TEAM, slant=SLANT, tilt=0.0, narrow=NARROW):
    """`slant`: how far the strips lean; `tilt`: how far the bands across a strip (name, panel, shading) lean the other way."""
    im = Image.new('RGBA', (240, 160), (10, 14, 24, 255)); x = int(HC * slant) // 2       # so that the strips are centered at mid height
    wide = TOTAL - narrow * 5; over = []
    for i in range(6):
        w = wide if i == chosen and not cancel else narrow if not cancel else TOTAL // 6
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
                over.append((pic, (cx(60) - 32, 28)))
            else:
                a = np.asarray(pic).astype(float)
                if fainted: g = a[..., :3].mean(axis=2, keepdims=True); a[..., :3] = g * 0.55
                else: a[..., :3] *= 0.66
                layer.alpha_composite(Image.fromarray(a.astype(np.uint8)), (cx(62) - 32, 30))
            d = ImageDraw.Draw(layer)
            if on:      # the whole of it: the name on a band at the head, and a panel at the foot with level, state and HP
                accent = mix(c1, (255, 255, 255), 0.55) if not fainted else (255, 170, 180)
                across(-200, 18, mix(dark, base, 0.25), (18, accent))
                nx = min(cx(4, 0) + 8, 226 - m.width(name, 'normal') - (12 if gender else 0)); m.text(layer, nx, 1, name, 'normal', (255, 255, 255), (0, 16, 32))
                if gender: layer.alpha_composite(Image.open(K + 'gender_%s.png' % ('male' if gender == 'M' else 'female')).convert('RGBA'), (min(cx(8, 1) - 15, 228), 4) if slant < 0.7 else (nx + m.width(name, 'normal') + 4, 4))
                d = ImageDraw.Draw(layer); yb = 102
                across(yb, 400, mix(dark, base, 0.22), (yb, accent))
                lab = p.hp_label('HP'); gx = max(6, cx(yb + 18, 0) + 8)
                m.text(layer, gx + 2, yb + 1, 'Lv.%d' % lv, 'small', (250, 214, 90), (0, 16, 32))
                if state: layer.alpha_composite(Image.open(K + 'status/%s.png' % state.lower()).convert('RGBA'), (gx + 36, yb + 5))
                layer.alpha_composite(lab, (gx, yb + 16)); p.gauge(layer, gx + lab.width + 1, yb + 17, hp, mx)
                num = p.digits('%d/%d' % (hp, mx)); layer.alpha_composite(num, (gx - 3 + lab.width + 51 - num.width, yb + 27))
            # one that is not the chosen shows nothing but its picture (and its strip in red if it has fainted)
        im.paste(layer, (0, 0), mask); d = ImageDraw.Draw(im)
        # between strips a dark gap with a thin line; the chosen one's two edges bright
        edge = (232, 255, 255) if on else (120, 230, 190) if marked == i else (36, 52, 78)
        if i: d.line([poly[0], poly[3]], fill=(4, 6, 10), width=3); d.line([poly[0], poly[3]], fill=edge)
        if on and i < 5: d.line([poly[1], poly[2]], fill=(4, 6, 10), width=3); d.line([(poly[1][0] - 1, 0), (poly[2][0] - 1, HC)], fill=edge)
        x += w
    for pic, at in over: im.alpha_composite(pic, at)
    d = ImageDraw.Draw(im)
    d.rectangle((0, HC, 240, 160), fill=(8, 10, 18)); d.line((0, HC, 240, HC), fill=(60, 150, 230))
    m.text(im, 8, 144, message, 'small', (236, 240, 248))
    p.plate(im, 178, 145, 58, 14, 'chosen' if cancel else 'normal', cut=4); m.text(im, 190, 144, 'Cancel', 'small', (255, 255, 255), (0, 16, 32))
    if actions:
        n = len(actions); top = 138 - n * 19
        for i, a_ in enumerate(actions):
            y = top + i * 19; p.plate(im, 150, y, 86, 17, 'chosen' if i == action else 'normal', cut=4); m.text(im, 160, y, a_, 'normal', (255, 255, 255), (0, 16, 32))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def stairs(chosen=2, team=TEAM, message='Choose a Pokémon.'):
    """A third reading: the six as slanted cards going down a diagonal of the screen, as a fanned deck; the chosen
    card is the large one, with its picture whole and its data, over its neighbors."""
    im = Image.new('RGBA', (240, 160), (10, 14, 24, 255)); d = ImageDraw.Draw(im); dark = (8, 10, 18)
    for gx in range(0, 240, 6): d.line((gx, 0, gx, HC), fill=(16, 20, 34))
    for gy in range(0, HC, 6): d.line((0, gy, 240, gy), fill=(16, 20, 34))
    def card(i, big):
        nonlocal im
        name, lv, hp, mx, folder, types, gender, state = team[i]; fainted = hp == 0
        w, h, lean = (124, 88, 18) if big else (62, 40, 9)
        ax = 8 + i * 32 + 31; ay = 6 + i * 19 + 20            # the card's middle, along the diagonal
        x = max(lean + 2, min(238 - w, ax - w // 2)); y = max(2, min(HC - h - 2, ay - h // 2))
        poly = [(x, y), (x + w, y), (x + w - lean, y + h), (x - lean, y + h)]
        base = mix(dark, TYPE[types[0]], 0.70 if big else 0.36)
        if fainted: base = (150, 28, 34) if big else (70, 16, 20)
        mask = Image.new('L', (240, 160), 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
        layer = Image.new('RGBA', (240, 160), (0, 0, 0, 0)); dl = ImageDraw.Draw(layer)
        dl.rectangle((0, 0, 240, 160), fill=base); dl.rectangle((0, y + h * 2 // 3, 240, 160), fill=mix(base, dark, 0.4))
        pic = front(folder)
        if not big:
            a = np.asarray(pic).astype(float); a[..., :3] = (a[..., :3].mean(axis=2, keepdims=True) * 0.55) if fainted else a[..., :3] * 0.66
            layer.alpha_composite(Image.fromarray(a.astype(np.uint8)), (x + w // 2 - 36, y - 10))
        else:
            accent = mix(TYPE[types[0]], (255, 255, 255), 0.55) if not fainted else (255, 170, 180)
            dl.rectangle((0, y, 240, y + 15), fill=mix(dark, base, 0.25)); dl.line((0, y + 16, 240, y + 16), fill=accent)
            m.text(layer, x + 6, y, name, 'normal', (255, 255, 255), (0, 16, 32))
            if gender: layer.alpha_composite(Image.open(K + 'gender_%s.png' % ('male' if gender == 'M' else 'female')).convert('RGBA'), (x + w - 22, y + 3))
            dl = ImageDraw.Draw(layer); dl.ellipse((x - 4, y + 66, x + 58, y + 82), fill=mix(base, dark, 0.55))
            px = x + w - lean - 62
            m.text(layer, px, y + 22, 'Lv.%d' % lv, 'small', (250, 214, 90), (0, 16, 32))
            if state: layer.alpha_composite(Image.open(K + 'status/%s.png' % state.lower()).convert('RGBA'), (px + 2, y + 38))
            lab = p.hp_label('HP'); layer.alpha_composite(lab, (px - 8, y + 52)); p.gauge(layer, px - 8 + lab.width + 1, y + 53, hp, mx) if False else None
            dl = ImageDraw.Draw(layer); dl.rectangle((px - 9 + lab.width + 1, y + 53, px - 8 + lab.width + 44, y + 57), fill=(16, 16, 16)); dl.rectangle((px - 8 + lab.width + 1, y + 54, px - 9 + lab.width + 44, y + 56), fill=(156, 148, 156))
            if hp: dl.rectangle((px - 8 + lab.width + 1, y + 54, px - 8 + lab.width + 1 + max(1, 42 * hp // mx), y + 56), fill=(0, 220, 70) if hp * 2 > mx else (240, 200, 0) if hp * 5 > mx else (240, 50, 60))
            num = p.digits('%d/%d' % (hp, mx)); layer.alpha_composite(num, (x + w - lean - 6 - num.width, y + 64))
        shadow = Image.new('L', (240, 160), 0); ImageDraw.Draw(shadow).polygon([(q[0] + 2, q[1] + 3) for q in poly], fill=255); im.paste((2, 4, 8, 255), (0, 0), shadow)
        im.paste(layer, (0, 0), mask); d2 = ImageDraw.Draw(im); d2.line(poly + [poly[0]], fill=(232, 255, 255) if big else (36, 52, 78))
        if big: im.alpha_composite(pic, (x - 6, y + 16))
    for i in range(len(team)):
        if i != chosen: card(i, False)
    card(chosen, True)
    d = ImageDraw.Draw(im); d.rectangle((0, HC, 240, 160), fill=(8, 10, 18)); d.line((0, HC, 240, HC), fill=(60, 150, 230))
    m.text(im, 8, 144, message, 'small', (236, 240, 248)); p.plate(im, 178, 145, 58, 14, 'normal', cut=4); m.text(im, 190, 144, 'Cancel', 'small', (255, 255, 255), (0, 16, 32))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def clip(poly, a, b, c, keep_less):
    """The part of a polygon where a*x + b*y <= c (or >= c)."""
    out = []; n = len(poly)
    for i in range(n):
        p0, p1 = poly[i], poly[(i + 1) % n]; v0 = a * p0[0] + b * p0[1] - c; v1 = a * p1[0] + b * p1[1] - c
        if not keep_less: v0, v1 = -v0, -v1
        if v0 <= 0: out.append(p0)
        if (v0 < 0 < v1) or (v1 < 0 < v0):
            t = v0 / (v0 - v1); out.append((p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t))
    return out

def centroid(poly):
    area = cx = cy = 0
    for i in range(len(poly)):
        x0, y0 = poly[i]; x1, y1 = poly[(i + 1) % len(poly)]; f = x0 * y1 - x1 * y0; area += f; cx += (x0 + x1) * f; cy += (y0 + y1) * f
    return cx / (3 * area), cy / (3 * area)

def dither(layer, poly, color):
    """A checker of `color` over a polygon: a half step between two tones."""
    mask = Image.new('L', layer.size, 0); ImageDraw.Draw(mask).polygon(poly, fill=255); a = np.asarray(mask).copy()
    yy, xx = np.indices(a.shape); a[(xx + yy) % 2 == 1] = 0; layer.paste(color + (255,), (0, 0), Image.fromarray(a))

def outlined(pic, color=(255, 255, 255)):
    """The picture with a line of `color` all around it."""
    a = np.asarray(pic); on = np.pad(a[..., 3] > 0, 1); near = np.zeros_like(on)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): near |= np.roll(np.roll(on, dy, 0), dx, 1)
    out = np.zeros(on.shape + (4,), np.uint8); out[near] = color + (255,); im = Image.fromarray(out); im.alpha_composite(pic, (1, 1)); return im

ICON_PAL = dict(zekrom=2, kyurem=0, gardevoir=1, mudkip=0, charizard=0, snorlax=3)
TOP = 28        # the strip at the head, for the six icons and nothing else

def corners(chosen=2, team=TEAM, message='Choose a Pokémon.', weight=3.2):
    """A strip at the head with the six icons. Under it the screen is cut by five parallel lines running from lower
    left to upper right: the first of the party has the upper left corner and the last the lower right one, both
    triangles, and the four between them are bands. The chosen one has `weight` shares of the room and shows its
    picture whole and its data; the others only their picture, cut by their region."""
    W = 240; Hh = HC - TOP; k = W / Hh; dark = (8, 10, 18)
    im = Image.new('RGBA', (240, 160), dark + (255,)); n = len(team)
    shares = [weight if i == chosen else 1.0 for i in range(n)]; total = sum(shares); f = 0; bounds = [0.0]
    for sh in shares:
        f += sh / total; by_area = W * (2 * f) ** 0.5 if f <= 0.5 else 2 * W - W * (2 * max(0.0, 1 - f)) ** 0.5
        bounds.append((by_area + 2 * W * f) / 2)       # between equal areas (thin bands, large corners) and equal widths (the reverse)
    rect = [(0, TOP), (W, TOP), (W, HC), (0, HC)]; over = []; C = k * TOP       # a cut is x + k*y = t + C
    ux, uy = k / (1 + k * k) ** 0.5, -1 / (1 + k * k) ** 0.5                      # along a band, toward the upper right
    for i in range(n):
        name, lv, hp, mx, folder, types, gender, state = team[i]; on = i == chosen; fainted = hp == 0
        poly = clip(clip(rect, 1, k, bounds[i] + C, False), 1, k, bounds[i + 1] + C, True); gx, gy = centroid(poly)
        base = mix(dark, TYPE[types[0]], 0.72 if on else 0.34)
        if fainted: base = (150, 28, 34) if on else (70, 16, 20)
        mask = Image.new('L', (240, 160), 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
        layer = Image.new('RGBA', (240, 160), base + (255,)); d = ImageDraw.Draw(layer)
        # three tones across the region: lighter along its upper cut, deeper along its lower one
        span = bounds[i + 1] - bounds[i]
        d.polygon(clip(rect, 1, k, bounds[i] + C + span * (0.16 if on else 0.22), True), fill=mix(base, (255, 255, 255), 0.14 if on else 0.07))
        band = lambda q0, q1: clip(clip(rect, 1, k, bounds[i] + C + span * q0, False), 1, k, bounds[i] + C + span * q1, True)
        d.polygon(band(0.60, 2), fill=mix(base, dark, 0.26)); d.polygon(band(0.86, 2), fill=mix(base, dark, 0.46))
        dither(layer, band(0.52, 0.60), mix(base, dark, 0.26)); dither(layer, band(0.80, 0.86), mix(base, dark, 0.46)); d = ImageDraw.Draw(layer)
        if on:      # fine lines along it, as a plate's sheen
            for q in (0.24, 0.28):
                t = bounds[i] + C + span * q; d.line([(t - k * TOP, TOP), (t - k * HC, HC)], fill=mix(base, (255, 255, 255), 0.26))
        pic = front(folder)
        if on:
            # along the band: the picture toward the lower left, its data toward the upper right
            sx = int(min(max(gx - ux * 36, 36), W - 36)); sy = int(min(max(gy - uy * 36, TOP + 34), HC - 36))
            px = int(min(max(gx + ux * 54 - 48, 4), W - 100)); py = int(min(max(gy + uy * 54 - 27, TOP + 4), HC - 58))
            if abs(px + 48 - sx) < 80 and abs(py + 27 - sy) < 54: px = sx + 38 if sx < W / 2 else sx - 134      # never over the picture
            px = min(max(px, 4), W - 100)
            d.ellipse((sx - 38, sy + 17, sx + 38, sy + 35), fill=mix(base, dark, 0.45)); d.ellipse((sx - 30, sy + 20, sx + 30, sy + 33), fill=mix(base, dark, 0.7))
            over.append((outlined(pic, mix(TYPE[types[0]], (255, 255, 255), 0.8) if hp else (255, 200, 205)), (sx - 33, sy - 33), (px, py), team[i]))
        else:
            a = np.asarray(pic).astype(float); a[..., :3] = (a[..., :3].mean(axis=2, keepdims=True) * 0.55) if fainted else a[..., :3] * 0.62
            layer.alpha_composite(Image.fromarray(a.astype(np.uint8)), (int(gx) - 32, int(gy) - 32))
        im.paste(layer, (0, 0), mask)
    d = ImageDraw.Draw(im)
    for i in range(1, n):       # the cuts: a dark gap with a thin line, bright on both sides of the chosen one
        t = bounds[i] + C; seg = [(t - k * TOP, TOP), (t - k * HC, HC)]; bright = i in (chosen, chosen + 1)
        d.line(seg, fill=(4, 6, 10), width=5 if bright else 3); d.line(seg, fill=(232, 255, 255) if bright else (40, 58, 86))
        if bright:
            off = 3 if i == chosen else -3; tc = mix(TYPE[team[chosen][5][0]], (255, 255, 255), 0.45) if team[chosen][2] else (255, 150, 160)
            d.line([(seg[0][0] + off * 2, seg[0][1]), (seg[1][0] + off * 2, seg[1][1])], fill=tc)
    for pic, at, (px, py), mon in over:
        name, lv, hp, mx, folder, types, gender, state = mon; accent = mix(TYPE[types[0]], (255, 255, 255), 0.55) if hp else (255, 170, 180)
        im.alpha_composite(pic, at)
        # its data on a plate with cut corners, edged in its type's color: name, gender, level, state, Kuronia's HP
        w, h = 96, 53; shape = p.octagon(px, py, w, h, 5); d = ImageDraw.Draw(im)
        d.polygon(p.octagon(px + 1, py + 2, w, h, 5), fill=(2, 4, 8)); d.polygon(shape, fill=(10, 14, 24)); d.polygon(p.octagon(px, py, w, 16, 5)[:4] + [(px + w - 1, py + 15), (px, py + 15)], fill=mix((10, 14, 24), TYPE[types[0]], 0.45))
        d.line(shape + [shape[0]], fill=accent); d.line((px + 1, py + 16, px + w - 2, py + 16), fill=accent)
        inner = p.octagon(px + 2, py + 2, w - 4, h - 4, 4); d.line(inner + [inner[0]], fill=mix((10, 14, 24), TYPE[types[0]], 0.35))
        m.text(im, px + 7, py + 1, name, 'normal', (255, 255, 255), (0, 16, 32))
        if gender: im.alpha_composite(Image.open(K + 'gender_%s.png' % ('male' if gender == 'M' else 'female')).convert('RGBA'), (px + w - 15, py + 4))
        # level and state at the left, the icons of its types at the right
        m.text(im, px + 6, py + 17, 'Lv.%d' % lv, 'small', (250, 214, 90), (0, 16, 32))
        if state: im.alpha_composite(Image.open(K + 'status/%s.png' % state.lower()).convert('RGBA'), (px + 36, py + 21))
        kinds = list(dict.fromkeys(types))
        for j, kind in enumerate(kinds): im.alpha_composite(Image.open(K + 'type_icons/%s.png' % kind).convert('RGBA'), (px + w - 6 - (len(kinds) - j) * 17, py + 18))
        lab = p.hp_label('HP'); im.alpha_composite(lab, (px + 6, py + 35)); d = ImageDraw.Draw(im)
        bx = px + 7 + lab.width; bw = w - 16 - lab.width
        d.rectangle((bx, py + 36, bx + bw + 1, py + 40), fill=(16, 16, 16)); d.rectangle((bx + 1, py + 37, bx + bw, py + 39), fill=(156, 148, 156)); d.line((bx + 1, py + 38, bx + bw, py + 38), fill=(246, 246, 246))
        if hp:
            lo, hi = ((0, 139, 41), (0, 255, 74)) if hp * 2 > mx else ((172, 131, 0), (255, 213, 0)) if hp * 5 > mx else ((148, 16, 32), (255, 49, 65))
            fw = max(1, bw * hp // mx); d.rectangle((bx + 1, py + 37, bx + fw, py + 39), fill=lo); d.line((bx + 1, py + 38, bx + fw, py + 38), fill=hi)
        num = p.digits('%d/%d' % (hp, mx)); im.alpha_composite(num, (px + w - 7 - num.width, py + 42))
    # the head: the six icons, each on a small leaning plate of its type's color; the chosen one's lit, with a mark
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 240, TOP - 1), fill=(8, 10, 18))
    for i in range(n):
        name, lv, hp, mx, folder, types, gender, state = team[i]; on = i == chosen; cx = 22 + i * 39
        c = TYPE[types[0]] if hp else (190, 40, 50); poly = [(cx - 14, 4), (cx + 20, 4), (cx + 14, TOP - 4), (cx - 20, TOP - 4)]
        d.polygon(poly, fill=mix(dark, c, 0.75 if on else 0.30)); d.line(poly + [poly[0]], fill=(232, 255, 255) if on else (40, 58, 86))
        icon = m.mon_icon(folder, ICON_PAL[folder])
        if not on: a = np.asarray(icon).astype(float); a[..., :3] *= 0.6; icon = Image.fromarray(a.astype(np.uint8))
        im.alpha_composite(icon.crop((0, 4, 32, 32)), (cx - 16, -2)); d = ImageDraw.Draw(im)
        if on: d.polygon([(cx - 4, TOP - 3), (cx + 4, TOP - 3), (cx, TOP + 2)], fill=(232, 255, 255))
    d.line((0, TOP - 1, 240, TOP - 1), fill=(60, 150, 230))
    if chosen is not None: cx = 22 + chosen * 39; d.polygon([(cx - 4, TOP - 2), (cx + 4, TOP - 2), (cx, TOP + 3)], fill=(232, 255, 255))
    d.rectangle((0, HC, 240, 160), fill=(8, 10, 18)); d.line((0, HC, 240, HC), fill=(60, 150, 230))
    d.polygon([(0, HC + 1), (12, HC + 1), (4, 160), (0, 160)], fill=(60, 150, 230)); d.polygon([(15, HC + 1), (18, HC + 1), (10, 160), (7, 160)], fill=(30, 80, 130))
    m.text(im, 24, 144, message, 'small', (236, 240, 248)); p.plate(im, 178, 145, 58, 14, 'normal', cut=4); m.text(im, 190, 144, 'Cancel', 'small', (255, 255, 255), (0, 16, 32))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 + 8 + 240 + 16, 512), (18, 18, 22)); out.paste(corners(2).resize((720, 480), Image.NEAREST), (8, 8))
    for j, sel in enumerate((0, 5, 3)): out.paste(corners(sel), (736, 8 + j * 168))
    out.save('previews/menu/equipo_diagonal_boceto.png')

if __name__ == '__main__':
    main()
