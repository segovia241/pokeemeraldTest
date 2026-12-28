#!/usr/bin/env python3
"""Sketch: the DexNav as Tessera Kuronia has it (branch maps-3d-followers of segovia241/tessera: addons/tessera_kuronia/screens/dexnav/*.tscn,
addons/tessera_pokebw2/screens/dexnav/*.gd, addons/tessera_pokebw2/dexnav/*.gd), brought to 240x160 with the look of this game's new
screens: Black 2's plates of the Pokedex (dex_pages_designs.py) over the sky blue ground that Noom chose (challenge_mock.py's FONDO).

Tessera's screen is 640x360: a strip with the title and the place, one tab for each kind of encounter the place has with "seen / total",
the Pokedex's rows at the left (caught in its colors, seen as a silhouette, never seen without icon or name), and at the right either the
section's counts (while a tab is being chosen) or the chosen species: its picture, search level, chain and three dark plates (hidden
ability, egg move, perfect IVs), with A to search. On the map it leaves a small plate with a blue line under it: the icon in a hexagon, the
name, the chain in a blue hexagon, the search level and a hint.

What Tessera does not have and stays from pokeemerald-expansion, in this look: registering a species with R, the arrow that points at the
hidden Pokemon, its level, and what the search shows when near (move, ability, item, stars).

Run from the project's root; writes previews/menu/dexnav_tessera_boceto.png. Sketches only; example data."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui_kit
from ui_kit import *
import dex_pages_designs as D
from dex_pages_designs import P, GOLD, SOFTW, NONE, ground, plate
L = D.L
P['back'], P['grid'] = (84, 128, 164), (70, 112, 146)       # challenge_mock.py's 'celeste'
BLUE_T, HEX_T, HINT_T = (34, 167, 253), (17, 47, 70), (20, 26, 38)       # Tessera's blue line, the icon's hexagon, the hint's plate

def strip(im, place):
    ImageDraw.Draw(im).rectangle((0, 0, 239, 13), fill=P['strip']); t(im, 6, 1, 'DexNav', P['num_on']); t(im, 234, 1, place, SOFTW, at='r')
def tabs(im, S, on, lit=True):
    """one per kind of encounter with species: its name and how many of them the Pokedex has seen"""
    for i, (name, seen, total) in enumerate(S):
        x = 4 + i * 78; k = i == on; plate(im, x, 16, 11, k, x + 74, 4); t(im, x + 9, 16, name, W if k else P['name']); t(im, x + 70, 16, f'{seen}/{total}', P['num_on'] if k else SOFTW, at='r')
def small(n): g = icon(n).resize((24, 24), 0); return g.crop(g.getbbox())
def ball(im, x, y): L.ball(ImageDraw.Draw(im), x, y)
def rows(im, R, on=None, first=0, more=False, registered=None):
    """the Pokedex's rows: (species, name, state) with state 2 caught, 1 seen, 0 never seen"""
    d = ImageDraw.Draw(im)
    for j, (n, name, st) in enumerate(R[first:first + 5]):
        y = 31 + j * 22; k = on == first + j; plate(im, 30, y + 2, 17, k, 110, 4); h = L.hexa(4, y, 32, 21); d = ImageDraw.Draw(im); d.polygon(h, fill=P['cell'])
        if st:
            g = small(n); g = g if st == 2 else shadow(g, (40, 46, 60)); im.alpha_composite(g, (20 - g.width // 2, y + 10 - g.height // 2))
            if st == 2: ball(im, 40, y + 6)
            t(im, 52, y + 4, name, W if k else P['name'] if st == 2 else SOFTW, limit=54)
        else: t(im, 20, y + 4, '?', NONE, at='c'); t(im, 52, y + 4, '-----', NONE)
        ImageDraw.Draw(im).line(h + [h[0]], fill=GOLD if k else P['edge'])
        if registered == n: t(im, 106, y + 4, 'R', GOLD, at='r')
    if more: ImageDraw.Draw(im).polygon([(66, 141), (74, 141), (70, 143)], fill=GOLD)
def cell(im): d = ImageDraw.Draw(im); d.rectangle((114, 29, 180, 94), fill=P['cell'], outline=P['edge'])
def detail(im, n, level, chain, ha, egg, ivs, ability=None):
    """the chosen species: picture, search level and chain, and what one found now may have. The hidden ability's name, once caught"""
    cell(im); im.alpha_composite(front(n), (115, 30))
    t(im, 185, 33, 'Búsqueda', SOFTW); t(im, 185, 44, f'Nv. {level}', W, 'normal'); t(im, 185, 64, 'Cadena', SOFTW); t(im, 185, 75, str(chain), P['num_on'], 'normal')
    plate(im, 114, 96, 46, False, 236, 4)
    for i, (word, value) in enumerate((('Habilidad oculta', f'{ha} %'), (ability or 'Captúralo para verla', None), ('Movimiento huevo', f'{egg} %'), ('IV perfectos', f'{ivs} %'))):
        y = 96 + i * 11; t(im, 124 if value else 132, y, word, W if value else SOFTW if ability else NONE, limit=80 if value else 98)
        if value: t(im, 231, y, value, P['num_on'], at='r')
def unknown(im):
    cell(im); t(im, 147, 54, '?', NONE, 'normal', at='c'); plate(im, 114, 96, 26, False, 236, 4); t(im, 124, 97, 'Aún no lo has visto:', SOFTW, limit=108); t(im, 124, 108, 'encuéntralo primero.', SOFTW, limit=108)
def summary(im, name, seen, caught, total, registered=None):
    """while a tab is being chosen: its counts, and the species that R looks for on the map"""
    plate(im, 114, 31, 44, False, 236, 4); t(im, 124, 33, name, P['num_on'], 'normal'); ImageDraw.Draw(im).line((121, 48, 231, 48), fill=P['edge']); t(im, 124, 50, f'Vistos: {seen} / {total}'); t(im, 124, 61, f'Capturados: {caught} / {total}')
    plate(im, 114, 82, 30, False, 236, 4); t(im, 124, 84, 'En el mapa, R busca a', SOFTW, limit=108); t(im, 124, 95, registered or 'ninguno aún', W if registered else NONE)

R102 = [('poochyena', 'Poochyena', 2), ('zigzagoon', 'Zigzagoon', 2), ('wurmple', 'Wurmple', 1), ('lotad', 'Lotad', 2), ('ralts', 'Ralts', 0), ('seedot', 'Seedot', 1)]
W102 = [('marill', 'Marill', 2), ('goldeen', 'Goldeen', 1), ('magikarp', 'Magikarp', 2), ('corphish', 'Corphish', 0)]
S102 = [('Hierba', 5, 6), ('Agua', 3, 4)]
def zone():
    im = ground(); strip(im, 'Ruta 102'); tabs(im, S102, 0); rows(im, R102, more=True, registered='lotad'); summary(im, 'Hierba', 5, 4, 6, 'Lotad'); bar(im, (('A', 'Entrar'), ('B', 'Atrás'))); return im
def caught():
    im = ground(); strip(im, 'Ruta 102'); tabs(im, S102, 0); rows(im, R102, 3, more=True, registered='lotad'); detail(im, 'lotad', 12, 3, 5, 46, 27, 'Ritmo Propio'); bar(im, (('R', 'Registrar'), ('A', 'Buscar'), ('B', 'Atrás'))); return im
def seen():
    im = ground(); strip(im, 'Ruta 102'); tabs(im, S102, 0); rows(im, R102, 2, more=True, registered='lotad'); detail(im, 'wurmple', 0, 0, 0, 0, 0); bar(im, (('R', 'Registrar'), ('A', 'Buscar'), ('B', 'Atrás'))); return im
def unseen():
    im = ground(); strip(im, 'Ruta 102'); tabs(im, S102, 0); rows(im, R102, 4, more=True, registered='lotad'); unknown(im); bar(im); return im
def water():
    im = ground(); strip(im, 'Ruta 102'); tabs(im, S102, 1); rows(im, W102, 0); detail(im, 'marill', 4, 0, 0, 0, 0, 'Herbívoro'); bar(im, (('R', 'Registrar'), ('A', 'Buscar'), ('B', 'Atrás'))); return im
def hidden():
    """the expansion's hidden species, which Tessera has not: a third tab only on a map that has them (none has yet), all unknown without the detector"""
    im = ground(); strip(im, 'Ruta 102'); tabs(im, S102 + [('Oculto', 0, 2)], 2); rows(im, [('', '', 0), ('', '', 0)]); summary(im, 'Oculto', 0, 0, 2); bar(im, (('A', 'Entrar'), ('B', 'Atrás'))); return im
def empty():
    im = ground(); strip(im, 'Villa Raíz'); plate(im, 30, 62, 20, False, 210, 5); t(im, 120, 66, 'Aquí no hay Pokémon salvajes.', W, at='c'); bar(im); return im

def star(im, x, y): d = ImageDraw.Draw(im); d.polygon([(x + 3, y), (x + 4, y + 2), (x + 6, y + 2), (x + 5, y + 4), (x + 6, y + 6), (x + 3, y + 5), (x, y + 6), (x + 1, y + 4), (x, y + 2), (x + 2, y + 2)], fill=YEL)
def arrow(im, x, y, way):
    d = ImageDraw.Draw(im); c = (x + 4, y + 5); q = {'U': [(0, 3), (4, -4), (8, 3)], 'D': [(0, -3), (4, 4), (8, -3)], 'L': [(3, -4), (-4, 0), (3, 4)], 'R': [(-3, -4), (4, 0), (-3, 4)]}[way]
    d.polygon([(x + a + (0 if way in 'UD' else 4), y + 5 + b) for a, b in q], fill=W)
def hud(n, name, level, chain, way, hint=None, move=None, item=None, ability=None, stars=0, owned=True, y=128, known=True):
    """on the map: a window of 28 by 3 tiles (the expansion's own, at the foot, or at the top when the Pokemon hides below), Tessera's plate"""
    im = Image.open('tools/title_mock/dexnav_field.png').convert('RGBA'); d = ImageDraw.Draw(im)
    d.polygon([(14, y), (231, y), (226, y + 11), (8, y + 11)], fill=BACK_T); d.rectangle((8, y + 12, 226, y + 12), fill=BLUE_T); d.polygon([(8, y + 13), (226, y + 13), (221, y + 23), (8, y + 23)], fill=HINT_T)
    d.polygon([(10, y + 6), (16, y - 1), (40, y - 1), (46, y + 6), (40, y + 13), (16, y + 13)], fill=HEX_T); g = icon(n); g = g if known else shadow(g, (8, 10, 16)); im.alpha_composite(g, (12, y - 14))
    if owned: ball(im, 38, y + 13)
    t(im, 52, y, name if known else '???'); t(im, 106, y, f'Nv.{level}', YEL)
    if move: t(im, 134, y, move, limit=62)
    for i in range(stars): star(im, 134 + i * 8, y + 15)
    arrow(im, 200, y, way); q = [(212, y + 5), (216, y + 1), (228, y + 1), (232, y + 5), (228, y + 10), (216, y + 10)]; ImageDraw.Draw(im).polygon(q, fill=BLUE_T); m.text(im, 222 - (m.width(str(chain)) - 1) // 2, y - 1, str(chain), 'small', (10, 16, 20))
    if hint: t(im, 52, y + 12, hint, limit=166)
    if item: t(im, 52, y + 12, item, SOFTW, limit=78)
    if ability: t(im, 162, y + 12, ability, SOFTW, limit=60)
    return im
BACK_T = (11, 16, 20)

if __name__ == '__main__':
    sheet('dexnav_tessera', [('1. Zona: elegir sección', zone()), ('2. Dentro: especie capturada', caught()),
                             ('3. Vista, no capturada', seen()), ('4. No vista: no se busca', unseen()),
                             ('5. Agua', water()), ('6. Ocultos (si el mapa tiene)', hidden()),
                             ('7. Zona sin Pokémon', empty()), ('8. Búsqueda: lejos', hud('lotad', 'Lotad', 7, 3, 'R', hint='Buscando…')),
                             ('9. Búsqueda: cerca (mantén A)', hud('lotad', 'Lotad', 7, 3, 'U', hint='¡Cerca! Mantén A para ir despacio.')),
                             ('10. Cerca, nivel de búsqueda alto', hud('lotad', 'Lotad', 7, 12, 'U', move='Drenadoras', item='Hierba Mental', ability='Ritmo Propio', stars=2, y=8))], cols=2, z=2)
    if MISSING: print('signs the font lacks:', MISSING)
