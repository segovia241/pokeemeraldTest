#!/usr/bin/env python3
"""Sketches of every interface still as Emerald (or the expansion) has it, in the style of the ones already remade. Each writes
previews/menu/<name>_boceto.png. Run from the project's root: ui_mocks.py [name...]. Sketches only: nothing of the game changes.
The data shown are examples; what each screen says and the buttons it reads are those of its source file, named in each function."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_kit import *
S_ = {}
def ui(f): S_[f.__name__] = f; return f

# --- shop (shop.c): list with prices, picture, description, how many in the bag; how many, the total; yes or no; no money
GOODS = [('Poké Ball', 200, 'poke_ball', None), ('Poción', 200, 'potion', None), ('Superpoción', 700, 'potion', 'super_potion'), ('Antídoto', 200, 'antidote', 'antidote'), ('Antiparalizador', 300, 'paralyze_heal', 'paralyze_heal'), ('Repelente', 400, 'repel', None), ('Cuerda Huida', 1000, 'escape_rope', None)]
def _shop(k, left, sold=None, cash=3000, at=0):
    im = backdrop('bag', 'Tienda', None); n, price, ic, pal = GOODS[k]; panel(im, 5, 32, 92, 140, 30); stand(im, 11, 46)
    try: im.alpha_composite(item(ic, pal), (15, 34))
    except FileNotFoundError: im.alpha_composite(item('potion', pal), (15, 34))
    t(im, 86, 36, 'Tienes', SOFT, at='r'); t(im, 86, 47, 'x3', at='r'); t(im, 11, 63, n, f='narrow', limit=76); ImageDraw.Draw(im).line((11, 79, 86, 79), fill=T['slant'])
    for i, a in enumerate(left): t(im, 11, 81 + i * 12, a, SOFT, limit=79)
    panel(im, 96, 32, 234, 140)
    for i, (n, price, _, _) in enumerate(GOODS + [('Salir', None, None, None)]):
        y = 35 + i * 13; row(im, 99, 226, y, i == k); t(im, 113, y - 2, n, W if i == k else T['ink'] if price else SOFT)
        if price: t(im, 219, y - 2, 'Agotado' if i == sold else str(price), (255, 120, 120) if i == sold else W if i == k else YEL, at='r')
    scroll(im, 229, 36, 136, .8); bar(im); money(im, cash, 178); return im
@ui
def tienda():
    d1 = ['Atrapa Pokémon', 'salvajes.']; a = _shop(0, d1)
    q = dim(_shop(1, ['Restaura 20 PS', 'a un Pokémon.']), 0); panel(q, 126, 74, 234, 140, 19); t(q, 180, 75, '¿Cuántas?', at='c'); d = ImageDraw.Draw(q)
    d.polygon([(180, 97), (175, 102), (185, 102)], fill=b.EDGE_ON); d.polygon([(180, 121), (175, 116), (185, 116)], fill=b.EDGE_ON); t(q, 180, 101, 'x05', f='normal', at='c'); t(q, 134, 124, 'Total', SOFT); t(q, 227, 124, '1000', YEL, at='r')
    y = dim(_shop(1, ['Restaura 20 PS', 'a un Pokémon.']), 0); bar(y, left='¿5 Pociones por 1000?'); yesno(y, 194, 108)
    z = _shop(4, ['Cura la', 'parálisis.'], cash=120, sold=2); bar(z, left='No tienes suficiente dinero.', col=(255, 150, 150))
    sheet('tienda', [('1. Comprar', a), ('2. Cuántas y total', q), ('3. Confirmar', y), ('4. Sin dinero, y un objeto agotado', z)])

# --- trainer card (trainer_card.c): both sides
def _card(stars, title, sub):
    im = backdrop('trainer_card', title); d = ImageDraw.Draw(im); q = [(8, 30), (222, 30), (232, 40), (232, 138), (18, 138), (8, 128)]; d.polygon([(x + 2, y + 2) for x, y in q], fill=(4, 6, 10)); d.polygon(q, fill=(20, 26, 42))
    d.polygon([(8, 30), (222, 30), (232, 40), (232, 45), (8, 45)], fill=(28, 78, 128)); d.polygon([(150, 45), (232, 45), (232, 138), (112, 138)], fill=(26, 36, 58)); d.line(q + [q[0]], fill=b.EDGE_ON); d.line((8, 45, 232, 45), fill=LINE); t(im, 16, 30, sub)
    for i in range(4):
        x, y = 184 + i * 11, 38; P = [(x + (4.6 if k % 2 == 0 else 2) * math.sin(k * math.pi / 5), y - (4.6 if k % 2 == 0 else 2) * math.cos(k * math.pi / 5)) for k in range(10)]; ImageDraw.Draw(im).polygon(P, fill=YEL if i < stars else (18, 50, 86))
    return im
@ui
def ficha():
    im = _card(2, 'Ficha', 'NOOM'); d = ImageDraw.Draw(im)
    for i, (a, v) in enumerate((('N.º ID', '04512'), ('Dinero', '3000'), ('Pokédex', '23'), ('Tiempo', '12:34'))): t(im, 16, 48 + i * 14, a, SOFT); t(im, 134, 48 + i * 14, v, at='r'); ImageDraw.Draw(im).line((16, 61 + i * 14, 134, 61 + i * 14), fill=(38, 48, 72))
    g = dg.outlined(nate(), b.EDGE_ON); d = ImageDraw.Draw(im); d.ellipse((160, 104, 212, 114), fill=(12, 18, 32)); im.alpha_composite(g, (186 - g.width // 2, 111 - g.height))
    d.rectangle((9, 114, 231, 127), fill=(12, 16, 28)); d.polygon([(9, 127), (231, 127), (231, 137), (18, 137)], fill=(12, 16, 28)); d.line((9, 113, 231, 113), fill=LINE)
    for i in range(8): im.alpha_composite(badge(i, i < 3), (22 + i * 25, 118))
    bar(im, [('A', 'Reverso'), ('B', 'Atrás')], 'Pueblo Escaso')
    v = _card(2, 'Ficha', 'Ficha de NOOM')
    for i, (a, x) in enumerate((('Hall de la Fama', '48:12:05'), ('Combates en red', 'G 12  P 7'), ('Intercambios', '31'), ('Pokécubos con amigos', '4'), ('Concursos ganados', '2'))): t(v, 16, 47 + i * 12, a, SOFT); t(v, 224, 47 + i * 12, x, at='r'); ImageDraw.Draw(v).line((16, 59 + i * 12, 224, 59 + i * 12), fill=(38, 48, 72))
    ImageDraw.Draw(v).polygon([(9, 109), (231, 109), (231, 137), (18, 137), (9, 128)], fill=(12, 16, 28)); ImageDraw.Draw(v).line((9, 108, 231, 108), fill=LINE)
    for i, n in enumerate(('zekrom', 'kyurem', 'gardevoir', 'mudkip', 'charizard', 'snorlax')): stand(v, 20 + i * 34, 122); v.alpha_composite(icon(n), (20 + i * 34, 104))
    bar(v, [('A', 'Anverso'), ('B', 'Atrás')], 'Equipo del Hall'); sheet('ficha', [('1. Anverso', im), ('2. Reverso', v)])

# --- Pokédex (pokedex_plus_hgss.c): list, entry, area, stats, evolutions; cry and size have their tabs
DEX = [(252, 'treecko', 'Treecko', 2), (255, 'torchic', 'Torchic', 1), (258, 'mudkip', 'Mudkip', 2), (261, 'poochyena', 'Poochyena', 2), (263, 'zigzagoon', 'Zigzagoon', 1), (264, None, '-----', 0), (265, 'wurmple', 'Wurmple', 2), (266, None, '-----', 0)]
TYPES = dict(treecko=('grass',), torchic=('fire',), mudkip=('water',), poochyena=('dark',), zigzagoon=('normal',), wurmple=('bug',))
def ball(im, x, y, on=True): d = ImageDraw.Draw(im); d.ellipse((x, y, x + 8, y + 8), fill=(232, 60, 60) if on else (40, 48, 68), outline=(8, 8, 16)); d.pieslice((x, y, x + 8, y + 8), 0, 180, fill=W if on else (60, 68, 92), outline=(8, 8, 16)); d.rectangle((x + 3, y + 3, x + 5, y + 5), fill=W, outline=(8, 8, 16))
def _dexlist(k):
    im = backdrop('pokedex', 'Pokédex', None); t(im, 108, 13, 'Hoenn', SOFT); t(im, 234, 1, 'Vistos 47', SOFT, at='r'); t(im, 234, 13, 'Atrapados 23', SOFT, at='r'); num, n, name, st = DEX[k]; panel(im, 5, 32, 92, 140, 72); d = ImageDraw.Draw(im); d.ellipse((18, 83, 80, 97), fill=(60, 110, 160), outline=b.EDGE_ON)
    if n: g = front(n); im.alpha_composite(g, (17, 38)); t(im, 11, 105, name, f='narrow')
    else: t(im, 49, 58, '?', DIM, 'normal', 'c'); t(im, 11, 105, 'Sin datos', SOFT, 'narrow')
    if st == 2: ball(im, 80, 109)
    ImageDraw.Draw(im).line((11, 121, 86, 121), fill=T['slant'])
    if n: [im.alpha_composite(c.chip(a), (11 + i * 34, 125)) for i, a in enumerate(TYPES[n])]
    panel(im, 96, 32, 234, 140)
    for i, (num, n, name, st) in enumerate(DEX):
        y = 35 + i * 13; row(im, 99, 226, y, i == k); t(im, 113, y - 2, '%04d' % num, BLUE if i == k else SOFT); t(im, 142, y - 2, name, W if i == k else T['ink'] if st else DIM)
        if st == 2: ball(im, 210, y + 1)
    scroll(im, 229, 36, 136, .12, .3); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im
TAB = ['INFO', 'ÁREA', 'STATS', 'EVOL.', 'GRITO', 'TALLA']
def _entry(tab, foot=None, L=(('B', 'Atrás'),)): k = c.theme('water'); im = c.field(k, 'water'); tabs(im, TAB, tab, k, 39, 1); bar(im, L, foot); return im
def _who(im, y0=18):
    s.card(im, 152, y0, 86, 34, '', head_h=14); t(im, 158, y0, 'Mudkip'); ball(im, 224, y0 + 3); im.alpha_composite(c.chip('water'), (158, y0 + 18)); g = dg.outlined(front('mudkip'), mix(c.COL['water'], W, .8)); im.alpha_composite(g, (161, 66))
@ui
def pokedex():
    e = _entry(0); _who(e); s.card(e, 4, 18, 142, 57, ''); t(e, 10, 17, 'N.º 0258'); t(e, 140, 17, 'Pez Lodo', at='r')
    for i, (a, v) in enumerate((('Altura', '0,4 m'), ('Peso', '7,6 kg'), ('Huella', None))): t(e, 10, 32 + i * 13, a, s.LABEL); v and t(e, 140, 32 + i * 13, v, at='r')
    fp = np.asarray(Image.open('graphics/pokemon/mudkip/footprint.png').convert('L')); o = np.zeros((16, 16, 4), np.uint8); o[fp < 128] = (246, 246, 246, 255); e.alpha_composite(Image.fromarray(o), (124, 57)); s.card(e, 4, 79, 142, 63, None)
    for i, a in enumerate(('La aleta de su cabeza nota', 'cómo se mueven el agua y el', 'aire. Así sabe qué tiene cerca', 'sin necesidad de mirar.')): t(e, 9, 81 + i * 14, a, limit=133)
    import dex_area_mock as A
    k = c.theme('normal'); a = A.H.render('tools/kuronia/region_map/regions/hoenn').convert('RGBA'); a = A.focus(a, *A.where('SPECIES_ZIGZAGOON')); tabs(a, TAB, 1, c.COL['normal'], 39, 1); bar(a); a.alpha_composite(icon('zigzagoon'), (2, 128)); m.text(a, 38, 145, 'Zigzagoon', 'normal', W, INK); c.theme('water')
    v = _entry(2, None, [('A', 'Habilidades'), ('B', 'Atrás')]); _who(v); s.card(v, 4, 18, 142, 92, ''); t(v, 10, 17, 'Stats base'); t(v, 140, 17, 'Total 310', YEL, at='r')
    for i, (n, q) in enumerate((('PS', 50), ('Ataque', 70), ('Defensa', 50), ('At. Esp.', 50), ('Def. Esp.', 50), ('Velocidad', 40))): y = 31 + i * 13; t(v, 10, y, n, s.LABEL); t(v, 80, y, str(q), at='r'); d = ImageDraw.Draw(v); d.rectangle((85, y + 5, 140, y + 9), fill=(30, 36, 54)); d.rectangle((85, y + 5, 85 + q * 55 // 160, y + 9), fill=(64, 200, 110) if q >= 70 else (232, 184, 48) if q >= 50 else (232, 110, 48))
    s.card(v, 4, 113, 142, 29, None); t(v, 10, 113, 'Habilidad', s.LABEL); t(v, 140, 113, 'Torrente', at='r'); t(v, 10, 126, 'Oculta', s.LABEL); t(v, 140, 126, 'Humedad', at='r')
    ev = _entry(3, None, [('START', 'Formas'), ('A', 'Ver'), ('B', 'Atrás')])
    for i, (n, name, how) in enumerate((('mudkip', 'Mudkip', None), ('marshtomp', 'Marshtomp', 'Nivel 16'), ('swampert', 'Swampert', 'Nivel 36'))):
        x = 4 + i * 80; s.card(ev, x, 34, 72, 84, ''); t(ev, x + 36, 33, name, at='c'); g = front(n) if i < 2 else shadow(front(n)); ev.alpha_composite(g, (x + 4, 50)); how and t(ev, x + 36, 120, how, YEL, at='c'); d = ImageDraw.Draw(ev)
        if i == 0: d.line(p.octagon(x - 2, 32, 76, 88, 4) + [p.octagon(x - 2, 32, 76, 88, 4)[0]], fill=W)
        if i: d.polygon([(x - 7, 71), (x - 2, 76), (x - 7, 81)], fill=W)
    sheet('pokedex', [('1. Lista', _dexlist(2)), ('2. Lista, sin ver', _dexlist(5)), ('3. INFO', e), ('4. ÁREA (ya en la ROM)', a), ('5. STATS: stats base', v), ('6. EVOL. (la que no has visto, en sombra)', ev)])

# --- region map (field_region_map.c, region_map.c) and Fly
def _map(sec, name, L, kind, title='Mapa', fly=()):
    im = backdrop('town_map', title); im.paste((10, 16, 30), (0, 22, 240, 144)); im.alpha_composite(hoenn(), (8, 23)); d = ImageDraw.Draw(im); d.line((0, 22, 239, 22), fill=T['edge']); im.alpha_composite(Image.open('tools/kuronia/tessera/menu_icons/town_map_selected.png').convert('RGBA').crop((1, 3, 32, 25)), (0, 0))
    for n in fly: q = SEC[n]; X, Y = 8 + q['x'] * 8, 23 + q['y'] * 8; ImageDraw.Draw(im).rectangle((X - 1, Y - 1, X + q['width'] * 8, Y + q['height'] * 8), outline=W)
    h = person('nate').crop((8, 2, 24, 18)); o = SEC['OLDALE_TOWN']; im.alpha_composite(h, (8 + o['x'] * 8 - 4, 23 + o['y'] * 8 - 5)); q = SEC[sec]; cursor(im, 8 + q['x'] * 8, 23 + q['y'] * 8, q['width'] * 8, q['height'] * 8)
    im.alpha_composite(shield(kind), (212, 1)); bar(im, L, name); return im
@ui
def mapa():
    f = _map('PETALBURG_CITY', 'Ciudad Petalia', [('B', 'Atrás')], 'city', 'Volar', ('LITTLEROOT_TOWN', 'OLDALE_TOWN', 'PETALBURG_CITY', 'RUSTBORO_CITY'))
    z = _map('RUSTBORO_CITY', 'Ciudad Férrica', [('A', 'Alejar'), ('B', 'Atrás')], 'city'); z.paste((10, 16, 30), (0, 23, 240, 144)); g = hoenn().crop((0, 16, 120, 76)).resize((240, 120), 0); z.alpha_composite(g, (0, 24)); cursor(z, 0 + 3, 24 + (40 - 16) * 2, 13, 32)
    panel(z, 120, 66, 235, 140, 15); t(z, 127, 67, 'En esta ciudad')
    for i, a in enumerate(('Gimnasio de Petra', 'Escuela Entrenadores', 'Devon S.A.', 'Centro y Tienda')): t(z, 127, 83 + i * 13, a, SOFT, limit=106)
    sheet('mapa', [('1. Mapa', _map('ROUTE_104', 'Ruta 104', [('A', 'Acercar'), ('B', 'Atrás')], 'route_4')), ('2. De cerca', z), ('3. Volar (con marco, adonde se puede ir)', f)])

# --- the sign with a place's name (map_name_popup.c), over the field
def _field(): return Image.open('previews/menu/menu_pausa_carrusel_real.png').convert('RGBA').crop((728, 488, 1448, 968)).resize((240, 160), 0)
@ui
def cartel_zona():
    P = TESSERA + 'art/bw2/ui/place_name/'; L = []
    a = _field()
    for sh, pl, y in (('band_top_shape', 'plate_top_b2', 0), ('band_bottom_shape', 'plate_bottom_b2', 128)):
        q = np.asarray(Image.open(P + sh + '.png').convert('RGBA'))[:, 40:280]; k = np.asarray(Image.open(P + pl + '.png').convert('RGBA'))[:q.shape[0], 40:280].copy(); k[..., 3] = np.where(q[..., 3] > 0, k[..., 3], 0); a.alpha_composite(Image.fromarray(k), (0, y))
    a.alpha_composite(shield('town'), (8, 3)); t(a, 38, 5, 'Villa Raíz', f='normal'); L.append(('1. Blanco y Negro 2 / Tessera: dos bandas', a))
    e = _field(); d = ImageDraw.Draw(e); q = [(0, 6), (118, 6), (108, 28), (0, 28)]; d.polygon([(x + 2, y + 2) for x, y in q], fill=(4, 6, 10)); d.polygon(q, fill=BACK); d.line([(0, 28), (108, 28), (118, 6)], fill=LINE); d.line((0, 6, 118, 6), fill=(40, 58, 86)); e.alpha_composite(shield('town'), (7, 7)); t(e, 34, 9, 'Villa Raíz', f='normal'); L.append(('2. Etiqueta inclinada, como las pestañas', e))
    f = _field(); d = ImageDraw.Draw(f); d.rectangle((0, 0, 239, 17), fill=BACK); d.line((0, 17, 239, 17), fill=LINE); f.alpha_composite(shield('route_1'), (6, 1)); t(f, 34, 1, 'Ruta 101', f='normal'); t(f, 234, 2, '12:34', SOFT, at='r'); L.append(('3. La barra común, arriba, con la hora', f))
    b4 = _field(); d = ImageDraw.Draw(b4); n = m.width('Villa Raíz', 'normal'); w = n + 48; button(b4, 120 - w // 2, 6, w, 20, '', False); b4.alpha_composite(shield('town'), (120 - w // 2 + 11, 6)); t(b4, 120 - w // 2 + 37, 8, 'Villa Raíz', f='normal'); L.append(('4. El botón hexagonal, centrado', b4)); sheet('cartel_zona', L)

# --- PokéNav (pokenav_menu_handler_gfx.c, pokenav_match_call_gfx.c)
@ui
def pokenav():
    im = backdrop('dexnav', 'PokéNav', '12:34'); O = [('Mapa', 'town_map'), ('Estado', 'pokemon'), ('Llamadas', 'pokedex'), ('Cintas', 'trainer_card'), ('Apagar', 'retire')]; message(im, 'Llama a un Entrenador registrado.')
    for i, (n, ic) in enumerate(O):
        x, y = (4 + i * 79, 50) if i < 3 else (44 + (i - 3) * 79, 98); d = ImageDraw.Draw(im); on = i == 2; b.card(d, x, y, 73, 43, on, 6); g = Image.open(f"tools/kuronia/tessera/menu_icons/{ic}{'_selected' if on else ''}.png").convert('RGBA'); im.alpha_composite(g, (x + 21, y)); t(im, x + 37, y + 28, n, W if on else (170, 178, 198), at='c')
    bar(im)
    v = backdrop('pokedex', 'Llamadas', 'Pueblo Escaso'); panel(v, 5, 32, 92, 140, 68); v.alpha_composite(trainer('youngster'), (17, 35)); t(v, 11, 101, 'Joven Calvin', f='narrow', limit=80); ImageDraw.Draw(v).line((11, 117, 86, 117), fill=T['slant']); t(v, 11, 119, 'Ruta 102', SOFT); panel(v, 96, 32, 234, 140)
    for i, (n, w_, re_) in enumerate((('Prof. Abedul', 'Villa Raíz', 0), ('Mamá', 'Villa Raíz', 0), ('Aura', 'Ruta 103', 0), ('Joven Calvin', 'Ruta 102', 1), ('Chica Tiana', 'Ruta 102', 0), ('Cazabichos Rick', 'Ruta 102', 1), ('Pescador Elliot', 'Ruta 106', 0), ('Montañero Lenny', 'Ruta 114', 0))):
        y = 35 + i * 13; on = i == 3; row(v, 99, 226, y, on); t(v, 113, y - 2, n, W if on else T['ink'])
        if re_: ball(v, 210, y + 1)
    scroll(v, 229, 36, 136, .5); bar(v, left='Quiere la revancha'); w = menu(v, ['Llamar', 'Datos', 'Cancelar'], 0, 76); bar(w, left='¿Qué hacer con Calvin?')
    q = _field(); d = ImageDraw.Draw(q); d.rectangle((0, 112, 239, 159), fill=(41, 41, 57)); d.line((0, 112, 239, 112), fill=(200, 204, 214)); q2 = [(0, 94), (112, 94), (104, 111), (0, 111)]; d.polygon(q2, fill=BACK); d.line([(0, 94), (112, 94), (104, 111)], fill=LINE); t(q, 8, 95, 'Joven Calvin', f='normal'); t(q, 12, 117, '¡Eh, Noom! Mis Pokémon están', f='normal'); t(q, 12, 133, 'mucho más fuertes que antes.', f='normal')
    sheet('pokenav', [('1. Menú', im), ('2. Llamadas (Poké Ball: quiere la revancha)', v), ('3. Elegido un Entrenador', w), ('4. Llamada en el mapa', q)])

# --- DexNav (dexnav.c): 12 on land, 5 in water, 3 hidden; name, types, search level, hidden ability, chain; R registers
@ui
def dexnav():
    im = b.backdrop(); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=(8, 10, 18)); d.line((0, 15, 239, 15), fill=LINE); t(im, 6, 0, 'DexNav'); t(im, 234, 0, 'Ruta 102', SOFT, at='r'); X = 5
    G = [('Hierba', (64, 150, 84), ['poochyena', 'wurmple', 'lotad', 'zigzagoon', 'ralts', 'seedot', None, None, None, None, None, None], 18), ('Agua', (64, 120, 210), ['marill', 'goldeen', None, None, None], 78), ('Oculto', (150, 96, 200), ['surskit', None, None], 78 + 33)]
    for n, col, L, y in G:
        rows = 2 if len(L) > 6 else 1; h = 13 + 23 * rows if rows == 2 else 30; d = ImageDraw.Draw(im); d.rounded_rectangle((X, y, X + 150, y + h), 4, fill=mix((10, 14, 24), col, .22), outline=mix((10, 14, 24), col, .8))
        x0 = X + 4 if rows == 2 else X + 38
        if rows == 2: d.polygon([(X + 1, y + 2), (X + 1, y + 11), (X + 44, y + 11), (X + 50, y + 1), (X + 3, y + 1)], fill=mix((10, 14, 24), col, .8)); t(im, X + 6, y - 2, n)
        else: d.polygon([(X + 1, y + 2), (X + 1, y + h - 2), (X + 30, y + h - 1), (X + 37, y + 1), (X + 3, y + 1)], fill=mix((10, 14, 24), col, .8)); t(im, X + 3, y + 7, n, limit=33)
        for i, q in enumerate(L):
            w_ = 24 if rows == 2 else 22; x, yy = x0 + (i % 6) * w_, (y + 12 if rows == 2 else y + 4) + i // 6 * 23; d = ImageDraw.Draw(im); d.rounded_rectangle((x, yy, x + w_ - 3, yy + 21), 3, fill=mix((10, 14, 24), col, .42) if q else mix((10, 14, 24), col, .12))
            if q: g = icon(q); g = g if q not in ('surskit', 'ralts') else shadow(g, (12, 16, 28)); im.alpha_composite(g, (x + (w_ - 34) // 2, yy - 7))
            else: t(im, x + w_ // 2 - 1, yy + 3, '-', mix((10, 14, 24), col, .6), at='c')
    cursor(im, X + 4 + 24 * 2, 30, 22, 22, W); panel(im, 160, 18, 235, 141, 46); im.alpha_composite(front('lotad').crop((8, 14, 56, 62)), (174, 20)); t(im, 166, 65, 'Lotad', f='narrow'); [im.alpha_composite(c.chip(a), (165 + i * 34, 82)) for i, a in enumerate(('water', 'grass'))]
    t(im, 166, 95, 'Nivel búsq.', SOFT); t(im, 231, 95, '12', at='r'); t(im, 166, 106, 'Cadena', SOFT); t(im, 231, 106, '3', YEL, at='r'); t(im, 166, 117, 'Hab. oculta', SOFT); t(im, 166, 128, 'Ritmo Propio', limit=66); bar(im, [('R', 'Registrar'), ('B', 'Atrás')], 'Lotad')
    e = _field(); d = ImageDraw.Draw(e); d.rectangle((0, 144, 239, 159), fill=BACK); d.line((0, 144, 239, 144), fill=LINE); q = [(0, 126), (150, 126), (140, 144), (0, 144)]; d.polygon(q, fill=BACK); d.line([(0, 126), (150, 126), (141, 143)], fill=LINE); e.alpha_composite(icon('lotad'), (2, 118)); t(e, 36, 128, 'Lotad'); t(e, 138, 128, 'Nv.7', YEL, at='r'); t(e, 8, 146, 'Mov.', SOFT); t(e, 32, 146, 'Drenadoras'); t(e, 104, 146, 'Objeto', SOFT); t(e, 136, 146, 'Hierba Mental'); t(e, 234, 146, 'x3', YEL, at='r'); sheet('dexnav', [('1. Lo que hay en la zona', im), ('2. Durante la búsqueda', e)])

# --- the first Pokemon (starter_choose.c)
@ui
def inicial():
    M = [('treecko', 'Treecko', 'Geco Bosque', 'grass'), ('torchic', 'Torchic', 'Polluelo', 'fire'), ('mudkip', 'Mudkip', 'Pez Lodo', 'water')]
    def f(k, ask=False):
        im = Image.new('RGBA', (240, 160), (8, 10, 18, 255)); wide, thin = 116, 62; x = 26
        for i, (n, name, cat, ty) in enumerate(M):
            w = wide if i == k else thin; col = c.COL[ty]; on = i == k; x0, x1 = x if i else -60, x + w if i < 2 else 330; q = lambda a, z: [(a, 0), (z, 0), (z - 52, 144), (a - 52, 144)]; mask = Image.new('L', (240, 160), 0); ImageDraw.Draw(mask).polygon(q(x0 + 2, x1 - 2), fill=255); l = Image.new('RGBA', (240, 160), mix((8, 10, 18), col, .75 if on else .3) + (255,)); d = ImageDraw.Draw(l)
            d.polygon(q(x + w - 34, x + w + 80), fill=mix((8, 10, 18), col, .58 if on else .22)); d.polygon(q(x + 6, x + 12), fill=mix((8, 10, 18), mix(col, W, .3), .8 if on else .35)); cx = x + w // 2 - 26; g = front(n)
            if on: d.ellipse((cx - 38, 88, cx + 38, 102), fill=mix((8, 10, 18), col, .4)); g = dg.outlined(g, mix(col, W, .8)); l.alpha_composite(g, (cx - 33, 34))
            else: a = np.array(g); a[..., :3] = a[..., :3] * .5; l.alpha_composite(Image.fromarray(a.astype(np.uint8)), (cx - 32, 38))
            im.paste(l, (0, 0), mask); d = ImageDraw.Draw(im); x += w
            if on: at = cx, name, cat, ty
        cx, name, cat, ty = at; c.theme(ty); s.card(im, cx - 49, 104, 98, 34, '', head_h=15); t(im, cx - 42, 104, name, f='normal'); t(im, cx - 42, 122, cat, SOFT, limit=55); im.alpha_composite(c.chip(ty), (cx + 12, 123))
        if ask: im = dim(im); bar(im, left=f'¿Eliges a {M[k][1]}?'); yesno(im, 8 if k == 2 else 194, 108)
        else: bar(im, [], '¡Abedul está en apuros! ¡Elige!')
        return im
    sheet('inicial', [('1. Treecko', f(0)), ('2. Torchic', f(1)), ('3. Mudkip', f(2)), ('4. Confirmar', f(2, True))])

# --- remembering moves (move_relearner.c)
@ui
def recordar():
    k = c.theme('water'); im = c.field(k, 'water'); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=(8, 10, 18)); d.line((0, 15, 239, 15), fill=LINE); t(im, 6, 0, 'Recordar movimientos'); t(im, 234, 0, '2/9', SOFT, at='r')
    for i, (ty, n, pp) in enumerate((('normal', 'Placaje', '35/35'), ('ground', 'Bofetón Lodo', '10/10'), ('water', 'Pistola Agua', '25/25'), ('rock', 'Lanzarrocas', '15/15'), ('normal', 'Profecía', '40/40'))):
        y = 18 + i * 15; q = p.octagon(4, y, 142, 14, 4); col = c.COL[ty]; d = ImageDraw.Draw(im); d.polygon(q, fill=mix(s.GROUND, col, .55 if i == 1 else .22)); d.line(q + [q[0]], fill=W if i == 1 else mix(s.GROUND, col, .6)); im.alpha_composite(c.chip(ty), (7, y + 1)); t(im, 43, y - 1, n); t(im, 141, y - 1, pp, at='r')
    s.card(im, 4, 95, 142, 47, None); im.alpha_composite(Image.open('tools/kuronia/tessera/categories/special.png').convert('RGBA'), (9, 98)); t(im, 44, 97, 'Pot.', s.LABEL); t(im, 68, 97, '20'); t(im, 92, 97, 'Prec.', s.LABEL); t(im, 140, 97, '100', at='r'); ImageDraw.Draw(im).line((8, 112, 141, 112), fill=s.ACC)
    t(im, 9, 113, 'Lanza lodo a la cara y baja', limit=133); t(im, 9, 126, 'la Precisión.'); s.card(im, 152, 18, 86, 34, '', head_h=14); t(im, 158, 18, 'Mudkip'); t(im, 233, 18, 'Nv16', YEL, at='r'); im.alpha_composite(c.chip('water'), (158, 36)); im.alpha_composite(dg.outlined(front('mudkip'), mix(k, W, .8)), (161, 66)); bar(im); y = dim(im, 0); bar(y, left='¿Enseñar Bofetón Lodo?'); yesno(y, 194, 108); sheet('recordar_mov', [('1. Lista', im), ('2. Confirmar', y)])

# --- the player's PC (player_pc.c): items kept, mail
@ui
def pc_jugador():
    def f(k):
        im = backdrop('bag', 'PC de Noom', '5/50'); L = [('Poción', 1, 'potion'), ('Repelente', 3, 'repel'), ('Cuerda Huida', 2, 'escape_rope'), ('Superbola', 5, 'great_ball'), ('Caramelo Raro', 1, 'rare_candy'), ('Cerrar', 0, None)]; panel(im, 5, 32, 92, 140, 30); stand(im, 11, 46); im.alpha_composite(item(L[k][2]), (15, 34)); t(im, 86, 41, f'x{L[k][1]}', f='narrow', at='r'); t(im, 11, 63, L[k][0], f='narrow', limit=80); ImageDraw.Draw(im).line((11, 79, 86, 79), fill=T['slant'])
        for i, a in enumerate(('Ahuyenta a los', 'Pokémon débiles', '100 pasos.')): t(im, 11, 81 + i * 12, a, SOFT, limit=79)
        panel(im, 96, 32, 234, 140)
        for i, (n, q, _) in enumerate(L):
            y = 35 + i * 13; row(im, 99, 226, y, i == k); t(im, 113, y - 2, n, W if i == k else T['ink'] if q else SOFT)
            if q: t(im, 219, y - 2, str(q), W if i == k else T['ink'], at='r'); t(im, 200, y - 2, 'x', SOFT)
        scroll(im, 229, 36, 136, 1); bar(im, [('SELECT', 'Mover'), ('B', 'Atrás')]); return im
    a = _field(); w = menu(a, ['Objetos', 'Correo', 'Decoración', 'Apagar'], 0, 92); bar(w, left='¿Qué quieres hacer?'); o = menu(f(1), ['Sacar', 'Dejar', 'Tirar', 'Cancelar'], 0, 76); bar(o, left='Repelente x3'); sheet('pc_jugador', [('1. Al encenderlo', w), ('2. Objetos guardados', f(1)), ('3. Con uno elegido', o)], 3, 2)

# --- the clock (wallclock.c)
@ui
def reloj():
    def f(set_, ask=False):
        im = backdrop('save', 'Reloj'); d = ImageDraw.Draw(im); im.paste(b.backdrop().crop((0, 0, 34, 30)), (0, 0)); d = ImageDraw.Draw(im); d.ellipse((9, 6, 27, 24), outline=(140, 240, 250), width=2); d.line((18, 15, 18, 10), fill=(140, 240, 250)); d.line((18, 15, 22, 17), fill=(140, 240, 250)); cx, cy, R = 70, 87, 50; d.ellipse((cx - R + 2, cy - R + 2, cx + R + 2, cy + R + 2), fill=(4, 6, 10)); d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(20, 26, 42), outline=b.EDGE_ON, width=2); d.ellipse((cx - R + 5, cy - R + 5, cx + R - 5, cy + R - 5), outline=(38, 52, 84))
        for i in range(60): r0, col = (R - 11, W) if i % 15 == 0 else (R - 9, LINE) if i % 5 == 0 else (R - 6, (60, 74, 104)); q = i * math.pi / 30; d.line((cx + r0 * math.sin(q), cy - r0 * math.cos(q), cx + (R - 5) * math.sin(q), cy - (R - 5) * math.cos(q)), fill=col, width=2 if i % 5 == 0 else 1)
        for q, r, col, w_ in ((10.5 * math.pi / 6, 24, W, 4), (30 * math.pi / 30, 36, b.EDGE_ON, 2)): d.line((cx, cy, cx + r * math.sin(q), cy - r * math.cos(q)), fill=col, width=w_)
        d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=(255, 96, 96)); panel(im, 132, 44, 232, 92, 17); t(im, 182, 46, 'Hora', SOFT, at='c'); big = Image.new('RGBA', (60, 16)); m.text(big, 0, 0, '10:30', 'normal', W, INK); big = big.crop(big.getbbox()); big = big.resize((big.width * 2, big.height * 2), 0); im.alpha_composite(big, (182 - big.width // 2, 65)); d = ImageDraw.Draw(im)
        if set_: d.polygon([(141, 76), (147, 70), (147, 82)], fill=b.EDGE_ON); d.polygon([(223, 76), (217, 70), (217, 82)], fill=b.EDGE_ON)
        panel(im, 132, 98, 232, 132); t(im, 140, 100, 'Mañana', YEL); t(im, 224, 100, 'a.m.', at='r'); t(im, 140, 114, 'La hora de ahora' if not set_ else 'Ajusta el reloj', SOFT)
        if ask: im = dim(im); bar(im, left='¿Son las 10:30?'); yesno(im, 194, 108)
        else: bar(im, [('A', 'Listo')] if set_ else [('B', 'Atrás')])
        return im
    sheet('reloj', [('1. Ver la hora', f(0)), ('2. Ponerlo en hora', f(1)), ('3. Confirmar', f(1, True))], 3, 2)

# --- the PC's boxes: the box first, all of the screen; only the chosen one's data, in the common bar; the party comes over it
BX = ['zekrom', 'squirtle', 'bulbasaur', 'charizard', 'gengar', 'kyurem', 'eevee', 'pikachu', 'snorlax', 'umbreon', 'gardevoir', 'lucario', 'eevee', 'pikachu', 'masquerain', 'mudkip', 'dragonite', 'zekrom', 'squirtle', 'bulbasaur', 'charizard', 'gengar', 'kyurem', 'eevee', 'pikachu', 'snorlax', None, 'gardevoir', None, None]
def _box(k, party=False, col=(70, 120, 210)):
    im = Image.new('RGBA', (240, 160), mix((8, 10, 18), col, .22) + (255,)); d = ImageDraw.Draw(im); tabs(im, ['CAJA 14', 'CAJA 1', 'CAJA 2'], 1, col, 78, 0)
    for r in range(5):
        for q in range(6):
            i = r * 6 + q; y = 18 + r * 25; x = 12 + q * 39 - r * 3; on = i == k and not party; P = [(x + 4, y), (x + 38, y), (x + 34, y + 23), (x, y + 23)]; d = ImageDraw.Draw(im); d.polygon(P, fill=mix((8, 10, 18), col, .85 if on else .5 if (q + r) % 2 else .42)); d.line(P + [P[0]], fill=W if on else mix((8, 10, 18), col, .7))
    for i, n in enumerate(BX):
        if n: r, q = divmod(i, 6); on = i == k and not party; im.alpha_composite(icon(n), (15 + q * 39 - r * 3, 18 + r * 25 - 8 - (3 if on else 0)))
    if party:
        im = dim(im, 16); d = ImageDraw.Draw(im); P = [(146, 17), (240, 17), (240, 143), (128, 143)]; d.polygon(P, fill=(12, 16, 28)); d.line((146, 17, 128, 143), fill=LINE, width=2); t(im, 194, 18, 'Equipo', SOFT, at='c')
        for i, n in enumerate(('zekrom', 'kyurem', 'gardevoir', 'mudkip', 'charizard', 'snorlax')):
            r, q = divmod(i, 2); x, y = 150 + q * 44 - r * 5, 34 + r * 36; on = i == 2; P = [(x + 5, y), (x + 43, y), (x + 38, y + 32), (x, y + 32)]; d = ImageDraw.Draw(im); d.polygon(P, fill=(8, 90, 140) if on else (28, 36, 58)); d.line(P + [P[0]], fill=W if on else (64, 74, 100)); im.alpha_composite(icon(n), (x + 5, y - 2))
    return im
def _data(im, name, lv, sex, it, L):
    bar(im, L); d = ImageDraw.Draw(im); e = t(im, 6, 145, name, f='normal'); g = Image.open(f'tools/kuronia/tessera/gender_{sex}.png').convert('RGBA'); im.alpha_composite(g, (e + 3, 148)); e = t(im, e + 14, 146, lv, YEL)
@ui
def cajas():
    a = _box(8); _data(a, 'Snorlax', 'Nv33', 'male', None, [('START', 'Equipo'), ('B', 'Atrás')]); g = _box(8, True); _data(g, 'Gardevoir', 'Nv45', 'female', None, [('START', 'Cerrar'), ('B', 'Atrás')]); q = _box(8); q = menu(q, ['Mover', 'Resumen', 'Sacar', 'Objeto', 'Marcar', 'Soltar', 'Cancelar'], 0, 84, 16); bar(q, left='¿Qué hacer con Snorlax?')
    f = _box(27, col=(70, 160, 96)); d = ImageDraw.Draw(f); P = [(112, 84), (228, 84), (218, 114), (102, 114)]; d.polygon([(x + 2, y + 2) for x, y in P], fill=(4, 6, 10)); d.polygon(P, fill=BACK); d.line(P + [P[0]], fill=W); t(f, 116, 85, 'Gardevoir', f='normal'); t(f, 214, 86, 'Nv45', YEL, at='r'); t(f, 113, 100, 'Restos', SOFT); [f.alpha_composite(Image.open(f'tools/kuronia/tessera/type_icons/{n}.png').convert('RGBA'), (178 + i * 17, 98)) for i, n in enumerate(('psychic', 'fairy'))]; bar(f, [('START', 'Equipo'), ('B', 'Atrás')], '28/30')
    sheet('cajas_inclinadas', [('1. Datos en la barra', a), ('2. START: el equipo encima', g), ('3. Menú', q), ('4. Otra forma: datos junto al elegido', f)])

# --- evolution (evolution_scene.c) and the Hall of Fame (hall_of_fame.c)
@ui
def evolucion():
    def f(n, words, white=False, ty='water', keysL=()):
        col = c.COL[ty]; im = Image.new('RGBA', (240, 160), mix((8, 10, 18), col, .25) + (255,)); d = ImageDraw.Draw(im)
        for i in range(24):
            q = i * math.pi / 12; d.polygon([(120, 66), (120 + 220 * math.cos(q), 66 + 220 * math.sin(q)), (120 + 220 * math.cos(q + .12), 66 + 220 * math.sin(q + .12))], fill=mix((8, 10, 18), col, .4))
        for r, k in ((46, .55), (38, .75)): d.ellipse((120 - r, 66 - r, 120 + r, 66 + r), fill=mix((8, 10, 18), col, k))
        g = front(n); g = shadow(g, W) if white else dg.outlined(g, mix(col, W, .8)); im.alpha_composite(g, (88, 34)); d = ImageDraw.Draw(im); d.rectangle((0, 112, 239, 159), fill=(41, 41, 57)); d.line((0, 112, 239, 112), fill=(200, 204, 214)); [t(im, 12, 117 + i * 16, a, f='normal') for i, a in enumerate(words)]; keysL and keys(im, keysL); return im
    sheet('evolucion', [('1. Empieza', f('mudkip', ['¡Vaya! ¡Mudkip está', 'evolucionando!'], keysL=[('B', 'Parar')])), ('2. El cambio', f('marshtomp', [''], True)), ('3. Al terminar', f('marshtomp', ['¡Enhorabuena! ¡Tu Mudkip se ha', 'convertido en Marshtomp!']))], 3, 2)
@ui
def hall_fama():
    TEAM = [('zekrom', 'Zekrom', 'dragon', 70), ('kyurem', 'Kyurem', 'dragon', 68), ('gardevoir', 'Gardevoir', 'psychic', 45), ('mudkip', 'Mudkip', 'water', 5), ('charizard', 'Charizard', 'fire', 100), ('snorlax', 'Snorlax', 'normal', 33)]
    def f(k):
        im = Image.new('RGBA', (240, 160), (8, 10, 18, 255)); wide = 110; thin = (240 - wide) // 5 if k is not None else 40; x = 26
        for i, (n, name, ty, lv) in enumerate(TEAM):
            on = i == k; w = wide if on else thin; col = c.COL[ty]; mask = Image.new('L', (240, 160), 0); q = lambda a, z: [(a, 0), (z, 0), (z - 52, 144), (a - 52, 144)]; ImageDraw.Draw(mask).polygon(q(x + 1 if i else -60, x + w - 1 if i < 5 else 330), fill=255); l = Image.new('RGBA', (240, 160), mix((8, 10, 18), col, .75 if on else .42) + (255,)); d = ImageDraw.Draw(l); d.polygon(q(x + w - 14, x + w), fill=mix((8, 10, 18), col, .3)); cx = x + w // 2 - 26 + (0 if on or k is None else 0); g = front(n)
            if not on and k is not None: a = np.array(g); a[..., :3] = a[..., :3] * .6; g = Image.fromarray(a.astype(np.uint8))
            else: g = dg.outlined(g, mix(col, W, .8))
            l.alpha_composite(g, (cx - 32, 36)); im.paste(l, (0, 0), mask); x += w
            if on: at = cx, name, ty, lv
        if k is not None: cx, name, ty, lv = at; c.theme(ty); x0 = max(4, min(cx - 49, 138)); s.card(im, x0, 104, 98, 34, '', head_h=15); t(im, x0 + 7, 104, name, f='normal'); t(im, x0 + 92, 105, f'Nv{lv}', YEL, at='r'); im.alpha_composite(c.chip(ty), (x0 + 6, 123)); t(im, x0 + 92, 121, 'N.º 04512', SOFT, at='r')
        return im
    a = f(2); bar(a, [], '¡Bienvenido al Hall de la Fama!'); z = dim(f(None)); d = ImageDraw.Draw(z); panel(z, 58, 22, 232, 134, 18); t(z, 66, 25, 'Campeón de la Liga', YEL, 'narrow'); g = dg.outlined(nate(), b.EDGE_ON); d.ellipse((66, 118, 114, 128), fill=(12, 18, 32)); z.alpha_composite(g, (90 - g.width // 2, 125 - g.height))
    for i, (q, v) in enumerate((('Nombre', 'NOOM'), ('N.º ID', '04512'), ('Pokédex', '187'), ('Tiempo', '48:12'))): t(z, 126, 48 + i * 19, q, SOFT); t(z, 224, 48 + i * 19, v, at='r'); ImageDraw.Draw(z).line((126, 62 + i * 19, 224, 62 + i * 19), fill=(44, 56, 84))
    bar(z, [], '¡Enhorabuena, Noom!'); sheet('hall_fama', [('1. Uno a uno', a), ('2. El equipo y el Entrenador', z)])

# --- Pokédex, what its STATS page also holds today (pokedex_plus_hgss.c): A changes the left card (stats, then breeding and the rest), up and down
#     walk every move the species learns; and an evolution page for a species with more branches than three cards hold
@ui
def pokedex_stats():
    b_ = _entry(2, None, [('A', 'Movimientos'), ('B', 'Atrás')]); _who(b_); s.card(b_, 4, 18, 142, 124, ''); t(b_, 10, 17, 'Crianza y más')
    R = (('Sexo', '♂ 87,5%  ♀ 12,5%'), ('Grupo huevo', 'Monstruo, Agua 1'), ('Pasos del huevo', '5120'), ('Captura', 'Muy difícil (45)'), ('Crecimiento', 'Medio lento'), ('Exp. base', '62'), ('Amistad base', '50'), ('Esfuerzo', 'Ataque +1'), ('Objetos', 'Ninguno'))
    for i, (q, v) in enumerate(R): y = 31 + i * 12; t(b_, 10, y, q, s.LABEL); t(b_, 140, y, v, at='r', limit=76)
    mv = _entry(2, None, [('A', 'Stats base'), ('B', 'Atrás')]); s.card(mv, 4, 18, 118, 124, '', head_h=14); t(mv, 10, 18, 'Movimientos'); t(mv, 116, 18, '2 / 70', YEL, at='r')
    M = (('Nv. 1', 'Placaje'), ('Nv. 1', 'Gruñido'), ('Nv. 6', 'Pistola Agua'), ('Nv. 10', 'Bofetón Lodo'), ('Nv. 15', 'Venganza'), ('MT', 'Surf'), ('MT', 'Rayo Hielo'), ('Huevo', 'Maldición'))
    for i, (h, n) in enumerate(M): y = 35 + i * 13; row(mv, 7, 114, y, i == 2); t(mv, 21, y - 2, h, BLUE if i == 2 else SOFT); t(mv, 52, y - 2, n, W if i == 2 else T['ink'], limit=60)
    scroll(mv, 116, 36, 138, .12, .02); s.card(mv, 126, 18, 110, 124, '', head_h=14); t(mv, 132, 18, 'Pistola Agua'); mv.alpha_composite(c.chip('water'), (132, 36)); t(mv, 230, 36, 'Especial', at='r')
    for i, (q, v) in enumerate((('Potencia', '40'), ('Precisión', '100'), ('PP', '25'))): t(mv, 132, 51 + i * 12, q, s.LABEL); t(mv, 230, 51 + i * 12, v, at='r')
    ImageDraw.Draw(mv).line((132, 89, 230, 89), fill=T['slant']); [t(mv, 132, 91 + i * 12, a, limit=99) for i, a in enumerate(('Ataca lanzando', 'agua con gran', 'fuerza.'))]; t(mv, 132, 128, 'Belleza', s.LABEL); t(mv, 230, 128, '+2  -0', at='r')
    h = _entry(2, None, [('A', 'Crianza'), ('B', 'Atrás')]); _who(h); s.card(h, 4, 18, 142, 124, ''); t(h, 10, 17, 'Habilidades')
    for i, (q, n, L) in enumerate((('1', 'Torrente', ('Potencia sus movimientos de', 'tipo Agua en un apuro.')), ('Oculta', 'Humedad', ('Evita la autodestrucción.',)))): y = 32 + i * 46; t(h, 10, y, q, s.LABEL); t(h, 140, y, n, YEL, at='r'); [t(h, 10, y + 13 + j * 12, a, limit=131) for j, a in enumerate(L)]
    c.theme('normal'); k = c.COL['normal']; ev = c.field(k, 'normal'); tabs(ev, TAB, 3, k, 39, 1); bar(ev, [('START', 'Formas'), ('A', 'Ver'), ('B', 'Atrás')]); s.card(ev, 4, 20, 72, 104, ''); t(ev, 40, 19, 'Eevee', at='c'); ev.alpha_composite(front('eevee'), (8, 46)); s.card(ev, 80, 20, 156, 120, None)
    E = (('vaporeon', 'Vaporeon', 'Piedra Agua', 1), ('jolteon', 'Jolteon', 'Piedra Trueno', 1), ('flareon', 'Flareon', 'Piedra Fuego', 0), ('espeon', 'Espeon', 'Amistad, de día', 1), ('umbreon', 'Umbreon', 'Amistad, de noche', 0))
    for i, (n, name, how, seen) in enumerate(E):
        y = 24 + i * 23; row(ev, 83, 228, y, i == 1, 21); g = icon(n).crop((0, 6, 32, 26)); g = g if seen else shadow(g); ev.alpha_composite(g.resize((26, 16), 0) if False else g.crop((3, 2, 29, 19)), (93, y + 2)); t(ev, 122, y - 2, name if seen else '?????', W if i == 1 else T['ink'] if seen else DIM); t(ev, 224, y + 9, how, YEL if i == 1 else SOFT, 'small', 'r', limit=100)
    scroll(ev, 231, 24, 136, .75); c.theme('water')
    sheet('pokedex_stats', [('1. STATS, A una vez: habilidades', h), ('2. STATS, A dos veces: crianza y lo demás', b_), ('3. STATS, A tres veces: movimientos', mv), ('4. EVOL. con más de dos ramas: lista', ev)])

# --- Pokédex, its first screen (the list) three ways: as sketched; with the six stat bars today's list shows; and as Black 2 and White 2 lay theirs
#     (the chosen one's picture loose at the left, the list a column at the right, a ball for a caught one and an empty circle for one only seen)
STATS6 = dict(mudkip=(50, 70, 50, 50, 50, 40))
def _dexlist_stats(k):
    im = backdrop('pokedex', 'Pokédex', None); t(im, 108, 13, 'Hoenn', SOFT); t(im, 234, 1, 'Vistos 47', SOFT, at='r'); t(im, 234, 13, 'Atrapados 23', SOFT, at='r'); num, n, name, st = DEX[k]; panel(im, 5, 32, 122, 140, 66); d = ImageDraw.Draw(im)
    im.alpha_composite(front(n), (7, 34)); t(im, 11, 100, name, f='narrow'); ball(im, 110, 104, st == 2); d.line((11, 116, 116, 116), fill=T['slant']); [im.alpha_composite(c.chip(a), (11 + i * 34, 121)) for i, a in enumerate(TYPES[n])]
    for i, (q, v) in enumerate(zip(('PS', 'At', 'Df', 'AE', 'DE', 'Vl'), STATS6[n])): y = 36 + i * 10; t(im, 74, y - 3, q, SOFT); d.rectangle((90, y + 3, 117, y + 6), fill=(30, 36, 54)); d.rectangle((90, y + 3, 90 + v * 27 // 160, y + 6), fill=(64, 200, 110) if v >= 70 else (232, 184, 48) if v >= 50 else (232, 110, 48))
    panel(im, 126, 32, 234, 140)
    for i, (num, n, name, st) in enumerate(DEX):
        y = 35 + i * 13; row(im, 129, 226, y, i == k); t(im, 142, y - 2, '%04d' % num, BLUE if i == k else SOFT); t(im, 168, y - 2, name, W if i == k else T['ink'] if st else DIM, limit=46)
        if st: ball(im, 216, y + 1, st == 2)
    scroll(im, 229, 36, 136, .12, .3); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im
def _dexlist_bw2(k):
    num, n, name, st = DEX[k]; ty = TYPES[n][0]; col = c.theme(ty); im = c.field(col, ty); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=(8, 10, 18)); d.line((0, 15, 239, 15), fill=LINE); t(im, 6, 0, 'Pokédex de Hoenn'); t(im, 234, 0, 'Vistos 47   Atrapados 23', SOFT, at='r')
    im.alpha_composite(dg.outlined(front(n), mix(col, W, .8)), (16, 30)); s.card(im, 4, 100, 94, 40, '', head_h=14); t(im, 10, 100, 'N.º %04d' % num, s.LABEL); ball(im, 84, 103, st == 2); t(im, 10, 112, name, f='narrow'); [im.alpha_composite(c.chip(a), (56 + i * 34, 126)) for i, a in enumerate(TYPES[n])]
    d = ImageDraw.Draw(im); d.rectangle((104, 16, 239, 143), fill=(10, 13, 22)); d.line((104, 16, 104, 143), fill=LINE)
    for i, (num, n, name, st) in enumerate(DEX[:7]):
        y = 20 + i * 17; row(im, 108, 230, y, i == k, 15); t(im, 122, y, '%04d' % num, BLUE if i == k else SOFT); t(im, 150, y, name, W if i == k else T['ink'] if st else DIM)
        if st: ball(im, 216, y + 3, st == 2)
    scroll(im, 234, 20, 138, .12, .3); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); c.theme('water'); return im
@ui
def pokedex_lista(): sheet('pokedex_lista', [('1. Como estaba: panel y lista', _dexlist(2)), ('2. Con las seis barras de stats de hoy', _dexlist_stats(2)), ('3. Como BW2: sprite suelto y columna', _dexlist_bw2(2)), ('3. La misma, uno solo visto', _dexlist_bw2(4))])

# --- Pokédex list, simpler (Noom): one background for all of it and no frames; only the chosen row is drawn as a capsule
def _dexback(slant):
    """the menus' background with its leaning line where the list begins (so it parts picture and list and crosses no letters), or with none"""
    T_ = b.T; im = Image.new('RGBA', (240, 160), T_['back'] + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=T_['grid'])
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=T_['grid'])
    if slant: d.polygon([(122, 0), (240, 0), (240, 160), (82, 160)], fill=T_['back2']); d.line((122, 0, 82, 160), fill=T_['slant'], width=2)
    im.alpha_composite(Image.open('tools/kuronia/tessera/menu_icons/pokedex_selected.png').convert('RGBA').crop((1, 3, 32, 29)), (0, 1)); m.text(im, 36, 5, 'Pokédex', 'narrow', W, INK); return im
def _dexlist_plain(k, bars=False, tall=False, slant=True, plates=False):
    im = _dexback(slant); t(im, 36, 17, 'Hoenn', SOFT); t(im, 234, 1, 'Vistos 47', SOFT, at='r'); t(im, 234, 13, 'Atrapados 23', SOFT, at='r'); num, n, name, st = DEX[k]; d = ImageDraw.Draw(im)
    if n:
        im.alpha_composite(front(n), (8 if bars else 14, 34)); t(im, 10, 100, 'N.º %04d' % num, SOFT); t(im, 10, 112, name, f='narrow'); [im.alpha_composite(c.chip(a), (10 + i * 34, 128)) for i, a in enumerate(TYPES[n])]
        if bars:
            for i, (q, v) in enumerate(zip(('PS', 'At', 'Df', 'AE', 'DE', 'Vl'), STATS6.get(n, (38, 30, 41, 30, 41, 60)))): y = 38 + i * 10; t(im, 76, y - 3, q, SOFT); d.rectangle((92, y + 3, 119, y + 6), fill=(30, 36, 54)); d.rectangle((92, y + 3, 92 + v * 27 // 160, y + 6), fill=(64, 200, 110) if v >= 70 else (232, 184, 48) if v >= 50 else (232, 110, 48))
    else: t(im, 50, 58, '?', DIM, 'normal', 'c'); t(im, 10, 100, 'N.º %04d' % num, SOFT); t(im, 10, 112, 'Sin datos', SOFT, 'narrow')
    x0 = 128 if bars else 108; h = 15 if tall else 11; step = 17 if tall else 13
    for i, (num, n, name, st) in enumerate(DEX[:6 if tall else 8]):
        y = (34 if tall else 35) + i * step
        if i == k or plates: row(im, x0, 228, y, i == k, h)
        t(im, x0 + 14, y + (0 if tall else -2), '%04d' % num, BLUE if i == k else SOFT); t(im, x0 + 42, y + (0 if tall else -2), name, W if i == k else T['ink'] if st else DIM)
        if st: ball(im, 216, y + (3 if tall else 1), st == 2)
    scroll(im, 233, 36, 138, .12, .3); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im
@ui
def pokedex_lista_simple(): sheet('pokedex_lista_simple', [('La 3, con fondo en cada fila', _dexlist_plain(2, slant=False, plates=True)), ('La misma, uno sin ver', _dexlist_plain(5, slant=False, plates=True))])

# --- Pokédex list with each one's icon in its row and air between the rows: five rows of 19 px, 22 apart; an icon is 32x32 and stands out of its row a little
OFF = [((18, 22, 34), None), ((30, 40, 64), None), ((24, 32, 52), (64, 82, 120)), ((40, 54, 86), (84, 106, 150))]      # the plate of a row not chosen: fill, edge
def lean(im, x0, x1, y, on, h, slope=10, off=0):
    """a row's plate as Noom drew it: the left edge leaning (as the tabs), the top, the bottom and the right edge straight"""
    d = ImageDraw.Draw(im); q = [(x0 + slope, y), (x1, y), (x1, y + h), (x0, y + h)]; fill, edge = OFF[off]; d.polygon(q, fill=b.LIT if on else fill)
    if on: d.line((x0 + slope, y + 1, x1 - 1, y + 1), fill=b.BAND); d.line(q + [q[0]], fill=b.EDGE_ON)
    elif edge: d.line(q + [q[0]], fill=edge)
def icon_space(im, x0, y, h, on, kind, slope=10, w=32):
    """the icon's part of a row's plate, hinted and not framed whole. 1: a leaning line after it; 2: its part a shade lighter, ending in that lean; 3: two corners"""
    d = ImageDraw.Draw(im); col = b.EDGE_ON if on else (64, 82, 120); xa, xb = x0 + w + slope, x0 + w        # the line's top and bottom, leaning as the plate's left edge
    if kind == 1: d.line((xa, y + 1, xb, y + h - 1), fill=col)
    if kind == 2: d.polygon([(x0 + slope + 1, y + 1), (xa, y + 1), (xb, y + h - 1), (x0 + 1, y + h - 1)], fill=(52, 104, 160) if on else (36, 48, 78)); d.line((xa, y + 1, xb, y + h - 1), fill=col)
    sky, sky_on = (56, 150, 220), (96, 196, 255); m_ = y + h // 2; tip = 6
    if kind == 4:       # the icon's part in strong sky blue, ending in a point (>); the left edge leans as the plate does
        d.polygon([(x0 + slope + 1, y + 1), (xb + 2, y + 1), (xb + 2 + tip, m_), (xb + 2, y + h - 1), (x0 + 1, y + h - 1)], fill=sky_on if on else sky)
    if kind == 5:       # the same with a point at each side (< >): the plate's own left edge becomes a point too
        d.polygon([(x0 + tip + 2, y + 1), (xb + 2, y + 1), (xb + 2 + tip, m_), (xb + 2, y + h - 1), (x0 + tip + 2, y + h - 1), (x0 + 2, m_)], fill=sky_on if on else sky)
    if kind == 6:       # no fill: the point alone, as a thick line
        d.line([(xb + 2, y + 2), (xb + 2 + tip, m_), (xb + 2, y + h - 2)], fill=sky_on if on else sky, width=2)
    if kind in (7, 8):  # the shape of Tessera's arrow (art/pbs/ui/arrow_yellow.png: a thick chevron with a dark edge, two of them), drawn small in sky blue: 5x9 each. 8: one alone
        for j in range(2 if kind == 7 else 1):
            x = xb + 3 + j * 5; q = [(x, m_ - 4), (x + 2, m_ - 4), (x + 5, m_), (x + 2, m_ + 4), (x, m_ + 4), (x + 3, m_)]; d.polygon(q, fill=sky_on if on else sky, outline=(6, 10, 22))
    if kind == 9:       # the point alone, smaller and thin
        d.line([(xb + 4, m_ - 4), (xb + 8, m_), (xb + 4, m_ + 4)], fill=sky_on if on else sky)
    if kind == 10:      # the thin point at each side of the icon, < and >, two pixels thick and brighter
        col = (150, 220, 255) if on else (84, 176, 240)
        for x, dx in ((x0 + slope + 3, -4), (xb + 4, 4)): d.line([(x, m_ - 4), (x + dx, m_), (x, m_ + 4)], fill=col, width=2)
    if kind == 3: d.line([(xa - 6, y + 2), (xa - 1, y + 2), (xa - 3, y + 7)], fill=col); d.line([(x0 + 4, y + h - 7), (x0 + 3, y + h - 2), (x0 + 9, y + h - 2)], fill=col)
def _dexlist_icons(k, off=0, space=0):
    im = _dexback(False); t(im, 36, 17, 'Hoenn', SOFT); t(im, 234, 1, 'Vistos 47', SOFT, at='r'); t(im, 234, 13, 'Atrapados 23', SOFT, at='r'); num, n, name, st = DEX[k]
    if n: im.alpha_composite(front(n), (10, 34)); t(im, 10, 100, 'N.º %04d' % num, SOFT); t(im, 10, 112, name, f='narrow'); [im.alpha_composite(c.chip(a), (10 + i * 34, 128)) for i, a in enumerate(TYPES[n])]
    else: t(im, 42, 58, '?', DIM, 'normal', 'c'); t(im, 10, 100, 'N.º %04d' % num, SOFT); t(im, 10, 112, 'Sin datos', SOFT, 'narrow')
    o = max(0, min(k - 2, len(DEX) - 5))
    for i, (num, n, name, st) in enumerate(DEX[o:o + 5]):
        y = 35 + i * 22; on = i + o == k; lean(im, 96, 229, y, on, 19, off=off); icon_space(im, 96, y, 19, on, space)
        if n: im.alpha_composite(icon(n), (104, y - 9))
        else: t(im, 120, y + 2, '?', DIM, at='c')
        t(im, 143, y + 2, '%04d' % num, BLUE if on else SOFT); t(im, 169, y + 2, name, W if on else T['ink'] if st else DIM, limit=46)
        if st: ball(im, 216, y + 5, st == 2)
    scroll(im, 233, 36, 138, .08, .3); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im
@ui
def pokedex_lista_iconos(): sheet('pokedex_lista_iconos', [('Una punta a cada lado del icono, más fuertes', _dexlist_icons(2, 2, 10)), ('La misma, uno sin ver', _dexlist_icons(5, 2, 10))])

# --- Pokédex list after the capture of Black 2 and White 2's that Noom sent: each icon inside a six-sided frame pointed at both sides (outline only), then a leaning
#     band with the ball, the number and the name; corners around the chosen one's picture. Our colors, not that game's red.
def _dexlist_ref(k):
    """no heading (Noom took the icon, the title and the region out): one line above with seen and caught, and the list gains a sixth row"""
    T_ = b.T; im = Image.new('RGBA', (240, 160), T_['back'] + (255,)); d = ImageDraw.Draw(im); sky, sky_on = (84, 176, 240), (150, 220, 255)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=T_['grid'])
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=T_['grid'])
    t(im, 150, 1, 'Vistos 47', SOFT, at='r'); t(im, 230, 1, 'Atrapados 23', SOFT, at='r'); num, n, name, st = DEX[k]
    for (x, y), (dx, dy) in zip(((6, 20), (82, 20), (6, 86), (82, 86)), ((1, 1), (-1, 1), (1, -1), (-1, -1))): d.line([(x + dx * 8, y), (x, y), (x, y + dy * 8)], fill=sky, width=2)
    if n: im.alpha_composite(front(n), (12, 21)); t(im, 10, 92, 'N.º %04d' % num, SOFT); t(im, 10, 104, name, f='narrow'); [im.alpha_composite(c.chip(a), (10 + i * 34, 122)) for i, a in enumerate(TYPES[n])]
    else: t(im, 44, 45, '?', DIM, 'normal', 'c'); t(im, 10, 92, 'N.º %04d' % num, SOFT); t(im, 10, 104, 'Sin datos', SOFT, 'narrow')
    o = max(0, min(k - 2, len(DEX) - 6))
    for i, (num, n, name, st) in enumerate(DEX[o:o + 6]):
        y = 16 + i * 22; on = i + o == k; h = 17; m_ = y + h // 2; xh = 93; w = 38
        q = [(xh + w // 2 + 5, y), (230, y), (230, y + h), (xh + w // 2, y + h)]; d.polygon(q, fill=b.LIT if on else (24, 32, 52)); d.line(q + [q[0]], fill=b.EDGE_ON if on else (64, 82, 120))      # the band starts behind the frame, as in the capture
        hx = [(xh, m_), (xh + 6, y), (xh + w - 6, y), (xh + w, m_), (xh + w - 6, y + h), (xh + 6, y + h)]; d.polygon(hx, fill=(14, 20, 36)); d.line(hx + [hx[0]], fill=sky_on if on else sky, width=2 if on else 1)
        if n: im.alpha_composite(icon(n), (xh + 3, y - 10))
        else: t(im, xh + w // 2, y + 1, '?', DIM, at='c')
        if st: ball(im, 138, y + 4, st == 2)
        t(im, 151, y + 1, '%04d' % num, BLUE if on else SOFT); t(im, 178, y + 1, name, W if on else T['ink'] if st else DIM, limit=47)
    scroll(im, 233, 17, 141, .08, .3); bar(im, [('START', 'Menú'), ('SELECT', 'Buscar'), ('B', 'Atrás')]); return im
@ui
def pokedex_lista_ref(): sheet('pokedex_lista_ref', [('Según la captura de BW2', _dexlist_ref(2)), ('La misma, uno sin ver', _dexlist_ref(5))])

if __name__ == '__main__':
    for n in sys.argv[1:] or S_: S_[n]()
    if MISSING: print('letters the font lacks:', MISSING)
