#!/usr/bin/env python3
"""Storyboard of the trade animation after Omega Ruby and Alpha Sapphire's, on our evolution room (Noom, 28 Dec 2026: "hacer una animacion de
intercambio con mismo fondo de evolucion ... busca todas las imagenes que puedas de ORAS y recrea el intercambio").
References: thumbnails of videos, in order in /tmp/out/intercambio_roza_referencia.png. What they show: the Pokemon with "Sending ... Good-bye!";
a Poke Ball among four-pointed stars on a ground that goes from blue above to black below; a white shape in a swirl of stars; the Pokemon inside
a white halo with golden rays and a ring of golden lights; the Pokemon received, among stars. Nothing was found of the two balls crossing.
-> previews/menu/intercambio_roza_boceto.png
"""
import os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evolution_mock as E
from evolution_mock import CX, CY, stage, aurora, shape, shape_at, front, white, half_white, band, stars
from challenge_mock import sheet

GOLD = (255, 214, 110)

def space():
    """the journey's ground, as the capture has it: blue above, black below"""
    y, x = np.mgrid[0:160, 0:240]; v = np.clip(1 - y / 150.0, 0, 1) ** 1.6; v = np.round(v * 11) / 11
    a = np.zeros((160, 240, 3)); a[..., 0] = 4 + 60 * v; a[..., 1] = 8 + 120 * v; a[..., 2] = 24 + 190 * v
    return Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGB').convert('RGBA')
def ball(im, x, y, r=14, top=(232, 56, 48)):
    d = ImageDraw.Draw(im); d.ellipse((x - r, y - r, x + r, y + r), fill=(244, 244, 248), outline=(24, 24, 32))
    d.pieslice((x - r, y - r, x + r, y + r), 180, 360, fill=top, outline=(24, 24, 32)); d.line((x - r, y, x + r, y), fill=(24, 24, 32), width=2)
    b = max(2, r // 3); d.ellipse((x - b, y - b, x + b, y + b), fill=(248, 248, 252), outline=(24, 24, 32)); d.arc((x - r + 3, y - r + 3, x + r - 3, y + r - 3), 200, 250, fill=(255, 190, 180))
def cluster(im, x, y, n, seed, spread=26):
    """four-pointed stars around the ball"""
    r = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(n):
        t = r.uniform(0, 6.283); q = r.uniform(.55, 1) * spread; sx = int(x + q * math.cos(t)); sy = int(y + q * 1.2 * math.sin(t)); a = r.choice((2, 3, 5))
        d.line((sx - a, sy, sx + a, sy), fill=(255, 255, 255)); d.line((sx, sy - a, sx, sy + a), fill=(255, 255, 255)); d.point((sx, sy), fill=(200, 240, 255))
def falling(im, n, seed):
    """stars left behind: short upright strokes"""
    r = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(n):
        x = r.randrange(4, 236); y = r.randrange(0, 150); l = r.choice((3, 5, 9)); d.line((x, y, x, y + l), fill=r.choice(((120, 200, 255), (200, 236, 255), (60, 150, 230))))
def rays(im, x, y, n, seed, length=150, al=200):
    r = random.Random(seed); o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for k in range(n):
        t = k * 6.283 / n + r.uniform(-.2, .2); w = r.choice((2, 3, 5)); d.line((x + 12 * math.cos(t), y + 12 * math.sin(t), x + length * math.cos(t), y + length * math.sin(t)), fill=GOLD + (al,), width=w)
    im.alpha_composite(o)
def beads(im, x, y, rx, ry, n):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.ellipse((x - rx, y - ry, x + rx, y + ry), outline=(255, 200, 120, 120))
    for k in range(n):
        t = k * 6.283 / n + .3; bx = x + rx * math.cos(t); by = y + ry * math.sin(t)
        d.ellipse((bx - 5, by - 5, bx + 5, by + 5), fill=(255, 220, 140, 110)); d.ellipse((bx - 2, by - 2, bx + 2, by + 2), fill=(255, 250, 220, 255))
    im.alpha_composite(o)
def halo(im, x, y, r):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for q, al in ((r, 70), (r * 3 // 4, 120), (r // 2, 210)): d.ellipse((x - q, y - q, x + q, y + q), fill=(230, 244, 255, al))
    im.alpha_composite(o)

GIVE, GET = 'ralts', 'seedot'
def p1(): im = stage(.5, 0, 0, 1, 0); aurora(im, .7); shape(im, front(GIVE), 1); return band(im, ['Ralts se enviará a Kobe.', '¡Adiós, Ralts!'])
def p2(): im = stage(.85, .6, 30, 3); aurora(im); shape(im, white(front(GIVE)), .5, 22); stars(im, 7, 2); return im
def p3(): im = stage(.85, .6, 30, 4); aurora(im); ball(im, CX, 44); cluster(im, CX, 44, 9, 5); return im
def p4(): im = space(); falling(im, 34, 1); ball(im, CX, 78); cluster(im, CX, 78, 12, 7); return im
def p5(): im = space(); falling(im, 40, 2); rays(im, CX, 80, 12, 4, al=150); beads(im, CX, 80, 96, 60, 12); ball(im, CX - 34, 62, 11); ball(im, CX + 34, 98, 11, top=(232, 56, 48)); cluster(im, CX, 80, 8, 9, 18); return im
def p6(): im = space(); falling(im, 34, 3); ball(im, CX, 104); cluster(im, CX, 104, 12, 11); return im
def p7(): im = stage(.85, .6, 30, 6); aurora(im); ball(im, CX, CY + 6); cluster(im, CX, CY + 2, 12, 13, 34); return im
def p8():
    im = stage(.6, .3, 0, 7); im.alpha_composite(Image.new('RGBA', im.size, (0, 6, 30, 150))); rays(im, CX, CY - 8, 12, 8); beads(im, CX, CY - 8, 100, 62, 12)
    halo(im, CX, CY - 8, 46); shape(im, half_white(front(GET), .35), 1); return im
def p9(): im = stage(.85, .6, 26, 9); aurora(im); shape(im, front(GET), 1); stars(im, 8, 6); return band(im, ['Kobe envía a Dots.'])
def p10(): im = stage(.72, .4, 14, 5); aurora(im, .8); shape(im, front(GET), 1); return band(im, ['¡Cuida bien de Dots!'])

if __name__ == '__main__':
    sheet('intercambio_roza', [('1. Despedida, en la sala de evolución', p1()), ('2. Se vuelve luz y se recoge', p2()),
                               ('3. La Poké Ball sube entre estrellas', p3()), ('4. El viaje: azul arriba, negro abajo', p4()),
                               ('5. Se cruzan las dos Poké Balls', p5()), ('6. La que llega, bajando', p6()),
                               ('7. Cae sobre la base, remolino de estrellas', p7()), ('8. Halo, rayos dorados y aro de luces', p8()),
                               ('9. El recibido, con estrellas', p9()), ('10. Mensaje final, sala en calma', p10())])
