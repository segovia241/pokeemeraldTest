#!/usr/bin/env python3
"""Sketch of the party's action menu as tessera_pokebw2 has it (party_menu.tscn): one button per action, no frame around, flush with
the bottom right, the screen dimmed behind, the chosen one lit and pulsing. Two dresses: Kuronia's button and B2W2's. Run from the root."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sp = importlib.util.spec_from_file_location('q', 'tools/title_mock/party_chips_mock.py'); q = importlib.util.module_from_spec(sp); sp.loader.exec_module(q)
m, W_, INK = q.m, q.W_, q.INK
def cut(c, w, h): return [(c, 0), (w - 1 - c, 0), (w - 1, c), (w - 1, h - 1 - c), (w - 1 - c, h - 1), (c, h - 1), (0, h - 1 - c), (0, c)]
def button(look, w, h, on, pulse):
    im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); mix = lambda a, b: tuple(round(x + (y - x) * pulse) for x, y in zip(a, b)); c = 3 if look == 'k' else min(6, h // 2 - 1)
    P = lambda i: [(x + (i if x < w / 2 else -i), y + (i if y < h / 2 else -i)) for x, y in cut(c, w, h)]
    if look == 'k': dark, line, fill, nick = ((0, 16, 32), (57, 148, 231), (16, 41, 74), (28, 78, 128)) if not on else (mix((33, 189, 206), (165, 247, 255)), (165, 247, 255), mix((24, 88, 144), (41, 132, 214)), (41, 132, 214))
    else: dark, line, fill, nick = ((33, 33, 41), (148, 148, 165), (57, 57, 82), None) if not on else (mix((0, 57, 90), (99, 206, 255)), (255, 255, 255), (8, 90, 140), None)
    d.polygon(P(0), fill=dark); d.polygon(P(1), fill=fill, outline=line)
    if nick:
        r = h // 2 - 3
        for i in range(r + 1): d.line((w - 3 - i, h // 2 - (r - i), w - 3 - i, h // 2 - 1 + (r - i)), fill=nick)
    return im
def menu(im, L, on, look, moves=(), pulse=0.5, w=72):
    """the dim leaves the bar alone; up to five are 20 tall, more share the 112 px between the strip and the bar"""
    a = np.array(im); a[28:144, :, :3] //= 2; im = Image.fromarray(a); n = len(L); h = 20 if n <= 5 else 112 // n; y0 = 144 - n * h
    for i, t in enumerate(L):
        im.alpha_composite(button(look, w, h, i == on, pulse), (240 - w, y0 + i * h)); f = 'normal' if h >= 16 and m.width(t, 'normal') <= w - 16 else 'small'
        m.text(im, 240 - w + 7, y0 + i * h + (h - 16) // 2 - (0 if f == 'normal' else 0), t, f, (150, 205, 255) if t in moves and i != on else W_, INK)
    return im
def shot(L, on, look, text, moves=(), who='zek', M=q.ZEK, x=75): i = q.cap(who); q.plate(i, x, 33, M); q.bar(i, text); return menu(i, L, on, look, moves)
if __name__ == '__main__':
    A = ['Resumen', 'Vuelo', 'Mover', 'Objeto', 'Cancelar']; Z = '¿Qué hacer con Zekrom?'
    S = [('A. Botón Kuronia', shot(A, 0, 'k', Z, ('Vuelo',))), ('B. Botón de Blanco y Negro 2', shot(A, 0, 'b', Z, ('Vuelo',))),
         ('A, submenú de objeto', shot(['Dar', 'Quitar', 'Mover', 'Cancelar'], 1, 'k', '¿Qué hacer con el objeto?')), ('A, el más largo (8 acciones)', shot(['Resumen', 'Vuelo', 'Surf', 'Fuerza', 'Corte', 'Mover', 'Objeto', 'Cancelar'], 2, 'k', Z, ('Vuelo', 'Surf', 'Fuerza', 'Corte')))]
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26); o = Image.new('RGB', (1448, 2 * 524), '#14161c'); d = ImageDraw.Draw(o)
    for k, (t, i) in enumerate(S): x, y = k % 2 * 728, k // 2 * 524; d.text((x + 8, y + 6), t, font=F, fill='#7fe3b0'); o.paste(i.convert('RGB').resize((720, 480), 0), (x, y + 40))
    o.save('previews/menu/equipo_menu_bw2_boceto.png')
