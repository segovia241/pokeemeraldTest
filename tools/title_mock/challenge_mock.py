#!/usr/bin/env python3
"""Sketches: the challenge modes (docs/desafios.md). Choosing the mode when a game starts, the mode's rules, the list of visited zones with
what became of each one's first encounter, and the notice when a Pokemon reaches the level cap. The Pokedex's Black 2 look: red ground with
its grid, near-black leaning plates, gold for what is chosen, the strip above and the common bar below (dex_pages_designs.py).
Run from the project's root; writes previews/menu/desafio_boceto.png. Sketches only; example data."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui_kit
from ui_kit import *
import dex_pages_designs as D
from dex_pages_designs import P, GOLD, SOFTW, NONE, ground, strip, plate
L = D.L
GOOD, LOST, AWAY = (120, 220, 140), (255, 120, 104), (240, 190, 96)      # caught, defeated, fled; pending is NONE (grey)

def lines(im, x, y, words, col=W, f='small', limit=None, pitch=11):
    for i, a in enumerate(words): t(im, x, y + i * pitch, a, col, f, limit=limit)

# --- (a) the mode, chosen once when the game starts ---
MODES = [('Normal', ['La aventura de siempre,', 'sin reglas añadidas.']),
         ('Tope de nivel', ['Cada medalla fija un nivel', 'máximo. Nadie lo supera:', 'ni con caramelos ni con', 'la guardería.']),
         ('Nuzlocke', ['Solo el primer Pokémon', 'de cada zona.', 'El que cae debilitado', 'se pierde para siempre.', 'Mote obligatorio.', 'Con tope de nivel.']),
         ('Randomlocke', ['Las reglas del Nuzlocke', 'y además al azar: los', 'salvajes, los iniciales y', 'los equipos rivales.'])]
def choose(on=2):
    im = ground(); strip(im, title='Modo de juego')
    for i, (a, _) in enumerate(MODES): y = 22 + i * 24; plate(im, 4, y, 19, i == on, 100); t(im, 16, y + 3, a, W if i == on else P['name'], limit=78)
    plate(im, 106, 22, 114, False, 236); t(im, 118, 25, MODES[on][0], P['num_on'], 'narrow'); ImageDraw.Draw(im).line((113, 40, 230, 40), fill=P['edge'])
    lines(im, 115, 44, MODES[on][1], limit=116); t(im, 115, 122, 'No se cambia después.', SOFTW, limit=116)
    bar(im, (('A', 'Elegir'), ('B', 'Atrás'))); return im

# --- (a2) the rules a mode lets the player set, before the game begins ---
RULES = [('Cláusula de duplicados', 'Sí'), ('Cláusula shiny', 'Sí'), ('Pokémon de regalo', 'Permitidos'), ('Tope de nivel', 'Estricto'), ('Estilo de combate', 'Fijo'), ('Objetos en combate', 'Permitidos')]
def rules(on=0):
    im = ground(); strip(im, title='Nuzlocke: reglas')
    for i, (a, v) in enumerate(RULES): y = 18 + i * 18; plate(im, 4, y, 15, i == on, 236); t(im, 16, y + 1, a, P['num_on'] if i == on else SOFTW); t(im, 228, y + 1, v, W if i == on else P['name'], at='r')
    plate(im, 4, 127, 14, False, 236); t(im, 120, 128, 'Si la especie ya la tienes, no gasta el encuentro.', W, at='c', limit=232)
    bar(im, (('A', 'Cambiar'), ('START', 'Empezar'), ('B', 'Atrás'))); return im

# --- (b) the visited zones and each one's first encounter ---
def cross(im, x, y, col):
    d = ImageDraw.Draw(im)
    for k in (0, 1): d.line((x + k, y, x + 8 + k, y + 8), fill=col); d.line((x + 8 + k, y, x + k, y + 8), fill=col)
def arrow(im, x, y, col):
    d = ImageDraw.Draw(im)
    for k in (0, 1): d.line((x, y + 4 + k, x + 9, y + 4 + k), fill=col)
    d.polygon([(x + 6, y), (x + 11, y + 4), (x + 11, y + 5), (x + 6, y + 9)], fill=col)
STATE = {'caught': ('Capturado', GOOD), 'beaten': ('Derrotado', LOST), 'fled': ('Huyó', AWAY), 'none': ('Pendiente', NONE)}
ZONES = [('Ruta 101', 'zigzagoon', 'Zigzagoon', 'caught'), ('Ruta 102', 'ralts', 'Ralts', 'beaten'), ('Ruta 103', 'wingull', 'Wingull', 'caught'),
         ('Bosque Petalia', 'shroomish', 'Shroomish', 'fled'), ('Ruta 116', None, None, 'none')]
def totals(im, T3):
    """the strip above as the count: what the screen is for"""
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 13), fill=P['strip']); x = 6
    for word, n, col in T3: x = t(im, x, 1, word, SOFTW) + 4; x = t(im, x, 1, str(n), col) + 13
def zone_row(im, j, z, on):
    name, mon, species, st = z; y = 17 + j * 25; word, col = STATE[st]; d = ImageDraw.Draw(im); q = [(26, y + 2), (233, y + 2), (233, y + 21), (20, y + 21)]
    d.polygon(q, fill=P['lit'] if on else P['plate']); e = P['lit_e'] if on else P['edge']; d.line(q + [q[0]], fill=e)
    t(im, 46, y + 5, name, W if on else P['name'], limit=78)
    if species: t(im, 130, y + 5, species, P['name'] if st == 'caught' else NONE, limit=52)
    t(im, 228, y + 5, word, col, at='r')
    h = L.hexa(4, y); d.polygon(h, fill=P['cell'])
    if mon:         # the icon at three quarters, as the Pokedex's list; grey when it was not caught
        g = icon(mon).resize((24, 24), 0); g = g.crop(g.getbbox()); g = g if st == 'caught' else shadow(g, (124, 120, 120)); im.alpha_composite(g, (20 - g.width // 2, y + 11 - g.height // 2))
        if st == 'beaten': cross(im, 25, y + 12, LOST)
        if st == 'fled': arrow(im, 23, y + 12, AWAY)
    else: t(im, 20, y + 5, '?', NONE, at='c')
    ImageDraw.Draw(im).line(h + [h[0]], fill=GOLD if st == 'caught' else P['edge'])
def routes(on=1):
    im = ground(); totals(im, (('Capturados', 7, GOOD), ('Perdidos', 2, LOST), ('Pendientes', 3, W)))
    for j, z in enumerate(ZONES): zone_row(im, j, z, j == on)
    d = ImageDraw.Draw(im); d.rectangle((237, 18, 238, 140), fill=P['cell']); d.rectangle((237, 18, 238, 68), fill=GOLD)
    bar(im, (('SELECT', 'Solo pendientes'), ('B', 'Atrás')), left='2 de 12'); return im

# --- (c) the notice when a Pokemon reaches the cap ---
CAPS = [15, 19, 24, 29, 31, 33, 42, 46, 58]
def cap(now=0):
    im = ground(); strip(im, title='Tope de nivel'); plate(im, 4, 18, 56, False, 236); t(im, 16, 20, 'Tope actual', SOFTW); t(im, 228, 20, 'Nv. %d' % CAPS[now], P['num_on'], at='r')
    d = ImageDraw.Draw(im); d.line((10, 32, 230, 32), fill=P['edge'])
    for i, n in enumerate(CAPS):        # the eight badges and the League; what is still ahead stays grey
        x = 12 + i * 24
        if i == now: d.rectangle((x - 2, 34, x + 19, 71), fill=P['lit'], outline=GOLD)
        if i < 8: im.alpha_composite(badge(i, i < now), (x + 1, 37))
        else: t(im, x + 9, 39, 'Liga', SOFTW, at='c')
        t(im, x + 9, 58, str(n), P['num_on'] if i == now else NONE if i < now else P['name'], at='c')
    plate(im, 4, 80, 26, False, 236); im.alpha_composite(icon('torchic'), (10, 75)); t(im, 46, 85, 'Torchic', W, 'narrow'); t(im, 228, 87, 'Nv. 15 = tope', P['num_on'], at='r')
    d = ImageDraw.Draw(im); d.rectangle((4, 112, 235, 141), fill=P['lit'], outline=GOLD)        # the message, where the battle writes its own
    lines(im, 11, 114, ['¡Torchic llegó al tope de nivel!', 'No subirá más hasta ganar a Petra.'], f='normal', limit=220, pitch=13)
    bar(im, (('A', 'Seguir'),)); return im

if __name__ == '__main__':
    sheet('desafio', [('a. Partida nueva: elegir modo', choose()), ('a2. Reglas del modo (antes de empezar)', rules()),
                      ('b. Zonas visitadas y su primer encuentro', routes()), ('c. Aviso al llegar al tope de nivel', cap())])
    if MISSING: print('letters the font lacks:', MISSING)
