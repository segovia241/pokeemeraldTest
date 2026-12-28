#!/usr/bin/env python3
"""Sketches: every other screen of the Pokédex (the pages of an entry, the search, the new entry after a catch) in the look of its list, the one
already in the ROM (previews/menu/paleta_bw2_boceto.png): Black 2 and White 2's red with its grid, near-black leaning plates with grey edges, gold for
what is chosen, the species' picture at the left over the color of its type behind the same arc, the strip above and every screen's bar below.
Run from the project's root; writes previews/menu/pokedex_ficha_boceto.png and pokedex_stats_bw2_boceto.png. Sketches only; example data."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui_kit
from ui_kit import *
import dex_list_designs as L
P = L.BW2; ui_kit.BACK, ui_kit.LINE = P['strip'], P['frame']        # the bar in this palette: near-black with a gold line
GOLD, SOFTW, NONE, DARK = P['frame'], P['num'], P['none'], (8, 12, 24)
TAB = ['INFO', 'ÁREA', 'STATS', 'EVOL.', 'GRITO', 'TALLA']
edge = lambda y: 86 + .00555 * (y - 79) ** 2                        # the arc between the picture's side and the rest, the list's own

def ground():
    im = Image.new('RGBA', (240, 160), P['back'] + (255,)); L.grid(im, P['grid']); return im
def strip(im, on=None, words=TAB, title=None):
    """the strip above. The list's says seen and caught; an entry's holds its pages, the open one a chosen plate (near-black, gold edge)"""
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 13), fill=P['strip'])
    if title: t(im, 120, 1, title, P['num_on'], at='c'); return
    w = 240 // len(TAB) if words is TAB else 56
    for i, a in enumerate(words):
        x = i * w
        if i == on: q = [(x + 5, 1), (x + w - 1, 1), (x + w - 6, 12), (x, 12)]; d.polygon(q, fill=P['lit']); d.line(q + [q[0]], fill=P['lit_e'])
        t(im, x + w // 2, 1, a, W if i == on else SOFTW, at='c')
def plate(im, x0, y, h, on=False, x1=240, lean=5):
    """a leaning plate, as a row of the list: open to the right edge of the screen unless x1 says where it ends"""
    d = ImageDraw.Draw(im); q = [(x0 + lean, y), (x1, y), (x1, y + h), (x0, y + h)]; d.polygon(q, fill=P['lit'] if on else P['plate']); e = P['lit_e'] if on else P['edge']
    d.line([q[3], q[0], q[1]], fill=e); d.line([q[3], q[2]], fill=e)
    if x1 < 240: d.line([q[1], q[2]], fill=e)
def side(im, ty, y1=144, col=None):
    """the left side in the color of a type, shaded and gridded, cut by the arc. Gives the color"""
    col = col or c.COL[ty]; f = Image.new('RGBA', (240, 160), 0); fd = ImageDraw.Draw(f)
    for y in range(14, y1): fd.line((0, y, 120, y), fill=mix(DARK, col, .70 - .22 * (y - 14) / 130) + (255,))
    for x in range(0, 120, 6): fd.line((x, 14, x, y1 - 1), fill=mix(DARK, col, .56) + (255,))
    for y in range(18, y1, 6): fd.line((0, y, 120, y), fill=mix(DARK, col, .56) + (255,))
    Q = [(0, 14)] + [(edge(y), y) for y in range(14, y1 + 1)] + [(0, y1)]; k = Image.new('L', (240, 160), 0); ImageDraw.Draw(k).polygon(Q, fill=255)
    g = Image.new('RGBA', (240, 160), 0); g.paste(f, (0, 0), k); im.alpha_composite(g); ImageDraw.Draw(im).line(Q[1:-1], fill=mix(col, W, .65), width=2); return col
def under(im, col, y0):
    """the darker foot of the side, where the list writes number, name and types"""
    k = Image.new('L', (240, 160), 0); ImageDraw.Draw(k).polygon([(0, y0)] + [(edge(y), y) for y in range(y0, 145)] + [(0, 144)], fill=255); q = Image.new('RGBA', (240, 160), mix(DARK, col, .22) + (235,))
    g = Image.new('RGBA', (240, 160), 0); g.paste(q, (0, 0), k); im.alpha_composite(g); ImageDraw.Draw(im).line((0, y0, edge(y0) - 2, y0), fill=mix(col, W, .45))
def pic(im, n, col, y=38, seen=True):
    if not seen: t(im, 44, y + 24, '?', NONE, 'normal', 'c'); return
    if L.ELEV.get(n.split('/')[0], 0) > 0: ImageDraw.Draw(im).ellipse((24, y + 58, 64, y + 67), fill=mix(DARK, col, .30))
    im.alpha_composite(dg.outlined(front(n), mix(col, W, .85)), (11, y - 1 - min(L.ELEV.get(n, 0), 8) // 2))
def left(im, n, num, name, types, seen=True):
    """the list's left side whole: picture, number and name on one line, types under them"""
    col = side(im, types[0]) if seen else side(im, None, col=(70, 78, 100)); pic(im, n, col, 38, seen); under(im, col, 110); e = t(im, 7, 113, '%04d' % num, mix(col, W, .7))
    t(im, e + 6, 111, name if seen else 'Sin datos', W if seen else mix(col, W, .7), 'narrow', limit=84 - e); [im.alpha_composite(c.chip(a), (7 + i * 34, 129)) for i, a in enumerate(types)] if seen else None; return col
def head(im, word, right=None, y=17):
    x = round(edge(y + 7)) + 8; plate(im, x, y, 14); t(im, x + 9, y + 1, word, W); right and t(im, 234, y + 1, right, P['num_on'], at='r')
def rowx(y, h): return round(max(edge(y), edge(y + h))) + 8
def frame(im, x, y, n, seen=True):
    """the list's six-sided frame with the icon at three quarters of its size"""
    d = ImageDraw.Draw(im); q = L.hexa(x, y); d.polygon(q, fill=P['cell'])
    if seen: g = icon(n) if isinstance(n, str) else n; g = g.resize((24, 24), 0); g = g.crop(g.getbbox()); im.alpha_composite(g, (x + 16 - g.width // 2, y + 11 - g.height // 2))
    else: t(im, x + 16, y + 4, '?', NONE, at='c')
    ImageDraw.Draw(im).line(q + [q[0]], fill=GOLD)
def wheel(im, R, on, y0=16, fade=()):
    """rows as the list's, each (icon or species, name, note at the right, seen). Five places; R may leave the first or last ones empty with None"""
    off = (16, 5, 0, 5, 16)
    for j, r in enumerate(R):
        if r is None: continue
        g, name, note, seen = r; y = y0 + j * 26; xx = 96 + off[j]; Lr = Image.new('RGBA', im.size, 0); d = ImageDraw.Draw(Lr); q = [(xx + 20, y + 2), (240, y + 2), (240, y + 21), (xx + 14, y + 21)]
        d.polygon(q, fill=P['lit'] if j == on else P['plate']); e = P['lit_e'] if j == on else P['edge']; d.line([q[3], q[0], q[1]], fill=e); d.line([q[3], q[2]], fill=e)
        x = t(Lr, xx + 38, y + 4, name if seen else '?????', (W if j == on else P['name']) if seen else NONE); note and t(Lr, 235, y + 4, note, P['num_on'] if j == on else SOFTW, at='r', limit=232 - x); frame(Lr, xx, y, g, seen)
        if j in fade: Lr.putalpha(Lr.getchannel('A').point(lambda v: int(v * .45)))
        im.alpha_composite(Lr)

MUD = ('mudkip', 258, 'Mudkip', ('water',))
def info(title=None, keys=(('B', 'Atrás'),)):
    """INFO: the side stops where the description begins; number, name, kind, types, height and weight on rows that follow the arc"""
    im = ground(); strip(im, 0, title=title); col = side(im, 'water', 94); pic(im, 'mudkip', col, 22); d = ImageDraw.Draw(im)
    R = [17, 36, 55, 74]; X = [rowx(y, 17) for y in R]; plate(im, X[0], R[0], 17, True); L.ball(ImageDraw.Draw(im), X[0] + 11, R[0] + 5); e = t(im, X[0] + 24, R[0] + 2, '0258', P['num_on']); t(im, e + 6, R[0] + 2, 'Mudkip')
    plate(im, X[1], R[1], 17); t(im, X[1] + 10, R[1] + 2, 'Pokémon Pez Lodo'); fp = np.asarray(Image.open('graphics/pokemon/mudkip/footprint.png').convert('L')); o = np.zeros((16, 16, 4), np.uint8); o[fp < 128] = SOFTW + (255,); im.alpha_composite(Image.fromarray(o), (220, R[1] + 1))
    plate(im, X[2], R[2], 17); im.alpha_composite(c.chip('water'), (X[2] + 10, R[2] + 3))
    plate(im, X[3], R[3], 17); e = t(im, X[3] + 10, R[3] + 2, 'Altura', SOFTW); t(im, e + 5, R[3] + 2, '0,4 m'); t(im, 234, R[3] + 2, '7,6 kg', at='r'); t(im, 234 - m.width('7,6 kg') - 4, R[3] + 2, 'Peso', SOFTW, at='r')
    d = ImageDraw.Draw(im); d.rectangle((0, 94, 239, 143), fill=P['strip']); d.line((0, 94, 239, 94), fill=P['edge'])
    for i, a in enumerate(('La aleta de su cabeza nota cómo se mueven', 'el agua y el aire. Así sabe qué tiene cerca', 'sin necesidad de mirar. Si hay peligro,', 'levanta rocas grandes con sus cuatro patas.')): t(im, 8, 95 + i * 12, a, limit=226)
    bar(im, list(keys)); return im
def area():
    import dex_area_mock as A
    a = A.H.render('tools/kuronia/region_map/regions/hoenn').convert('RGBA'); a = A.focus(a, *A.where('SPECIES_ZIGZAGOON')); strip(a, 1); bar(a); a.alpha_composite(icon('zigzagoon'), (2, 128)); m.text(a, 38, 145, 'Zigzagoon', 'normal', W, INK); return a
def stats_base():
    im = ground(); strip(im, 2); left(im, *MUD); head(im, 'Stats base', 'Total 310')
    for i, (n, q) in enumerate((('PS', 50), ('Ataque', 70), ('Defensa', 50), ('At. Esp.', 50), ('Def. Esp.', 50), ('Velocidad', 40))):
        y = 34 + i * 18; x = rowx(y, 15); plate(im, x, y, 15); t(im, x + 9, y + 1, n, SOFTW); t(im, 182, y + 1, str(q), at='r'); d = ImageDraw.Draw(im); d.rectangle((186, y + 5, 233, y + 10), fill=P['cell']); d.rectangle((186, y + 5, 186 + q * 47 // 160, y + 10), fill=GOLD)
    bar(im, [('A', 'Habilidades'), ('B', 'Atrás')]); return im
def abilities():
    im = ground(); strip(im, 2); left(im, *MUD); head(im, 'Habilidades')
    for i, (q, n, T_) in enumerate((('1', 'Torrente', ('Potencia sus movimientos', 'de tipo Agua en un apuro.')), ('Oculta', 'Humedad', ('Evita la autodestrucción.',)))):
        y = 34 + i * 54; x = rowx(y, 50); plate(im, x, y, 50, i == 0); t(im, x + 9, y + 1, q, SOFTW); t(im, 234, y + 1, n, P['num_on'], at='r'); [t(im, x + 8, y + 14 + j * 12, a, limit=227 - x) for j, a in enumerate(T_)]
    bar(im, [('A', 'Crianza'), ('B', 'Atrás')]); return im
def breeding():
    im = ground(); strip(im, 2); left(im, *MUD); head(im, 'Crianza y más')
    R = (('Sexo', '♂ 87,5%  ♀ 12,5%'), ('Huevo', 'Monstruo, Agua 1'), ('Pasos', '5120'), ('Captura', 'Muy difícil (45)'), ('Crece', 'Medio lento'), ('Exp. base', '62'), ('Amistad', '50'), ('Esfuerzo', 'Ataque +1'), ('Objetos', 'Ninguno'))
    for i, (q, v) in enumerate(R): y = 34 + i * 12; x = rowx(y, 10); plate(im, x, y, 10, lean=3); e = t(im, x + 8, y - 2, q, SOFTW); t(im, 234, y - 2, v, at='r', limit=228 - e)
    bar(im, [('A', 'Movimientos'), ('B', 'Atrás')]); return im
def moves():
    """the moves: the side takes the chosen move's type (its dark shade, so the letters read on any type) and holds its data, where the picture was; the species' name goes to the bar"""
    im = ground(); strip(im, 2); col = side(im, 'ice'); under(im, col, 15); t(im, 7, 16, 'Rayo Hielo', W, 'narrow'); im.alpha_composite(c.chip('ice'), (7, 34)); t(im, 43, 33, 'Especial', mix(col, W, .7))
    for i, (q, v) in enumerate((('Potencia', '90'), ('Precisión', '100'), ('PP', '10'))): t(im, 7, 48 + i * 12, q, mix(col, W, .7)); t(im, 80, 48 + i * 12, v, at='r')
    ImageDraw.Draw(im).line((0, 88, edge(88) - 2, 88), fill=mix(col, W, .45)); [t(im, 7, 89 + i * 12, a, limit=round(edge(100 + i * 12)) - 12) for i, a in enumerate(('Puede congelar', 'al objetivo.'))]; t(im, 7, 128, 'Belleza', mix(col, W, .7)); t(im, 86, 128, '+2  -0', at='r')
    head(im, 'Movimientos', '7 / 70'); M = (('Nv. 10', 'Bofetón Lodo'), ('Nv. 15', 'Venganza'), ('MT', 'Surf'), ('MT', 'Rayo Hielo'), ('MT', 'Cascada'), ('Huevo', 'Maldición'), ('Huevo', 'Bostezo'))
    for i, (h, n) in enumerate(M): y = 34 + i * 15; x = rowx(y, 13); plate(im, x, y, 13, i == 3); t(im, x + 9, y, h, P['num_on'] if i == 3 else SOFTW); t(im, x + 44, y, n, W if i == 3 else P['name'], limit=190 - x)
    d = ImageDraw.Draw(im); d.rectangle((237, 34, 238, 137), fill=P['cell']); d.rectangle((237, 44, 238, 58), fill=GOLD); bar(im, [('A', 'Stats base'), ('B', 'Atrás')], 'Mudkip'); return im
def evo():
    im = ground(); strip(im, 3); left(im, 'marshtomp', 259, 'Marshtomp', ('water', 'ground')); wheel(im, [None, ('mudkip', 'Mudkip', None, 1), ('marshtomp', 'Marshtomp', 'Nv. 16', 1), ('swampert', 'Swampert', 'Nv. 36', 0), None], 2)
    d = ImageDraw.Draw(im); [d.line((x, y, x, y + 3), fill=GOLD, width=2) for x, y in ((117, 65), (112, 91))]; bar(im, [('START', 'Formas'), ('A', 'Ver'), ('B', 'Atrás')], 'Al nivel 16'); return im
def evo_many():
    im = ground(); strip(im, 3); left(im, 'jolteon', 135, 'Jolteon', ('electric',)); wheel(im, [('eevee', 'Eevee', None, 1), ('vaporeon', 'Vaporeon', 'Piedra', 1), ('jolteon', 'Jolteon', 'Piedra', 1), ('flareon', 'Flareon', 'Piedra', 0), ('espeon', 'Espeon', 'Amistad', 1)], 2, fade=(0, 4))
    bar(im, [('A', 'Ver'), ('B', 'Atrás')], 'Con Piedra Trueno'); return im
def forms():
    im = ground(); strip(im, 3); g = m.mon_icon('zigzagoon/galar', 0)
    try: col = side(im, 'dark'); im.alpha_composite(dg.outlined(dg.front('zigzagoon/galar'), mix(col, W, .85)), (11, 37)); under(im, col, 110); e = t(im, 7, 113, '0263', mix(col, W, .7)); t(im, e + 6, 111, 'Zigzagoon', W, 'narrow'); [im.alpha_composite(c.chip(a), (7 + i * 34, 129)) for i, a in enumerate(('dark', 'normal'))]
    except Exception as x: print('no Galarian front:', x); left(im, 'zigzagoon', 263, 'Zigzagoon', ('normal',))
    wheel(im, [None, ('zigzagoon', 'Zigzagoon', 'Hoenn', 1), (g, 'Zigzagoon', 'Galar', 1), None, None], 2); bar(im, [('START', 'Evol.'), ('A', 'Ver'), ('B', 'Atrás')], 'Formas'); return im
def cry():
    im = ground(); strip(im, 4); left(im, *MUD); head(im, 'Grito'); x = rowx(34, 44); plate(im, x, 34, 44); d = ImageDraw.Draw(im); d.line((x + 9, 56, 233, 56), fill=P['cell'])
    for X in range(x + 9, 234): h = 17 * math.sin((X - x) / 6) * math.exp(-((X - x - 50) / 30) ** 2) * (1 if X % 3 else .5); d.line((X, 56 - h, X, 56 + h * .8), fill=GOLD if X < x + 70 else P['edge'])
    d.line((x + 70, 37, x + 70, 75), fill=W); head(im, 'Volumen', y=83); x = rowx(100, 40); plate(im, x, 100, 40)
    for i in range(13): h = int(20 * abs(math.sin(i * 1.7 + 1)) + 6); [d.rectangle((x + 10 + i * 8, 135 - j, x + 15 + i * 8, 136 - j), fill=GOLD if j < 14 else W if j < 21 else (232, 84, 60)) for j in range(0, h, 4)]
    bar(im, [('A', 'Oír'), ('B', 'Atrás')]); return im
def size():
    """TALLA: the two side by side need the whole width; the species keeps its type's color as the field, the arc turned into the ground"""
    im = ground(); strip(im, 5); d = ImageDraw.Draw(im); q = [(11, 18), (240, 18), (240, 140), (6, 140)]; d.polygon(q, fill=P['plate']); d.line([q[3], q[0], q[1]], fill=P['edge']); d.line([q[3], q[2]], fill=P['edge'])
    for i in range(1, 7): d.line((12, 128 - i * 16, 239, 128 - i * 16), fill=P['cell'])
    d.line((8, 129, 239, 129), fill=GOLD); n = L.shadow(nate(), GOLD) if hasattr(L, 'shadow') else shadow(nate(), GOLD); im.alpha_composite(n, (66, 129 - n.height)); w = front('mudkip'); w = shadow(w.crop(w.getbbox()), mix(c.COL['water'], W, .55)); w = w.resize((w.width * 22 // w.height, 22), 0); im.alpha_composite(w, (156, 107))
    t(im, 84, 129 - n.height - 14, 'NOOM', SOFTW, at='c'); t(im, 168, 92, 'Mudkip', at='c'); bar(im, left='Tú 1,5 m   Mudkip 0,4 m'); return im
def search():
    im = ground(); strip(im, 0, words=['Buscar', 'Ordenar']); O = [('Nombre', 'M - O'), ('Color', 'Azul'), ('Tipo 1', 'Agua'), ('Tipo 2', 'Ninguno'), ('Orden', 'Numérico'), ('Modo', 'Nacional')]
    for i, (q, v) in enumerate(O): y = 18 + i * 17; plate(im, 4, y, 14, i == 1, 114); t(im, 15, y, q, P['num_on'] if i == 1 else SOFTW); t(im, 109, y, v, W if i == 1 else P['name'], at='r')
    button(im, 28, 122, 60, 18, 'Buscar', False)
    for i, a in enumerate(('Ninguno', 'Rojo', 'Azul', 'Amarillo', 'Verde', 'Negro', 'Marrón', 'Morado')):
        y = 18 + i * 15; plate(im, 122, y, 13, i == 2, 234); t(im, 134, y, a, W if i == 2 else P['name']); i and ImageDraw.Draw(im).rectangle((218, y + 3, 225, y + 10), fill=[0, (220, 60, 60), (70, 120, 230), (240, 210, 70), (80, 180, 90), (40, 40, 48), (150, 100, 60), (160, 90, 200)][i], outline=(8, 8, 16))
    d = ImageDraw.Draw(im); d.rectangle((237, 18, 238, 136), fill=P['cell']); d.rectangle((237, 18, 238, 100), fill=GOLD); bar(im); return im

if __name__ == '__main__':
    sheet('pokedex_ficha', [('1. INFO', info()), ('2. ÁREA (el mapa ya está en la ROM)', area()), ('3. EVOL.', evo()), ('4. EVOL. con muchas ramas', evo_many()), ('5. EVOL. con START: formas', forms()), ('6. GRITO', cry()), ('7. TALLA', size()), ('8. Al atrapar uno nuevo', info('¡Datos añadidos a la Pokédex!', (('A', 'Seguir'),)))])
    sheet('pokedex_stats_bw2', [('9. STATS: stats base', stats_base()), ('10. STATS, A: habilidades', abilities()), ('11. STATS, A: crianza y lo demás', breeding()), ('12. STATS, A: movimientos', moves()), ('13. Buscar (SELECT en la lista)', search())])
    if MISSING: print('letters the font lacks:', MISSING)
