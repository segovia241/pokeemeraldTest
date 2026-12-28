#!/usr/bin/env python3
"""Sketches: ten other ways to lay out the Pokédex's first screen, each built around one idea of comfort (see more at once, find one sooner, press less).
Run from the project's root; writes previews/menu/pokedex_lista_ideas_boceto.png. Sketches only; example data (Hoenn's first twenty, some seen, some caught)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dex_list_designs as D
from dex_list_designs import *
D.FIT = 1
M = D.MONS; K = 6; DARK = (8, 12, 24); PLATE = (22, 28, 46); EDGE = (56, 72, 108); LIT = (26, 70, 120); LIT_E = (140, 205, 255)
PAD = M + [('x', None, 0, 'normal')] * 20
def base(strip=True):
    im = Image.new('RGBA', (240, 160), b.T['back'] + (255,)); D.grid(im, b.T['grid'])
    if strip: ImageDraw.Draw(im).rectangle((0, 0, 239, 13), fill=BACK); t(im, 8, 1, 'Vistos 47'); t(im, 70, 1, 'Atrapados 23')
    return im
def ico(im, i, cx, cy, small=True):
    """an icon around a point; a species not seen: a question mark"""
    n, name, st, ty = PAD[i]
    if not st: t(im, cx, cy - 7, '?', (90, 100, 126), at='c'); return
    g = icon(n); g = g.resize((24, 24), 0) if small else g; g = g.crop(g.getbbox()); im.alpha_composite(g, (cx - g.width // 2, cy - g.height // 2))
def chips(im, i, x, y, right=False):
    L = [c.chip(a) for a in PAD[i][3].split()]; x = x - len(L) * 34 + 2 if right else x; [im.alpha_composite(g, (x + j * 34, y)) for j, g in enumerate(L)]
def line(im, i, y, x=8, x1=232):
    """one line about the chosen one: number, name, types at the right"""
    e = t(im, x, y + 2, '%04d' % (252 + i), SOFT); m.text(im, e + 6, y, PAD[i][1] or '-----', 'narrow', W, INK); chips(im, i, x1, y + 2, True)
def band(d, x0, y, x1, h, on, lean=6):
    q = [(x0 + lean, y), (x1, y), (x1, y + h), (x0, y + h)]; d.polygon(q, fill=LIT if on else PLATE); d.line(q + [q[0]], fill=LIT_E if on else EDGE)
def keys(im, L): bar(im, L + [('B', 'Atrás')])

def i1():
    """1. Honeycomb: thirty-two at once, no names but the chosen one's, in a line below. To find one by its look."""
    im = base(); d = ImageDraw.Draw(im)
    for i in range(32):
        col, r = i % 8, i // 8; x = 10 + col * 27 + (13 if r % 2 else 0) - 6; y = 17 + r * 25
        q = D.hexa(x, y, 28, 23, 6); d.polygon(q, fill=LIT if i == K else (12, 16, 28)); d.line(q + [q[0]], fill=LIT_E if i == K else SKY); ico(im, i, x + 14, y + 12)
        if PAD[i][2] == 2: D.ball(ImageDraw.Draw(im), x + 20, y + 15)
    d = ImageDraw.Draw(im); d.rectangle((0, 120, 239, 143), fill=DARK); d.line((0, 120, 239, 120), fill=EDGE); line(im, K, 124); keys(im, [('START', 'Menú'), ('SELECT', 'Buscar')]); return im
def i2():
    """2. Two columns: eighteen names at once, read as a page. The chosen one's icon and type ride in the bar."""
    im = base(); d = ImageDraw.Draw(im)
    for i in range(18):
        col, r = i // 9, i % 9; x = 4 + col * 118; y = 17 + r * 14; on = i == K; band(d, x, y, x + 114, 12, on, 4); n, name, st, ty = PAD[i]
        if st: D.ball(d, x + 8, y + 2, st == 2)
        t(im, x + 20, y - 1, '%04d' % (252 + i), BLUE if on else SOFT); t(im, x + 46, y - 1, name or '-----', (W if on else (222, 228, 240)) if st else (104, 112, 136), limit=66)
    bar(im, [('SELECT', 'Buscar'), ('B', 'Atrás')]); ico(im, K, 16, 146, False); m.text(im, 34, 145, 'Mudkip', 'normal', W, INK); return im
def i3():
    """3. Carousel: the chosen one large in the middle, its neighbors at the sides, a strip of icons below to see where you are. Left and right, as turning pages."""
    im = base(); d = ImageDraw.Draw(im); d.polygon([(70, 14), (170, 14), (160, 104), (80, 104)], fill=mix(DARK, c.COL['water'], .55)); d.line([(70, 14), (80, 104)], fill=LIT_E); d.line([(170, 14), (160, 104)], fill=LIT_E)
    for j, i in ((-1, K - 1), (1, K + 1)): g = front(PAD[i][0]); a = np.array(g); a[..., :3] = a[..., :3] // 3 + np.array(b.T['back']) * 2 // 3; im.alpha_composite(Image.fromarray(a), (88 + j * 84, 30))
    im.alpha_composite(dg.outlined(front('mudkip'), (230, 244, 255)), (87, 22)); t(im, 120, 84, 'N.º 0258', (200, 222, 250), at='c'); d = ImageDraw.Draw(im); m.text(im, 120 - m.width('Mudkip', 'narrow') // 2, 104, 'Mudkip', 'narrow', W, INK); chips(im, K, 104, 122)
    d.polygon([(8, 60), (16, 52), (16, 68)], fill=LIT_E); d.polygon([(232, 60), (224, 52), (224, 68)], fill=LIT_E)
    d = ImageDraw.Draw(im); d.rectangle((0, 136, 239, 143), fill=DARK)
    for j in range(-9, 10): x = 120 + j * 12; d.rectangle((x - 4, 138, x + 4, 141), fill=LIT_E if j == 0 else SKY if PAD[max(0, K + j)][2] == 2 else EDGE)
    keys(im, [('L/R', 'Saltar 10'), ('SELECT', 'Buscar')]); return im
def i4():
    """4. By type: a row of types above; L and R move along it and the list shows only that type. To build a team."""
    im = base(False); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 17), fill=BACK); T_ = ['bug', 'dark', 'water', 'fire', 'grass', 'normal', 'flying']
    for j, a in enumerate(T_):
        g = c.chip(a); x = 3 + j * 34
        if a != 'water': q = np.array(g); q[..., :3] = q[..., :3] * 2 // 5; g = Image.fromarray(q)
        im.alpha_composite(g, (x, 3))
    d = ImageDraw.Draw(im); d.rectangle((70, 1, 104, 16), outline=W); im.alpha_composite(front('mudkip'), (8, 22)); t(im, 8, 88, 'Agua: vistos 9', SOFT); t(im, 8, 100, 'N.º 0258', SOFT); m.text(im, 8, 112, 'Mudkip', 'narrow', W, INK); chips(im, K, 8, 130)
    for j, i in enumerate((6, 7, 8, 18, 19)):
        y = 21 + j * 24; on = j == 0; band(d, 106, y + 2, 240, 19, on); q = D.hexa(92, y); d.polygon(q, fill=(12, 16, 28)); d.line(q + [q[0]], fill=SKY); ico(im, i, 108, y + 12); n, name, st, ty = PAD[i]; d = ImageDraw.Draw(im)
        if st: D.ball(d, 130, y + 7, st == 2)
        t(im, 142, y + 4, '%04d' % (252 + i), BLUE if on else SOFT); t(im, 168, y + 4, name or '-----', W if st else (104, 112, 136))
    keys(im, [('L/R', 'Tipo'), ('SELECT', 'Buscar')]); return im
def i5():
    """5. With an index at the edge, as an address book: tabs of fifty; L and R jump from tab to tab, so the far end is three presses away."""
    im = base(); d = ImageDraw.Draw(im); im.alpha_composite(front('mudkip'), (6, 22)); t(im, 8, 90, 'N.º 0258', SOFT); m.text(im, 8, 102, 'Mudkip', 'narrow', W, INK); chips(im, K, 8, 122)
    for j in range(5):
        i = K - 2 + j; y = 17 + j * 25; on = i == K; band(d, 96, y + 2, 208, 19, on); q = D.hexa(82, y); d.polygon(q, fill=(12, 16, 28)); d.line(q + [q[0]], fill=SKY); ico(im, i, 98, y + 12); n, name, st, ty = PAD[i]; d = ImageDraw.Draw(im)
        if st: D.ball(d, 119, y + 7, st == 2)
        t(im, 131, y + 4, '%04d' % (252 + i), BLUE if on else SOFT); t(im, 157, y + 4, name or '-----', (W if on else (222, 228, 240)) if st else (104, 112, 136), limit=50)
    for j, a in enumerate(('001', '051', '101', '151', '201', '251', '301', '351')):
        y = 16 + j * 16; on = j == 5; d.polygon([(214, y), (240, y), (240, y + 14), (210, y + 14)], fill=LIT if on else PLATE); d.line([(210, y + 14), (214, y), (240, y)], fill=LIT_E if on else EDGE); t(im, 237, y, a, W if on else SOFT, at='r')
    keys(im, [('L/R', 'Bloque'), ('SELECT', 'Buscar')]); return im
def i6():
    """6. With its habitat in sight: under the picture a small map lights where the chosen one lives, so the area needs no page of its own."""
    import dex_area_mock as A
    im = base(); d = ImageDraw.Draw(im); im.alpha_composite(front('zigzagoon'), (0, 13)); mp = A.H.render('tools/kuronia/region_map/regions/hoenn').convert('RGBA'); mp = A.focus(mp, *A.where('SPECIES_ZIGZAGOON')).crop((0, 16, 240, 144)).resize((90, 48), Image.BILINEAR)
    im.alpha_composite(mp, (4, 94)); d.rectangle((3, 93, 94, 142), outline=SKY); e_ = t(im, 6, 79, '0263', SOFT); m.text(im, e_ + 5, 77, 'Zigzagoon', 'narrow', W, INK); chips(im, 11, 64, 58)
    for j in range(9):
        i = 7 + j; y = 17 + j * 14; on = i == 11; band(d, 100, y, 236, 12, on, 4); n, name, st, ty = PAD[i]
        if st: D.ball(d, 108, y + 2, st == 2)
        t(im, 120, y - 1, '%04d' % (252 + i), BLUE if on else SOFT); t(im, 146, y - 1, name or '-----', (W if on else (222, 228, 240)) if st else (104, 112, 136))
    keys(im, [('START', 'Menú'), ('SELECT', 'Buscar')]); return im
def i7():
    """7. The entry first: what one wants to know (type, size, where it lives, its text) fills the screen while moving; the list is a thin dock of icons at the right."""
    im = base(False); d = ImageDraw.Draw(im); col = c.COL['water']
    for y in range(0, 144): d.line((0, y, 199, y), fill=mix(DARK, col, .62 - .25 * y / 144))
    d.line((200, 0, 200, 143), fill=mix(col, W, .6)); im.alpha_composite(dg.outlined(front('mudkip'), mix(col, W, .85)), (5, 6)); t(im, 78, 6, 'N.º 0258', mix(col, W, .7)); m.text(im, 78, 18, 'Mudkip', 'narrow', W, INK); D.ball(d, 186, 9); chips(im, K, 78, 36); t(im, 78, 52, 'Pez Lodo', mix(col, W, .7))
    for j, (a, v) in enumerate((('Altura', '0,4 m'), ('Peso', '7,6 kg'), ('Vive en', 'No se sabe'))): y = 74 + j * 12; t(im, 8, y, a, mix(col, W, .7)); t(im, 194, y, v, at='r')
    d.line((8, 112, 194, 112), fill=mix(col, W, .45)); [t(im, 8, 114 + j * 13, a, limit=186) for j, a in enumerate(('La aleta de su cabeza nota cómo', 'se mueven el agua y el aire.'))]
    for j in range(6):
        i = K - 2 + j; y = 3 + j * 24; q = D.hexa(205, y, 31, 22, 7); d = ImageDraw.Draw(im); d.polygon(q, fill=LIT if i == K else (12, 16, 28)); d.line(q + [q[0]], fill=LIT_E if i == K else SKY); ico(im, i, 220, y + 11)
    keys(im, [('A', 'Más páginas'), ('SELECT', 'Buscar')]); return im
def i8():
    """8. By families: each row one line of evolution, linked; one sees at once which stage is missing."""
    im = base(); d = ImageDraw.Draw(im); F = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10), (11, 12)]
    for j, fam in enumerate(F):
        y = 17 + j * 25; on = K in fam; band(d, 2, y + 2, 238, 19, on, 5); got = sum(PAD[i][2] == 2 for i in fam)
        for q_, i in enumerate(fam):
            x = 12 + q_ * 46; q = D.hexa(x, y); d = ImageDraw.Draw(im); d.polygon(q, fill=(12, 16, 28)); d.line(q + [q[0]], fill=LIT_E if i == K else SKY, width=2 if i == K else 1); ico(im, i, x + 16, y + 12)
            if q_: ImageDraw.Draw(im).polygon([(x - 10, y + 8), (x - 5, y + 12), (x - 10, y + 16)], fill=SKY)
        d = ImageDraw.Draw(im); nm = PAD[K][1] if on else (PAD[fam[0]][1] or '-----'); t(im, 150, y + 4, nm, W if on else (200, 208, 226)); t(im, 234, y + 4, '%d/%d' % (got, len(fam)), YEL if got == len(fam) else SOFT, at='r')
    keys(im, [('START', 'Menú'), ('SELECT', 'Buscar')]); return im
def i9():
    """9. By places, as the habitat list of Black 2 and White 2: the places visited at the left, who lives in the chosen one at the right. To finish a route."""
    im = base(); d = ImageDraw.Draw(im)
    for j, (a, v, done) in enumerate((('Ruta 101', '3/3', 1), ('Ruta 102', '4/6', 0), ('Ruta 103', '2/3', 0), ('Bosque Petalia', '1/5', 0), ('Ruta 104', '0/6', 0), ('Ruta 116', '0/5', 0), ('Cueva Granito', '0/6', 0), ('Ruta 110', '0/8', 0), ('Ruta 117', '0/7', 0))):
        y = 17 + j * 14; on = j == 1; band(d, 2, y, 112, 12, on, 4); t(im, 12, y - 1, a, W if on else (200, 208, 226), limit=72); t(im, 108, y - 1, v, YEL if done else BLUE if on else SOFT, at='r')
    t(im, 120, 15, 'Hierba', SOFT)
    for q_, i in enumerate((9, 11, 13, 18, 12, 17)):
        x = 118 + q_ % 3 * 40; y = 29 + q_ // 3 * 30; q = D.hexa(x, y, 36, 26, 8); d = ImageDraw.Draw(im); d.polygon(q, fill=LIT if q_ == 1 else (12, 16, 28)); d.line(q + [q[0]], fill=LIT_E if q_ == 1 else SKY); ico(im, i, x + 18, y + 13, False)
        if PAD[i][2] == 2: D.ball(ImageDraw.Draw(im), x + 26, y + 17)
    d = ImageDraw.Draw(im); d.line((118, 92, 236, 92), fill=EDGE); t(im, 120, 94, 'Agua', SOFT); t(im, 234, 94, 'Sin explorar', (104, 112, 136), at='r'); d.rectangle((116, 112, 239, 143), fill=DARK); d.line((116, 112, 239, 112), fill=EDGE); t(im, 120, 113, '0263', SOFT); m.text(im, 146, 111, 'Zigzagoon', 'narrow', W, INK); chips(im, 11, 120, 129)
    keys(im, [('L/R', 'Hierba, agua, pesca'), ('SELECT', 'Buscar')]) if False else keys(im, [('L/R', 'Terreno'), ('SELECT', 'Buscar')]); return im
def i10():
    """10. As the PC's boxes, with a filter above: all, seen, caught, missing. Twenty-eight at once; to finish the Pokédex."""
    im = base(False); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=BACK)
    for j, (a, n_) in enumerate((('Todos', '386'), ('Vistos', '47'), ('Tengo', '23'), ('Faltan', '363'))):
        x = 2 + j * 59; on = j == 0; q = [(x + 5, 1), (x + 57, 1), (x + 52, 13), (x, 13)]; d.polygon(q, fill=LIT if on else (16, 22, 36)); d.line(q + [q[0]], fill=LIT_E if on else (40, 58, 86)); t(im, x + 8, 0, a, W if on else SOFT); t(im, x + 51, 0, n_, YEL if on else (104, 112, 136), at='r')
    for i in range(28):
        col, r = i % 7, i // 7; x = 4 + col * 33; y = 19 + r * 25; on = i == K; d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + 30, y + 22), 3, fill=LIT if on else (14, 19, 33), outline=LIT_E if on else EDGE); ico(im, i, x + 15, y + 11)
        if PAD[i][2] == 2: D.ball(ImageDraw.Draw(im), x + 21, y + 13)
    d = ImageDraw.Draw(im); d.rectangle((0, 120, 239, 143), fill=DARK); d.line((0, 120, 239, 120), fill=EDGE); line(im, K, 124); keys(im, [('L/R', 'Filtro'), ('SELECT', 'Buscar')]); return im
if __name__ == '__main__':
    L = [('1. Panal: 32 a la vez', i1), ('2. Dos columnas: 18 nombres', i2), ('3. Carrusel: uno grande y sus vecinos', i3), ('4. Por tipo', i4), ('5. Con índice lateral de bloques', i5), ('6. Con el hábitat a la vista', i6),
         ('7. La ficha primero, lista en un lateral', i7), ('8. Por familias evolutivas', i8), ('9. Por zonas', i9), ('10. Como las cajas, con filtro', i10)]
    sheet('pokedex_lista_ideas', [(a, f()) for a, f in L]); print('letters the font lacks:', MISSING) if MISSING else None
