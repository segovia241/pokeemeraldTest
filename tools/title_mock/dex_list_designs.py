#!/usr/bin/env python3
"""Sketches: four whole designs for the Pokédex's first screen (the list), to choose a direction. Run from the project's root; writes
previews/menu/pokedex_lista_disenos_boceto.png. In all of them the icon's frame is the one of Black 2 and White 2's list at its size there
(six sides, pointed left and right, 32x23, taller than its band of 19, rows 24 apart) and is the same chosen or not: what shows the choice is the band,
the name and the big picture. Sketches only; example data."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_kit import *
from PIL import ImageChops
MONS = [('treecko', 'Treecko', 2, 'grass'), ('grovyle', 'Grovyle', 1, 'grass'), ('sceptile', None, 0, 'grass'), ('torchic', 'Torchic', 1, 'fire'), ('combusken', 'Combusken', 2, 'fire fighting'), ('blaziken', 'Blaziken', 1, 'fire'),
        ('mudkip', 'Mudkip', 2, 'water'), ('marshtomp', 'Marshtomp', 1, 'water'), ('swampert', None, 0, 'water'), ('poochyena', 'Poochyena', 2, 'dark'), ('mightyena', 'Mightyena', 1, 'dark'), ('zigzagoon', 'Zigzagoon', 2, 'normal'),
        ('linoone', None, 0, 'normal'), ('wurmple', 'Wurmple', 2, 'bug'), ('silcoon', 'Silcoon', 1, 'bug'), ('beautifly', 'Beautifly', 2, 'bug flying'), ('cascoon', None, 0, 'bug'), ('dustox', None, 0, 'bug'), ('lotad', 'Lotad', 2, 'water'), ('lombre', None, 0, 'water')]
BASE = 252
JOHTO = [('totodile', 'Totodile', 2, 'water'), ('croconaw', 'Croconaw', 1, 'water'), ('feraligatr', 'Feraligatr', 2, 'water'), ('sentret', 'Sentret', 2, 'normal'), ('furret', None, 0, 'normal')]      # 158 to 162, to try a long name and a big picture
import re as _re, glob as _glob
ELEV = {}               # how high each one floats in battle (enemyMonElevation): with the game's Gen 3 shadows (B_ENEMY_MON_SHADOW_STYLE), only those that float cast one
for f_ in _glob.glob('src/data/pokemon/species_info/*.h'):
    for blk in open(f_, encoding='utf-8').read().split('[SPECIES_')[1:]:
        m_ = _re.search(r'enemyMonElevation = (?:\w+ \? )?(\d+)', blk)
        if m_: ELEV.setdefault(blk[:blk.index(']')].lower(), int(m_[1]))
K = 6                                                       # the chosen one: Mudkip
GOLD, SKY = (240, 196, 64), (84, 176, 240)
def ball(d, x, y, on=True):
    d.ellipse((x, y, x + 8, y + 8), fill=(232, 60, 60) if on else (40, 48, 68), outline=(8, 8, 16)); d.pieslice((x, y, x + 8, y + 8), 0, 180, fill=W if on else (60, 68, 92), outline=(8, 8, 16)); d.rectangle((x + 3, y + 3, x + 5, y + 5), fill=W, outline=(8, 8, 16))
def hexa(x, y, w=32, h=23, tip=7): m_ = y + h // 2; return [(x, m_), (x + tip, y), (x + w - tip, y), (x + w, m_), (x + w - tip, y + h), (x + tip, y + h)]
FIT = 0                 # how an icon is kept inside its frame. 0: not at all (it stands out). 1: every icon at three quarters of its size. 2: whole size, cut by the frame
def frame(im, x, y, i, col, fill=(12, 16, 28)):
    """the icon in its frame; a species not seen yet: a question mark"""
    d = ImageDraw.Draw(im); q = hexa(x, y); d.polygon(q, fill=fill); n, name, st, ty = MONS[i]
    if st:
        g = icon(n)
        if FIT == 1: g = g.resize((24, 24), 0)
        g = g.crop(g.getbbox())
        if FIT == 2:
            L = Image.new('RGBA', im.size, 0); L.alpha_composite(g, (x + 16 - g.width // 2, y + 11 - g.height // 2)); k = Image.new('L', im.size, 0); ImageDraw.Draw(k).polygon(hexa(x + 1, y + 1, 30, 21, 6), fill=255); L.putalpha(ImageChops.multiply(L.getchannel('A'), k)); im.alpha_composite(L)
        else: im.alpha_composite(g, (x + 16 - g.width // 2, (y + 11 - g.height // 2) if FIT else (y + 21 - g.height)))
    else: t(im, x + 16, y + 4, '?', (90, 100, 126), at='c')
    ImageDraw.Draw(im).line(q + [q[0]], fill=col)
def grid(im, col):
    d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=col)
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=col)
def who(im, x, y, ink=W, soft=SOFT, k=K, plate=None):
    """the chosen one: number, name, type"""
    n, name, st, ty = MONS[k]
    if plate: d = ImageDraw.Draw(im); d.polygon([(x - 4, y - 1), (x + 80, y - 1), (x + 74, y + 41), (x - 4, y + 41)], fill=plate)
    t(im, x, y, 'N.º %04d' % (BASE + k), soft); t(im, x, y + 12, name, ink, 'narrow'); im.alpha_composite(c.chip(ty), (x, y + 28))
def rows(im, y0, n, band, off=lambda j: 0, x=92, fade=None):
    """the list: frame, then a leaning band that begins behind it with the ball, the number and the name. band(on) -> (fill, edge, number color, name color)"""
    first = K - n // 2
    for j in range(n):
        i = first + j; name, st = MONS[i][1], MONS[i][2]; on = i == K; y = y0 + j * 24; xx = x + off(j); fill, edge, cn, cm = band(on); d = ImageDraw.Draw(im)
        q = [(xx + 20, y + 2), (240, y + 2), (240, y + 21), (xx + 14, y + 21)]; d.polygon(q, fill=fill)
        if edge: d.line([q[3], q[0], q[1]], fill=edge); d.line([q[3], q[2]], fill=edge)
        if st: ball(d, xx + 37, y + 7, st == 2)
        t(im, xx + 49, y + 4, '%04d' % (BASE + i), cn); t(im, xx + 75, y + 4, name or '-----', cm if st else (104, 112, 136), limit=239 - xx - 75)
    for j in range(n): frame(im, x + off(j), y0 + j * 24, first + j, GOLD)

def a():
    """1. Ours, with that list: the menus' dark background, a strip above for seen and caught, five rows"""
    im = Image.new('RGBA', (240, 160), b.T['back'] + (255,)); grid(im, b.T['grid']); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 13), fill=BACK); d.line((0, 14, 239, 14), fill=LINE); t(im, 6, 1, 'Pokédex de Hoenn'); t(im, 166, 1, 'Vistos 47', SOFT, at='r'); t(im, 234, 1, 'Atrapados 23', SOFT, at='r')
    im.alpha_composite(front('mudkip'), (10, 26)); who(im, 8, 96); rows(im, 19, 5, lambda on: ((26, 70, 120), (140, 205, 255), BLUE, W) if on else ((22, 28, 46), (56, 72, 108), SOFT, (222, 228, 240))); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im
def b_():
    """2. The Pokédex's red: red above, dark bands, a white strip, the chosen band black with white letters, the ones above it paler"""
    im = Image.new('RGBA', (240, 160), (200, 44, 44, 255)); grid(im, (184, 36, 38)); d = ImageDraw.Draw(im); d.polygon([(0, 84), (240, 60), (240, 144), (0, 144)], fill=(36, 36, 44)); d.line((0, 84, 240, 60), fill=(20, 20, 26), width=2)
    d.rectangle((0, 0, 239, 13), fill=(240, 240, 244)); d.line((0, 14, 239, 14), fill=(60, 16, 20)); m.text(im, 6, 1, 'Pokédex de Hoenn', 'small', (40, 40, 52), (200, 204, 214)); m.text(im, 124, 1, 'Vistos 47', 'small', (40, 40, 52), (200, 204, 214)); m.text(im, 176, 1, 'Atrapados 23', 'small', (40, 40, 52), (200, 204, 214))
    im.alpha_composite(dg.outlined(front('mudkip'), (250, 250, 250)), (8, 24)); who(im, 8, 98, plate=(24, 24, 30))
    rows(im, 19, 5, lambda on: ((12, 12, 16), GOLD, GOLD, W) if on else ((52, 26, 32), None, (236, 200, 200), (250, 236, 236))); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im
def c_():
    """3. The wheel: the list bends around a big Poké Ball that holds the chosen one's picture, as the dial of Diamond and Pearl's"""
    im = Image.new('RGBA', (240, 160), (14, 20, 40, 255)); grid(im, (20, 28, 52)); d = ImageDraw.Draw(im); cx, cy, r = 44, 76, 58
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(24, 34, 64), outline=SKY, width=2); d.pieslice((cx - r + 3, cy - r + 3, cx + r - 3, cy + r - 3), 180, 360, fill=(150, 40, 48)); d.rectangle((cx - r + 2, cy - 3, cx + r - 2, cy + 3), fill=(10, 14, 28)); d.ellipse((cx - 38, cy - 38, cx + 38, cy + 38), fill=(16, 22, 42), outline=(10, 14, 28), width=3)
    im.alpha_composite(front('mudkip'), (cx - 32, cy - 34)); t(im, 6, 1, 'Vistos 47', SOFT); t(im, 234, 1, 'Atrapados 23', SOFT, at='r')
    rows(im, 13, 5, lambda on: ((26, 70, 120), (140, 205, 255), BLUE, W) if on else ((22, 28, 46), (56, 72, 108), SOFT, (222, 228, 240)), off=lambda j: (22, 6, 0, 6, 22)[j], x=100)
    d = ImageDraw.Draw(im); d.rectangle((0, 132, 99, 143), fill=(14, 20, 40)); t(im, 6, 131, 'N.º 0258', SOFT); m.text(im, 50, 130, 'Mudkip', 'narrow', W, INK); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im
def d_():
    """4. The honeycomb: no rows; twenty frames at once, the chosen one lit, and its data at the left"""
    im = Image.new('RGBA', (240, 160), b.T['back'] + (255,)); grid(im, b.T['grid']); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 13), fill=BACK); d.line((0, 14, 239, 14), fill=LINE); t(im, 6, 1, 'Pokédex de Hoenn'); t(im, 166, 1, 'Vistos 47', SOFT, at='r'); t(im, 234, 1, 'Atrapados 23', SOFT, at='r')
    im.alpha_composite(front('mudkip'), (4, 24)); who(im, 6, 92); ball(ImageDraw.Draw(im), 60, 95)
    for i in range(20):
        r, q = divmod(i, 4); x = 78 + q * 34 + (17 if r % 2 else 0); y = 19 + r * 25; frame(im, x, y, i, GOLD, (26, 70, 120) if i == K else (12, 16, 28))
        if MONS[i][2] == 2: ball(ImageDraw.Draw(im), x + 24, y + 15)
    bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im

# --- The one Noom chose, polished: the wheel, in our palette (the menus' dark blue, sky-blue frames), with no Poké Ball behind the picture
# --- the left side of the wheel, five ways. Each draws the chosen one's picture, number, name and type between x = 0 and about 90
def _data(im, k, x, y, ink=W, soft=SOFT):
    n, name, st, ty = MONS[k]; t(im, x, y, 'N.º %04d' % (BASE + k), soft); t(im, x, y + 12, name if st else 'Sin datos', ink if st else soft, 'narrow'); [im.alpha_composite(c.chip(a_), (x + i_ * 34, y + 29)) for i_, a_ in enumerate(ty.split())] if st else None
def _pic(im, k, x, y, edge=None):
    n, name, st, ty = MONS[k]
    if st: g = front(n); im.alpha_composite(dg.outlined(g, edge) if edge else g, (x - (1 if edge else 0), y - (1 if edge else 0)))
    else: t(im, x + 32, y + 24, '?', (90, 100, 126), 'normal', 'c')
def left_plain(im, k): _pic(im, k, 12, 22); _data(im, k, 8, 92)
def left_base(im, k):
    """a stand under the picture, as a battle's, and the data on a leaning plate cut as the list's bands"""
    d = ImageDraw.Draw(im); d.ellipse((10, 70, 78, 90), fill=(26, 70, 120), outline=(140, 205, 255)); d.ellipse((18, 74, 70, 86), fill=(34, 90, 150)); _pic(im, k, 12, 20)
    q = [(0, 97), (90, 97), (80, 141), (0, 141)]; d = ImageDraw.Draw(im); d.polygon(q, fill=(22, 28, 46)); d.line([q[0], q[1], q[2], q[3]], fill=(56, 72, 108)); _data(im, k, 8, 98)
def left_number(im, k):
    """the number, huge and faint, behind the picture"""
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 46); d = ImageDraw.Draw(im); d.text((-2, 24), '%03d' % (BASE + k), font=F, fill=(26, 38, 68)); _pic(im, k, 14, 24); n, name, st, ty = MONS[k]
    t(im, 8, 96, name if st else 'Sin datos', W if st else SOFT, 'narrow'); d = ImageDraw.Draw(im); d.line((8, 113, 84, 113), fill=SKY); st and im.alpha_composite(c.chip(ty), (8, 118))
def left_type(im, k):
    """the left side takes the color of the chosen one's (first) type. Its edge is an arc that runs beside the list's frames, so picture and wheel read as one piece;
    the data on a darker shade of the same color; the picture edged in a light shade, with a shadow under it"""
    n, name, st, ty = MONS[k]; col = c.COL[ty.split()[0]] if st else (70, 78, 100); dark = (8, 12, 24); f = Image.new('RGBA', (240, 160), 0); fd = ImageDraw.Draw(f)
    for y in range(14, 144): fd.line((0, y, 120, y), fill=mix(dark, col, .70 - .22 * (y - 14) / 130) + (255,))             # lighter above, deeper below
    if TEX == 1:                                            # the menus' grid, in the type's tint
        for x in range(0, 120, 6): fd.line((x, 14, x, 144), fill=mix(dark, col, .56) + (255,))
        for y in range(18, 144, 6): fd.line((0, y, 120, y), fill=mix(dark, col, .56) + (255,))
    if TEX == 2:                                            # rings around the wheel's own center: the arc's echo
        for r in range(150, 260, 14): fd.ellipse((176 - r, 79 - r, 176 + r, 79 + r), outline=mix(dark, col, .80) + (255,))
    edge = lambda y: 86 + .00555 * (y - 79) ** 2; P = [(0, 14)] + [(edge(y), y) for y in range(14, 145)] + [(0, 144)]; k_ = Image.new('L', (240, 160), 0); ImageDraw.Draw(k_).polygon(P, fill=255)
    g = Image.new('RGBA', (240, 160), 0); g.paste(f, (0, 0), k_); im.alpha_composite(g); d = ImageDraw.Draw(im); d.line(P[1:-1], fill=mix(col, W, .65), width=2)
    if MARK and st:      # the type's own icon (Kuronia's, 16x16), large and in one tint of the side's color, behind the picture. The tint: over 1 toward white, under 1 toward dark
        z, cx_, cy_, tint = MARK; g = Image.open('tools/kuronia/tessera/type_icons/%s.png' % ty.split()[0]).convert('RGBA'); a_ = np.array(g); on_ = a_[..., 3] > 127
        o_ = np.zeros((16, 16, 4), np.uint8); o_[on_] = (mix(col, W, tint - 1) if tint > 1 else mix(dark, col, tint)) + (255,); g = Image.fromarray(o_).resize((16 * z, 16 * z), 0); L_ = Image.new('RGBA', (240, 160), 0); L_.alpha_composite(g, (cx_ - 8 * z, cy_ - 8 * z)); q_ = Image.new('RGBA', (240, 160), 0); q_.paste(L_, (0, 0), k_); im.alpha_composite(q_)
    soft = mix(col, W, .7); chips = [c.chip(a_) for a_ in ty.split()] if st else []; nm = name if st else 'Sin datos'; num = 'N.º %04d' % (BASE + k)
    def plate(y0):
        q = Image.new('RGBA', (240, 160), 0); ImageDraw.Draw(q).rectangle((0, y0, 120, 143), fill=mix(dark, col, .22) + (235,)); g = Image.new('RGBA', (240, 160), 0); g.paste(q, (0, 0), k_); im.alpha_composite(g); ImageDraw.Draw(im).line((0, y0, edge(y0) - 2, y0), fill=mix(col, W, .45))
    def pic(y):
        if st and ELEV.get(n, 0) > 0: ImageDraw.Draw(im).ellipse((24, y + 58, 64, y + 67), fill=mix(dark, col, .30))        # a shadow only for one that has it in battle (it floats)
        _pic(im, k, 12, y - min(ELEV.get(n, 0), 8) // 2 if st else y, mix(col, W, .85) if st else None)
    if DATA == 0:       # as it was: number, name, type, one under another
        pic(22); plate(96); _data(im, k, 7, 98, W, soft)
    if DATA == 1:       # the number a small tab in the corner above; below, the name alone and big, and the type beside the ball
        pic(26); d = ImageDraw.Draw(im); d.polygon([(0, 14), (50, 14), (44, 27), (0, 27)], fill=mix(dark, col, .22)); d.line([(50, 14), (44, 27), (0, 27)], fill=mix(col, W, .45)); t(im, 5, 14, num, soft)
        plate(106); t(im, 7, 107, nm, W if st else soft, 'narrow'); [im.alpha_composite(g, (7 + i_ * 34, 126)) for i_, g in enumerate(chips)]
    if DATA == 2:       # all of it centered under the picture
        pic(20); plate(94); cx = 44; t(im, cx, 95, num, soft, at='c'); t(im, cx, 106, nm, W if st else soft, 'narrow', 'c'); x0_ = cx - (len(chips) * 34 - 2) // 2; [im.alpha_composite(g, (x0_ + i_ * 34, 126)) for i_, g in enumerate(chips)]
    if DATA == 3:       # two lines: number and name on one, the type under them; the picture gets the room
        pic(28 + DROP); plate(110); e = t(im, 7, 113, '%04d' % (BASE + k), soft); t(im, e + 6, 111, nm, W if st else soft, 'narrow'); [im.alpha_composite(g, (7 + i_ * 34, 129)) for i_, g in enumerate(chips)]
def left_hex(im, k):
    """the picture in a frame of the list's shape, large; the data loose under it"""
    d = ImageDraw.Draw(im); q = hexa(3, 18, 86, 70, 16); d.polygon(q, fill=(12, 16, 28)); d.line(q + [q[0]], fill=SKY, width=2); _pic(im, k, 14, 21); _data(im, k, 10, 94)
OURS = dict(back=b.T['back'], grid=b.T['grid'], plate=(22, 28, 46), edge=(56, 72, 108), lit=(26, 70, 120), lit_e=(140, 205, 255), num=SOFT, num_on=BLUE, name=(222, 228, 240), name_on=W, none=(104, 112, 136), frame=SKY, cell=(12, 16, 28), strip=BACK)
PALS_ = {   # the list's colors (the left side keeps the type's; the bar below is every screen's)
    'Nuestra (azul)': OURS,
    'Roja, como la Pokédex': dict(OURS, back=(120, 22, 28), grid=(136, 30, 34), plate=(44, 22, 26), edge=(196, 84, 84), lit=(16, 14, 18), lit_e=(240, 196, 64), num=(236, 190, 190), num_on=(240, 196, 64), name=(250, 236, 236), frame=(240, 196, 64), cell=(40, 12, 16), strip=(20, 10, 12), none=(168, 120, 120)),
    'Grafito y dorado': dict(OURS, back=(26, 28, 34), grid=(34, 36, 44), plate=(44, 46, 56), edge=(92, 94, 108), lit=(88, 70, 22), lit_e=(250, 210, 90), num=(170, 172, 184), num_on=(250, 220, 120), name=(232, 232, 238), frame=(240, 196, 64), cell=(16, 17, 22), strip=(12, 12, 16), none=(112, 114, 126)),
    'Verde Esmeralda': dict(OURS, back=(10, 40, 34), grid=(16, 50, 42), plate=(18, 58, 50), edge=(60, 130, 106), lit=(24, 110, 84), lit_e=(150, 250, 200), num=(150, 200, 180), num_on=(190, 255, 220), name=(226, 244, 236), frame=(110, 230, 170), cell=(8, 26, 22), strip=(4, 18, 16), none=(92, 132, 118)),
    'Morada': dict(OURS, back=(30, 18, 52), grid=(40, 26, 66), plate=(44, 30, 74), edge=(110, 84, 160), lit=(96, 50, 150), lit_e=(220, 180, 255), num=(180, 164, 210), num_on=(232, 208, 255), name=(236, 228, 246), frame=(196, 150, 255), cell=(20, 12, 36), strip=(14, 8, 26), none=(118, 104, 146)),
    'Clara': dict(OURS, back=(226, 232, 240), grid=(212, 220, 232), plate=(248, 250, 252), edge=(150, 168, 196), lit=(44, 110, 190), lit_e=(20, 60, 120), num=(96, 110, 136), num_on=(210, 232, 255), name=(36, 44, 64), name_on=W, frame=(44, 110, 190), cell=(240, 244, 250), strip=(36, 44, 64), none=(150, 160, 178)),
}
SINNOH = {  # after the Sinnoh games' own colors, from memory of their covers: Diamond's icy blue and silver, Pearl's nacre pink and lilac, Platinum's grey metal, gold and near-black
    'Diamante: azul hielo y plata': dict(OURS, back=(18, 44, 78), grid=(26, 56, 94), plate=(30, 66, 110), edge=(120, 176, 226), lit=(214, 236, 250), lit_e=(255, 255, 255), num=(168, 204, 236), num_on=(40, 96, 160), name=(232, 244, 255), name_on=(16, 44, 84), frame=(176, 224, 255), cell=(10, 30, 58), strip=(8, 22, 44), none=(110, 146, 184)),
    'Perla: rosa nácar y lila': dict(OURS, back=(74, 30, 62), grid=(88, 40, 76), plate=(104, 46, 88), edge=(226, 150, 196), lit=(250, 226, 238), lit_e=(255, 255, 255), num=(236, 186, 214), num_on=(168, 60, 120), name=(255, 238, 246), name_on=(92, 24, 64), frame=(255, 196, 226), cell=(52, 18, 42), strip=(40, 12, 32), none=(176, 120, 150)),
    'Platino: metal gris, dorado y negro': dict(OURS, back=(34, 34, 40), grid=(44, 44, 52), plate=(58, 58, 68), edge=(150, 150, 164), lit=(202, 204, 212), lit_e=(250, 214, 96), num=(184, 184, 196), num_on=(150, 104, 16), name=(238, 238, 244), name_on=(24, 24, 30), frame=(236, 198, 84), cell=(18, 18, 22), strip=(12, 12, 16), none=(122, 122, 136)),
    'Sinnoh: las tres juntas': dict(OURS, back=(22, 36, 70), grid=(30, 46, 84), plate=(40, 52, 96), edge=(150, 160, 190), lit=(228, 232, 240), lit_e=(255, 176, 214), num=(176, 200, 236), num_on=(196, 72, 132), name=(236, 242, 252), name_on=(24, 36, 72), frame=(140, 208, 255), cell=(12, 22, 46), strip=(10, 16, 34), none=(116, 134, 170)),
}
UNIDA = {   # one palette for the three Sinnoh games at once, and letters always light on dark: Diamond's blue, Pearl's pink, Platinum's silver and gold
    'Índigo: azul y rosa mezclados, marcos plata': dict(OURS, back=(30, 28, 72), grid=(40, 38, 88), plate=(44, 42, 96), edge=(150, 154, 190), lit=(40, 88, 168), lit2=(170, 62, 128), lit_e=(255, 214, 236), num=(190, 196, 226), num_on=(255, 226, 150), name=(238, 240, 250), name_on=W, frame=(206, 212, 228), cell=(16, 16, 40), strip=(12, 12, 30), none=(124, 126, 162)),
    'Fondo de azul a rosa, fila en platino oscuro': dict(OURS, back=(20, 52, 104), back2=(104, 36, 86), grid=(0, 0, 0), plate=(26, 30, 56), edge=(170, 176, 200), lit=(70, 72, 84), lit_e=(250, 214, 96), num=(196, 206, 232), num_on=(250, 220, 120), name=(240, 242, 250), name_on=W, frame=(214, 220, 234), cell=(14, 18, 38), strip=(10, 12, 26), none=(132, 138, 168)),
    'Platino de base, fila de azul a rosa': dict(OURS, back=(36, 38, 48), grid=(46, 48, 60), plate=(56, 58, 72), edge=(140, 144, 162), lit=(44, 104, 184), lit2=(190, 74, 138), lit_e=(255, 255, 255), num=(184, 188, 204), num_on=(255, 226, 150), name=(238, 240, 246), name_on=W, frame=(236, 198, 84), cell=(18, 19, 26), strip=(12, 12, 18), none=(122, 126, 142)),
}
BW2 = dict(OURS,     # measured on the capture of Black 2 and White 2's Pokédex that Noom sent (a JPEG: the values are near, not exact): its red with a darker grid, near-black bands and bars, grey edges, gold frames and accents, white letters
           back=(182, 37, 20), grid=(150, 28, 14), plate=(26, 24, 24), edge=(96, 92, 90), lit=(8, 6, 6), lit_e=(217, 172, 70), num=(196, 196, 200), num_on=(232, 190, 80), name=(240, 240, 240), name_on=W, none=(132, 128, 128),
           frame=(217, 172, 70), cell=(44, 40, 38), strip=(24, 24, 24))
PAL = OURS
FADE = 0                # how much of the list's first and last row is left (0: whole)
DROP = 0                # how much lower than the first version the picture stands
MARK = None             # the type's icon behind the picture: (times its size, center x, center y, how much of the type's color)
DATA = 0                # how the chosen one's data are laid out on the type-colored side
TEX = 0                 # what the type-colored side carries over its shading. 0: nothing. 1: the menus' grid. 2: rings
LEFT = [left_plain, left_base, left_number, left_type, left_hex]
def wheel(k, fit=1, nr=5, pitch=26, y0=16, off=(15, 5, 0, 5, 15), at=2, left=0, tex=0, data=0, fade=0, pal=None, mark=None, drop=0):
    global FIT, TEX, DATA, FADE, PAL, MARK, DROP; FIT = fit; TEX = tex; DATA = data; FADE = fade; PAL = pal or OURS; MARK = mark; DROP = drop
    P_ = PAL; im = Image.new('RGBA', (240, 160), P_['back'] + (255,))
    if 'back2' in P_: [ImageDraw.Draw(im).line((0, y_, 239, y_), fill=mix(P_['back'], P_['back2'], y_ / 143)) for y_ in range(144)]; g_ = Image.new('RGBA', im.size, 0); grid(g_, (255, 255, 255, 14)); im.alpha_composite(g_)
    else: grid(im, P_['grid'])
    d = ImageDraw.Draw(im); n, name, st, ty = MONS[k]
    d.rectangle((0, 0, 239, 13), fill=P_['strip']); t(im, 8, 1, 'Vistos 47'); t(im, 70, 1, 'Atrapados 23')     # the strip above: the bar's own near-black
    LEFT[left](im, k)
    x0 = 96; first = k - at
    for j in range(nr):
        # each row on a layer of its own, so the outer two can be laid half faded, as the far rows of Black 2 and White 2's list
        L = Image.new('RGBA', im.size, 0); i = first + j; nm, s_ = MONS[i][1], MONS[i][2]; on = i == k; y = y0 + j * pitch; xx = x0 + off[j]; d = ImageDraw.Draw(L)
        q = [(xx + 20, y + 2), (240, y + 2), (240, y + 21), (xx + 14, y + 21)]; d.polygon(q, fill=P_['lit'] if on else P_['plate'])
        if on and 'lit2' in P_:
            G_ = Image.new('RGBA', im.size, 0); [ImageDraw.Draw(G_).line((x_, y, x_, y + 23), fill=mix(P_['lit'], P_['lit2'], (x_ - xx) / (240 - xx)) + (255,)) for x_ in range(xx, 240)]; k_ = Image.new('L', im.size, 0); ImageDraw.Draw(k_).polygon(q, fill=255); L.paste(G_, (0, 0), k_); d = ImageDraw.Draw(L)
        e = P_['lit_e'] if on else P_['edge']; d.line([q[3], q[0], q[1]], fill=e); d.line([q[3], q[2]], fill=e)
        if s_: ball(d, xx + 37, y + 7, s_ == 2)
        t(L, xx + 49, y + 4, '%04d' % (BASE + i), P_['num_on'] if on else P_['num']); t(L, xx + 75, y + 4, nm or '-----', (P_['name_on'] if on else P_['name']) if s_ else P_['none'], limit=237 - xx - 75)
        frame(L, xx, y, i, P_['frame'], P_['cell'])
        if FADE and j in (0, nr - 1): L.putalpha(L.getchannel('A').point(lambda v: int(v * FADE)))
        im.alpha_composite(L)
    bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im

# --- a palette to be the one of every screen: its roles, named, with the game's values (0 to 31 a channel), beside the screen drawn with it, bar included
ROLES = (('back', 'Fondo'), ('grid', 'Rejilla'), ('plate', 'Placa'), ('edge', 'Borde'), ('lit', 'Elegido'), ('lit2', 'Elegido, fin'), ('lit_e', 'Borde elegido'), ('frame', 'Marco'), ('cell', 'Celda'), ('strip', 'Franja y barra'),
         ('name', 'Texto'), ('num', 'Texto suave'), ('none', 'Texto apagado'), ('num_on', 'Acento'))
def card_of(title, P_):
    im = Image.new('RGBA', (240, 160), (16, 18, 24, 255)); d = ImageDraw.Draw(im); m.text(im, 6, 2, title, 'narrow', W, INK); L = [(k_, a_) for k_, a_ in ROLES if k_ in P_]
    for n_, (k_, a_) in enumerate(L):
        x = 6 + n_ // 7 * 118; y = 24 + n_ % 7 * 19; col = P_[k_]; d.rectangle((x, y, x + 17, y + 13), fill=col, outline=(200, 204, 214)); t(im, x + 22, y - 3, a_); t(im, x + 22, y + 7, 'RGB(%d, %d, %d)' % tuple(v >> 3 for v in col), SOFT)
    return im
def with_bar(P_, k=6, mark=None, drop=0):
    import ui_kit; o = ui_kit.BACK, ui_kit.LINE; ui_kit.BACK, ui_kit.LINE = P_['strip'], P_['frame']
    try: return wheel(k, left=3, tex=1, data=3, fade=.45, pal=P_, mark=mark, drop=drop)
    finally: ui_kit.BACK, ui_kit.LINE = o
if __name__ == '__main__':
    H_ = MONS; MONS = JOHTO; BASE = 158; fe = wheel(2, left=3, tex=1, data=3, fade=.45); MONS = H_; BASE = 252
    sheet('pokedex_lista_rueda_sinnoh', [('%d. %s' % (n_ + 1, a_), wheel(6, left=3, tex=1, data=3, fade=.45, pal=q_)) for n_, (a_, q_) in enumerate(UNIDA.items())] + [('1. Con otro tipo', wheel(4, left=3, tex=1, data=3, fade=.45, pal=list(UNIDA.values())[0]))])
    sheet('paleta_bw2', [('La paleta de BW2, medida en tu captura', card_of('Paleta de BW2', BW2)), ('En la Pokédex, con su barra', with_bar(BW2)), ('Con otro tipo', with_bar(BW2, 4)), ('Con uno que flota', with_bar(BW2, 15))])
    sheet('pokedex_lista_icono_tipo', [(a_, with_bar(BW2, 6, m_, 10)) for a_, m_ in [('1. Arriba a la izquierda, 48 px', (3, 26, 40, 1.22)), ('2. Arriba a la derecha, junto al arco, 48 px', (3, 66, 42, 1.22)), ('3. Arriba al centro, 64 px, el sprite lo pisa', (4, 44, 50, 1.22))]] + [(a_[:2] + ' Con Feraligatr' if n_ == 0 else a_[:2] + (' Fuego', ' Bicho', ' Siniestro')[n_], with_bar(BW2, (6, 15, 10)[n_] if n_ else 6, m_, 10) if n_ else None) for n_, (a_, m_) in enumerate([('1. Arriba a la izquierda, 48 px', (3, 26, 40, 1.22)), ('2. Arriba a la derecha, junto al arco, 48 px', (3, 66, 42, 1.22)), ('3. Arriba al centro, 64 px, el sprite lo pisa', (4, 44, 50, 1.22))])][1:] , cols=3)
    sheet('pokedex_lista_disenos', [('1. La nuestra, con la lista de BW2', a()), ('2. Roja, como la Pokédex', b_()), ('3. Rueda alrededor de una Poké Ball', c_()), ('4. Panal: veinte a la vez', d_())])
    if MISSING: print('letters the font lacks:', MISSING)
