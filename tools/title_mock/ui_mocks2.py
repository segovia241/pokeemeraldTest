#!/usr/bin/env python3
"""The second half of ui_mocks.py: the interfaces that an inventory of the code (docs/inventario_ui.md) showed to be missing from it.
Same rules: sketches only, example data, what each one says and reads is its source file's, named beside it. ui_mocks2.py [name...]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_kit import *
S_ = {}
def ui(f): S_[f.__name__] = f; return f
EDGE = (64, 74, 100)
def art(path, box=None):
    """a picture of the game's without its first color"""
    im = Image.open(path); a = np.array(im.convert('RGBA')); i = np.asarray(im.convert('P') if im.mode != 'P' else im); a[i == i[0, 0]] = 0; im = Image.fromarray(a); return im.crop(box) if box else im
def field(): return Image.open('previews/menu/menu_pausa_carrusel_real.png').convert('RGBA').crop((728, 488, 1448, 968)).resize((240, 160), 0)
def battle(): return Image.open('previews/batalla/batalla_blissey_real.png').convert('RGBA').resize((240, 160), 0)
def band(im, L, y=112):
    """the message band of the map"""
    d = ImageDraw.Draw(im); d.rectangle((0, y, 239, 159), fill=(41, 41, 57)); d.line((0, y, 239, y), fill=(200, 204, 214)); [t(im, 12, y + 5 + i * 16, a, f='normal') for i, a in enumerate(L)]; return im
def tag(im, x, y, w, word, val=None, h=18):
    """a small window over the map: leaning, as the tabs"""
    d = ImageDraw.Draw(im); q = [(x + 6, y), (x + w, y), (x + w - 6, y + h), (x, y + h)]; d.polygon([(a + 2, b_ + 2) for a, b_ in q], fill=(4, 6, 10)); d.polygon(q, fill=BACK); d.line(q + [q[0]], fill=LINE); t(im, x + 9, y + 1, word, SOFT if val else W); val and t(im, x + w - 9, y + 1, val, at='r')
def lista(im, L, k, x0=96, x1=234, y0=32, n=8, sc=True):
    """the bag's list: (name, right side, color)"""
    panel(im, x0, y0, x1, 140); e = x1 - 8 if sc else x1 - 3
    for i, r in enumerate(L[:n]):
        r = r if isinstance(r, tuple) else (r,); y = y0 + 3 + i * 13; row(im, x0 + 3, e, y, i == k); t(im, x0 + 17, y - 2, r[0], W if i == k else T['ink'] if len(r) < 4 else SOFT)
        if len(r) > 1 and r[1] is not None: t(im, e - 7, y - 2, str(r[1]), W if i == k else r[2] if len(r) > 2 and r[2] else SOFT, at='r')
    if sc: scroll(im, x1 - 5, y0 + 4, 136, min(1, n / max(n, len(L))))
def left(im, name, pic, lines, b_=30, at=None):
    panel(im, 5, 32, 92, 140, b_)
    if pic: im.alpha_composite(pic, at or (49 - pic.width // 2, 33 + (b_ - pic.height) // 2))
    y = 33 + b_; t(im, 11, y, name, f='narrow', limit=78); ImageDraw.Draw(im).line((11, y + 16, 86, y + 16), fill=T['slant']); [t(im, 11, y + 18 + i * 12, a, SOFT, limit=79) for i, a in enumerate(lines)]
def ring(im, cx, cy, r, vals, labels, col=(96, 200, 255), mx=100):
    n = len(vals); P = lambda i, f: (cx + r * f * math.sin(2 * math.pi * i / n), cy - r * f * math.cos(2 * math.pi * i / n)); d = ImageDraw.Draw(im)
    for f in (1, .66, .33): d.polygon([P(i, f) for i in range(n)], outline=(70, 84, 116), fill=(16, 22, 38) if f == 1 else None)
    for i in range(n): d.line([(cx, cy), P(i, 1)], fill=(44, 56, 84))
    A = [P(i, max(.05, v / mx)) for i, v in enumerate(vals)]; d.polygon(A, fill=mix((16, 22, 38), col, .6), outline=W)
    for i, (a, q) in enumerate(labels): x, y = P(i, 1.22); t(im, round(x) + (0 if abs(x - cx) < 6 else 1 if x > cx else -1), round(y) - 8, a, q, at='c' if abs(x - cx) < 6 else 'l' if x > cx else 'r')
FL = [('Carisma', (240, 120, 72)), ('Belleza', (96, 150, 255)), ('Dulzura', (255, 140, 190)), ('Ingenio', (110, 210, 110)), ('Dureza', (250, 214, 90))]     # hoenn's order: cool, beauty, cute, smart, tough

# --- the rest of the Pokédex (pokedex.c, pokedex_plus_hgss.c)
@ui
def pokedex_mas():
    TAB = ['INFO', 'ÁREA', 'STATS', 'EVOL.', 'GRITO', 'TALLA']; k = c.theme('water')
    q = backdrop('pokedex', 'Buscar'); O = [('Nombre', 'M - O'), ('Color', 'Azul'), ('Tipo 1', 'Agua'), ('Tipo 2', 'Ninguno'), ('Orden', 'Numérico'), ('Modo', 'Nacional')]
    for i, a in enumerate(('Buscar', 'Ordenar')): b.card(ImageDraw.Draw(q), 126 + i * 55, 5, 52, 17, i == 0, 5); t(q, 152 + i * 55, 5, a, W if i == 0 else SOFT, at='c')
    lista(q, O, 1, 5, 124, n=6, sc=False); panel(q, 130, 32, 234, 140)
    for i, a in enumerate(('Ninguno', 'Rojo', 'Azul', 'Amarillo', 'Verde', 'Negro', 'Marrón', 'Morado')):
        y = 35 + i * 13; row(q, 133, 226, y, i == 2); t(q, 147, y - 2, a, W if i == 2 else T['ink']); i and ImageDraw.Draw(q).rectangle((210, y + 2, 217, y + 9), fill=[0, (220, 60, 60), (70, 120, 230), (240, 210, 70), (80, 180, 90), (40, 40, 48), (150, 100, 60), (160, 90, 200)][i], outline=(8, 8, 16))
    scroll(q, 229, 36, 136, .75); button(q, 34, 117, 60, 18, 'Buscar', False); bar(q)
    def e(i, L=(('B', 'Atrás'),), left_=None): im = c.field(k, 'water'); tabs(im, TAB, i, k, 39, 1); bar(im, L, left_); return im
    g = e(4, [('A', 'Oír'), ('B', 'Atrás')], 'Mudkip'); s.card(g, 4, 20, 142, 62, ''); t(g, 10, 19, 'Grito'); d = ImageDraw.Draw(g); d.line((10, 57, 139, 57), fill=(40, 60, 90))
    for x in range(10, 140): h = 18 * math.sin((x - 10) / 7) * math.exp(-((x - 60) / 34) ** 2) * (1 if x % 3 else .5); d.line((x, 57 - h, x, 57 + h * .8), fill=s.ACC if x < 82 else (60, 84, 130))
    d.line((82, 36, 82, 79), fill=W); s.card(g, 4, 86, 142, 54, ''); t(g, 10, 85, 'Volumen')
    for i in range(16): h = int(22 * abs(math.sin(i * 1.7 + 1)) + 6); [d.rectangle((11 + i * 8, 134 - j, 16 + i * 8, 135 - j), fill=(64, 200, 110) if j < 14 else (232, 184, 48) if j < 21 else (232, 84, 60)) for j in range(0, h, 4)]
    g.alpha_composite(dg.outlined(front('mudkip'), mix(k, W, .8)), (161, 56))
    z = e(5, left_='Tú 1,5 m   Mudkip 0,4 m'); s.card(z, 4, 20, 232, 121, None); d = ImageDraw.Draw(z)
    for i in range(1, 7): d.line((10, 130 - i * 16, 229, 130 - i * 16), fill=(26, 34, 54))
    d.line((10, 131, 229, 131), fill=s.ACC); n = nate(); n = shadow(n, (120, 190, 255)); z.alpha_composite(n, (62, 131 - n.height)); w = front('mudkip'); w = shadow(w.crop(w.getbbox()), W); w = w.resize((w.width * 22 // w.height, 22), 0); z.alpha_composite(w, (152, 109)); t(z, 80, 44, 'NOOM', SOFT, at='c'); t(z, 165, 92, 'Mudkip', at='c')
    c.theme('normal'); kw, k = k, c.COL['normal']; f = c.field(k, 'normal'); tabs(f, TAB, 3, k, 39, 1); bar(f, [('START', 'Evol.'), ('A', 'Ver'), ('B', 'Atrás')], 'Formas') if True else e(3, [('START', 'Evol.'), ('A', 'Ver'), ('B', 'Atrás')], 'Formas'); s.card(f, 4, 20, 72, 104, ''); t(f, 40, 19, 'Zigzagoon', at='c'); f.alpha_composite(front('zigzagoon'), (8, 46))
    for i in range(6):
        x, y = 84 + i % 3 * 51, 22 + i // 3 * 52; d = ImageDraw.Draw(f); d.polygon(p.octagon(x, y, 47, 46, 4), fill=(8, 90, 140) if i == 1 else (14, 18, 32) if i < 2 else (10, 13, 22)); d.line(p.octagon(x, y, 47, 46, 4) + [p.octagon(x, y, 47, 46, 4)[0]], fill=W if i == 1 else EDGE)
        if i < 2: f.alpha_composite(icon('zigzagoon') if not i else m.mon_icon('zigzagoon/galar', 0), (x + 7, y + 2)); t(f, x + 23, y + 31, ('Hoenn', 'Galar')[i], at='c')
    k = kw; c.theme('water'); r = c.field(k, 'water'); d = ImageDraw.Draw(r); d.rectangle((0, 0, 239, 15), fill=(8, 10, 18)); d.line((0, 15, 239, 15), fill=LINE); t(r, 120, 0, '¡Datos añadidos a la Pokédex!', YEL, at='c'); s.card(r, 4, 20, 142, 34, ''); t(r, 10, 19, 'N.º 0258 Mudkip'); t(r, 10, 36, 'Pez Lodo', s.LABEL); r.alpha_composite(c.chip('water'), (108, 38)); s.card(r, 4, 58, 142, 82, None); [t(r, 10, 62 + i * 15, a, limit=130) for i, a in enumerate(('Altura 0,4 m   Peso 7,6 kg', 'La aleta de su cabeza nota', 'cómo se mueven el agua y', 'el aire.'))]; r.alpha_composite(dg.outlined(front('mudkip'), mix(k, W, .8)), (161, 60)); bar(r, [('A', 'Seguir')])
    L = backdrop('pokedex', 'Pokédex'); lista(L, [('%04d Mudkip' % 258,)] * 1 + ['0261 Poochyena', '0263 Zigzagoon', '0265 Wurmple'], 0); left(L, 'Mudkip', front('mudkip'), [], 70); L = menu(L, ['Al principio', 'Al final', 'Volver a la lista', 'Cerrar'], 0, 112); bar(L, left='¿Adónde vas?'); sheet('pokedex_mas', [('1. Buscar y ordenar', q), ('2. GRITO', g), ('3. TALLA', z), ('4. EVOL. con START: formas', f), ('5. Al atrapar uno nuevo', r), ('6. START en la lista', L)])

# --- windows over the map: shop's menu, money, coins, points, who speaks, long lists with a picture, floors, Safari, Repel, sign
@ui
def ventanas_mapa():
    a = menu(band(field(), []), ['Comprar', 'Vender', 'Salir'], 0, 80); band(a, ['¿En qué puedo ayudarte?', ''], 112) if False else None; a = field(); [button(a, 152, 48 + i * 20, 84, 20, x, i == 0) for i, x in enumerate(('Comprar', 'Vender', 'Salir'))]; band(a, ['¡Hola! ¿En qué puedo ayudarte?']); tag(a, 4, 6, 84, 'Dinero', '3000')
    e = field(); tag(e, 4, 6, 84, 'Fichas', '1250'); tag(e, 4, 30, 84, 'Puntos', '48 PB'); q = [(0, 94), (90, 94), (82, 111), (0, 111)]; d = ImageDraw.Draw(e); d.polygon(q, fill=BACK); d.line([(0, 94), (90, 94), (82, 111)], fill=LINE); t(e, 8, 95, 'Prof. Abedul', f='normal'); band(e, ['¡Vaya! ¡Cuánto has crecido,', 'Noom!'])
    f = field(); L = [('Proteína', '1 PB'), ('Calcio', '1 PB'), ('Hierro', '1 PB'), ('Zinc', '1 PB'), ('Carburante', '1 PB'), ('Más PS', '1 PB')]; panel(f, 122, 6, 236, 90)
    for i, (n, v) in enumerate(L): y = 9 + i * 13; row(f, 125, 228, y, i == 2); t(f, 139, y - 2, n); t(f, 222, y - 2, v, W if i == 2 else YEL, at='r')
    scroll(f, 230, 10, 86, .7); panel(f, 4, 60, 40, 90); f.alpha_composite(item('vitamin', 'iron') if os.path.exists('graphics/items/icons/vitamin.png') else item('hp_up', 'iron'), (10, 63)); tag(f, 4, 6, 80, 'Puntos', '48 PB'); band(f, ['Sube la Defensa base de un', 'Pokémon.'])
    s1 = field(); tag(s1, 4, 6, 96, 'Pasos', '412/500'); tag(s1, 4, 30, 96, 'Safari Balls', '27'); tag(s1, 158, 6, 78, 'Planta', '2F'); tag(s1, 158, 30, 78, 'Batalla', '3'); band(s1, ['Se pasó el efecto del', 'Repelente. ¿Usar otro?']); button(s1, 194, 78, 42, 16, 'Sí', 1); button(s1, 194, 94, 42, 16, 'No', 0)
    sheet('ventanas_mapa', [('1. Tienda y dinero', a), ('2. Fichas, puntos y quién habla', e), ('3. Lista larga con objeto y descripción', f), ('4. Safari, planta, desafío y Repelente', s1)])
@ui
def tienda_mas():
    v = backdrop('bag', 'Vender'); left(v, 'Repelente', item('repel'), ['Te doy por él:', '200'], 30); lista(v, [('Poción', 'x5'), ('Repelente', 'x3'), ('Caramelo Raro', 'x1'), ('Cuerda Huida', 'x2')], 1); bar(v); money(v, 3000, 178); q = dim(v, 0); panel(q, 126, 74, 234, 140, 19); t(q, 180, 75, '¿Cuántos?', at='c'); d = ImageDraw.Draw(q); d.polygon([(180, 97), (175, 102), (185, 102)], fill=b.EDGE_ON); d.polygon([(180, 121), (175, 116), (185, 116)], fill=b.EDGE_ON); t(q, 180, 101, 'x02', f='normal', at='c'); t(q, 134, 124, 'Recibes', SOFT); t(q, 227, 124, '400', YEL, at='r')
    e = backdrop('bag', 'Decoración'); left(e, 'Muñeco Snorlax', art('graphics/decorations/snorlax_doll.png'), ['Un muñeco grande.', 'Va en el suelo.'], 34); lista(e, [('Muñeco Snorlax', 10000, YEL), ('Muñeco Rhydon', 10000, YEL), ('Alfombra Surf', 4000, YEL), ('Póster Bola', 1000, YEL), ('Salir',)], 0); bar(e); money(e, 12000, 178); sheet('tienda_mas', [('1. Vender', v), ('2. Cuántos', q), ('3. Decoración', e)])

# --- PokéNav: condition, search, ribbons, a Trainer's data
@ui
def pokenav_mas():
    a = backdrop('pokemon', 'Estado', '3/6'); panel(a, 5, 32, 92, 140, 72); a.alpha_composite(front('gardevoir'), (17, 36)); t(a, 11, 105, 'Gardevoir', f='narrow'); ImageDraw.Draw(a).line((11, 121, 86, 121), fill=T['slant']); t(a, 11, 123, 'Nv45', YEL); t(a, 86, 123, 'Brillo 180', SOFT, at='r'); panel(a, 96, 32, 234, 140); ring(a, 162, 92, 31, (70, 45, 90, 60, 30), FL); bar(a, [('A', 'Marcas'), ('B', 'Atrás')])
    q = backdrop('pokemon', 'Buscar', 'Dulzura'); left(q, 'Gardevoir', front('gardevoir'), ['Caja 3'], 70); lista(q, [('1  Gardevoir', 90), ('2  Mudkip', 84), ('3  Eevee', 71), ('4  Pikachu', 71), ('5  Snorlax', 40)], 0); bar(q)
    r = backdrop('trainer_card', 'Cintas', 'Gardevoir  6'); panel(r, 5, 32, 234, 108); R = lambda i: art('graphics/pokenav/ribbons/icons_big.png', (0, i * 32, 32, i * 32 + 32))
    for i in range(18):
        x, y = 8 + i % 9 * 25, 36 + i // 9 * 35; d = ImageDraw.Draw(r); d.rounded_rectangle((x, y, x + 22, y + 32), 3, fill=(8, 90, 140) if i == 1 else (28, 34, 54) if i < 6 else (16, 20, 34), outline=W if i == 1 else EDGE if i < 6 else (30, 36, 56))
        if i < 6: r.alpha_composite(R(i), (x - 5, y + 1))
    panel(r, 5, 112, 234, 140); t(r, 12, 113, 'Cinta Carisma', YEL); t(r, 12, 125, 'Ganó un concurso de Carisma normal.', SOFT); bar(r)
    e = backdrop('pokedex', 'Datos', 'Ruta 102'); panel(e, 5, 32, 92, 140, 68); e.alpha_composite(trainer('youngster'), (17, 35)); t(e, 11, 101, 'Joven Calvin', f='narrow'); ImageDraw.Draw(e).line((11, 117, 86, 117), fill=T['slant']); t(e, 11, 119, 'Combates 4', SOFT); panel(e, 96, 32, 234, 140)
    for i, (h, v) in enumerate((('Estrategia', 'Ataca sin parar.'), ('Pokémon', 'Poochyena Nv15'), ('Sobre él', 'Le gustan los'))): t(e, 104, 34 + i * 34, h, BLUE); t(e, 104, 47 + i * 34, v); ImageDraw.Draw(e).line((104, 64 + i * 34, 226, 64 + i * 34), fill=EDGE) if i < 2 else t(e, 104, 126, 'pantalones cortos.')
    bar(e); sheet('pokenav_mas', [('1. Estado', a), ('2. Buscar por cualidad', q), ('3. Cintas', r), ('4. Datos de un Entrenador', e)])

# --- berries: tag, Blender and what comes out; Pokéblocks: case and giving one (berry_tag_screen.c, berry_blender.c, pokeblock.c, use_pokeblock.c)
TASTE = [('Picante', (240, 120, 72)), ('Seco', (96, 150, 255)), ('Dulce', (255, 140, 190)), ('Amargo', (110, 210, 110)), ('Ácido', (250, 214, 90))]
@ui
def bayas():
    a = backdrop('bag', 'Etiqueta', 'N.º 7'); panel(a, 5, 32, 92, 140, 62); d = ImageDraw.Draw(a); d.ellipse((22, 34, 76, 88), fill=(44, 58, 92), outline=b.EDGE_ON); a.alpha_composite(art('graphics/berries/oran.png'), (25, 37)); t(a, 11, 95, 'Baya Aranja', f='narrow'); d.line((11, 111, 86, 111), fill=T['slant']); t(a, 11, 113, 'Tamaño', SOFT); t(a, 86, 113, '3,5 cm', at='r'); t(a, 11, 126, 'Dureza', SOFT); t(a, 86, 126, 'Muy dura', at='r'); panel(a, 96, 32, 234, 140); t(a, 104, 34, 'Una baya con mezcla de', limit=124); t(a, 104, 47, 'todos los sabores.'); d.line((104, 64, 226, 64), fill=EDGE)
    for i, (n, col) in enumerate(TASTE): y = 67 + i * 14; on = i != 2; t(a, 104, y, n, col if on else DIM); [ImageDraw.Draw(a).rounded_rectangle((150 + j * 15, y + 5, 162 + j * 15, y + 10), 2, fill=col if on and j < 1 else (30, 36, 54)) for j in range(5)]
    bar(a)
    q = b.backdrop(); d = ImageDraw.Draw(q); cx, cy = 120, 70
    for r, col in ((66, (12, 16, 28)), (63, (40, 60, 96)), (58, (20, 26, 42))): d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    for i in range(4): w = i * math.pi / 2 + .5; d.pieslice((cx - 57, cy - 57, cx + 57, cy + 57), math.degrees(w), math.degrees(w) + 42, fill=(38, 88, 140))
    d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(28, 36, 58), outline=b.EDGE_ON); q.alpha_composite(art('graphics/berries/oran.png'), (96, 46)); d = ImageDraw.Draw(q); d.polygon([(cx + 40, cy - 48), (cx + 54, cy - 34), (cx + 32, cy - 32)], fill=(255, 96, 96))
    for i, (n, x, y) in enumerate((('NOOM', 4, 6), ('Señor', 178, 6), ('Chica', 4, 100), ('Chico', 178, 100))): panel(q, x, y, x + 58, y + 30); t(q, x + 6, y + 1, n, YEL if not i else W); t(q, x + 6, y + 14, ('Perfecto', 'Bien', 'Bien', 'Fallo')[i], ((130, 240, 170), BLUE, BLUE, (255, 130, 130))[i])
    d = ImageDraw.Draw(q); d.rectangle((66, 137, 174, 141), fill=(10, 12, 20), outline=EDGE); d.rectangle((67, 138, 140, 140), fill=(64, 200, 110)); bar(q, [('A', 'Pulsa')], '86,40 RPM')
    r = backdrop('bag', 'Resultado', '1:12'); lista(r, [('1  NOOM', 'Aranja'), ('2  Señor', 'Zreza'), ('3  Chica', 'Meloc'), ('4  Chico', 'Atania')], 0, 5, 128, n=4, sc=False); panel(r, 134, 32, 234, 140, 17); t(r, 184, 34, 'Pokécubo rojo', at='c')
    for i, (a_, v) in enumerate((('Nivel', '12'), ('Textura', '24'), ('Velocidad', '86,40'))): t(r, 142, 56 + i * 16, a_, SOFT); t(r, 226, 56 + i * 16, v, YEL, at='r')
    d = ImageDraw.Draw(r); d.polygon([(176, 116), (190, 112), (200, 118), (186, 123)], fill=(255, 150, 130)); d.polygon([(176, 116), (186, 123), (186, 135), (176, 128)], fill=(214, 72, 62)); d.polygon([(186, 123), (200, 118), (200, 130), (186, 135)], fill=(170, 44, 44)); bar(r, [], '¿Mezclar otra baya?'); button(r, 152, 144, 40, 16, 'Sí', 1); button(r, 194, 144, 40, 16, 'No', 0); sheet('bayas', [('1. Etiqueta', a), ('2. Licuabayas', q), ('3. Resultado', r)])
def cube(im, x, y, col): d = ImageDraw.Draw(im); d.polygon([(x, y + 2), (x + 5, y), (x + 9, y + 2), (x + 4, y + 4)], fill=mix(col, W, .5)); d.polygon([(x, y + 2), (x + 4, y + 4), (x + 4, y + 9), (x, y + 7)], fill=col); d.polygon([(x + 4, y + 4), (x + 9, y + 2), (x + 9, y + 7), (x + 4, y + 9)], fill=mix(col, (0, 0, 0), .35))
@ui
def pokecubos():
    a = backdrop('bag', 'Pokécubos', '6/40'); panel(a, 5, 32, 92, 140, 17); t(a, 49, 34, 'Sabor', at='c'); C = [('Rojo', 12, 0), ('Azul', 9, 1), ('Rosa', 14, 2), ('Verde', 8, 3), ('Amarillo', 20, 4), ('Dorado', 26, 4)]
    for i, (n, col) in enumerate(TASTE): y = 53 + i * 14; on = i in (0, 3); t(a, 11, y, n, col if on else DIM); d = ImageDraw.Draw(a); d.rectangle((52, y + 5, 86, y + 9), fill=(30, 36, 54)); on and d.rectangle((52, y + 5, 52 + (24 if i == 0 else 9), y + 9), fill=col)
    ImageDraw.Draw(a).line((11, 124, 86, 124), fill=T['slant']); t(a, 11, 125, 'Textura', SOFT); t(a, 86, 125, '24', at='r'); lista(a, [('    ' + n, f'Nv{l}', YEL) for n, l, _ in C] + [('Cerrar',)], 0); [cube(a, 113, 36 + i * 13, TASTE[q][1] if n != 'Dorado' else (250, 200, 40)) for i, (n, l, q) in enumerate(C)]; bar(a, [('SELECT', 'Mover'), ('B', 'Atrás')]); o = menu(a, ['Usar', 'Tirar', 'Cancelar'], 0, 76); bar(o, left='Pokécubo rojo')
    u = backdrop('pokemon', 'Dar Pokécubo'); panel(u, 5, 32, 92, 140, 72); u.alpha_composite(front('gardevoir'), (17, 36)); t(u, 11, 105, 'Gardevoir', f='narrow'); ImageDraw.Draw(u).line((11, 121, 86, 121), fill=T['slant']); t(u, 11, 123, 'Miedosa', SOFT); panel(u, 96, 32, 234, 140); ring(u, 162, 92, 31, (82, 45, 90, 60, 30), FL); t(u, 165, 34, '+12', (130, 240, 170), at='c') if False else None; bar(u, [('A', 'Seguir')], '¡Carisma aumentó!'); sheet('pokecubos', [('1. Tubo', a), ('2. Con uno elegido', o), ('3. Al dárselo', u)])

# --- contests (contest.c, contest_util.c)
@ui
def concurso():
    J = ['Gardevoir', 'Mudkip', 'Eevee', 'Pikachu']; pk = (240, 120, 72)
    a = Image.new('RGBA', (240, 160), (26, 18, 34, 255)); d = ImageDraw.Draw(a); d.polygon([(40, 0), (110, 0), (160, 92), (0, 92)], fill=(66, 44, 70)); d.ellipse((12, 74, 142, 98), fill=(96, 64, 84)); g = art('graphics/pokemon/gardevoir/back.png') if False else front('gardevoir').transpose(0); a.alpha_composite(dg.outlined(g, (255, 220, 200)), (42, 24)); d.rectangle((0, 0, 156, 13), fill=BACK); d.line((0, 13, 156, 13), fill=pk); t(a, 5, -1, 'Carisma'); t(a, 151, -1, 'Turno 2/5', YEL, at='r'); t(a, 6, 14, 'Público', SOFT)
    for i in range(5): d.rounded_rectangle((44 + i * 12, 19, 53 + i * 12, 25), 2, fill=pk if i < 3 else (40, 32, 48))
    for i, n in enumerate(J):
        y = 1 + i * 23; d = ImageDraw.Draw(a); d.rectangle((158, y, 239, y + 21), fill=(8, 90, 140) if i == 0 else (18, 22, 36), outline=W if i == 0 else EDGE); a.alpha_composite(icon(n.lower()).crop((0, 6, 32, 28)), (156, y)); t(a, 189, y - 2, str(i + 1) + '.º', YEL if i == 0 else SOFT); [d.polygon([(190 + j * 6, y + 15), (193 + j * 6, y + 18), (196 + j * 6, y + 15), (193 + j * 6, y + 13)], fill=(255, 96, 120) if j < 5 - i else (40, 44, 64)) for j in range(8)]
    d.rectangle((0, 94, 239, 159), fill=BACK); d.line((0, 94, 239, 94), fill=LINE)
    for i, (n, q) in enumerate((('Hojas Mágicas', 1), ('Paz Mental', 3), ('Psíquico', 3), ('Doble Equipo', 0))): y = 97 + i * 15; col = FL[q][1]; P = p.octagon(4, y, 112, 14, 4); d.polygon(P, fill=mix((10, 14, 24), col, .55 if i == 0 else .22)); d.line(P + [P[0]], fill=W if i == 0 else mix((10, 14, 24), col, .6)); t(a, 11, y - 1, n)
    t(a, 124, 96, 'Belleza', FL[1][1]); t(a, 124, 110, 'Encanto', SOFT); t(a, 124, 122, 'Molestia', SOFT); [d.rectangle((168 + j * 8, 115, 173 + j * 8, 120), fill=(255, 96, 120) if j < 3 else (40, 44, 64)) for j in range(8)]; [d.rectangle((168 + j * 8, 127, 173 + j * 8, 132), fill=(120, 150, 255) if j < 1 else (40, 44, 64)) for j in range(8)]; t(a, 124, 135, 'Gusta más si sales', limit=112); t(a, 124, 146, 'el primero.')
    r = backdrop('trainer_card', 'Resultado', 'Carisma, normal')
    for i, (n, v, w) in enumerate(zip(J, (92, 70, 64, 40), ('NOOM', 'Marcos', 'Lía', 'Tino'))): y = 31 + i * 28; b.card(ImageDraw.Draw(r), 5, y, 228, 25, i == 0, 6); r.alpha_composite(icon(n.lower()), (24, y - 6)); t(r, 14, y + 4, str(i + 1), YEL if i == 0 else SOFT, 'normal'); t(r, 58, y - 1, n); t(r, 58, y + 11, w, SOFT); d = ImageDraw.Draw(r); d.rectangle((118, y + 6, 222, y + 10), fill=(10, 12, 20)); d.rectangle((118, y + 6, 118 + v, y + 10), fill=(255, 140, 90)); d.rectangle((118, y + 14, 222, y + 18), fill=(10, 12, 20)); d.rectangle((118, y + 14, 118 + v * 9 // 10, y + 18), fill=(255, 96, 120))
    bar(r, [('A', 'Seguir')], '¡Ganó Gardevoir!')
    z = Image.new('RGBA', (240, 160), (24, 20, 30, 255)); d = ImageDraw.Draw(z); d.rectangle((62, 10, 178, 112), fill=(150, 104, 52), outline=(232, 188, 110)); d.rectangle((70, 18, 170, 104), fill=(226, 214, 190), outline=(90, 58, 26)); g = front('gardevoir'); u = np.array(g); u[..., :3] = np.minimum(u[..., :3] // 48 * 48, 235) + 20; z.alpha_composite(Image.fromarray(u), (88, 28)); d.rectangle((76, 118, 164, 136), fill=(20, 26, 42), outline=(232, 188, 110)); t(z, 120, 119, 'Gardevoir', at='c'); bar(z, [('B', 'Atrás')], 'La belleza de lo sereno'); sheet('concurso', [('1. Actuación', a), ('2. Resultado', r), ('3. Cuadro', z)])

# --- mail (mail.c, player_pc.c) and the easy chat (easy_chat.c)
@ui
def correo_frases():
    a = Image.new('RGBA', (240, 160), (16, 34, 62, 255)); d = ImageDraw.Draw(a)
    for i in range(7): d.arc((-20 + i * 44, 104, 34 + i * 44, 150), 180, 360, fill=(48, 104, 164), width=2); d.arc((-42 + i * 44, 118, 12 + i * 44, 164), 180, 360, fill=(36, 80, 134), width=2)
    panel(a, 14, 10, 226, 112); [t(a, 28, 18 + i * 17, x, f='normal') for i, x in enumerate(('¡HOLA! ¿QUÉ TAL EL VIAJE?', 'YO ENTRENO MUCHO', 'NOS VEMOS EN LA LIGA', 'SUERTE AMIGO'))]; t(a, 214, 92, 'De AURA', YEL, 'normal', 'r'); a.alpha_composite(icon('mudkip'), (18, 84)); bar(a, left='Carta Ola')
    q = backdrop('save', 'Correo', '3/10'); left(q, 'De Aura', item('wave_mail') if os.path.exists('graphics/items/icon_palettes/wave_mail.pal') else item('potion'), ['Carta Ola'], 30); lista(q, ['Aura', 'Blasco', 'Mamá', ('Cerrar',)], 0); q = menu(q, ['Leer', 'A la mochila', 'Dar', 'Cancelar'], 0, 90); bar(q, left='¿Qué hacer con la carta?')
    e = backdrop('trainer_card', 'Tu perfil'); message(e, 'Forma una frase de cuatro palabras.'); panel(e, 5, 50, 234, 100)
    for i, x in enumerate(('SOY', 'ENTRENADOR', 'DE', '- - - - -')): X, Y = 14 + i % 2 * 110, 55 + i // 2 * 21; row(e, X, X + 102, Y, i == 3, 15); t(e, X + 18, Y, x, W if i == 3 else T['ink'], limit=80)
    button(e, 12, 112, 68, 20, 'Borrar', 0); button(e, 86, 112, 68, 20, 'Salir', 0); button(e, 160, 112, 68, 20, 'Listo', 0); bar(e)
    g = backdrop('trainer_card', 'Palabras', 'Grupos'); panel(g, 5, 32, 234, 140); G = ['Pokémon', 'Entrenador', 'Estado', 'Combate', 'Saludos', 'Gente', 'Voces', 'Charla', 'Finales', 'Sentimientos', 'Condición', 'Acciones', 'Vida', 'Aficiones', 'Tiempo', 'Varios']
    for i, x in enumerate(G): X, Y = 9 + i % 2 * 110, 35 + i // 2 * 13; row(g, X, X + 106, Y, i == 4); t(g, X + 14, Y - 2, x, W if i == 4 else T['ink'])
    scroll(g, 229, 36, 136, .7); bar(g, [('SELECT', 'A-Z'), ('B', 'Atrás')]); sheet('correo_frases', [('1. Leer una carta', a), ('2. Buzón', q), ('3. Frase', e), ('4. Grupos de palabras', g)])

# --- secret base (decoration.c, secret_base.c)
@ui
def base_secreta():
    a = backdrop('bag', 'Decoración'); G = [('Mesas', '3/10'), ('Sillas', '2/10'), ('Plantas', '4/10'), ('Adornos', '0/30'), ('Alfombras', '6/30'), ('Pósteres', '1/10'), ('Muñecos', '8/40'), ('Cojines', '2/10')]; left(a, 'Muñecos', art('graphics/decorations/snorlax_doll.png'), ['Ponlos sobre una', 'mesa o el suelo.'], 34); lista(a, G, 6); bar(a)
    q = backdrop('bag', 'Muñecos', '8/40'); left(q, 'Muñeco Snorlax', art('graphics/decorations/snorlax_doll.png'), ['Un muñeco grande.', 'En uso.'], 34); lista(q, [('Muñeco Snorlax', 'En uso', (130, 240, 170)), ('Muñeco Pikachu',), ('Muñeco Mudkip',), ('Cerrar',)], 0); bar(q)
    e = field(); cursor(e, 104, 72, 32, 32, (130, 240, 170)); e.alpha_composite(art('graphics/decorations/snorlax_doll.png').resize((32, 32), 0), (104, 72)); bar(e, [('A', 'Poner'), ('B', 'Atrás')], 'Muñeco Snorlax'); r = backdrop('town_map', 'Registro', '3/10'); lista(r, [('Base de Aura', 'Ruta 111'), ('Base de Marcos', 'Ruta 114'), ('Base de Lía', 'Ruta 119')], 0, 5, 234); r = menu(r, ['Borrar', 'Cancelar'], 1, 80); bar(r, left='Base de Aura'); sheet('base_secreta', [('1. Clases', a), ('2. Una clase', q), ('3. Colocar', e), ('4. Registro de bases', r)])

# --- trade (trade.c), egg (egg_hatch.c), day care (daycare.c)
@ui
def intercambio():
    A = ['zekrom', 'kyurem', 'gardevoir', 'mudkip', 'charizard', 'snorlax']; B = ['pikachu', 'eevee', 'gengar', 'lucario', 'dragonite']
    def f(k):
        im = Image.new('RGBA', (240, 160), (10, 14, 24, 255)); d = ImageDraw.Draw(im); d.polygon([(0, 0), (146, 0), (94, 144), (0, 144)], fill=(20, 40, 74)); d.polygon([(148, 0), (240, 0), (240, 144), (96, 144)], fill=(70, 30, 46)); d.line((147, 0, 95, 144), fill=W, width=2); t(im, 8, 0, 'NOOM', BLUE, 'normal'); t(im, 232, 0, 'AURA', (255, 170, 180), 'normal', 'r')
        for S, x0, s_ in ((A, 8, -1), (B, 148, 0)):
            for i in range(6):
                r, q = divmod(i, 2); x, y = x0 + q * 45 + (22 - r * 11 if s_ else 0) * (1 if s_ else 1) - (0 if s_ else r * 11 - 0), 18 + r * 40; on = k == (0 if s_ else 1, i); P = [(x + 8, y), (x + 43, y), (x + 34, y + 36), (x - 1, y + 36)]; d = ImageDraw.Draw(im); d.polygon(P, fill=((8, 90, 140) if on else (26, 50, 88)) if s_ else ((170, 50, 74) if on else (86, 40, 58))); d.line(P + [P[0]], fill=W if on else (70, 100, 150) if s_ else (150, 84, 104))
                if i < len(S): im.alpha_composite(icon(S[i]), (x + 5, y - 2)); t(im, x + 4, y + 23, 'Nv%d' % (70 - i * 7), YEL)
        return im
    a = f((0, 2)); bar(a, left='Elige un Pokémon.'); q = f((0, 2)); q = menu(q, ['Resumen', 'Cambiar', 'Cancelar'], 1, 76); bar(q, left='¿Qué hacer con Gardevoir?')
    e = Image.new('RGBA', (240, 160), (10, 14, 24, 255)); d = ImageDraw.Draw(e); d.polygon([(0, 0), (146, 0), (94, 144), (0, 144)], fill=(20, 40, 74)); d.polygon([(148, 0), (240, 0), (240, 144), (96, 144)], fill=(70, 30, 46)); d.line((147, 0, 95, 144), fill=W, width=2)
    for n, name, ty, x, x1 in (('gardevoir', 'Gardevoir', ('psychic', 'fairy'), 6, 22), ('gengar', 'Gengar', ('ghost', 'poison'), 136, 152)): c.theme(ty[0]); e.alpha_composite(dg.outlined(front(n), W), (x1, 6)); s.card(e, x, 74, 98, 64, '', head_h=15); t(e, x + 7, 74, name, f='normal'); [e.alpha_composite(c.chip(z), (x + 7 + i * 35, 93)) for i, z in enumerate(ty)]; [t(e, x + 7, 107 + i * 13, z, SOFT) for i, z in enumerate(('Paz Mental', 'Psíquico') if n == 'gardevoir' else ('Bola Sombra', 'Hipnosis'))]
    d = ImageDraw.Draw(e); d.polygon([(108, 30), (124, 30), (124, 24), (134, 33), (124, 42), (124, 36), (108, 36)], fill=YEL); d.polygon([(134, 52), (118, 52), (118, 46), (108, 55), (118, 64), (118, 58), (134, 58)], fill=YEL); bar(e, [], '¿Hacéis el cambio?'); button(e, 152, 144, 40, 16, 'Sí', 1); button(e, 194, 144, 40, 16, 'No', 0)
    g = Image.new('RGBA', (240, 160), (10, 20, 44, 255)); d = ImageDraw.Draw(g); [d.ellipse((120 - r * 1.6, 60 - r, 120 + r * 1.6, 60 + r), outline=mix((10, 20, 44), BLUE, .7 - r / 140)) for r in range(14, 90, 12)]; g.alpha_composite(dg.outlined(front('gengar'), W), (87, 26)); band(g, ['¡Cuida bien de Gengar!']); sheet('intercambio', [('1. Los dos equipos', a), ('2. Con uno elegido', q), ('3. Confirmar', e), ('4. La escena', g)])
@ui
def huevo_guarderia():
    def f(ph):
        col = (120, 200, 150); im = Image.new('RGBA', (240, 160), (12, 30, 34, 255)); d = ImageDraw.Draw(im); [d.polygon([(120, 62), (120 + 230 * math.cos(q), 62 + 230 * math.sin(q)), (120 + 230 * math.cos(q + .12), 62 + 230 * math.sin(q + .12))], fill=(20, 52, 54)) for q in [i * math.pi / 12 for i in range(24)]]; [d.ellipse((120 - r, 62 - r, 120 + r, 62 + r), fill=mix((12, 30, 34), col, k)) for r, k in ((46, .4), (38, .6))]; e = art('graphics/pokemon/egg/anim_front.png', (0, 0, 64, 64)) if ph < 2 else front('mudkip'); im.alpha_composite(dg.outlined(e, W), (87, 29)); return im
    a = band(f(0), ['¿Eh?']); q = band(f(2), ['¡Mudkip salió del Huevo!']); n = band(f(2), ['¿Quieres ponerle un mote al', 'Mudkip recién nacido?']); button(n, 194, 78, 42, 16, 'Sí', 1); button(n, 194, 94, 42, 16, 'No', 0); g = field(); panel(g, 104, 30, 236, 108, 17); t(g, 112, 32, 'Guardería'); t(g, 228, 32, 'Nivel', SOFT, at='r')
    for i, (x, l) in enumerate((('Gardevoir', 'Nv47'), ('Mudkip', 'Nv12'), ('Cancelar', None))): y = 51 + i * 18; row(g, 108, 232, y, i == 0, 15); t(g, 124, y, x); l and t(g, 224, y, l, YEL, at='r')
    band(g, ['¿Cuál te llevas?']); sheet('huevo_guarderia', [('1. Eclosión', a), ('2. Nace', q), ('3. Mote', n), ('4. Guardería', g)])

# --- the Game Corner (slot_machine.c, roulette.c)
@ui
def casino():
    a = b.backdrop(); d = ImageDraw.Draw(a); y0 = 34; R = lambda i: art(f'graphics/slot_machine/reel_symbols/{i}.png'); panel(a, 5, 4, 110, 28); t(a, 12, 4, 'Fichas', SOFT); t(a, 12, 15, '1250', f='small'); a2 = [('Premio', '0'), ('Suerte', '3')]; panel(a, 130, 4, 235, 28); t(a, 138, 4, 'Premio', SOFT); t(a, 138, 15, '90', YEL)
    d = ImageDraw.Draw(a); d.rounded_rectangle((44, 33, 196, 140), 6, fill=(20, 26, 42), outline=b.EDGE_ON, width=2)
    for i, S in enumerate(((3, 1, 5), (4, 1, 3), (6, 1, 2))):
        x = 54 + i * 46; d.rectangle((x, 38, x + 40, 135), fill=(232, 236, 246)); d.rectangle((x, 38, x + 40, 46), fill=(150, 160, 190)); d.rectangle((x, 127, x + 40, 135), fill=(150, 160, 190)); [a.alpha_composite(R(q), (x + 4, 39 + j * 32)) for j, q in enumerate(S)]
    for i, (y, on) in enumerate(((54, 1), (86, 1), (118, 1), (40, 0), (131, 0))): d.ellipse((12, y - 5, 24, y + 7), fill=YEL if on else (40, 46, 66)); t(a, 28, y - 7, ('2', '1', '2', '3', '3')[i], W if on else DIM); d.ellipse((216, y - 5, 228, y + 7), fill=YEL if on else (40, 46, 66))
    d.line((46, 87, 194, 87), fill=(255, 90, 90)); bar(a, [('R', 'Máx.'), ('SELECT', 'Ayuda'), ('B', 'Salir')])
    q = b.backdrop(); d = ImageDraw.Draw(q); cx, cy = 62, 74; C = [(232, 120, 60), (90, 170, 100), (170, 90, 200)]; N = ['wynaut', 'azurill', 'skitty', 'makuhita']
    d.ellipse((cx - 60, cy - 60, cx + 60, cy + 60), fill=(20, 26, 42), outline=b.EDGE_ON, width=2)
    for i in range(12): d.pieslice((cx - 55, cy - 55, cx + 55, cy + 55), i * 30, i * 30 + 29, fill=C[i % 3])
    for i in range(12): w = math.radians(i * 30 + 15); q.alpha_composite(icon(N[i % 4]).resize((20, 20), 0), (int(cx + 42 * math.cos(w)) - 10, int(cy + 42 * math.sin(w)) - 11))
    d = ImageDraw.Draw(q); d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(28, 36, 58), outline=b.EDGE_ON); ball(q, cx + 26, cy - 46); panel(q, 128, 28, 236, 118)
    for i in range(4): q.alpha_composite(icon(N[i]).resize((20, 20), 0), (149 + i * 21, 28))
    for r in range(3):
        d = ImageDraw.Draw(q); d.rounded_rectangle((132, 50 + r * 22, 146, 69 + r * 22), 3, fill=C[r])
        for i in range(4): on = (r, i) == (1, 2); d.rounded_rectangle((149 + i * 21, 50 + r * 22, 168 + i * 21, 69 + r * 22), 3, fill=(8, 90, 140) if on else mix((14, 18, 32), C[r], .35), outline=W if on else mix((14, 18, 32), C[r], .8)); t(q, 159 + i * 21, 52 + r * 22, 'x12', W if on else SOFT, at='c')
    t(q, 132, 4, 'Fichas', SOFT); t(q, 234, 4, '1250', at='r'); t(q, 132, 122, 'Bolas', SOFT); [ball(q, 166 + i * 11, 126, i < 4) for i in range(6)]; bar(q, [('SELECT', 'Salir'), ('A', 'Apostar')], 'Skitty x12'); sheet('casino', [('1. Tragaperras', a), ('2. Ruleta', q)])
def ball(im, x, y, on=True): d = ImageDraw.Draw(im); d.ellipse((x, y, x + 8, y + 8), fill=(232, 60, 60) if on else (40, 48, 68), outline=(8, 8, 16)); d.pieslice((x, y, x + 8, y + 8), 0, 180, fill=W if on else (60, 68, 92), outline=(8, 8, 16)); d.rectangle((x + 3, y + 3, x + 5, y + 5), fill=W, outline=(8, 8, 16))

# --- Battle Frontier (frontier_pass.c, battle_factory_screen.c, battle_dome.c, frontier_util.c, battle_arena.c)
FA = ['Torre', 'Cúpula', 'Palacio', 'Estadio', 'Fábrica', 'Senda', 'Pirámide']
@ui
def frente():
    a = backdrop('trainer_card', 'Pase Frontera', 'NOOM'); panel(a, 5, 32, 120, 72, 15); t(a, 12, 33, 'Puntos de Batalla', SOFT); t(a, 112, 51, '48 PB', YEL, 'normal', 'r'); panel(a, 5, 76, 120, 140, 15); t(a, 12, 77, 'Símbolos', SOFT)
    for i in range(7):
        g = art('graphics/frontier_pass/medals.png', (0, i * 16, 16, i * 16 + 16)); u = np.array(g).astype(float); l = u[..., :3].mean(-1, keepdims=True) / 255; u[..., :3] = l * (np.array((255, 214, 90)) if i == 0 else np.array((210, 220, 236)) if i in (2, 4) else np.array((70, 80, 108))); a.alpha_composite(Image.fromarray(u.astype(np.uint8)), (15 + i % 4 * 27, 95 + i // 4 * 21))
    for i, (n, ic) in enumerate((('Mapa', 'town_map'), ('Ficha', 'trainer_card'), ('Combate grabado', 'save'))): y = 32 + i * 37; b.card(ImageDraw.Draw(a), 126, y, 108, 33, i == 0, 6); a.alpha_composite(Image.open(f'tools/kuronia/tessera/menu_icons/{ic}.png').convert('RGBA'), (127, y)); t(a, 160, y + 9, n, W if i == 0 else SOFT, limit=74)
    bar(a, left='Ver el mapa'); im = backdrop('town_map', 'Frente Batalla'); panel(im, 5, 32, 142, 140); d = ImageDraw.Draw(im); d.polygon([(14, 60), (40, 40), (110, 38), (134, 70), (126, 112), (80, 134), (28, 122)], fill=(38, 58, 88), outline=(70, 130, 190)); P = [(100, 48), (48, 50), (120, 92), (112, 68), (34, 80), (70, 72), (76, 108)]
    for i, (x, y) in enumerate(P): d.rectangle((x - 5, y - 4, x + 5, y + 4), fill=(250, 196, 84), outline=(8, 14, 28))
    cursor(im, 95, 44, 11, 9); im.alpha_composite(person('nate').crop((8, 2, 24, 18)), (62, 88)); lista(im, [n for n in FA], 0, 146, 234, n=8, sc=False); bar(im, left='Vence y llega a lo alto')
    q = Image.new('RGBA', (240, 160), (8, 10, 18, 255)); d = ImageDraw.Draw(q); tabs(q, ['Alquiler'], 0, (70, 120, 210), 70, 2, '1.º de 3')
    for i, n in enumerate(('gardevoir', 'lucario', 'gengar', 'snorlax', 'dragonite', 'umbreon')): x = 4 + i * 39; on = i == 2; d = ImageDraw.Draw(q); PP = [(x + 6, 20), (x + 38, 20), (x + 32, 52), (x, 52)]; d.polygon(PP, fill=(8, 90, 140) if on else (24, 32, 54)); d.line(PP + [PP[0]], fill=W if on else EDGE); q.alpha_composite(icon(n), (x + 3, 17)); i == 0 and ball(q, x + 27, 40)
    c.theme('ghost'); s.card(q, 100, 58, 136, 82, '', head_h=15); t(q, 107, 58, 'Gengar', f='normal'); t(q, 230, 59, 'Nv50', YEL, at='r'); [q.alpha_composite(c.chip(z), (107 + i * 35, 77)) for i, z in enumerate(('ghost', 'poison'))]; [t(q, 107 + i % 2 * 64, 92 + i // 2 * 13, z, limit=62) for i, z in enumerate(('Bola Sombra', 'Hipnosis', 'Rayo', 'Bomba Lodo'))]; t(q, 107, 123, 'Restos', SOFT); q.alpha_composite(dg.outlined(front('gengar'), (190, 170, 230)), (17, 68)); bar(q, left='Elige el primero.'); o = menu(q, ['Alquilar', 'Resumen', 'Otros'], 0, 78, 16); bar(o, left='¿Qué hacer con Gengar?'); sheet('frente', [('1. Pase', a), ('2. Mapa', im), ('3. Fábrica: alquilar', q), ('4. Fábrica: con uno elegido', o)])
@ui
def frente_mas():
    a = b.backdrop(); d = ImageDraw.Draw(a); d.rectangle((0, 0, 239, 15), fill=(8, 10, 18)); d.line((0, 15, 239, 15), fill=LINE); t(a, 6, 0, 'Torneo de la Cúpula'); t(a, 234, 0, 'Cuartos', YEL, at='r'); N = ['NOOM', 'Marcos', 'Lía', 'Tino', 'Aura', 'Rita', 'Leo', 'Eva', 'Paco', 'Nora', 'Iván', 'Olga', 'Saúl', 'Inés', 'Hugo', 'Mía']
    for i, n in enumerate(N):
        R = i >= 8; y = 18 + (i % 8) * 15 + (i % 8) // 2 * 1; x = 186 if R else 4; won = i % 2 == 0; d.rectangle((x, y, x + 50, y + 12), fill=(8, 90, 140) if i == 0 else (20, 26, 42) if won else (12, 15, 24), outline=W if i == 0 else EDGE); t(a, x + 25, y - 1, n, W if won else DIM, at='c'); X = x - 1 if R else x + 51; k = -1 if R else 1; yc = y + 6; d.line((X, yc, X + 10 * k, yc), fill=YEL if won and i == 0 else (120, 140, 180) if won else (44, 52, 76))
        if i % 2 == 0: ya = yc + 15; m_ = yc + 8; d.line((X + 10 * k, yc, X + 10 * k, ya), fill=(120, 140, 180)); d.line((X + 10 * k, m_, X + 22 * k, m_), fill=(120, 140, 180))
        if i % 4 == 0: m_ = yc + 8; d.line((X + 22 * k, m_, X + 22 * k, m_ + 31), fill=(80, 96, 130)); d.line((X + 22 * k, m_ + 15, X + 34 * k, m_ + 15), fill=(80, 96, 130))
        if i % 8 == 0: m_ = yc + 23; d.line((X + 34 * k, m_, X + 34 * k, m_ + 62), fill=(80, 96, 130)); d.line((X + 34 * k, m_ + 31, X + 46 * k, m_ + 31), fill=(80, 96, 130))
    ball(a, 116, 78); bar(a, [('A', 'Datos'), ('B', 'Atrás')], 'NOOM'); q = backdrop('trainer_card', 'Datos', 'Cuartos'); left(q, 'NOOM', nate(), ['1.er favorito'], 74); panel(q, 96, 32, 234, 140); [(q.alpha_composite(icon(n), (104 + i * 42, 34)), t(q, 120 + i * 42, 64, z, at='c')) for i, (n, z) in enumerate((('zekrom', 'Zekrom'), ('gardevoir', 'Gardevoir'), ('mudkip', 'Mudkip')))]; ImageDraw.Draw(q).line((104, 82, 226, 82), fill=EDGE); [t(q, 104, 86 + i * 14, z, SOFT if i else W, limit=126) for i, z in enumerate(('Un candidato al título.', 'Prefiere atacar fuerte.', 'Equipo bien repartido.'))]; bar(q)
    r = backdrop('trainer_card', 'Torre Batalla', 'Individual'); [(panel(r, 5 + i * 117, 32, 117 + i * 117, 140, 17), t(r, 61 + i * 117, 34, z, at='c')) for i, z in enumerate(('Nivel 50', 'Nivel libre'))]
    for i in range(2):
        for j, (n, v) in enumerate((('Racha', ('7', '0')[i]), ('Mejor', ('21', '14')[i]))): t(r, 13 + i * 117, 60 + j * 30, n, SOFT); t(r, 109 + i * 117, 58 + j * 30, v, YEL if j else W, 'normal', 'r'); ImageDraw.Draw(r).line((13 + i * 117, 77 + j * 30, 109 + i * 117, 77 + j * 30), fill=EDGE)
    bar(r); e = backdrop('trainer_card', 'Decisión', 'Estadio'); [(panel(e, x, 32, x + 76, 140, 62), e.alpha_composite(g, (x + 38 - g.width // 2, 94 - g.height)), t(e, x + 38, 96, n, at='c'), t(e, x + 38, 114, v, col, 'normal', 'c')) for x, g, n, v, col in ((5, nate().crop((0, 0, 40, 58)), 'Zekrom', '5', YEL), (158, trainer('youngster').crop(trainer('youngster').getbbox()), 'Lucario', '1', W))]
    panel(e, 86, 32, 153, 140)
    for i, (n, v) in enumerate((('Mente', ('O', 'X')), ('Técnica', ('O', 'O')), ('Cuerpo', ('O', 'X')))): y = 38 + i * 32; t(e, 120, y, n, SOFT, at='c'); d = ImageDraw.Draw(e); [(d.ellipse((94 + k * 44, y + 14, 102 + k * 44, y + 22), outline=(130, 240, 170), width=2) if z == 'O' else (d.line((94 + k * 44, y + 14, 102 + k * 44, y + 22), fill=(255, 120, 120), width=2), d.line((102 + k * 44, y + 14, 94 + k * 44, y + 22), fill=(255, 120, 120), width=2))) for k, z in enumerate(v)]
    bar(e, [('A', 'Seguir')], '¡Gana Zekrom!'); sheet('frente_mas', [('1. Cúpula: cuadro', a), ('2. Cúpula: datos', q), ('3. Marcas (igual en los siete)', r), ('4. Estadio: los jueces', e)])

# --- playing with others (union_room.c, union_room_chat.c, wireless_communication_status_screen.c, battle_records.c, mystery_gift*.c)
@ui
def conexion():
    a = field(); panel(a, 100, 6, 236, 108, 17); t(a, 108, 8, 'Sala Unión'); t(a, 228, 8, '3 cerca', SOFT, at='r'); [(row(a, 104, 232, 27 + i * 16, i == 0, 13), t(a, 120, 26 + i * 16, n), t(a, 226, 26 + i * 16, 'ID ' + v, SOFT, at='r')) for i, (n, v) in enumerate((('Aura', '10234'), ('Marcos', '55120'), ('Lía', '00871')))]; band(a, ['Elige con quién quieres', 'conectar.'])
    q = b.backdrop(); d = ImageDraw.Draw(q); d.rectangle((0, 0, 239, 15), fill=(8, 10, 18)); d.line((0, 15, 239, 15), fill=LINE); t(q, 6, 0, 'Charla'); t(q, 234, 0, '3 personas', SOFT, at='r'); panel(q, 5, 19, 234, 84)
    for i, (n, x, col) in enumerate((('Aura', '¡Hola a todos!', (255, 170, 180)), ('Marcos', '¿Combate?', (130, 240, 170)), ('NOOM', '¡Vale!', BLUE), ('Lía', 'Yo miro', YEL))): t(q, 12, 20 + i * 15, n, col); t(q, 58, 20 + i * 15, x)
    row(q, 5, 234, 88, True, 14); t(q, 22, 88, 'Nos vemos en la Torre'); panel(q, 5, 105, 234, 141); [t(q, 12 + i % 14 * 16, 107 + i // 14 * 16, z, W if i != 4 else (8, 10, 18)) if i != 4 else (ImageDraw.Draw(q).rounded_rectangle((9 + i * 16, 109, 20 + i * 16, 121), 3, fill=b.EDGE_ON), t(q, 12 + i * 16, 107, z)) for i, z in enumerate('ABCDEFGHIJKLMNÑOPQRSTUVWXYZ')]; bar(q, [('SELECT', 'abc'), ('START', 'Enviar'), ('B', 'Borrar')])
    w = backdrop('dexnav', 'Conexión'); panel(w, 5, 32, 234, 140); [(t(w, 14, 38 + i * 25, n), t(w, 224, 36 + i * 25, v, YEL, 'normal', 'r'), ImageDraw.Draw(w).line((14, 57 + i * 25, 224, 57 + i * 25), fill=EDGE)) for i, (n, v) in enumerate((('Cambiando Pokémon', '2'), ('Combatiendo', '4'), ('En la Sala Unión', '3'), ('En total', '9')))]; bar(w)
    r = backdrop('trainer_card', 'Combates', 'G 12  P 7  E 1'); panel(r, 5, 32, 234, 140, 15); [t(r, x, 33, z, SOFT, at='r') for x, z in ((132, 'Ganados'), (184, 'Perdidos'), (226, 'Emp.'))]; [[t(r, 14, 52 + i * 17, n, W if n[0] != '-' else DIM)] + [t(r, x, 52 + i * 17, z, W if n[0] != '-' else DIM, at='r') for x, z in zip((132, 184, 226), v)] for i, (n, v) in enumerate((('Aura', '750'), ('Marcos', '420'), ('Lía', '101'), ('-------', '---'), ('-------', '---')))]; bar(r)
    sheet('conexion', [('1. Sala Unión', a), ('2. Charla', q), ('3. Gente conectada', w), ('4. Resultados en red', r)])
@ui
def regalo():
    a = backdrop('save', 'Regalo Misterioso'); [(b.card(ImageDraw.Draw(a), 20, 40 + i * 32, 200, 27, i == 0, 6), t(a, 34, 44 + i * 32, n, W if i == 0 else SOFT, 'normal')) for i, n in enumerate(('Tarjeta Misteriosa', 'Noticias Misteriosas', 'Salir'))]; bar(a); q = Image.new('RGBA', (240, 160), (12, 26, 50, 255)); d = ImageDraw.Draw(q); [d.line((x, 0, x - 60, 144), fill=(16, 36, 66), width=6) for x in range(0, 320, 24)]; panel(q, 8, 6, 231, 138, 22); t(q, 18, 9, 'Ticket Eón', YEL, 'normal'); t(q, 222, 11, 'N.º 0003', SOFT, at='r'); [t(q, 18, 34 + i * 15, z, limit=140) for i, z in enumerate(('Enseña este ticket en el', 'puerto de Calagua.', '', 'Recógelo en la Tienda.'))]; d = ImageDraw.Draw(q); d.ellipse((166, 40, 222, 96), fill=(44, 58, 92), outline=b.EDGE_ON); q.alpha_composite(icon('latias'), (178, 48)); d.line((18, 108, 222, 108), fill=EDGE); t(q, 18, 112, 'Dura hasta que lo recojas.', SOFT); bar(q, [('A', 'Opciones'), ('B', 'Atrás')]); n = backdrop('save', 'Noticias', '1/3'); panel(n, 5, 32, 234, 140, 17); t(n, 14, 34, '¡Bayas raras!', YEL); [t(n, 14, 54 + i * 16, z, SOFT) for i, z in enumerate(('Habla con el hombre de las bayas.', 'Te dará una distinta cada vez', 'que leas noticias nuevas.'))]; scroll(n, 228, 54, 136, .4); bar(n); sheet('regalo', [('1. Menú', a), ('2. Tarjeta', q), ('3. Noticias', n)])
@ui
def minijuegos():
    a = b.backdrop(); d = ImageDraw.Draw(a); d.polygon([(84, 60), (156, 60), (166, 142), (74, 142)], fill=(28, 40, 66), outline=b.EDGE_ON); d.rectangle((92, 30, 148, 66), fill=(60, 80, 120), outline=W); d.rectangle((110, 0, 130, 30), fill=(90, 110, 150)); d.polygon([(82, 112), (158, 112), (164, 141), (76, 141)], fill=(200, 120, 70)); [(panel(a, x, y, x + 62, y + 28), t(a, x + 6, y, n, YEL if i == 0 else W), t(a, x + 6, y + 13, v, SOFT)) for i, (n, v, x, y) in enumerate((('NOOM', 'x34', 4, 40), ('Aura', 'x30', 174, 40), ('Marcos', 'x28', 4, 80), ('Lía', 'x25', 174, 80)))]; tag(a, 4, 6, 90, 'Tiempo', '0:42'); bar(a, [('A', 'Pulsa')], 'Machacabayas')
    q = Image.new('RGBA', (240, 160), (70, 140, 200, 255)); d = ImageDraw.Draw(q); d.rectangle((0, 92, 239, 143), fill=(96, 170, 96)); [q.alpha_composite(art('graphics/dodrio_berry_picking/dodrio.png', (0, 0, 64, 64)), (x, 78)) for x in (88, 14, 162)]; [q.alpha_composite(art('graphics/berries/%s.png' % n).resize((24, 24), 0), (x, y)) for n, x, y in (('cheri', 60, 34), ('oran', 108, 50), ('pecha', 156, 26))]; d.rectangle((0, 0, 239, 15), fill=BACK); d.line((0, 15, 239, 15), fill=LINE); [(t(q, 6 + i * 80, 0, n, YEL if i == 0 else W), t(q, 74 + i * 80, 0, v, at='r')) for i, (n, v) in enumerate((('NOOM', '34'), ('Aura', '29'), ('Lía', '31')))]; bar(q, [], 'Dodrio Agarrabayas')
    w = Image.new('RGBA', (240, 160), (28, 60, 74, 255)); d = ImageDraw.Draw(w); d.rectangle((0, 96, 239, 143), fill=(60, 120, 80)); d.arc((20, 30, 220, 150), 0, 180, fill=(190, 230, 150), width=3); [w.alpha_composite(front(n), (x, 60 - (12 if i == 1 else 0))) for i, (n, x) in enumerate((('eevee', 24), ('mudkip', 88), ('pikachu', 152)))]; d.rectangle((0, 0, 239, 15), fill=BACK); d.line((0, 15, 239, 15), fill=LINE); t(w, 6, 0, '1240 puntos'); t(w, 234, 0, '18 saltos', YEL, at='r'); bar(w, [('A', 'Saltar')], '¡Excelente!')
    r = field(); panel(r, 20, 8, 220, 104, 17); t(r, 120, 10, 'Mejores marcas', at='c'); [(t(r, 32, 32 + i * 22, n, SOFT), t(r, 208, 30 + i * 22, v, YEL, 'normal', 'r')) for i, (n, v) in enumerate((('Saltos seguidos', '48'), ('Mejor puntuación', '5310'), ('Excelentes seguidos', '9')))]; band(r, ['Estas son tus marcas.']); sheet('minijuegos', [('1. Machacabayas', a), ('2. Dodrio Agarrabayas', q), ('3. Salto Pokémon', w), ('4. Marcas (la misma ventana en todos)', r)])

# --- what the system says (clear_save_data_screen.c, save_failed_screen.c, reset_rtc_screen.c, diploma.c, credits.c, main_menu.c)
@ui
def sistema():
    a = backdrop('save', 'Borrar partida'); message(a, '¿Borrar todos los datos guardados?'); panel(a, 5, 54, 234, 104); t(a, 120, 62, 'Esto no se puede deshacer.', (255, 150, 150), at='c'); t(a, 120, 80, 'Noom   12:34   3 medallas', SOFT, at='c'); button(a, 74, 114, 42, 18, 'Sí', 0); button(a, 124, 114, 42, 18, 'No', 1); bar(a)
    e = backdrop('save', 'No se pudo guardar'); panel(e, 5, 32, 234, 140); [t(e, 16, 42 + i * 16, z, W if i < 2 else SOFT) for i, z in enumerate(('Fallo al guardar.', 'Comprobando la memoria de reserva...', 'Puede tardar un minuto.', 'No apagues la consola.'))]; d = ImageDraw.Draw(e); d.rectangle((16, 118, 224, 126), fill=(10, 12, 20), outline=EDGE); d.rectangle((17, 119, 130, 125), fill=T['slant']); bar(e, [], 'Comprobando...')
    r = backdrop('save', 'Reiniciar reloj'); r.paste(b.backdrop().crop((0, 0, 34, 30)), (0, 0)); d = ImageDraw.Draw(r); d.ellipse((9, 6, 27, 24), outline=(140, 240, 250), width=2); d.line((18, 15, 18, 10), fill=(140, 240, 250)); d.line((18, 15, 22, 17), fill=(140, 240, 250)); panel(r, 5, 32, 234, 76); [(t(r, 14, 36 + i * 18, n, SOFT), t(r, 224, 36 + i * 18, v, at='r')) for i, (n, v) in enumerate((('Hora del juego', 'Día 12   10:30:05'), ('Última partida', 'Día 11   22:14:40')))]; panel(r, 5, 82, 234, 120)
    for i, (n, v) in enumerate((('Día', '12'), ('Hora', '10'), ('Min.', '30'), ('Seg.', '00'))): x = 34 + i * 57; t(r, x, 82, n, SOFT, at='c'); on = i == 1; b.card(ImageDraw.Draw(r), x - 18, 97, 36, 18, on, 5); t(r, x, 98, v, f='normal', at='c')
    bar(r, [('A', 'Aceptar'), ('B', 'Atrás')]); z = Image.new('RGBA', (240, 160), (14, 18, 30, 255)); d = ImageDraw.Draw(z); d.rectangle((8, 8, 231, 151), outline=YEL); d.rectangle((11, 11, 228, 148), outline=(140, 110, 40)); t(z, 120, 20, 'DIPLOMA', YEL, 'normal', 'c'); t(z, 120, 44, 'NOOM', f='normal', at='c'); d.line((70, 62, 170, 62), fill=EDGE); [t(z, 120, 70 + i * 16, x, SOFT, at='c') for i, x in enumerate(('Por completar la Pokédex', 'de Hoenn.', '¡Enhorabuena!'))]; [z.alpha_composite(icon(n), (x, 112)) for n, x in (('treecko', 72), ('torchic', 104), ('mudkip', 136))]; t(z, 218, 130, 'GAME FREAK', DIM, at='r') if False else None
    k = Image.new('RGBA', (240, 160), (8, 12, 24, 255)); d = ImageDraw.Draw(k); d.polygon([(150, 0), (240, 0), (240, 160), (92, 160)], fill=(20, 40, 74)); d.line((150, 0, 92, 160), fill=LINE, width=2); k.alpha_composite(nate(), (176, 58)); t(k, 16, 50, 'DIRECCIÓN', BLUE); [t(k, 16, 66 + i * 16, x, f='normal') for i, x in enumerate(('Noom',))]; t(k, 16, 96, 'INTERFACES', BLUE); t(k, 16, 112, 'Tessera, Kuronia', f='normal'); g = Image.new('RGBA', (240, 160), (8, 10, 18, 255)); d = ImageDraw.Draw(g); panel(g, 20, 40, 220, 116, 17); t(g, 120, 42, 'Error de conexión', (255, 150, 150), at='c'); [t(g, 120, 64 + i * 15, x, at='c') for i, x in enumerate(('Comprueba el cable o el', 'adaptador y vuelve al título.'))]; bar(g, [('A', 'Al título')]); sheet('sistema', [('1. Borrar partida', a), ('2. Fallo al guardar', e), ('3. Reiniciar el reloj', r), ('4. Error de conexión', g), ('5. Diploma', z), ('6. Créditos', k)])

# --- battle: what the remade battle screen had no sketch for (battle_script_commands.c, battle_intro.c, battle_main.c)
@ui
def combate_mas():
    a = battle(); d = ImageDraw.Draw(a); panel(a, 128, 22, 236, 124, 17); t(a, 136, 24, 'Zekrom'); t(a, 228, 24, 'Nv71', YEL, at='r'); [(t(a, 136, 42 + i * 13, n, SOFT), t(a, 204, 42 + i * 13, str(v), at='r'), t(a, 228, 42 + i * 13, f'+{q}', (130, 240, 170), at='r')) for i, (n, v, q) in enumerate((('PS', 234, 3), ('Ataque', 239, 3), ('Defensa', 166, 2), ('At. Esp.', 194, 2), ('Def. Esp.', 184, 2), ('Velocidad', 154, 2)))]; d.rectangle((8, 134, 200, 156), fill=(24, 24, 24)); t(a, 12, 138, '¡Zekrom subió al nivel 71!', f='normal')
    q = Image.new('RGBA', (240, 160), (8, 10, 18, 255)); d = ImageDraw.Draw(q); d.polygon([(0, 20), (160, 20), (110, 140), (0, 140)], fill=(20, 60, 120)); d.polygon([(164, 20), (240, 20), (240, 140), (114, 140)], fill=(140, 40, 60)); d.line((162, 20, 112, 140), fill=W, width=2); g = nate(); q.alpha_composite(dg.outlined(g, W), (34, 50)); g = trainer('youngster'); q.alpha_composite(dg.outlined(g, W), (156, 54)); t(q, 8, 2, 'NOOM', f='normal'); t(q, 232, 142, 'AURA', f='normal', at='r'); [ball(q, 60 + i * 11, 6, i < 5) for i in range(6)]; [ball(q, 120 + i * 11, 147, i < 4) for i in range(6)]; v = Image.new('RGBA', (30, 16)); m.text(v, 0, 0, 'VS', 'normal', W, INK); v = v.crop(v.getbbox()); v = v.resize((v.width * 3, v.height * 3), 0); q.alpha_composite(v, (136 - v.width // 2, 66))
    r = battle(); d = ImageDraw.Draw(r); d.rectangle((0, 128, 239, 159), fill=(24, 24, 24)); d.line((0, 128, 239, 128), fill=(130, 130, 148)); [button(r, 2 + i * 59, 134, 58, 20, z, i == 0, 'small') for i, z in enumerate(('Ball', 'Cubo', 'Acercar', 'Huir'))]; d.rectangle((108, 90, 239, 126), fill=(68, 164, 118)); tag(r, 140, 98, 96, 'Safari Balls', '27')
    e = battle(); d = ImageDraw.Draw(e); d.rectangle((0, 128, 239, 159), fill=(24, 24, 24)); d.line((0, 128, 239, 128), fill=(130, 130, 148)); t(e, 10, 137, '¿Grabar este combate?', f='normal'); button(e, 192, 94, 42, 16, 'Sí', 1); button(e, 192, 110, 42, 16, 'No', 0); sheet('combate_mas', [('1. Subir de nivel', a), ('2. VS en red', q), ('3. Zona Safari', r), ('4. Grabar el combate', e)])

if __name__ == '__main__':
    for n in sys.argv[1:] or S_: S_[n]()
    if MISSING: print('letters the font lacks:', MISSING)
