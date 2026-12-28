#!/usr/bin/env python3
"""Sketches of a title screen with Dialga on the cover (Noom, 28 Dec 2026: "vamos a cambiar el title screen ... con dialga como legendario
de portada"; the project turns from a remake of Hoenn to one of Sinnoh).

Dialga here is the front sprite the project already has (graphics/pokemon/dialga), enlarged; no artwork from outside. The scenery (pillars,
rings, rays) is drawn by this script. The logo is the game's own (graphics/title_screen/pokemon_logo.png).
-> previews/menu/titulo_dialga_boceto.png
"""
import os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import challenge_mock as C
from challenge_mock import t, sheet, W

def dialga(scale, tint=None, rim=None):
    g = Image.open('graphics/pokemon/dialga/anim_front.png').convert('RGBA').crop((0, 0, 64, 64)); a = np.asarray(g).copy(); bg = a[0, 0, :3].copy()
    a[(a[..., :3] == bg).all(-1), 3] = 0; m_ = a[..., 3] > 0
    if tint is not None: a[m_, :3] = tint
    g = Image.fromarray(a, 'RGBA').resize((int(64 * scale), int(64 * scale)), 0)
    if rim:
        b = np.asarray(g); mm = b[..., 3] > 0; e = np.zeros_like(mm)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): e |= np.roll(mm, (dy, dx), (0, 1))
        o = np.zeros(b.shape, np.uint8); o[e & ~mm] = rim + (255,); o = Image.fromarray(o, 'RGBA'); o.alpha_composite(g); g = o
    return g
def logo(w=120):
    g = Image.open('graphics/title_screen/pokemon_logo.png').convert('RGBA'); a = np.asarray(g).copy(); bg = a[0, 0, :3].copy(); a[(a[..., :3] == bg).all(-1), 3] = 0
    g = Image.fromarray(a, 'RGBA'); box = g.getbbox(); g = g.crop(box); return g.resize((w, max(1, g.height * w // g.width)), Image.LANCZOS)
def sky(top, bottom, glow=None, gc=(120, 200, 255), bands=18):
    y, x = np.mgrid[0:160, 0:240]; k = np.round(y / 159 * bands) / bands; a = np.zeros((160, 240, 3))
    for i in range(3): a[..., i] = top[i] + (bottom[i] - top[i]) * k
    if glow:
        d = np.hypot((x - glow[0]) / glow[2], (y - glow[1]) / glow[2]); v = np.round(np.clip(1 - d, 0, 1) ** 1.6 * 10) / 10
        for i in range(3): a[..., i] += (gc[i] - a[..., i]) * v
    return Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGB').convert('RGBA')
def stars(im, n, seed, ymax=120):
    r = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(n): x = r.randrange(240); y = r.randrange(ymax); d.point((x, y), fill=r.choice(((255, 255, 255), (170, 200, 255), (120, 150, 220))))
def rings(im, cx, cy, radii, col, squash=1.0, ticks=0):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for r_, al in radii: d.ellipse((cx - r_, cy - r_ * squash, cx + r_, cy + r_ * squash), outline=col + (al,))
    for k in range(ticks):
        a = k * 2 * math.pi / ticks; r0, r1 = radii[0][0] - 4, radii[0][0]
        d.line((cx + r0 * math.cos(a), cy + r0 * squash * math.sin(a), cx + r1 * math.cos(a), cy + r1 * squash * math.sin(a)), fill=col + (220,))
    im.alpha_composite(o)
def rays(im, cx, cy, n, col, length=260):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for k in range(n):
        a = k * 2 * math.pi / n + .2; w = .05 if k % 2 else .025
        d.polygon([(cx, cy), (cx + length * math.cos(a - w), cy + length * math.sin(a - w)), (cx + length * math.cos(a + w), cy + length * math.sin(a + w))], fill=col)
    im.alpha_composite(o)
def pillars(im, xs, base, col, light):
    d = ImageDraw.Draw(im)
    for x, w, h in xs:
        d.rectangle((x, base - h, x + w, base), fill=col); d.rectangle((x, base - h, x + 1, base), fill=light); d.rectangle((x - 2, base - h - 3, x + w + 2, base - h), fill=light)
        d.polygon([(x + w // 2 - 3, base - h - 3), (x + w + 2, base - h - 3), (x + w + 2, base - h - 9)], fill=col)
def press(im, y=140, col=W): t(im, 120, y, 'PULSA START', col, at='c')
def version(im, x, y, col=(200, 226, 255)): t(im, x, y, 'Edición Kuronia', col, at='c')

def a1():   # the legend whole, at the right, over a disc of light; the logo at the left
    im = sky((6, 10, 34), (20, 44, 96), (168, 78, 96)); stars(im, 60, 1); rings(im, 168, 78, ((70, 200), (58, 120), (86, 90)), (150, 210, 255), ticks=12)
    g = dialga(2, rim=(170, 226, 255)); im.alpha_composite(g, (168 - 64, 78 - 64)); im.alpha_composite(logo(104), (8, 14)); version(im, 60, 56); press(im); return im
def a2():   # its shape in shadow before the light, the gem of its chest lit: the eclipse of the old title, with the legend in it
    im = sky((2, 4, 16), (10, 22, 60), (120, 84, 78), (190, 230, 255)); stars(im, 40, 2, 60); rays(im, 120, 84, 14, (150, 210, 255, 34))
    g = dialga(2, tint=(6, 8, 20), rim=(120, 200, 255)); im.alpha_composite(g, (120 - 64, 92 - 64)); d = ImageDraw.Draw(im); d.ellipse((116, 98, 124, 106), fill=(140, 230, 255)); d.ellipse((118, 100, 122, 104), fill=W)
    im.alpha_composite(logo(112), (64, 6)); version(im, 120, 46); press(im, 144); return im
def a3():   # on the summit, between broken pillars, rings of time behind it
    im = sky((14, 20, 60), (92, 120, 190), (120, 70, 110), (220, 236, 255)); stars(im, 30, 3, 50); rings(im, 120, 70, ((54, 230), (66, 150), (80, 100), (96, 70)), (235, 245, 255), ticks=24)
    pillars(im, ((14, 12, 84), (40, 10, 56), (190, 10, 62), (214, 12, 92)), 132, (52, 62, 110), (150, 170, 220)); d = ImageDraw.Draw(im); d.rectangle((0, 132, 239, 159), fill=(30, 36, 76)); d.line((0, 132, 239, 132), fill=(150, 170, 220))
    g = dialga(1.5, rim=(20, 26, 60)); im.alpha_composite(g, (120 - 48, 132 - 92)); im.alpha_composite(logo(96), (72, 4)); version(im, 120, 38, (235, 245, 255)); press(im, 144); return im
def a4():   # close: head and chest, three times its size, filling the right half
    im = sky((4, 8, 30), (16, 40, 92), (190, 70, 120)); rays(im, 200, 60, 18, (120, 190, 255, 26)); stars(im, 40, 4)
    g = dialga(3, rim=(170, 226, 255)); im.alpha_composite(g.crop((0, 0, 150, 160)), (96, 0)); o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for x in range(110): d.line((x, 0, x, 159), fill=(4, 8, 30, max(0, 230 - x * 2)))
    im.alpha_composite(o); im.alpha_composite(logo(108), (6, 30)); version(im, 60, 74); t(im, 60, 126, 'PULSA START', W, at='c'); return im

if __name__ == '__main__':
    sheet('titulo_dialga', [('1. Entero, sobre un disco de luz', a1()), ('2. En sombra ante la luz, la gema encendida', a2()),
                            ('3. En la cima, entre columnas, con aros', a3()), ('4. De cerca, al triple de tamaño', a4())])
