#!/usr/bin/env python3
"""Sketches: the base training, as the lower screen of X/Y and Omega Ruby/Alpha Sapphire's Super Training shows it (Noom: "debes usar como es el
superentrenamiento en la pantalla inferior de la 3DS"), over the ROM's own art (tools/kuronia/training_screen.py) and with Noom's bags.
Run from the project's root; writes previews/menu/entreno_boceto.png. Example data."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, 'tools/kuronia')
import ui_kit
from ui_kit import *
import training_screen as A
ui_kit.BACK, ui_kit.LINE = (8, 8, 16), (56, 144, 224)
LAB = [('PS', 7, 'c', 0, -45), ('Ataque', 8, 'l', 24, -27), ('Defensa', 9, 'l', 24, 15), ('Velocidad', 10, 'c', 0, 37), ('Def. Esp.', 11, 'r', -24, 15), ('At. Esp.', 11, 'r', -24, -27)]
BAGNAME = ['Saco vacío'] + [f'Saco {s} {z}' for s in ('PS', 'Ataque', 'Defensa', 'Velocidad', 'At. Esp.', 'Def. Esp.') for z in 'SML'] + ['Saco Reinicio', 'Saco Relax']
def bagim(k): return Image.fromarray(A.bag(k), 'RGBA')
def base(mon, name, level, kind, base_, evs, swing=0, lunge=0, party=('mudkip', 'zigzagoon', 'wurmple', 'taillow'), on=0, left=None, show_bag=True):
    im = A.background().convert('RGBA'); d = ImageDraw.Draw(im); cx, cy, r = A.HEX
    P_ = lambda k, v: A.corner(k, v); bs = [P_(k, .18 + .5 * min(v, 180) / 180) for k, v in enumerate(base_)]; ev = [P_(k, .18 + .5 * min(v, 180) / 180 + .32 * w / 252) for k, (v, w) in enumerate(zip(base_, evs))]
    d.polygon(ev, fill=A.TEXT[5]); d.line(ev + [ev[0]], fill=A.TEXT[6]); d.polygon(bs, fill=A.TEXT[4])
    for n, c, at, dx, dy in LAB: t(im, cx + dx, cy + dy, n, A.TEXT[c], 'small', at)
    x, y, w, h = A.BAR; f = h * sum(evs) // 510; d.rectangle((x, y, x + w - 1, y + h - 1), fill=A.TEXT[15]); f and d.rectangle((x, y + h - f, x + w - 1, y + h - 1), fill=A.TEXT[14])
    t(im, 120, 4, name, W, at='c'); t(im, 198, 2, 'Nv. %d' % level, W, 'small', at='c')
    if show_bag: g = bagim(kind).rotate(-swing, resample=0, center=(16, 0)); im.alpha_composite(g, (A.BAG[0] - 16 + swing // 2, A.BAG[1]))
    f = icon(mon).resize((64, 64), 0); im.alpha_composite(f, (A.PIC[0] - 32 - lunge, A.PIC[1] - 32))       # its icon at twice its size, as the 3DS shows it
    for i, p in enumerate(party): im.alpha_composite(icon(p), (A.ICON[0] - 16 + i * A.ICON[2], A.ICON[1] - 20 - (4 if i == on else 0)))
    bar(im, [('START', 'Sacos'), ('B', 'Atrás')], left); return im
def panel(im, bags, sel, menu=None):
    im = Image.eval(im, lambda v: v * 5 // 8).convert('RGBA'); im.putalpha(255); d = ImageDraw.Draw(im); d.rectangle((8, 24, 151, 119), fill=A.T0); d.rectangle((8, 24, 151, 119), outline=A.T2)
    for i, k in enumerate(bags):
        if k is not None: im.alpha_composite(bagim(k).crop((4, 0, 28, 48)), (8 + i % 6 * 24, 24 + i // 6 * 48))
    x, y = 8 + sel % 6 * 24 + 6, 24 + sel // 6 * 48 - 8; d.polygon([(x, y), (x + 11, y), (x + 6, y + 6), (x + 5, y + 6)], fill=W, outline=(8, 8, 16))
    d.rectangle((158, 24, 235, 84), fill=A.T0); d.rectangle((158, 24, 235, 84), outline=A.T2); k = bags[sel]; t(im, 162, 26, BAGNAME[k], W, 'small', limit=72)
    for j, a in enumerate(('Sube 4 puntos', 'de esfuerzo de', 'Def. Esp.', '25 golpes.')): t(im, 162, 38 + j * 11, a, W, 'small', limit=72)
    for j, a in enumerate(('Usar', 'Tirar', 'Atrás')):
        y = 88 + j * 18; onb = menu == j; d.rounded_rectangle((158, y, 235, y + 14), 7, fill=A.L1 if onb else A.L0, outline=(8, 8, 16) if menu is not None else A.TEXT[15]); t(im, 166, y + 1, a, (8, 8, 16), 'small')
    bar(im, [('B', 'Atrás')], 'Sacos  7 / 12'); return im

if __name__ == '__main__':
    MB = (50, 70, 50, 40, 50, 50)
    sheet('entreno', [('1. Entreno base: el saco cuelga a la izquierda; A lo golpea', base('mudkip', 'Mudkip', 12, 5, MB, (0, 12, 0, 0, 0, 4), left='Ataque M  0/25')),
                      ('2. Cada golpe: embiste y el saco se mece', base('mudkip', 'Mudkip', 12, 5, MB, (0, 12, 0, 0, 0, 4), swing=14, lunge=14, left='Ataque M  14/25')),
                      ('3. Roto: sube el esfuerzo (amarillo) y queda el saco vacío', base('mudkip', 'Mudkip', 12, 0, MB, (0, 16, 0, 0, 0, 4), left='¡Ataque +4!')),
                      ('4. START: los sacos guardados (hasta 12)', panel(base('mudkip', 'Mudkip', 12, 0, MB, (0, 16, 0, 0, 0, 4), show_bag=True), [17, 5, 12, 2, 19, 20, 8, None, None, None, None, None], 0, 0)),
                      ('5. Muy entrenado: la barra de la derecha se llena', base('mudkip', 'Mudkip', 40, 12, MB, (6, 252, 0, 200, 0, 4), left='Velocidad L  31/50'))])
    if MISSING: print('letters the font lacks:', MISSING)

# --- sharing the effort out again (sketches only, 28 Dec 2026: Noom asked for a screen to redistribute EVs) ----------------------------------
NAMES6 = ('PS', 'Ataque', 'Defensa', 'Velocidad', 'Def. Esp.', 'At. Esp.'); COL6 = (7, 8, 9, 10, 11, 11)
def shapes(im, c, base_, evs, old=None):
    d = ImageDraw.Draw(im); P_ = lambda k, v: A.corner(k, v, c); rb = lambda v: .18 + .5 * min(v, 180) / 180
    ev = [P_(k, rb(v) + .32 * w / 252) for k, (v, w) in enumerate(zip(base_, evs))]; d.polygon(ev, fill=A.TEXT[5]); d.line(ev + [ev[0]], fill=A.TEXT[6]); d.polygon([P_(k, rb(v)) for k, v in enumerate(base_)], fill=A.TEXT[4])
    if old: o = [P_(k, rb(v) + .32 * w / 252) for k, (v, w) in enumerate(zip(base_, old))]; d.line(o + [o[0]], fill=W)
def top(im, name, level, free): t(im, 120, 4, name, W, at='c'); t(im, 198, 2, 'Nv. %d' % level, W, 'small', at='c'); t(im, 42, 2, 'Libres %d' % free, A.TEXT[5] if free else (192, 200, 208), 'small', at='c')
def share_meter(mon, base_, old, evs, on):
    """1. on the meter itself: the cursor walks the six corners, the numbers sit by their names"""
    c = (158, 68, 36); im = A.background(hexc=c, effort=False, tray=False).convert('RGBA'); d = ImageDraw.Draw(im); cx, cy, r = c; shapes(im, c, base_, evs, old); top(im, 'Mudkip', 40, 510 - sum(evs) if 0 else sum(old) - sum(evs))
    for k, (n, c, at, dx, dy) in enumerate(LAB):
        s = '%s %d' % (n, evs[k]); w = m.width(s) if hasattr(m, 'width') else 40; x = cx + dx; x0 = x - w // 2 if at == 'c' else x if at == 'l' else x - w
        if k == on: d.rectangle((x0 - 3, cy + dy, x0 + w + 2, cy + dy + 11), fill=(8, 8, 16), outline=A.TEXT[5])
        t(im, cx + dx, cy + dy, s, A.TEXT[c] if k != on else W, 'small', at)
    f = icon(mon).resize((64, 64), 0); im.alpha_composite(f, (22, 44)); t(im, 8, 110, 'Total %d/510' % sum(evs), W, 'small')
    t(im, 8, 124, 'Ataque: 132 > 126', W, 'small'); bar(im, [('A', 'Aceptar'), ('B', 'Atrás')], '< > de 4 en 4'); return im
def rows(im, x0, x1, y0, step, base_, old, evs, on, stats=None):
    d = ImageDraw.Draw(im)
    for k in range(6):
        y = y0 + k * step; d.rectangle((x0, y, x1, y + step - 3), fill=(8, 8, 16) if k == on else A.G0, outline=A.TEXT[5] if k == on else A.G1); t(im, x0 + 4, y, NAMES6[k], A.TEXT[COL6[k]], 'small')
        bx0 = x0 + 52; bx1 = x1 - (88 if stats else 26); d.rectangle((bx0, y + 4, bx1, y + 8), fill=A.TEXT[15]); d.rectangle((bx0, y + 4, bx0 + (bx1 - bx0) * evs[k] // 252, y + 8), fill=A.TEXT[5])
        o = bx0 + (bx1 - bx0) * old[k] // 252; d.line((o, y + 2, o, y + 10), fill=W); t(im, bx1 + 22, y, str(evs[k]), W, 'small', 'r')
        if stats: a, b = stats[k]; t(im, x1 - 3, y, ('%d > %d' % (a, b)) if a != b else str(a), A.TEXT[14] if b > a else (240, 120, 120) if b < a else (192, 200, 208), 'small', 'r')
def share_split(mon, base_, old, evs, on):
    """2. the meter at the left, six rows with bars at the right"""
    c = (60, 74, 40); im = A.background(hexc=c, effort=False, tray=False).convert('RGBA'); shapes(im, c, base_, evs, old); top(im, 'Mudkip', 40, sum(old) - sum(evs))
    for k, (n, col, at, dx, dy) in enumerate(LAB): t(im, c[0] + (dx * 26 // 24), c[1] + (dy * 40 // 36), ('PS', 'Atq', 'Def', 'Vel', 'DfE', 'AtE')[k], A.TEXT[col], 'small', at)
    im.alpha_composite(icon(mon), (2, 112)); rows(im, 124, 236, 26, 18, base_, old, evs, on); bar(im, [('A', 'Aceptar'), ('B', 'Atrás')], 'Total %d/510' % sum(evs)); return im
def share_table(mon, base_, old, evs, on, stats):
    """3. no meter: six rows across the screen, with what each stat becomes"""
    im = A.background(hexc=None, effort=False, tray=False).convert('RGBA'); top(im, 'Mudkip', 40, sum(old) - sum(evs)); im.alpha_composite(icon(mon), (4, 22))
    t(im, 40, 28, 'Total %d/510' % sum(evs), W, 'small'); t(im, 233, 28, 'Stat', (192, 200, 208), 'small', 'r'); rows(im, 6, 233, 44, 16, base_, old, evs, on, stats); bar(im, [('A', 'Aceptar'), ('B', 'Atrás')], '< > de 4 en 4'); return im
def share():
    MB = (50, 70, 50, 40, 50, 50); old = (6, 252, 0, 200, 0, 4); new = (6, 200, 0, 200, 0, 4); st = [(121, 121), (132, 126), (48, 48), (60, 60), (48, 48), (49, 49)]
    sheet('entreno_repartir', [('1. Sobre el hexágono', share_meter('mudkip', MB, old, new, 1)),
                               ('2. Hexágono y filas con barra', share_split('mudkip', MB, old, new, 1)),
                               ('3. Solo filas, con el stat resultante', share_table('mudkip', MB, old, new, 1, st))])

# --- with effort tokens (Noom, 28 Dec 2026: "asi como tenemos dinero podemos tener fichas de intercambio evs") ------------------------------
RED = (248, 120, 112)
def plate_tokens(im, n, col=W): t(im, 42, 2, 'Fichas %d' % n, col, 'small', at='c')
def train_tokens(tokens, left, kind=12, evs=(6, 252, 0, 200, 0, 4)):
    im = base('mudkip', 'Mudkip', 40, kind, (50, 70, 50, 40, 50, 50), evs, left=left); plate_tokens(im, tokens); return im
def share_tokens(old, evs, on, tokens, stat, note=None):
    c = (60, 68, 38); base_ = (50, 70, 50, 40, 50, 50); im = A.background(hexc=c, effort=False, tray=False).convert('RGBA'); shapes(im, c, base_, evs, old)
    t(im, 120, 4, 'Mudkip', W, at='c'); t(im, 198, 2, 'Nv. 40', W, 'small', at='c'); moved = sum(max(o - e, 0) for o, e in zip(old, evs)); cost = -(-moved // 4); free = sum(old) - sum(evs)
    plate_tokens(im, tokens, RED if cost > tokens else W)
    for k, (n, col, at, dx, dy) in enumerate(LAB): t(im, c[0] + (dx * 26 // 24), c[1] + (dy * 38 // 36), ('PS', 'Atq', 'Def', 'Vel', 'DfE', 'AtE')[k], A.TEXT[col], 'small', at)
    rows(im, 124, 236, 24, 17, base_, old, evs, on); d = ImageDraw.Draw(im); d.rectangle((124, 127, 236, 141), fill=A.G0, outline=A.G1)
    t(im, 128, 128, 'Libres %d' % free, A.TEXT[5] if free else (192, 200, 208), 'small'); t(im, 233, 128, 'Cuesta %d' % cost, RED if cost > tokens else W, 'small', 'r')
    t(im, 8, 128, stat, W, 'small'); bar(im, [('A', 'Aceptar'), ('B', 'Atrás')] if note is None else [('B', 'Atrás')], note); return im
def tokens():
    old = (6, 252, 0, 200, 0, 4)
    sheet('entreno_fichas', [('1. Entreno: las fichas, arriba a la izquierda', train_tokens(37, 'Velocidad L  49/50')),
                             ('2. Saco roto: esfuerzo y fichas', train_tokens(41, '¡Vel. +12!  Fichas +4', 0, (6, 252, 0, 212, 0, 4))),
                             ('3. SELECT: repartir. Sin mover nada no cuesta', share_tokens(old, old, 1, 41, 'Ataque 132')),
                             ('4. Quitar de Ataque: quedan libres', share_tokens(old, (6, 200, 0, 200, 0, 4), 1, 41, 'Ataque 132 > 126')),
                             ('5. Ponerlos en Defensa: listo para aceptar', share_tokens(old, (6, 200, 52, 200, 0, 4), 2, 41, 'Defensa 48 > 54')),
                             ('6. No alcanzan las fichas: no deja aceptar', share_tokens(old, (6, 52, 200, 200, 0, 4), 2, 41, 'Defensa 48 > 71', 'Faltan 9 fichas'))])
if __name__ == '__main__': share(); tokens()

# --- the token bags (sketch, 28 Dec 2026): three bags that give tokens, drawn over the shape of Noom's plain bag ------------------------------
def tinted(ramp):
    """Noom's plain bag with its body in another ramp of colors (dark to light); the chain and the outline stay"""
    a = np.asarray(Image.open(A.SRC + '/Saco_Reinicio.png').convert('RGBA')).copy(); x0, y0, x1, y1 = Image.fromarray(a).getbbox(); a = a[:, x0:x1]
    for y in range(a.shape[0]):
        if (a[y, :, 3] > 0).sum() < 14: continue
        for x in range(a.shape[1]):
            r, g, b, al = (int(v) for v in a[y, x]); l = .3 * r + .59 * g + .11 * b
            if al and l > 70: a[y, x, :3] = ramp[min(len(ramp) - 1, int((l - 70) / 186 * len(ramp)))]
    return a
def coin(a, cx, cy, hi=(255, 240, 150), mid=(240, 196, 56), lo=(150, 104, 16)):
    for y in range(-3, 4):
        for x in range(-3, 4):
            if x * x + y * y <= 10: a[cy + y, cx + x, :3] = lo if x * x + y * y > 5 else mid; a[cy + y, cx + x, 3] = 255
    a[cy - 1, cx - 1, :3] = hi; a[cy - 1, cx, :3] = hi; a[cy, cx - 1, :3] = hi
def star(a, cx, cy, c=(255, 224, 96), e=(150, 104, 16)):
    for dx, dy in ((0, -3), (0, -2), (-1, -1), (0, -1), (1, -1), (-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (3, 0), (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 1), (-2, 2), (-1, 2), (1, 2), (2, 2), (-3, 3), (3, 3)): a[cy + dy, cx + dx, :3] = c; a[cy + dy, cx + dx, 3] = 255
def band(a, y, c, h=2):
    for yy in range(y, y + h):
        for x in range(a.shape[1]):
            if a[yy, x, 3] and sum(int(v) for v in a[yy, x, :3]) > 210: a[yy, x, :3] = c
GOLD_R = [(150, 104, 16), (200, 150, 32), (232, 190, 64), (248, 220, 120)]; TEAL_R = [(8, 96, 96), (16, 136, 128), (40, 176, 160), (120, 216, 200)]; NAVY_R = [(24, 32, 72), (40, 52, 104), (56, 72, 136), (96, 116, 176)]
def token_bag(style, size):
    n = size + 1; ys = {1: (34,), 2: (28, 38), 3: (25, 33, 41)}[n]
    if style == 0:                      # gold, one coin more for each size
        a = tinted(GOLD_R); band(a, 19, (120, 72, 16)); [coin(a, 9, y, (255, 255, 255), (216, 224, 232), (104, 112, 128)) for y in ys]
    elif style == 1:                    # the screen's teal, gold bands and a coin
        a = tinted(TEAL_R); [band(a, 18 + i * 4, (240, 196, 56)) for i in range(n)]; coin(a, 9, 37)
    else:                               # navy with gold stars
        a = tinted(NAVY_R); band(a, 19, (240, 196, 56), 1); [star(a, 9, y) for y in ys]
    return Image.fromarray(a, 'RGBA')
def token_bags():
    o = Image.new('RGBA', (724, 600), (20, 22, 28, 255)); d = ImageDraw.Draw(o); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
    for s, name in enumerate(('1. Dorado con monedas', '2. Verde azulado con franjas', '3. Azul marino con estrellas')):
        y = s * 198; d.text((12, y + 8), name, fill=(127, 227, 176), font=F)
        for z, lab in enumerate('SML'):
            g = token_bag(s, z); o.alpha_composite(g.resize((g.width * 3, g.height * 3), 0), (30 + z * 90, y + 28)); d.text((52 + z * 90, y + 174), lab, fill=(200, 204, 212), font=F)
        im = A.background().convert('RGBA'); g = token_bag(s, 2); im.alpha_composite(g, (A.BAG[0] - g.width // 2, A.BAG[1])); im.alpha_composite(icon('mudkip').resize((64, 64), 0), (A.PIC[0] - 32, A.PIC[1] - 32)); plate_tokens(im, 37)
        t(im, 120, 4, 'Mudkip', W, at='c'); bar(im, [('START', 'Sacos'), ('B', 'Atrás')], 'Fichas L  0/50'); o.alpha_composite(im.crop((0, 0, 240, 160)).resize((288, 192), 0), (400, y + 4))
    o = o.crop((0, 0, 724, 600)); o.convert('RGB').save('previews/menu/entreno_sacos_fichas_boceto.png'); print('entreno_sacos_fichas', o.size)
if __name__ == '__main__': token_bags()
