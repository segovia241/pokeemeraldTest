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
    v = np.maximum(v, np.round(.62 * np.clip(1 - y / 64.0, 0, 1) * (.75 + .25 * np.cos((x - 60) / 38.0)) * glow * 9) / 9)      # the colors the ROM has now: teal and cyan, light from above too
    a = np.zeros((160, 240, 3)); a[..., 0] = 2 + 66 * v ** 1.6; a[..., 1] = 34 + 204 * v; a[..., 2] = 56 + 192 * v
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

# --- the animation itself (Noom, 28 Dec 2026: "solo has cambiado fondo y efectos pero no la animacion de evolucion") ---
# Now the ROM still does Emerald's: sparkles in a spiral, then the two shapes taking turns, growing and shrinking. Proposed: one shape of light
# that swells and shrinks on its own, gathers into a ball, bursts, and the new shape grows out of the burst.
def stage(glow, k, n, seed, lit=1):
    im = room(glow); beams(im, k); pad(im, lit); flecks(im, n, seed, True); return im
def ring_of_light(im, r, al):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.ellipse((CX - r, CY + 22 - r // 4, CX + r, CY + 22 + r // 4), outline=(200, 252, 255, al), width=2); im.alpha_composite(o)
def shape(im, g, scale, glowr=0):
    if glowr:
        o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for r, al in ((glowr, 60), (glowr * 2 // 3, 90), (glowr // 3, 140)): d.ellipse((CX - r, CY - 6 - r, CX + r, CY - 6 + r), fill=(190, 250, 255, al))
        im.alpha_composite(o)
    g = g.resize((max(2, int(64 * scale)), max(2, int(64 * scale))), 0); im.alpha_composite(g, (CX - g.width // 2, CY - 8 - g.height // 2))
def half_white(g, k):
    a = np.asarray(g).copy().astype(float); m_ = a[..., 3] > 0; a[m_, :3] = a[m_, :3] * (1 - k) + 255 * k; return Image.fromarray(a.astype('uint8'), 'RGBA')
def a1(): im = stage(.5, 0, 0, 1, 0); shape(im, front('mudkip'), 1); return band(im, ['¡Anda!', '¡Mudkip está evolucionando!'])
def a2(): im = stage(.8, .6, 22, 3); shape(im, half_white(front('mudkip'), .6), 1); ring_of_light(im, 40, 160); return im
def a3(): im = stage(1.0, 1, 50, 7); shape(im, white(front('mudkip')), 1.25, 30); ring_of_light(im, 64, 120); return im
def a4(): im = stage(1.0, 1, 60, 8); shape(im, white(front('mudkip')), .8, 20); return im
def a5(): im = stage(1.1, 1, 70, 9); shape(im, white(front('mudkip')), .3, 26); ring_of_light(im, 30, 200); return im
def a6(): im = room(1.0); im.alpha_composite(Image.new('RGBA', im.size, (255, 255, 255, 215))); return im
def a7(): im = stage(1.0, 1, 60, 12); shape(im, white(front('marshtomp')), .6, 34); ring_of_light(im, 76, 110); return im
def a8(): im = stage(.72, .4, 14, 5); shape(im, front('marshtomp'), 1); return band(im, ['¡Enhorabuena! ¡Tu Mudkip', 'evolucionó a Marshtomp!'])

# --- as Noom remembers Omega Ruby and Alpha Sapphire's (28 Dec 2026): "se envuelve en una luz haciendo como una bolita y luego sube y baja
# ya evolucionado" ---
def ball(im, y, r, trail=0):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    if trail: d.polygon([(CX - r // 2, y), (CX + r // 2, y), (CX, y + trail)], fill=(170, 248, 255, 110))
    for q, al in ((r * 2, 50), (r * 3 // 2, 90), (r, 255)): d.ellipse((CX - q, y - q, CX + q, y + q), fill=(255, 255, 255, al) if q == r else (170, 248, 255, al))
    im.alpha_composite(o)
def shape_at(im, g, scale, cy, glowr=0):
    if glowr:
        o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for r, al in ((glowr, 60), (glowr * 2 // 3, 90)): d.ellipse((CX - r, cy - r, CX + r, cy + r), fill=(190, 250, 255, al))
        im.alpha_composite(o)
    g = g.resize((max(2, int(64 * scale)), max(2, int(64 * scale))), 0); im.alpha_composite(g, (CX - g.width // 2, cy - g.height // 2))
def b1(): im = stage(.5, 0, 0, 1, 0); shape(im, front('mudkip'), 1); return band(im, ['¡Anda!', '¡Mudkip está evolucionando!'])
def b2(): im = stage(.8, .6, 22, 3); shape(im, half_white(front('mudkip'), .7), 1, 30); return im
def b3(): im = stage(1.0, 1, 50, 7); shape(im, white(front('mudkip')), .55, 26); ring_of_light(im, 44, 150); return im
def b4(): im = stage(1.0, 1, 60, 8); ball(im, CY - 4, 9); ring_of_light(im, 60, 110); return im
def b5(): im = stage(1.1, 1, 70, 9); ball(im, 26, 9, 44); return im
def b6(): im = room(1.0); im.alpha_composite(Image.new('RGBA', im.size, (255, 255, 255, 200))); ball(im, 26, 16); return im
def b7(): im = stage(1.0, 1, 60, 12); shape_at(im, white(front('marshtomp')), 1, 44, 36); return im
def b8(): im = stage(.72, .4, 14, 5); shape(im, front('marshtomp'), 1); ring_of_light(im, 70, 120); return band(im, ['¡Enhorabuena! ¡Tu Mudkip', 'evolucionó a Marshtomp!'])

# --- as Noom remembers Omega Ruby and Alpha Sapphire's (28 Dec 2026): "se envuelve en una luz haciendo como una bolita... sube la bolita,
# luego baja la bolita y estalla y sale evolucionado" ---
def ball(im, y, r=7, trail=0):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for k in range(trail): yy = y + trail_dir * (6 + k * 7); rr = max(1, r - 2 - k); d.ellipse((CX - rr, yy - rr, CX + rr, yy + rr), fill=(170, 248, 255, 150 - k * 30))
    for rr, al in ((r * 3, 50), (r * 2, 90), (r + 3, 150)): d.ellipse((CX - rr, y - rr, CX + rr, y + rr), fill=(190, 250, 255, al))
    d.ellipse((CX - r, y - r, CX + r, y + r), fill=(255, 255, 255, 255)); im.alpha_composite(o)
trail_dir = 1
def b1(): im = stage(.5, 0, 0, 1, 0); shape(im, front('mudkip'), 1); return band(im, ['¡Anda!', '¡Mudkip está evolucionando!'])
def b2(): im = stage(.9, .8, 30, 3); shape(im, white(front('mudkip')), 1, 34); return im
def b3(): im = stage(1.0, 1, 50, 7); shape(im, white(front('mudkip')), .45, 22); return im
def b4():
    global trail_dir; trail_dir = 1; im = stage(1.0, 1, 60, 8); ball(im, 28, 7, 4); return im
def b5():
    global trail_dir; trail_dir = -1; im = stage(1.0, 1, 60, 9); ball(im, 70, 7, 4); return im
def b6(): im = stage(1.1, 1, 30, 10); im.alpha_composite(Image.new('RGBA', im.size, (255, 255, 255, 170))); ring_of_light(im, 84, 230); ring_of_light(im, 50, 255); ball(im, CY, 16); return im
def b7(): im = stage(1.0, .8, 40, 12); shape(im, half_white(front('marshtomp'), .7), 1, 30); ring_of_light(im, 100, 90); return im
def b8(): im = stage(.72, .4, 14, 5); shape(im, front('marshtomp'), 1); return band(im, ['¡Enhorabuena! ¡Tu Mudkip', 'evolucionó a Marshtomp!'])

# --- after the captures found on the web (28 Dec 2026): thumbnails of eight videos of level-up evolutions in Omega Ruby and Alpha Sapphire,
# put in order in /tmp/out/evolucion_roza_referencia.png. What they show: the Pokemon on the pad; flecks and four-pointed stars rise around it;
# an egg of white light grows from the pad over it, with streaks flying past; the light fills the screen, thin rings turning in it; the new
# Pokemon comes out pale and its color comes back; then stars again, and its animation.
def aurora(im, k=1.0):
    """green bands across the room and a thin beam down to the Pokemon, as the captures have"""
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for y0, h, al in ((58, 10, 60), (70, 6, 40), (46, 5, 30)): d.rectangle((0, y0, 239, y0 + h), fill=(110, 220, 120, int(al * k)))
    d.rectangle((CX - 1, 0, CX, CY - 20), fill=(150, 235, 255, int(200 * k))); im.alpha_composite(o)
def stars(im, n, seed):
    r = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(n):
        x = CX + r.randrange(-70, 70); y = r.randrange(18, 100); a = r.choice((3, 5, 7)); d.line((x - a, y, x + a, y), fill=(255, 255, 255)); d.line((x, y - a, x, y + a), fill=(255, 255, 255)); d.point((x, y), fill=(200, 250, 255))
def streaks(im, n, seed, flat=False):
    r = random.Random(seed); o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for _ in range(n):
        x = r.randrange(0, 200); y = r.randrange(10, 105); l = r.randrange(18, 44); dy = 0 if flat else r.randrange(-8, 9); d.line((x, y, x + l, y + dy), fill=(210, 250, 240, 200))
    im.alpha_composite(o)
def egg(im, w, h, al=255):
    """the egg of light, standing on the pad"""
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o); by = CY + 26
    for k, (g, a2) in enumerate(((14, 50), (9, 90), (4, 150))): d.ellipse((CX - w - g, by - h - g, CX + w + g, by + g // 2), fill=(150, 240, 220, a2))
    d.ellipse((CX - w, by - h, CX + w, by), fill=(250, 252, 250, al)); im.alpha_composite(o)
def orbit(im):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for box in ((70, 14, 170, 140), (52, 40, 188, 112), (84, 6, 156, 150)): d.ellipse(box, outline=(120, 215, 200, 170))
    im.alpha_composite(o)
def c1(): im = stage(.5, 0, 0, 1, 0); aurora(im, .7); shape(im, front('mudkip'), 1); return band(im, ['¡Anda!', '¡Mudkip está evolucionando!'])
def c2(): im = stage(.85, .6, 34, 3); aurora(im); shape(im, front('mudkip'), 1); stars(im, 9, 2); return im
def c3(): im = stage(1.0, 1, 50, 7); aurora(im); shape(im, white(front('mudkip')), 1, 30); stars(im, 5, 4); return im
def c4(): im = stage(1.0, 1, 30, 8); aurora(im); streaks(im, 9, 5); egg(im, 30, 84); return im
def c5(): im = stage(1.1, 1, 0, 9); streaks(im, 12, 6); egg(im, 62, 132); im.alpha_composite(Image.new('RGBA', im.size, (235, 250, 240, 120))); orbit(im); return im
def c6(): im = stage(1.0, .8, 46, 12); aurora(im); streaks(im, 7, 9, True); shape(im, half_white(front('marshtomp'), .75), 1, 22); return im
def c7(): im = stage(.9, .6, 26, 13); aurora(im); shape(im, front('marshtomp'), 1); stars(im, 7, 8); return im
def c8(): im = stage(.72, .4, 14, 5); aurora(im, .8); shape(im, front('marshtomp'), 1); return band(im, ['¡Enhorabuena! ¡Tu Mudkip', 'evolucionó a Marshtomp!'])

if __name__ == '__main__':
    sheet('evolucion_roza', [('1. Empieza: sala con franjas verdes y rayo fino', c1()), ('2. Suben motas y estrellas', c2()),
                             ('3. Se vuelve silueta de luz', c3()), ('4. Un capullo de luz crece desde la base', c4()),
                             ('5. La luz llena la pantalla, con aros', c5()), ('6. Sale pálido y recupera el color', c6()),
                             ('7. Estrellas otra vez; su animación y grito', c7()), ('8. Mensaje, sala en calma', c8())])
    sheet('evolucion_bolita', [('1. Su animación y su grito', b1()), ('2. Se envuelve en luz', b2()),
                               ('3. Se encoge hasta ser una bolita', b3()), ('4. La bolita sube', b4()),
                               ('5. La bolita baja', b5()), ('6. Estalla sobre la base', b6()),
                               ('7. Sale el evolucionado, aún con luz', b7()), ('8. Su animación, su grito y el mensaje', b8())])

    sheet('evolucion_animacion', [('1. Su animación y su grito, sala apagada', a1()), ('2. Se va volviendo de luz; un aro sale de la base', a2()),
                                  ('3. La silueta se hincha (late tres veces)', a3()), ('4. ...y se encoge; no alterna con la otra', a4()),
                                  ('5. Se recoge en una bola de luz', a5()), ('6. Estalla: destello', a6()),
                                  ('7. La forma nueva crece desde el destello', a7()), ('8. Recupera el color; animación y grito', a8())])
    sheet('evolucion', [('1. Empieza: sala oscura, la base apagada', s1()), ('2. La base se enciende, suben motas', s2()),
                        ('3. Silueta blanca, cúpula de luz', s3()), ('4. La silueta cambia de forma', s4()),
                        ('5. Destello', s5()), ('6. Evolucionó: la sala se calma', s6())])
