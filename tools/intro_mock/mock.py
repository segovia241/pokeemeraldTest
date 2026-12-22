#!/usr/bin/env python3
"""Pictures of the planned new-game intro at the GBA's size (240x160), made from
the game's own sprites and font, to agree on the look before writing it in C.
Usage: mock.py <pokeemerald dir> <out dir>"""
import sys, os, re, math
import numpy as np
from PIL import Image, ImageDraw

ROOT, OUT = sys.argv[1], sys.argv[2]
W, H = 240, 160
q = lambda c: tuple((v >> 3) * 255 // 31 for v in c)          # the GBA has 5 bits per channel


class Font:
    def __init__(self):
        self.img = np.array(Image.open(os.path.join(ROOT, 'graphics/fonts/latin_normal.png')).convert('P'))
        src = open(os.path.join(ROOT, 'src/fonts.c')).read()
        body = src[src.index('gFontNormalLatinGlyphWidths[]'):]
        self.widths = [int(v) for v in re.findall(r'\d+', body[body.index('{'):body.index('}')])]
        self.code = {}
        for line in open(os.path.join(ROOT, 'charmap.txt'), encoding='utf-8'):
            m = re.match(r"^'(.)'\s*=\s*([0-9A-F]{2})\s*$", line.strip())
            if m: self.code.setdefault(m.group(1), int(m.group(2), 16))
        cell = lambda ch: self.img[self.code[ch] // 16 * 16:self.code[ch] // 16 * 16 + 16, self.code[ch] % 16 * 16:self.code[ch] % 16 * 16 + 16]
        vals, counts = np.unique(self.img, return_counts=True)
        a = cell('A'); av, ac = np.unique(a, return_counts=True)
        self.bg = {int(v) for v in av[np.argsort(-ac)][:2]}                    # sheet filler and the glyph's paper
        ink = [int(v) for v in av if int(v) not in self.bg]              # the stroke, and its shadow down and to the right
        self.fg = min(ink, key=lambda v: sum(c.mean() for c in np.nonzero(a == v)))

    def draw(self, im, x, y, text, color, shadow=None):
        px = im.load()
        for ch in text:
            c = self.code.get(ch, 0)
            g = self.img[c // 16 * 16:c // 16 * 16 + 16, c % 16 * 16:c % 16 * 16 + 16]
            for r in range(16):
                for k in range(16):
                    v = g[r, k]
                    if int(v) in self.bg: continue
                    col = color if v == self.fg else shadow
                    if col and 0 <= x + k < im.size[0] and 0 <= y + r < im.size[1]: px[x + k, y + r] = col
            x += self.widths[c]
        return x

    def width(self, text): return sum(self.widths[self.code.get(ch, 0)] for ch in text)


FONT = Font()
SKY, MIST, FLOOR = (96, 176, 232), (232, 246, 255), (200, 232, 216)
INK, SOFT, ACCENT, ACCENT2 = q((40, 48, 72)), q((176, 192, 208)), q((48, 120, 216)), q((240, 88, 104))
WHITE = (255, 255, 255)


def sprite(path, scale=1):
    im = Image.open(os.path.join(ROOT, path)).convert('RGBA')
    a = np.array(im); bg = a[0, 0].copy()
    a[(a[..., :3] == bg[:3]).all(-1)] = 0                      # index 0 is transparent
    im = Image.fromarray(a)
    return im.resize((im.size[0] * scale, im.size[1] * scale), Image.NEAREST)


def stage(ring=(150, 62, 74)):
    """Sky that fades to white (one color per screen line, set in the HBlank
    interrupt), light bands and a ring (a background layer blended at 25%)."""
    a = np.zeros((H, W, 3), float)
    for y in range(H):
        t = y / (H - 1)
        c = np.array(SKY) + (np.array(MIST) - np.array(SKY)) * min(1, t / 0.62) if t < 0.62 else \
            np.array(MIST) + (np.array(FLOOR) - np.array(MIST)) * ((t - 0.62) / 0.38)
        a[y] = c
    glow = np.zeros((H, W), float)
    yy, xx = np.mgrid[0:H, 0:W]
    for off, wd in ((40, 26), (118, 12), (190, 34)):
        d = (xx + yy * 0.9) - off - 60
        glow[(d > 0) & (d < wd)] = 1
    cx, cy, r = ring
    rr = np.hypot(xx - cx, yy - cy)
    glow[(rr > r - 5) & (rr < r)] = 1
    glow[(rr < r) & (abs(yy - cy) < 3)] = 1
    glow[(rr < 14) & (rr > 9)] = 1
    a += glow[..., None] * (255 - a) * 0.25
    return Image.fromarray(((a.astype(int) >> 3) * 255 // 31).astype(np.uint8)).convert('RGBA')


def panel(im, box, fill=WHITE, outline=None, alpha=235, radius=6, width=2):
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius, fill=fill + (alpha,), outline=(outline + (255,)) if outline else None, width=width)
    im.alpha_composite(layer)


def shadow(im, cx, cy, rx, ry):
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(40, 72, 96, 70))
    im.alpha_composite(layer)


def textbox(im, speaker, lines):
    panel(im, (8, 112, 231, 153), outline=None)
    ImageDraw.Draw(im).rectangle([14, 150, 225, 151], fill=ACCENT)
    if speaker:
        w = FONT.width(speaker) + 14
        panel(im, (14, 100, 14 + w, 116), fill=ACCENT, alpha=255, radius=7)
        FONT.draw(im, 21, 100, speaker, WHITE)
    for i, line in enumerate(lines): FONT.draw(im, 18, 118 + i * 15, line, INK, SOFT)
    d = ImageDraw.Draw(im); d.polygon([(216, 142), (224, 142), (220, 147)], fill=ACCENT2)


def scene_greeting():
    im = stage()
    shadow(im, 150, 126, 46, 8)
    im.alpha_composite(sprite('graphics/birch_speech/birch.png', 2), (86, 2))
    textbox(im, 'PROF. BIRCH', ['Hi! Sorry to keep you waiting!', 'Welcome to the world of POKéMON!'])
    return im


def scene_gender(selected=0):
    im = stage(ring=(120, 70, 96))
    panel(im, (40, 6, 199, 26), alpha=235, radius=9)
    t = 'Are you a boy? Or are you a girl?'
    FONT.draw(im, 120 - FONT.width(t) // 2, 8, t, INK, SOFT)
    for i, (label, pic, x) in enumerate((('BOY', 'brendan', 28), ('GIRL', 'may', 130))):
        on = i == selected
        y = 34 if on else 40
        panel(im, (x, y, x + 82, y + 104), outline=ACCENT if on else None, alpha=250 if on else 150, radius=8, width=3)
        s = sprite(f'graphics/trainers/front_pics/{pic}.png')
        if not on: s.putalpha(s.getchannel('A').point(lambda v: v * 150 // 255))
        im.alpha_composite(s, (x + 9, y + 8))
        col = ACCENT if on else q((120, 136, 152))
        FONT.draw(im, x + 41 - FONT.width(label) // 2, y + 80, label, col)
        if on: ImageDraw.Draw(im).polygon([(x + 35, y - 8), (x + 47, y - 8), (x + 41, y - 2)], fill=ACCENT2)
    return im


def scene_name():
    im = stage(ring=(60, 70, 70))
    shadow(im, 60, 100, 30, 6)
    im.alpha_composite(sprite('graphics/trainers/front_pics/brendan.png'), (28, 32))
    panel(im, (104, 22, 228, 62), radius=8)
    FONT.draw(im, 112, 23, 'Your name', ACCENT)
    name = 'JOAQUIN'
    for i in range(7):
        x = 114 + i * 15
        ImageDraw.Draw(im).rectangle([x, 56, x + 11, 57], fill=ACCENT if i < len(name) else SOFT)
        if i < len(name): FONT.draw(im, x + 2, 39, name[i], INK, SOFT)
    textbox(im, 'PROF. BIRCH', ['So it\'s JOAQUIN?', ''])
    panel(im, (176, 68, 228, 108), outline=ACCENT, radius=6)
    FONT.draw(im, 196, 72, 'YES', INK, SOFT); FONT.draw(im, 196, 88, 'NO', INK, SOFT)
    ImageDraw.Draw(im).polygon([(184, 76), (184, 84), (190, 80)], fill=ACCENT2)
    return im


def scene_sendoff():
    im = stage(ring=(120, 66, 60))
    a = np.array(im).astype(float); yy, xx = np.mgrid[0:H, 0:W]
    g = np.clip(1 - np.hypot(xx - 120, yy - 66) / 110, 0, 1) ** 2
    a[..., :3] += g[..., None] * (255 - a[..., :3]) * 0.85
    im = Image.fromarray(((a[..., :3].astype(int) >> 3) * 255 // 31).astype(np.uint8)).convert('RGBA')
    shadow(im, 120, 106, 26, 5)
    im.alpha_composite(sprite('graphics/trainers/front_pics/brendan.png'), (88, 38))
    textbox(im, 'PROF. BIRCH', ['Your very own adventure is about', 'to unfold. Take courage, and go!'])
    return im


os.makedirs(OUT, exist_ok=True)
frames = [('1_saludo', scene_greeting()), ('2_genero', scene_gender(0)), ('3_nombre', scene_name()), ('4_despedida', scene_sendoff())]
sheet = Image.new('RGB', (W * 2 * 2 + 18, H * 2 * 2 + 18), (24, 24, 32))
for i, (name, im) in enumerate(frames):
    im.convert('RGB').save(os.path.join(OUT, name + '.png'))
    sheet.paste(im.convert('RGB').resize((W * 2, H * 2), Image.NEAREST), (6 + (i % 2) * (W * 2 + 6), 6 + (i // 2) * (H * 2 + 6)))
sheet.save(os.path.join(OUT, 'intro_preview.png'))
