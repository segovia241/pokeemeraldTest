#!/usr/bin/env python3
"""The Mega Evolution toggle of the move menu, as Tessera's (addons/tessera_pokebw2/battle/scene/move_menu.tscn, node Top/Mega): its bar
(art/pbs/ui/mech_bar.png, stretched from its ends) centered above the plates with, on its right end, the item icon of the Mega Stone the Pokemon holds (Noom; Tessera has one icon for all); grey while off, tinted cyan
once on. Here START turns it on and off; the bar does not say so (Noom). Over captures of the game. Run from the project's root: previews/batalla/mega_boton_boceto.png"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'tools/title_mock'); import ui_kit as k
D = 'tools/title_mock/battle_info/'; A = lambda n: Image.open(D + n + '.png').convert('RGBA')
def piedra(n):
    """the held Mega Stone's own item icon: every one of the 92 is drawn 14x14 in the middle of its 24x24"""
    i = Image.open(f'graphics/items/icons/{n}.png'); a = np.array(i); p = np.array(i.getpalette()[:48]).reshape(-1, 3); return Image.fromarray(np.dstack([p[a], (a > 0) * 255]).astype(np.uint8), 'RGBA').crop((5, 5, 19, 19))
Y0, H = 2, 14        # the bar's rows: two free above it for the edge that shows around it while it is on
def barra(im, texto, on, stone='charizardite_x', modo=0, fase=0.):
    """14 tall from y 2 (the plates begin at y 17): the words and the held stone's icon. No key on it, no X or Y (Noom).
    While on, an edge outside the bar's own shape moves (Noom: "bordes que se noten fuera del sprite"). modo, fase (0 to 1):
    1 a cyan edge that swells from one to two pixels and fades; 2 an edge two pixels thick whose Mega colors run around the bar; 3 rings that leave the bar and fade"""
    import colorsys, math
    from PIL import ImageFilter
    w = 12 + k.m.width(texto, 'normal') + 20; x0 = (240 - w) // 2; b = A('mech_bar'); bw, bh = b.size; o = Image.new('RGBA', (w, H))
    for (sx0, sx1, dx0, dx1) in ((0, 11, 0, 11), (11, bw - 11, 11, w - 11), (bw - 11, bw, w - 11, w)):
        for (sy0, sy1, dy0, dy1) in ((0, 3, 0, 3), (3, bh - 3, 3, H - 3), (bh - 3, bh, H - 3, H)): o.paste(b.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), 0), (dx0, dy0))
    a = np.array(o).astype(float); a[..., :3] *= (.5, 1, 1) if on else (.72, .72, .72)
    capa = Image.new('RGBA', im.size); capa.alpha_composite(Image.fromarray(a.astype(np.uint8)), (x0, Y0)); capa.alpha_composite(piedra(stone), (x0 + w - 15, Y0))
    if on and modo:
        m0 = Image.fromarray(((np.array(capa)[..., 3] > 0) * 255).astype(np.uint8)); crece = lambda r: np.array(m0.filter(ImageFilter.MaxFilter(2 * r + 1))) > 0 if r else np.array(m0) > 0
        halo = np.zeros(im.size[::-1] + (4,), float); t = (1 - math.cos(fase * 2 * math.pi)) / 2; yy, xx = np.mgrid[0:im.size[1], 0:im.size[0]]
        if modo == 1:
            halo[crece(1) & ~crece(0)] = (120, 255, 255, 255 * (.55 + .45 * t)); halo[crece(2) & ~crece(1)] = (60, 220, 255, 255 * t)
        elif modo == 2:
            q = crece(2) & ~crece(0); ang = (np.arctan2((yy - (Y0 + H / 2)) * 4, xx - 120) / (2 * math.pi) + fase) % 1
            for (y, x) in zip(*np.where(q)): r, g, bl = colorsys.hsv_to_rgb(ang[y, x], .6, 1); halo[y, x] = (255 * r, 255 * g, 255 * bl, 255)
        else:
            for r in (1, 2, 3):
                v = max(0., 1 - abs((fase * 3.6 + .2) - r) / 1.1)
                if v > 0: halo[crece(r) & ~crece(r - 1)] = (150, 255, 255, 255 * v)
        im.alpha_composite(Image.fromarray(np.clip(halo, 0, 255).astype(np.uint8)))
    im.alpha_composite(capa); k.m.text(im, x0 + 12, Y0 - 1, texto, 'normal', k.W, (10, 10, 10))
def pantalla(base, texto=None, on=False, stone='charizardite_x', modo=0, fase=0.):
    im = A(base)
    if texto: barra(im, texto, on, stone, modo, fase)
    return im.convert('RGB')
L = [('1 · Puede megaevolucionar: botón apagado', pantalla('moves_mega', 'Megaevolucionar')), ('2 · START lo enciende (y lo apaga)', pantalla('moves_mega', 'Megaevolucionar', True, modo=2, fase=.1)),
     ('3 · Otra megapiedra (Lucarionita)', pantalla('moves_mega', 'Megaevolucionar', True, 'lucarionite', 1, .5)), ('4 · Quien no puede: sin botón, como hoy', pantalla('moves_plain'))]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20); S = Image.new('RGB', (1008, 2 * 372 + 12), (24, 26, 34)); d = ImageDraw.Draw(S)
for i, (t, p) in enumerate(L): x, y = 16 + i % 2 * 496, 44 + i // 2 * 372; d.text((x, y - 30), t, (255, 255, 255), F); S.paste(p.resize((480, 320), 0), (x, y))
os.makedirs('previews/batalla', exist_ok=True); S.save('previews/batalla/mega_boton_boceto.png')

# how it moves while on: three ways, one above another, as a GIF (24 steps of 4 frames of the game each); the first row is the bar off, to compare
G = []; F2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
for i in range(24):
    S = Image.new('RGB', (720, 4 * 160), (24, 26, 34)); d = ImageDraw.Draw(S)
    for j, t in enumerate(('Apagado (sin borde, quieto)', '1 · Aura cian que late', '2 · Borde con los colores de la megaevolución, girando', '3 · Ondas que salen de la barra')):
        d.text((8, j * 160 + 4), t, (255, 255, 255), F2); S.paste(pantalla('moves_mega', 'Megaevolucionar', j > 0, modo=j, fase=i / 24).crop((0, 0, 240, 44)).resize((720, 132), 0), (0, j * 160 + 28))
    G.append(S)
G[0].save('previews/batalla/mega_boton_animacion.gif', save_all=True, append_images=G[1:], duration=66, loop=0)
