#!/usr/bin/env python3
"""Choosing a target in a double battle, as Tessera does (addons/tessera_pokebw2/battle/scene/target_menu.tscn): the scene darkened and one card
for each Pokemon, the foes above, laid out as they stand. The cards are the move plates; the chosen one is lit, and those that cannot be chosen are faint.
Each says how well the move works on it. Run from the project's root: previews/batalla/dobles_objetivo_boceto.png"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'tools/title_mock'); import ui_kit as k
D = 'tools/title_mock/target_menu/'; A = lambda n: Image.open(D + n + '.png').convert('RGBA'); CW, CH = 118, 48
def placa(n, alfa=1.):
    p = A(n); o = Image.new('RGBA', (CW, CH)); o.paste(p.crop((0, 0, CW // 2, CH)), (0, 0)); o.paste(p.crop((128 - CW // 2, 0, 128, CH)), (CW // 2, 0)); a = np.array(o); a[..., 3] = (a[..., 3] * alfa).astype(np.uint8); return Image.fromarray(a)
def icono(n):
    i = Image.open(f'graphics/pokemon/{n}/icon.png'); a = np.array(i)[:32]; p = np.array(i.getpalette()[:48]).reshape(-1, 3); return Image.fromarray(np.dstack([p[a], (a > 0) * 255]).astype(np.uint8), 'RGBA')
EFECTO = {2: ('Muy eficaz', (120, 228, 128)), 1: ('Eficaz', (255, 255, 255)), .5: ('Poco eficaz', (255, 176, 96)), 0: ('No afecta', (168, 176, 192)), None: ('', None)}
ESTADO = dict(PAR=(232, 176, 32), QUE=(232, 88, 56), ENV=(160, 80, 200), DOR=(136, 136, 152), CON=(72, 168, 224))
def carta(im, x, y, mon, sel, puede):
    """mon: (species, name, gender, level, hp of 48, status, effect)"""
    sp, nombre, sexo, nivel, hp, estado, efecto = mon; c = Image.new('RGBA', (CW, CH)); c.alpha_composite(placa('move_normal_lit') if sel else placa('move_none_normal', .85 if puede else .45))
    ic = icono(sp); c.alpha_composite(ic, (10, 6)); g = A('hp_gauge'); c.alpha_composite(g.crop((0, 0, 18, 5)), (44, 24)); c.alpha_composite(g.crop((32, 0, 50, 5)), (62, 24))      # the gauge 36 long, to leave the level its room
    f = A('hp_fill_green' if hp > 24 else 'hp_fill_yellow' if hp > 10 else 'hp_fill_red').crop((0, 2, 1, 5)).resize((max(hp * 34 // 48, 1), 3)); c.alpha_composite(f, (45, 25))
    e = k.t(c, 44, 5, nombre, f='normal', limit=56)
    if sexo: c.alpha_composite(A('gender_male' if sexo == 'M' else 'gender_female'), (e + 2, 8))
    e2 = 109 - (k.m.width(str(nivel), 'small') - 1); k.t(c, e2, 17, str(nivel), f='small'); k.t(c, e2 - 2, 17, 'Lv', k.YEL, at='r')
    w, col = EFECTO[efecto if puede else None]
    if w: k.t(c, 44, 29, w, col, limit=64)
    if estado: d = ImageDraw.Draw(c); d.rounded_rectangle((12, 36, 32, 43), 2, fill=ESTADO[estado], outline=(16, 16, 24)); k.t(c, 14, 31, estado, limit=18)
    if not puede: a = np.array(c); a[..., 3] = (a[..., 3] * .5).astype(np.uint8); c = Image.fromarray(a)
    im.alpha_composite(c, (x, y))
def pantalla(cartas, sel, puede, titulo='Elige un objetivo'):
    """cartas: far left, far right, near left, near right. The scene is darkened 9 of 16, as the status menu does"""
    im = Image.open(D + 'scene.png').convert('RGBA'); a = np.array(im); a[:128, :, :3] = (a[:128, :, :3].astype(int) * 7 // 16).astype(np.uint8); a[134:158, 4:236, :3] = a[135, 120, :3]; im = Image.fromarray(a)
    for i, m in enumerate(cartas): carta(im, 2 + i % 2 * CW, 14 + i // 2 * CH, m, i == sel, puede[i])
    k.m.text(im, 10, 140, titulo, 'normal', k.W, k.INK); q = Image.new('RGBA', (240, 160)); k.keys(q, [('B', 'Atrás')]); im.alpha_composite(q.crop((0, 145, 240, 160)), (0, 140)); return im.convert('RGB')
MI, PL, CH_, KY = ('minun', 'Minun', 'F', 15, 48, None), ('plusle', 'Plusle', 'F', 15, 48, None), ('charizard', 'Charizard', 'M', 100, 48, None), ('kyurem', 'Kyurem', None, 68, 48, None)
MU, GA = ('mudkip', 'Mudkip', 'M', 5, 3, None), ('gardevoir', 'Gardevoir', 'F', 45, 2, 'PAR')
L = [('1 · Apuntas al rival de la izquierda', pantalla([MI + (1,), PL + (1,), CH_ + (None,), KY + (1,)], 0, (1, 1, 0, 1))),
     ('2 · Cursor al de la derecha', pantalla([MI + (1,), PL + (1,), CH_ + (None,), KY + (1,)], 1, (1, 1, 0, 1))),
     ('3 · Dice cuánto le hace a cada uno', pantalla([MI + (2,), PL + (2,), CH_ + (0,), KY + (None,)], 1, (1, 1, 1, 0))),
     ('4 · Movimiento solo para el compañero', pantalla([MI + (None,), PL + (None,), MU + (None,), GA + (None,)], 3, (0, 0, 0, 1)))]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20); S = Image.new('RGB', (1008, 2 * 372 + 12), (24, 26, 34)); d = ImageDraw.Draw(S)
for i, (t, p) in enumerate(L): x, y = 16 + i % 2 * 496, 44 + i // 2 * 372; d.text((x, y - 30), t, (255, 255, 255), F); S.paste(p.resize((480, 320), 0), (x, y))
os.makedirs('previews/batalla', exist_ok=True); S.save('previews/batalla/dobles_objetivo_boceto.png')
