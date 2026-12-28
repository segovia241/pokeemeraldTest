#!/usr/bin/env python3
"""The L Button's battle data, asked for by Noom: a tab under the R Button's that says L opens it, and the cards of the target menu to choose whose
data to see (all of them can be chosen; each shows its stat stages gained and lost as marks). Over captures of the game (tools/title_mock/battle_info/).
Run from the project's root: previews/batalla/datos_L_boceto.png"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'tools/title_mock'); import ui_kit as k
D = 'tools/title_mock/battle_info/'; A = lambda n: Image.open(D + n + '.png').convert('RGBA'); RED, BLUE, TAB = (232, 48, 112), (56, 144, 224), (24, 24, 24)
def marca(d, x, y, sube):
    for r in range(4):
        h = r if sube else 3 - r; d.rectangle((x + 3 - h, y + r, x + 4 + h, y + r), fill=RED if sube else BLUE)
def pestana(im, y, derecha=False):
    """the R Button's tab, with an L in the same letter (the small font, white on near black) and the two stat marks where the ball is; `derecha`: from the right edge"""
    t = A('wild').crop((0, 46, 36, 63)); q = np.array(t); q[q[..., :3].max(2) - q[..., :3].min(2) > 40, 3] = 0; t = Image.fromarray(q); d = ImageDraw.Draw(t)     # the scene behind it, out
    d.rectangle((2, 1, 18, 15), fill=TAB); d.rectangle((19, 4, 26, 13), fill=TAB)
    if derecha: t = t.transpose(Image.FLIP_LEFT_RIGHT); d = ImageDraw.Draw(t)
    o = 12 if derecha else 0; marca(d, 4 + o + (2 if derecha else 0), 4, True); marca(d, 10 + o + (2 if derecha else 0), 9, False); k.m.text(t, 9 if derecha else 20, 2, 'L', 'small', (231, 231, 231), (8, 8, 8)); im.alpha_composite(t, (204 if derecha else 0, y))
def ordenes(base, y=66, derecha=False):
    im = A(base); pestana(im, y, derecha); return im.convert('RGB')
def lugares():
    """where the tab could go: each place in a wild battle (with the R tab) and in a double battle against trainers (without it)"""
    L = [('1 · Bajo la R, siempre ahí', (66, False), (66, False)), ('2 · Bajo la R; sin R, en su sitio', (66, False), (46, False)), ('3 · Arriba a la derecha', (2, True), (2, True)), ('4 · Sobre la banda, a la izquierda', (115, False), (115, False))]
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 19); S = Image.new('RGB', (16 + 4 * 496, 44 + 2 * 332), (24, 26, 34)); d = ImageDraw.Draw(S)
    for i, (t, a, b) in enumerate(L):
        d.text((16 + i * 496, 12), t, (255, 255, 255), F)
        for j, (base, q) in enumerate((('wild', a), ('doubles', b))): S.paste(ordenes(base, *q).resize((480, 320), 0), (16 + i * 496, 40 + j * 332))
    S.save('previews/batalla/datos_L_lugares.png')
def cartas():
    im = A('cards'); a = np.array(im); a[134:158, 4:236, :3] = a[150, 120, :3]; im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for (x, y), (sube, baja) in zip(((4, 14), (120, 14), (4, 64), (120, 64)), ((0, 1), (2, 0), (2, 1), (0, 0))):      # stages gained and lost
        for i in range(sube + baja): marca(d, x + 45 + i * 10, y + 33, i < sube)
    k.m.text(im, 10, 140, 'Elige un Pokémon', 'normal', k.W, k.INK); q = Image.new('RGBA', (240, 160)); k.keys(q, [('A', 'Ver'), ('B', 'Atrás')]); im.alpha_composite(q.crop((0, 145, 240, 160)), (0, 140)); return im.convert('RGB')
L = [('1 · Órdenes: la pestaña L, bajo la de R', ordenes('wild')), ('2 · Sin Poké Balls que lanzar: solo la L', ordenes('doubles')),
     ('3 · L: eliges de quién ver los datos', cartas()), ('4 · A: sus datos, como ahora; B vuelve a las cartas', A('panel').convert('RGB'))]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20); S = Image.new('RGB', (1008, 2 * 372 + 12), (24, 26, 34)); d = ImageDraw.Draw(S)
for i, (t, p) in enumerate(L): x, y = 16 + i % 2 * 496, 44 + i // 2 * 372; d.text((x, y - 30), t, (255, 255, 255), F); S.paste(p.resize((480, 320), 0), (x, y))
os.makedirs('previews/batalla', exist_ok=True); S.save('previews/batalla/datos_L_boceto.png')
lugares()
