#!/usr/bin/env python3
"""Sketch of the evolution scene after Omega Ruby and Alpha Sapphire's (Noom, 28 Dec 2026: "quiero un fondo y animacion como la de
omega ruby y safiro alfa"). Reference: Bulbapedia's Evolution_ORAS.png: a dark blue room lit in cyan, a round pad of rings under the
Pokemon, a dome of light around it, cyan flecks rising, and the Pokemon as a white shape.
-> previews/menu/evolucion_boceto.png
"""
import os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import challenge_mock as C
from challenge_mock import t, lines, sheet, W

CX, CY = 120, 92          # where the Pokemon stands: the pad's centre

def room(glow=1.0):
    """the ground: navy at the edges, cyan toward the middle, in bands as a 16-color palette gives them"""
    y, x = np.mgrid[0:160, 0:240]; d = np.hypot((x - CX) / 150.0, (y - 70) / 95.0)
    v = np.clip(1 - d, 0, 1) ** 1.5 * glow; v = np.round(v * 9) / 9
    a = np.zeros((160, 240, 3)); a[..., 0] = 4 + 20 * v; a[..., 1] = 14 + 150 * v; a[..., 2] = 48 + 190 * v
    return Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGB').convert('RGBA')
def beams(im, k=1.0):
    """the dome: upright bars of light, brighter near the Pokemon"""
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for bx, w, al in ((40, 10, 40), (64, 6, 60), (88, 14, 50), (150, 12, 50), (176, 6, 60), (198, 10, 40)):
        d.rectangle((bx, 0, bx + w, 118), fill=(120, 232, 255, int(al * k)))
    d.arc((CX - 92, -40, CX + 92, 200), 180, 360, fill=(150, 240, 255, int(120 * k)), width=2); im.alpha_composite(o)
def pad(im, lit=0):
    """the round pad: rings of grey metal seen from above, the inner ones lit"""
    d = ImageDraw.Draw(im)
    for rx, ry, col in ((78, 21, (30, 52, 84)), (74, 19, (112, 132, 152)), (62, 16, (60, 84, 112)), (58, 14, (150, 170, 186)), (44, 11, (70, 98, 126)),
                        (40, 9, (176, 200, 212) if not lit else (200, 248, 255)), (24, 6, (96, 128, 152)), (20, 4, (210, 236, 244) if not lit else (255, 255, 255))):
        d.ellipse((CX - rx, CY + 22 - ry, CX + rx, CY + 22 + ry), fill=col)
def flecks(im, n, seed, big=False):
    """cyan ovals going up, as sprites of 8x8 and 16x8"""
    r = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(n):
        x = r.randrange(4, 236); y = r.randrange(2, 138); w = r.choice((3, 4, 6, 8) if big else (2, 3, 4)); h = max(2, w // 2 + r.choice((0, 1)))
        d.ellipse((x, y, x + w, y + h), fill=r.choice(((64, 224, 255), (140, 240, 255), (40, 180, 240))))
def front(name):
    g = Image.open('graphics/pokemon/%s/anim_front.png' % name).convert('RGBA').crop((0, 0, 64, 64)); a = np.asarray(g).copy(); bgc = a[0, 0, :3].copy()
    a[(a[..., :3] == bgc).all(-1), 3] = 0; return Image.fromarray(a, 'RGBA')
def white(g):
    a = np.asarray(g).copy(); a[a[..., 3] > 0, :3] = 255; return Image.fromarray(a, 'RGBA')
def band(im, words):
    """the map's message band, the one every screen uses"""
    a = np.asarray(im).copy().astype(float); a[116:160, :, :3] = a[116:160, :, :3] * 3 / 16 + np.array((8, 8, 16)); im = Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA')
    d = ImageDraw.Draw(im); d.line((0, 118, 239, 118), fill=W); d.line((0, 157, 239, 157), fill=W); lines(im, 16, 121, words, f='narrow', limit=216, pitch=16); return im
def put(im, g, scale=1.0):
    if scale != 1.0: g = g.resize((max(1, int(64 * scale)), max(1, int(64 * scale))), 0)
    im.alpha_composite(g, (CX - g.width // 2, CY + 24 - g.height + (g.height - 64 * scale > 0) * 0 - 2))

def s1():
    im = room(.55); pad(im); put(im, front('mudkip')); return band(im, ['¡Anda!', '¡Mudkip está evolucionando!'])
def s2():
    im = room(.8); beams(im, .6); pad(im, 1); flecks(im, 26, 3); put(im, front('mudkip')); return band(im, ['¡Anda!', '¡Mudkip está evolucionando!'])
def s3():
    im = room(1.0); beams(im, 1); pad(im, 1); flecks(im, 60, 7, True); put(im, white(front('mudkip'))); return im
def s4():
    im = room(1.0); beams(im, 1); pad(im, 1); flecks(im, 70, 11, True); put(im, white(front('marshtomp')), .8); return im
def s5():
    im = room(1.0); o = Image.new('RGBA', im.size, (255, 255, 255, 190)); im.alpha_composite(o); put(im, white(front('marshtomp'))); return im
def s6():
    im = room(.7); beams(im, .4); pad(im, 1); flecks(im, 14, 5); put(im, front('marshtomp')); return band(im, ['¡Enhorabuena! ¡Tu Mudkip', 'evolucionó a Marshtomp!'])

if __name__ == '__main__':
    sheet('evolucion', [('1. Empieza: sala oscura, la base apagada', s1()), ('2. La base se enciende, suben motas', s2()),
                        ('3. Silueta blanca, cúpula de luz', s3()), ('4. La silueta cambia de forma', s4()),
                        ('5. Destello', s5()), ('6. Evolucionó: la sala se calma', s6())])
