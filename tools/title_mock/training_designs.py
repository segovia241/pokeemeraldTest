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
        y = y0 + k * step; d.rectangle((x0, y, x1, y + step - 3), fill=(8, 8, 16), outline=A.TEXT[5] if k == on else A.TEXT[15]); t(im, x0 + 4, y, NAMES6[k], A.TEXT[COL6[k]], 'small')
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
    rows(im, 124, 236, 24, 17, base_, old, evs, on); d = ImageDraw.Draw(im); d.rectangle((124, 127, 236, 141), fill=(8, 8, 16), outline=A.TEXT[15])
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

# --- the token bags again, built as Noom's are (28 Dec 2026: "no termina de ser el mismo estilo que las demas") ------------------------------
# His bags: one flat color per part of a Pokémon's body, its markings as flat marks, and the same light on every bag: the first column and the
# twelfth and thirteenth a tone lighter, the last two lighter still, the rim and the foot's band darker. Three bags are a line of evolutions.
def template():
    a = np.asarray(Image.open(A.SRC + '/Saco_Reinicio.png').convert('RGBA')).copy(); x0, y0, x1, y1 = Image.fromarray(a).getbbox(); return a[y0:y1, x0:x1]
def lit(c, k): return tuple(min(255, int(v * k)) for v in c)
def built(region, marks=()):
    """region(x, y) gives the body's flat color at a pixel of the 17x47 bag; marks are (x, y, color) painted flat over it"""
    a = template(); OUT_ = (40, 40, 40); body = {(184, 200, 216), (144, 160, 184), (224, 232, 240)}; trim = (120, 128, 136)
    for y in range(13, 46):
        for x in range(17):
            p = tuple(int(v) for v in a[y, x, :3])
            if not a[y, x, 3] or p == OUT_ or (p not in body and p != trim) or (p == trim and (x < 2 or x > 14) and y < 43 and y != 15): continue
            c = region(x, y); k = 1.0 if 2 <= x <= 11 else 1.25 if x in (1, 12, 13) else 1.5
            if p == trim and (y == 15 or y >= 43): k = .6           # the rim and the band of the foot
            a[y, x, :3] = lit(c, k)
    for x, y, c in marks: a[y, x, :3] = c
    return Image.fromarray(a, 'RGBA')
def disc(cx, cy, r, c): return [(cx + dx, cy + dy, c) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if dx * dx + dy * dy <= r * r + 1 and 1 <= cx + dx <= 15]
GOLDC, GOLDD, EYE = (232, 184, 48), (168, 120, 24), (248, 224, 96)
def line_bag(line, z):
    if line == 0:                                   # Gimmighoul roaming, Gimmighoul in its chest, Gholdengo: the coins
        return Image.fromarray(A.token_bag(z), 'RGBA')      # chosen by Noom (28 Dec 2026); the ROM's own art now
        if z == 0: return built(lambda x, y: (56, 64, 88) if y < 20 else (136, 152, 184) if y < 38 else (88, 104, 136), disc(8, 29, 3, GOLDC) + [(8, 29, GOLDD), (5, 23, EYE), (11, 23, EYE)])
        if z == 1: return built(lambda x, y: (120, 76, 40) if y < 24 else (48, 52, 72) if y < 28 else (152, 100, 52) if y < 40 else (104, 64, 32), [(5, 25, EYE), (6, 25, EYE), (10, 25, EYE), (11, 25, EYE)] + [(x, 30, GOLDD) for x in range(2, 12)] + disc(8, 35, 2, GOLDC) + [(x, 19, GOLDC) for x in range(3, 11, 2)])
        return built(lambda x, y: (224, 176, 48) if y < 22 else (48, 52, 72) if y < 26 else (240, 200, 72) if y < 40 else (184, 136, 32), [(5, 23, EYE), (6, 23, EYE), (10, 23, EYE), (11, 23, EYE)] + sum((disc(cx, cy, 1, GOLDD) for cy in (29, 33, 37) for cx in ((4, 8, 12) if cy != 33 else (6, 10))), []) + [(x, 18, GOLDD) for x in range(3, 12, 2)])
    if line == 1:                                   # Porygon, Porygon2, Porygon-Z: what changes one thing into another
        PK, BL, RD = (232, 112, 128), (72, 144, 216), (224, 80, 96)
        if z == 0: return built(lambda x, y: PK if y < 30 - (abs(x - 8) % 4 < 2) * 3 else BL, [(5, 22, (255, 255, 255)), (6, 22, (40, 40, 40)), (10, 22, (255, 255, 255)), (11, 22, (40, 40, 40))])
        if z == 1: return built(lambda x, y: BL if (x - 8) ** 2 * 4 + (y - 34) ** 2 < 64 else RD, [(5, 21, (255, 255, 255)), (6, 21, (40, 40, 40)), (10, 21, (255, 255, 255)), (11, 21, (40, 40, 40))])
        return built(lambda x, y: BL if (x - 8) ** 2 * 4 + (y - 36) ** 2 < 49 or y < 18 else RD, [(x_, y_, EYE) for cx in (5, 11) for x_, y_ in ((cx - 1, 22), (cx, 21), (cx + 1, 22), (cx, 23))] + [(5, 22, (40, 40, 40)), (11, 22, (40, 40, 40))])
    if line == 2:                                   # Abra, Kadabra, Alakazam
        YL, BR = (224, 192, 72), (136, 92, 48)
        if z == 0: return built(lambda x, y: YL if y < 30 else BR if y < 38 else YL, [(x, 22, (88, 60, 32)) for x in (4, 5, 6, 10, 11, 12)])
        if z == 1: return built(lambda x, y: YL if y < 28 else BR if y < 36 else YL if y < 40 else BR, [(x, 23, (88, 60, 32)) for x in (4, 5, 6, 10, 11, 12)] + [(8, 18, (216, 64, 56)), (7, 19, (216, 64, 56)), (8, 19, (216, 64, 56)), (9, 19, (216, 64, 56)), (8, 20, (216, 64, 56))])
        return built(lambda x, y: YL if y < 26 else (240, 224, 168) if y < 29 else BR if y < 34 else YL if y < 37 else BR if y < 41 else YL, [(x, 22, (88, 60, 32)) for x in (4, 5, 6, 10, 11, 12)])
    GR, DK = (160, 168, 184), (88, 96, 112)          # Klink, Klang, Klinklang
    ring = lambda cx, cy, r: [(cx + dx, cy + dy, DK) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if r * r - r <= dx * dx + dy * dy <= r * r + 1 and 1 <= cx + dx <= 15]
    if z == 0: return built(lambda x, y: GR, ring(8, 28, 4) + disc(8, 28, 1, (64, 184, 168)))
    if z == 1: return built(lambda x, y: GR, ring(6, 24, 3) + ring(10, 34, 4) + disc(6, 24, 0, (64, 184, 168)) + disc(10, 34, 1, (64, 184, 168)))
    return built(lambda x, y: GR if y < 38 else DK, ring(8, 27, 6) + ring(8, 27, 3) + disc(8, 27, 1, (216, 64, 56)) + [(x, 36, DK) for x in range(2, 15, 2)])
def token_bags2():
    L = ('1. Gimmighoul y Gholdengo (monedas)', '2. Porygon, Porygon2, Porygon-Z (convertir)', '3. Abra, Kadabra, Alakazam', '4. Klink, Klang, Klinklang')
    o = Image.new('RGBA', (760, 220 * 4 + 230), (20, 22, 28, 255)); d = ImageDraw.Draw(o); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16); z4 = lambda g: g.resize((g.width * 4, g.height * 4), 0)
    d.text((12, 8), 'Tus sacos, para comparar', fill=(200, 204, 212), font=F)
    for i, n in enumerate(('Saco_Ataque_S', 'Saco_Ataque_M', 'Saco_Ataque_L', 'Saco_Velocidad_S', 'Saco_Velocidad_M', 'Saco_Velocidad_L', 'Saco_de_PS_L')): g = Image.open(f'{A.SRC}/{n}.png').convert('RGBA'); g = g.crop(g.getbbox()); o.alpha_composite(z4(g), (20 + i * 84, 30))
    for s, name in enumerate(L):
        y = 230 + s * 220; d.text((12, y + 2), name, fill=(127, 227, 176), font=F)
        for z, lab in enumerate('SML'): o.alpha_composite(z4(line_bag(s, z)), (20 + z * 84, y + 24)); d.text((48 + z * 84, y + 24 + 190), '', fill=(200, 204, 212), font=F)
        im = A.background().convert('RGBA'); g = line_bag(s, 2); im.alpha_composite(g, (A.BAG[0] - g.width // 2, A.BAG[1])); im.alpha_composite(icon('mudkip').resize((64, 64), 0), (A.PIC[0] - 32, A.PIC[1] - 32)); plate_tokens(im, 37)
        t(im, 120, 4, 'Mudkip', W, at='c'); bar(im, [('START', 'Sacos'), ('B', 'Atrás')], 'Fichas L  0/50'); o.alpha_composite(im.resize((288, 192), 0), (300, y + 22))
        for z in range(3): g = line_bag(s, z); o.alpha_composite(g, (620 + z * 26, y + 80))
    o.convert('RGB').save('previews/menu/entreno_sacos_fichas_boceto.png'); print('entreno_sacos_fichas', o.size)

# --- the panel of the bags kept, again (28 Dec 2026: Noom circled it, "mejoralos esa interfaz") ----------------------------------------------
BAGS12 = [21, 22, 23, 5, 17, 12, 2, 19, 20, None, None, None]
EFFECT = {21: ('Da 1 ficha', 10), 22: ('Da 3 fichas', 25), 23: ('Da 8 fichas', 50), 5: ('Ataque +4', 25), 17: ('Def. Esp. +4', 25), 12: ('Velocidad +12', 50), 2: ('PS +4', 25), 19: ('Esfuerzo a cero', 100), 20: ('Más amistad', 250)}
NAME = dict(enumerate(BAGNAME)); NAME.update({21: 'Saco Fichas S', 22: 'Saco Fichas M', 23: 'Saco Fichas L'})
def dimmed(): im = Image.eval(base('mudkip', 'Mudkip', 12, 0, (50, 70, 50, 40, 50, 50), (0, 16, 0, 0, 0, 4)), lambda v: v * 5 // 8).convert('RGBA'); im.putalpha(255); return im
def frame_box(d, box, fill=None, edge=None): d.rounded_rectangle(box, 4, fill=fill or A.T0, outline=edge or A.T2); d.line((box[0] + 4, box[1] + 1, box[2] - 4, box[1] + 1), fill=A.T1)
def corners(d, x, y, w, h, c=W):
    for cx, cy, sx, sy in ((x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)): d.line((cx, cy, cx + 4 * sx, cy), fill=c); d.line((cx, cy, cx, cy + 4 * sy), fill=c)
def pill(im, x, y, w, word, on): d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + w, y + 13), 6, fill=A.L1 if on else A.L0, outline=(8, 8, 16)); t(im, x + 8, y, word, (8, 8, 16), 'small')
def panel_cells(sel, menu=None):
    """1. As the 3DS: a framed tray of twelve cells, each with its own outline and the crosses between them; the chosen one in white corners"""
    im = dimmed(); d = ImageDraw.Draw(im); frame_box(d, (5, 21, 154, 122))
    for i, k in enumerate(BAGS12):
        x, y = 8 + i % 6 * 24, 24 + i // 6 * 48; d.rectangle((x + 1, y + 1, x + 22, y + 46), fill=A.T1 if i == sel else (12, 136, 130), outline=(8, 112, 112))
        if k is not None: im.alpha_composite(bagim(k).crop((4, 0, 28, 48)), (x, y))
        else: d.line((x + 9, y + 23, x + 13, y + 23), fill=A.T1); d.line((x + 11, y + 21, x + 11, y + 25), fill=A.T1)
    x, y = 8 + sel % 6 * 24, 24 + sel // 6 * 48; corners(d, x, y, 23, 47)
    k = BAGS12[sel]; frame_box(d, (158, 21, 235, 84)); d.rectangle((159, 22, 234, 34), fill=(8, 112, 112)); t(im, 162, 22, NAME[k], W, 'small', limit=70); t(im, 162, 38, EFFECT[k][0], A.TEXT[5], 'small', limit=70); t(im, 162, 52, '%d golpes' % EFFECT[k][1], W, 'small')
    t(im, 162, 68, 'x1', (192, 232, 224), 'small') if 0 else None
    for j, a in enumerate(('Usar', 'Tirar', 'Atrás')): pill(im, 158, 90 + j * 17, 77, a, menu == j)
    bar(im, [('B', 'Atrás')], 'Sacos  %d/12' % sum(k is not None for k in BAGS12)); return im
def panel_strip(sel):
    """2. A strip instead of a panel: the training stays in view, the bags run along the tray's place, the chosen one hangs from the hook"""
    im = base('mudkip', 'Mudkip', 12, BAGS12[sel], (50, 70, 50, 40, 50, 50), (0, 16, 0, 0, 0, 4), party=()).convert('RGBA'); d = ImageDraw.Draw(im); d.rectangle((0, 92, 239, 143), fill=(8, 8, 16)); d.line((0, 92, 239, 92), fill=A.T2)
    own = [k for k in BAGS12 if k is not None]
    for i, k in enumerate(own):
        x = 6 + i * 26
        if i == sel: d.rectangle((x - 1, 94, x + 24, 143), fill=A.T0); corners(d, x - 1, 94, 25, 49)
        im.alpha_composite(bagim(k).crop((4, 0, 28, 48)), (x, 95))
    k = BAGS12[sel]; d.rectangle((44, 60, 130, 88), fill=(8, 8, 16), outline=A.T2); t(im, 48, 61, NAME[k], W, 'small', limit=80); t(im, 48, 74, '%s · %d' % (EFFECT[k][0], EFFECT[k][1]), A.TEXT[5], 'small', limit=80)
    bar(im, [('A', 'Usar'), ('SELECT', 'Tirar'), ('B', 'Atrás')], '%d/12' % len(own)); return im
def panel_list(sel):
    """3. A list: a row for each bag with its picture cut to its top, its name, what it gives and its hits"""
    im = dimmed(); d = ImageDraw.Draw(im); frame_box(d, (5, 21, 234, 140)); own = [k for k in BAGS12 if k is not None]; top = max(0, min(sel - 2, len(own) - 5))
    for j in range(5):
        i = top + j
        if i >= len(own): break
        k = own[i]; y = 25 + j * 23; d.rectangle((9, y, 226, y + 20), fill=A.T1 if i == sel else (12, 136, 130), outline=W if i == sel else (8, 112, 112))
        im.alpha_composite(bagim(k).crop((6, 14, 26, 34)), (12, y + 1)); t(im, 38, y + 4, NAME[k], (8, 8, 16) if i == sel else W, 'small'); t(im, 176, y + 4, EFFECT[k][0], (8, 8, 16) if i == sel else A.TEXT[5], 'small', 'r'); t(im, 222, y + 4, str(EFFECT[k][1]), (8, 8, 16) if i == sel else (192, 232, 224), 'small', 'r')
    d.rectangle((229, 25, 231, 136), fill=(8, 112, 112)); d.rectangle((229, 25 + top * 12, 231, 80 + top * 12), fill=W)
    bar(im, [('A', 'Usar'), ('SELECT', 'Tirar'), ('B', 'Atrás')], '%d/12' % len(own)); return im
def panels():
    sheet('entreno_sacos_panel', [('1. Bandeja de casillas, como la 3DS', panel_cells(1)), ('1b. La misma, con el saco elegido', panel_cells(1, 0)),
                                  ('2. Tira abajo: el entreno sigue a la vista', panel_strip(1)), ('3. Lista con nombre, efecto y golpes', panel_list(1))])
if __name__ == '__main__': panels()
