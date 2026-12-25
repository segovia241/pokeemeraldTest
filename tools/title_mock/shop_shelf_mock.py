#!/usr/bin/env python3
"""The shop as shelves, the one Noom chose of tienda_opciones, in all its states: previews/menu/tienda_estanteria_boceto.png. Real stock,
prices (src/data/items.h) and texts (translations/dex_es.tsv). Five to a shelf, two shelves in sight; with five things or fewer, one shelf
under the awning. Run from the root."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_kit import *
src = open('src/data/items.h').read(); gfx = open('src/data/graphics/items.h').read()
DEX = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1:] for l in open('translations/dex_es.tsv')}
RED, GREEN = (255, 128, 128), (130, 240, 170)
def entry(i):
    g = src[src.index(f'[{i}] ='):]; g = g[:g.index('\n    },')]; pr = re.search(r'\.price = (.*?),\n', g)[1]
    def ev(e):
        q = re.match(r'\((I_\w+|\w+) (>=|==) (GEN_\d)\) \? (.+?) : (.+)$', e)
        if not q: return int(re.match(r'\d+', e)[0])
        v = 9; n = int(q[3][-1]); return ev(q[4]) if (v >= n if q[2] == '>=' else v == n) else ev(q[5])
    pic_ = re.search(r'\.iconPic = (gItemIcon_\w+)', g); pal = re.search(r'\.iconPalette = (gItemIconPalette_\w+)', g)
    a = re.search(re.escape(pic_[1]) + r'\[\] = \w+\("graphics/items/icons/(\w+)\.png', gfx)[1] if pic_ else 'tm'
    q = re.search(re.escape(pal[1]) + r'\[\] = \w+\("graphics/items/icon_palettes/(\w+)\.pal', gfx)[1] if pal else None
    return DEX[i][0], ev(pr), a, q, DEX[i][1]
def stock(w): return [entry('ITEM_' + a) for a in w.split()]
SMALL = stock('POKE_BALL POTION ANTIDOTE PARALYZE_HEAL AWAKENING')
BIG = stock('POKE_BALL GREAT_BALL POTION SUPER_POTION ANTIDOTE PARALYZE_HEAL AWAKENING ESCAPE_ROPE REPEL X_SPEED X_ATTACK X_DEFENSE ORANGE_MAIL')
TMS = [(f'{DEX["ITEM_TM_" + a][0]} {DEX["MOVE_" + a][0]}', entry('ITEM_TM_' + a)[1], 'tm', ty + '_tm_hm', DEX['MOVE_' + a][1]) for a, ty in (('FIRE_BLAST', 'fire'), ('THUNDER', 'electric'), ('BLIZZARD', 'ice'), ('HYPER_BEAM', 'normal'))]

WOOD, TOP, LIP, LIP2 = (13, 19, 36), (120, 160, 214), (40, 58, 96), (26, 38, 66)
def wrap(w, n):
    L, x = [], ''
    for a in w.split():
        if x and m.width(x + ' ' + a) > n: L.append(x); x = a
        else: x = (x + ' ' + a).strip()
    return L + [x]
def picture(g, k=1., line=None):
    im = item(g[2], g[3]); im = im.crop(im.getbbox()); o = Image.new('RGBA', (im.width + 2, im.height + 2)); a = np.array(im)
    if k != 1: a[..., :3] = (a[..., :3] * k).astype(np.uint8)
    im = Image.fromarray(a)
    if line:
        for x, y in ((0, 1), (2, 1), (1, 0), (1, 2)): o.alpha_composite(shadow(im, line), (x, y))
    o.alpha_composite(im, (1, 1)); return o
def shelf(im, y, h, G, on, cash, sold, wide):
    """One shelf: its back, the things, the board and the rail with the prices. y: top; h: down to the board."""
    X0, X1, C = (5, 234, 45) if wide else (5, 228, 44); d = ImageDraw.Draw(im); base = y + h
    for j in range(h): v = j / h; d.line((X0, y + j, X1, y + j), fill=mix((9, 13, 26), (24, 36, 66), v))
    d.line((X0, y, X1, y), fill=(4, 6, 12)); d.line((X0, y + 1, X1, y + 1), fill=(6, 9, 18))
    if on is not None:
        x = X0 + 2 + wide * 1 + on * C + C // 2
        for j in range(2, h): r = 9 + j * 11 // h; q = im.load(); [q.__setitem__((X, y + j), mix(q[X, y + j][:3], (92, 176, 240), .16 + .3 * j / h) + (255,)) for X in range(x - r, x + r + 1)]
    d.rectangle((X0, base, X1, base + 2), fill=TOP); d.line((X0, base, X1, base), fill=(186, 214, 246)); d.rectangle((X0, base + 3, X1, base + 12), fill=LIP); d.line((X0, base + 3, X1, base + 3), fill=(70, 98, 150)); d.line((X0, base + 12, X1, base + 12), fill=(8, 12, 22))
    for i, g in enumerate(G):
        x = X0 + 2 + wide * 1 + i * C + C // 2; o = i == on; gone = g[0] in sold; poor = g[1] > cash; k = .4 if gone else 1.
        d = ImageDraw.Draw(im); d.ellipse((x - 9, base - 1, x + 9, base + 2), fill=(66, 96, 144)); q = picture(g, k, W if o else None); im.alpha_composite(q, (x - q.width // 2, base + 1 - q.height - (2 if o else 0)))
        w = 'Agotado' if gone else str(g[1]) if g[1] else 'Gratis'; n = m.width(w); a, e = x - n // 2 - 4, x - n // 2 + n + 2; d = ImageDraw.Draw(im)
        if o: d.rectangle((a, base + 2, e, base + 12), fill=W); d.line((a, base + 12, e, base + 12), fill=(150, 176, 210)); m.text(im, a + 4, base, w, 'small', (190, 40, 50) if gone or poor else (16, 60, 120), (206, 218, 234))
        else: d.rectangle((a, base + 4, e, base + 11), fill=LIP2); m.text(im, a + 4, base, w, 'small', RED if gone or poor else YEL, INK)
def awning(im, y):
    d = ImageDraw.Draw(im); d.rectangle((3, y, 236, y + 1), fill=(150, 190, 236))
    for i in range(18):
        x = 3 + i * 13; q = (34, 104, 168) if i % 2 else (206, 224, 244); d.rectangle((x, y + 2, x + 12, y + 11), fill=q); d.ellipse((x, y + 6, x + 12, y + 16), fill=mix(q, (0, 0, 0), .18)); d.rectangle((x, y + 2, x + 12, y + 10), fill=q)
    d.rectangle((3, y + 2, 236, y + 3), fill=(96, 146, 204))
def frame(im, y0, y1):
    d = ImageDraw.Draw(im); d.rectangle((2, y0, 237, y1), fill=(4, 6, 12)); d.rectangle((3, y0, 236, y1 - 1), fill=LIP2); d.rectangle((3, y0, 4, y1 - 1), fill=(70, 98, 150)); d.rectangle((235, y0, 236, y1 - 1), fill=(70, 98, 150)); d.rectangle((229, y0, 234, y1 - 1), fill=(10, 14, 26))
def shop(G, k, cash=3000, have=0, top=0, sold=(), foot=None, left=None, col=W, asking=False, sure=False):
    im = backdrop('bag', 'Tienda'); d = ImageDraw.Draw(im); n = m.width(str(cash)); d.ellipse((221 - n, 9, 229 - n, 17), outline=YEL); d.line((225 - n, 11, 225 - n, 15), fill=YEL); t(im, 234, 7, str(cash), at='r')
    one = len(G) <= 5; frame(im, 28, 103)
    if one:
        shelf(im, 42, 48, G, k, cash, sold, True); awning(im, 28)
    else:
        for r in range(2):
            i = (top + r) * 5; shelf(im, 28 + r * 38, 25, G[i:i + 5], k - i if i <= k < i + 5 else None, cash, sold, len(G) <= 10)
        R = -(-len(G) // 5)
        if R > 2: scroll(im, 230, 30, 100, 2 / R, top / (R - 2))
    if asking: im = lit(im, G, k, top, one)
    g = G[k]; panel(im, 3, 105, 236, 142)
    if foot is None:
        t(im, 11, 105, g[0], f='normal'); t(im, 229, 106, f'Tienes x{have}', SOFT, at='r'); L = wrap(g[4], 216)
        if len(L) > 2: print('MORE THAN TWO LINES:', g[0], L)
        for i, w in enumerate(L[:2]): t(im, 11, 118 + i * 11, w, SOFT)
    elif sure:
        n_, = foot; t(im, 11, 107, g[0], f='normal'); t(im, 178, 108, f'x{n_:02d}', f='normal', at='r'); t(im, 11, 124, 'Total', SOFT); t(im, 178, 124, str(n_ * g[1]), YEL, at='r'); yesno(im, 191, 108)
    else:
        n_, = foot; d = ImageDraw.Draw(im); t(im, 11, 107, g[0], f='normal'); t(im, 11, 124, f'Tienes x{have}', SOFT); d.line((92, 111, 92, 136), fill=(44, 60, 92)); d.line((148, 111, 148, 136), fill=(44, 60, 92))
        for y0, y1 in ((114, 109), (133, 138)): d.polygon([(120, y1), (114, y0), (126, y0)], fill=b.EDGE_ON)
        t(im, 121, 115, f'x{n_:02d}', f='normal', at='c'); t(im, 156, 108, 'Total', SOFT); t(im, 229, 108, str(n_ * g[1]), YEL, at='r'); t(im, 156, 124, 'Te queda', SOFT); t(im, 229, 124, str(cash - n_ * g[1]), at='r')
    bar(im, left=left, col=col); return im
def lit(im, G, k, top, one):
    """The shelves go dark and the thing being bought stays lit."""
    o = np.array(dim(im, 28, 104)); r, c_ = (0, k) if one else ((k // 5) - top, k % 5); w = len(G) <= 10; x = 7 + w + c_ * (44 + w); y0, y1 = (45, 103) if one else (28 + r * 38, 66 + r * 38); a = np.array(im); o[y0:y1, x + 4:x + 40] = a[y0:y1, x + 4:x + 40]; return Image.fromarray(o)
if __name__ == '__main__':
    ALL = [a for a in re.findall(r'ITEM_\w+', ' '.join(re.findall(r'\.2byte (ITEM_\w+)', ' '.join(open(f).read() for f in glob.glob('data/maps/*/scripts.inc'))))) if a in DEX and DEX[a][1]]
    over = {a: len(wrap(DEX[a][1], 216)) for a in ALL if len(wrap(DEX[a][1], 216)) > 2}; print(len(set(ALL)), 'items sold; more than two lines:', over)
    print('widest name', max((m.width(DEX[a][0], 'normal'), DEX[a][0]) for a in ALL))
    A = shop(SMALL, 1, have=3)
    Q = shop(BIG, 3, have=2, cash=5200, foot=(5,), left='¿Cuántas?', asking=True)
    Y = shop(BIG, 3, have=2, cash=5200, foot=(5,), left='¿Lo compras?', asking=True, sure=True)
    sheet('tienda_estanteria', [('1. Hasta cinco cosas: una balda con toldo', A), ('2. Hasta diez: dos baldas', shop(BIG[:10], 3, have=2, cash=5200)), ('3. Más de diez: baja de balda en balda', shop(BIG, 11, have=0, top=1, cash=5200)), ('4. Cuántas: lo demás se apaga', Q), ('5. Confirmar', Y), ('6. Comprado', shop(BIG, 3, have=7, cash=1700, left='¡Muchas gracias!')), ('7. Sin dinero: el precio en rojo', shop(BIG, 1, have=0, cash=350, left='No tienes suficiente dinero.', col=(255, 150, 150))), ('8. Máquinas, y una agotada', shop(TMS, 1, have=1, cash=9000, sold=(TMS[1][0],), left='Ese objeto está agotado.', col=(255, 150, 150)))])
    if MISSING: print(MISSING)
