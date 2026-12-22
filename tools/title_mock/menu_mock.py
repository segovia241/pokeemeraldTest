#!/usr/bin/env python3
"""Pictures of the planned main menu (240x160), in the style of the title film:
the film's scene, dimmed and out of focus, behind panels of dark glass with an
emerald edge; the game's own font. Two states: with a saved game and without.
Usage: menu_mock.py <pokeemerald dir> <a frame of the film (png)> <out dir> [trainer frames.png]"""
import sys, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT, FRAME, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
HERO = sys.argv[4] if len(sys.argv) > 4 else None     # a trainer's frames.png from Tessera (addons/tessera_pokebw2/battle/trainers/front)
W, H = 240, 160


class Font:
    def __init__(self, name='latin_normal', table='gFontNormalLatinGlyphWidths'):
        self.img = np.array(Image.open(os.path.join(ROOT, f'graphics/fonts/{name}.png')).convert('P'))
        src = open(os.path.join(ROOT, 'src/fonts.c')).read(); body = src[src.index(table + '[]'):]
        self.widths = [int(v) for v in re.findall(r'\d+', body[body.index('{'):body.index('}')])]
        self.code = {}
        for line in open(os.path.join(ROOT, 'charmap.txt'), encoding='utf-8'):
            m = re.match(r"^'(.)'\s*=\s*([0-9A-F]{2})\s*$", line.strip())
            if m: self.code.setdefault(m.group(1), int(m.group(2), 16))
        a = self.cell('A'); av, ac = np.unique(a, return_counts=True)
        self.bg = {int(v) for v in av[np.argsort(-ac)][:2]}
        ink = [int(v) for v in av if int(v) not in self.bg]              # the stroke, and its shadow down and to the right
        self.fg = min(ink, key=lambda v: sum(c.mean() for c in np.nonzero(a == v)))

    def cell(self, ch):
        c = self.code.get(ch, 0); return self.img[c // 16 * 16:c // 16 * 16 + 16, c % 16 * 16:c % 16 * 16 + 16]

    def draw(self, im, x, y, text, color, shadow=None):
        px = im.load()
        for ch in text:
            g = self.cell(ch)
            for r in range(16):
                for k in range(16):
                    v = int(g[r, k])
                    if v in self.bg: continue
                    col = color if v == self.fg else shadow
                    if col and 0 <= x + k < W and 0 <= y + r < H: px[x + k, y + r] = col + (255,)
            x += self.widths[self.code.get(ch, 0)]
        return x

    def width(self, text): return sum(self.widths[self.code.get(ch, 0)] for ch in text)


F = Font()
# Palettes, neutral like Black 2 / White 2: greys with one cool accent.
THEMES = {
    'negro': dict(tint=(0.42, 0.44, 0.48), sel_fill=(44, 48, 58, 235), sel_edge=(96, 200, 255), bar=(96, 200, 255),
                  fill=(16, 18, 24, 175), edge=(84, 90, 104), text=(245, 247, 250), text_sh=(20, 24, 32),
                  dim=(132, 138, 150), dim_sh=(8, 10, 14), key=(150, 205, 240), foot=(170, 176, 188), badge=(255, 214, 90), badge_off=(58, 62, 72)),
    'blanco': dict(tint=(1.25, 1.27, 1.30), lift=118, sel_fill=(255, 255, 255, 245), sel_edge=(40, 130, 220), bar=(40, 130, 220),
                   fill=(236, 238, 242, 200), edge=(170, 176, 188), text=(34, 38, 48), text_sh=(196, 202, 212),
                   dim=(128, 134, 146), dim_sh=(214, 218, 226), key=(40, 120, 200), foot=(70, 76, 90), badge=(236, 168, 20), badge_off=(196, 200, 208)),
}
THEMES['grafito'] = dict(THEMES['negro'], keep=0.45, sel_edge=(110, 240, 190), bar=(110, 240, 190), key=(120, 220, 180),
                         sel_fill=(40, 46, 50, 235), fill=(14, 18, 20, 175), edge=(80, 92, 92))
T = THEMES['negro']


def backdrop():
    im = Image.open(FRAME).convert('L').resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))   # no color: a neutral scene
    g = np.asarray(im).astype(float)
    yy = np.mgrid[0:H, 0:W][0]
    g = g * (0.75 + 0.25 * (1 - np.abs(yy - 80) / 80)) + T.get('lift', 0)
    a = np.stack([g * k for k in T['tint']], -1)
    if T.get('keep'):                               # let some of the title's own color through
        c = np.asarray(Image.open(FRAME).convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))).astype(float)
        a = a * (1 - T['keep']) + c * 0.5 * T['keep']
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')


def card(im, box, selected):
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    if selected:
        glow = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow).rounded_rectangle([box[0] - 2, box[1] - 2, box[2] + 2, box[3] + 2], 7, outline=T['sel_edge'] + (130,), width=3)
        im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(2)))
        d.rounded_rectangle(box, 6, fill=T['sel_fill'], outline=T['sel_edge'] + (255,), width=1)
        d.rectangle([box[0] + 3, box[1] + 5, box[0] + 4, box[3] - 5], fill=T['bar'] + (255,))
    else:
        d.rounded_rectangle(box, 6, fill=T['fill'], outline=T['edge'] + (220,), width=1)
    im.alpha_composite(layer)


def label(im, x, y, text, selected):
    F.draw(im, x, y, text, T['text'] if selected else T['dim'], T['text_sh'] if selected else T['dim_sh'])


def footer(im):
    t = 'A  OK      B  BACK'
    F.draw(im, W - 12 - F.width(t), 142, t, T['foot'], None)


def with_save(sel=0):
    im = backdrop()
    card(im, (14, 8, 225, 78), sel == 0)
    label(im, 26, 11, 'CONTINUE', sel == 0)
    ImageDraw.Draw(im).line([26, 28, 213, 28], fill=(T['sel_edge'] if sel == 0 else T['edge']) + (255,))
    for i, (k, v) in enumerate((('PLAYER', 'JOAQUIN'), ('TIME', '12:34'), ('POKéDEX', '23'), ('BADGES', ''))):
        x, y = 26 + (i % 2) * 98, 31 + (i // 2) * 21
        F.draw(im, x, y, k, T['key'] if sel == 0 else T['dim'], None)
        if v: F.draw(im, x + 46, y, v, T['text'] if sel == 0 else T['dim'], T['text_sh'] if sel == 0 else T['dim_sh'])
    d = ImageDraw.Draw(im)
    for b in range(8):                              # badges as small gems: won ones lit
        x = 26 + 98 + 46 + b * 6; y = 31 + 21 + 5
        d.polygon([(x + 2, y), (x + 4, y + 3), (x + 2, y + 6), (x, y + 3)], fill=(T['badge'] if b < 2 else T['badge_off']) + (255,))
    card(im, (14, 84, 225, 106), sel == 1); label(im, 26, 87, 'NEW GAME', sel == 1)
    card(im, (14, 112, 225, 134), sel == 2); label(im, 26, 115, 'OPTION', sel == 2)
    footer(im)
    return im


def without_save(sel=0):
    im = backdrop()
    card(im, (40, 40, 199, 68), sel == 0); label(im, 54, 46, 'NEW GAME', sel == 0)
    card(im, (40, 78, 199, 106), sel == 1); label(im, 54, 84, 'OPTION', sel == 1)
    footer(im)
    return im


def console(im):
    a = np.asarray(im.convert('RGB')).astype(int)
    return Image.fromarray(((a >> 3) * 255 // 31).astype(np.uint8))


os.makedirs(OUT, exist_ok=True)
def keyed(path, box=None):
    im = Image.open(os.path.join(ROOT, path)).convert('RGBA')
    if box: im = im.crop(box)
    a = np.array(im); a[(a[..., :3] == a[0, 0][:3]).all(-1)] = 0
    return Image.fromarray(a)


def small_text(im, x, y, text, color):
    return SMALL.draw(im, x, y, text, color, None)


def dimmed(sprite, k):
    a = np.array(sprite).astype(float); a[..., :3] *= k; return Image.fromarray(a.astype(np.uint8))


TEAM = [('grovyle', 18), ('taillow', 15), ('ralts', 14), ('marill', 13), ('aron', 12), ('wingull', 12)]


def with_team(sel=0, team=TEAM):
    """With a saved game: the player on the left, the team on the right, the choices below the team."""
    im = backdrop()
    on = sel == 0
    # the player
    card(im, (8, 8, 100, 151), on)
    if HERO:                                        # the Black 2 / White 2 protagonist of Tessera: his standing pose
        hero = Image.open(HERO).convert('RGBA').crop((37, 0, 73, 70))
        im.alpha_composite(hero if on else dimmed(hero, 0.55), (36, 11))
    else:
        hero = keyed('graphics/trainers/front_pics/brendan.png')
        im.alpha_composite(hero if on else dimmed(hero, 0.55), (22, 12))
    name = 'JOAQUIN'
    F.draw(im, 54 - F.width(name) // 2, 81, name, T['text'] if on else T['dim'], T['text_sh'] if on else T['dim_sh'])
    ImageDraw.Draw(im).line([18, 98, 90, 98], fill=(T['sel_edge'] if on else T['edge']) + (255,))
    for i, (k, v) in enumerate((('TIME', '12:34'), ('POKéDEX', '23'))):
        F.draw(im, 18, 100 + i * 15, k, T['key'] if on else T['dim'], None)
        F.draw(im, 90 - F.width(v), 100 + i * 15, v, T['text'] if on else T['dim'], None)
    d = ImageDraw.Draw(im)
    for b in range(8):
        x = 20 + b * 9; y = 135
        d.polygon([(x + 3, y), (x + 6, y + 5), (x + 3, y + 10), (x, y + 5)], fill=(T['badge'] if b < 2 else T['badge_off']) + (255,))
    # the team: six places, empty ones stay as outlines
    card(im, (106, 8, 232, 88), on)
    for i in range(6):
        x, y = 112 + (i % 3) * 40, 12 + (i // 3) * 38
        if i < len(team):
            sp, lv = team[i]
            icon = keyed(f'graphics/pokemon/{sp}/icon.png', (0, 0, 32, 32))
            im.alpha_composite(icon if on else dimmed(icon, 0.55), (x + 2, y - 2))
            t = f'Lv{lv}'
            F.draw(im, x + 18 - F.width(t) // 2, y + 22, t, T['text'] if on else T['dim'], None)
        else:
            d.ellipse([x + 10, y + 8, x + 26, y + 24], outline=T['edge'] + (255,))
    # the choices
    for i, text in enumerate(('CONTINUE', 'NEW GAME', 'OPTION')):
        y = 92 + i * 20
        card(im, (106, y, 232, y + 18), sel == i); label(im, 118, y + 1, text, sel == i)
    return im


title = Image.open(FRAME).convert('RGB').resize((W, H), Image.LANCZOS)
T = THEMES['negro'] = dict(THEMES['negro'], keep=0.5)
sheet = Image.new('RGB', (3 * (W * 2 + 8) + 8, H * 2 + 16), (16, 16, 24))
for i, im in enumerate((title, console(with_team(0)), console(with_team(1, TEAM[:3])))):
    sheet.paste(im.resize((W * 2, H * 2), Image.NEAREST), (8 + i * (W * 2 + 8), 8))
sheet.save(os.path.join(OUT, 'menu_equipo_preview.png'))
console(with_team(0)).resize((W * 4, H * 4), Image.NEAREST).save(os.path.join(OUT, 'menu_equipo_grande.png'))
