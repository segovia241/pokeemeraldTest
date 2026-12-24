#!/usr/bin/env python3
"""Sketch of the party screen with the summary's plate (type chips, level in the head, star, state under the HP) and the bag's
action cards, in Spanish. Over captures of the game (/tmp/ref/ui/eq_*.png). Run from the project's root."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFont
spec = importlib.util.spec_from_file_location('c', 'tools/title_mock/summary_chips_mock.py'); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
s, m, p, dg, mix = c.s, c.m, c.p, c.dg, c.mix; W_, INK, YEL, GREY = (255, 255, 255), (0, 16, 32), (250, 214, 90), (140, 152, 176)
cap = lambda n: Image.open(f'/tmp/ref/ui/eq_{n}.png').convert('RGBA').resize((240, 160), 0)
def plate(im, x, y, M):
    col = c.theme(M['types'][0]); s.card(im, x, y, 95, 52, '', head_h=15); m.text(im, x + 6, y, M['name'], 'normal', W_, INK); w = m.width(M['name'], 'normal'); d = ImageDraw.Draw(im)
    if M.get('shiny'): a, b = x + 9 + w, y + 4; d.polygon([(a + 3, b), (a + 4, b + 2), (a + 7, b + 3), (a + 5, b + 4), (a + 6, b + 7), (a + 3, b + 5), (a, b + 7), (a + 1, b + 4), (a - 1, b + 3), (a + 2, b + 2)], fill=YEL)
    t = 'Nv%d' % M['lv']; m.text(im, x + 90 - m.width(t, 'small'), y, t, 'small', YEL, INK)
    for i, t in enumerate(M['types']): im.alpha_composite(c.chip(t), (x + 6 + i * 34, y + 18))
    if M.get('sex'): im.alpha_composite(Image.open(dg.K + f"gender_{M['sex']}.png").convert('RGBA'), (x + 82, y + 19))
    b = Image.open('graphics/kuronia/party/bits.png'); q = np.array(b.convert('RGBA')); q[np.asarray(b) == 0] = 0; im.alpha_composite(Image.fromarray(q[0:7, 16:32]), (x + 6, y + 33)); d = ImageDraw.Draw(im); hp, mx = M['hp']; f = max(1, hp * 64 // mx)
    lo, hi = ((0, 140, 40), (24, 232, 72)) if hp * 2 > mx else ((150, 100, 16), (248, 176, 0)) if hp * 5 > mx else ((150, 24, 40), (248, 56, 72))
    d.rectangle((x + 23, y + 34, x + 88, y + 38), fill=c.DARK); d.rectangle((x + 24, y + 35, x + 87, y + 37), fill=(156, 148, 156)); d.rectangle((x + 24, y + 35, x + 23 + f, y + 37), fill=lo); d.line((x + 24, y + 36, x + 23 + f, y + 36), fill=hi)
    n = p.digits('%d/%d' % (hp, mx)); im.alpha_composite(n, (x + 90 - n.width, y + 41))
    if M.get('state'): im.alpha_composite(Image.open(dg.K + f"status/{M['state']}.png").convert('RGBA'), (x + 6, y + 41))
def bar(im, t):
    d = ImageDraw.Draw(im); d.rectangle((0, 145, 185, 159), fill=(8, 8, 16)); m.text(im, 8, 145, t, 'normal', W_, INK)
def back(im): im.paste(cap('zek').crop((186, 144, 240, 160)), (186, 144))
def cards(im, L, on=0, moves=(), w=78):
    """the bag's: cards one under another, a cut corner at the right, the chosen one lit; they end over the bar"""
    n = len(L); x0, x1 = 236 - w, 236; y0 = 141 - n * 14 - 5; d = ImageDraw.Draw(im); d.rectangle((x0 - 1, y0 - 1, x1 + 1, 142), fill=(8, 8, 16)); d.rectangle((x0, y0, x1, 141), fill=(10, 14, 24), outline=(57, 148, 231))
    for i, t in enumerate(L):
        a, b = x0 + 3, y0 + 3 + i * 14; r = x1 - 3; q = [(a, b), (r - 4, b), (r, b + 4), (r, b + 12), (a, b + 12)]; d = ImageDraw.Draw(im); d.polygon(q, fill=(26, 70, 120) if i == on else (18, 22, 34)); d.line(q + [q[0]], fill=(140, 205, 255) if i == on else (64, 74, 100)); 
        m.text(im, a + 5, b - 1, t, 'small', W_ if i == on else (130, 170, 235) if t in moves else (200, 208, 224), INK)
ZEK = dict(name='Zekrom', lv=70, types=('dragon', 'electric'), hp=(181, 231), shiny=1); GAR = dict(name='Gardevoir', lv=45, types=('psychic', 'fairy'), hp=(20, 124), sex='female', state='par')
def a(): i = cap('zek'); plate(i, 75, 33, ZEK); bar(i, 'Elige un Pokémon.'); return i
def b(): i = cap('gar'); plate(i, 110, 33, GAR); bar(i, 'Elige un Pokémon.'); return i
def e(): i = cap('zek'); plate(i, 75, 33, ZEK); bar(i, '¿Qué hacer con Zekrom?'); cards(i, ['Resumen', 'Vuelo', 'Mover', 'Objeto', 'Cancelar'], 0, ('Vuelo',)); return i
def f(): i = cap('zek'); plate(i, 75, 33, ZEK); bar(i, '¿Qué hacer con el objeto?'); cards(i, ['Dar', 'Quitar', 'Mover', 'Cancelar'], 1); return i
if __name__ == '__main__':
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26); L = [('Ahora', cap('gar')), ('Ahora, menú abierto', cap('menu')), ('Nuevo', a()), ('Nuevo, con estado', b()), ('Nuevo, menú abierto', e()), ('Nuevo, objeto', f())]
    o = Image.new('RGB', (1448, 3 * 524), '#14161c'); d = ImageDraw.Draw(o)
    for k, (t, i) in enumerate(L): x, y = k % 2 * 728, k // 2 * 524; d.text((x + 8, y + 6), t, font=F, fill='#ff9a9a' if k < 2 else '#7fe3b0'); o.paste(i.convert('RGB').resize((720, 480), 0), (x, y + 40))
    o.save('previews/menu/equipo_tipos_boceto.png')
