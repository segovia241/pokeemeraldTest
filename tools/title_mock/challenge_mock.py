#!/usr/bin/env python3
"""Sketches: the challenge modes (docs/desafios.md). Choosing the mode when a game starts, the mode's rules, the list of visited zones with
what became of each one's first encounter (and four ways to draw the lost ones), and the pause menu's action that raises the team to two
levels under the cap, and the box of the fallen. The Pokedex's Black 2 look for the new screens (dex_pages_designs.py); the pause menu and the team's screen are
captures of the game (previews/menu/menu_pausa_carrusel_real.png, equipo_real.png) drawn over.
Run from the project's root; writes previews/menu/desafio_boceto.png. Sketches only; example data."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui_kit
from ui_kit import *
import dex_pages_designs as D
from dex_pages_designs import P, GOLD, SOFTW, NONE, ground, strip, plate
L = D.L
GOOD, LOST, AWAY = (120, 220, 140), (255, 120, 104), (240, 190, 96)      # caught, defeated, fled; pending is NONE (grey)

# Noom (28 Dec 2026): "deja listo manera rapida de cambiar los fondos rojos usados porque eso era solo para la dex". These screens take
# their ground (its color and its grid's) from here: FONDO names it, and one word changes it in every panel. The ROM will do the same:
# one pair of colors in the screens' shared palette.
FONDOS = {'rojo': (P['back'], P['grid']), 'azul': ((22, 52, 108), (16, 40, 88)), 'verde': ((18, 84, 76), (12, 66, 60)), 'gris': ((46, 50, 64), (36, 40, 52)), 'morado': ((66, 42, 108), (52, 32, 88)),
          'celeste': ((84, 128, 164), (70, 112, 146))}       # Noom, 28 Dec 2026: "usamos 5" of desafio_celestes_boceto.png
FONDO = 'celeste'
def fondo(name): P['back'], P['grid'] = FONDOS[name]

def lines(im, x, y, words, col=W, f='small', limit=None, pitch=11):
    for i, a in enumerate(words): t(im, x, y + i * pitch, a, col, f, limit=limit)

# --- (a) the mode, chosen once when the game starts ---
MODES = [('Normal', ['La aventura de siempre,', 'sin reglas añadidas.']),
         ('Nuzlocke', ['Solo el primer Pokémon', 'de cada zona.', 'El que cae debilitado', 'se pierde para siempre.', 'Va a la caja Caídos y', 'su objeto, a la mochila.', 'Mote obligatorio.']),
         ('Randomlocke', ['Las reglas del Nuzlocke', 'y además al azar: los', 'salvajes, los iniciales y', 'los equipos rivales.'])]
def choose(on=1):
    im = ground(); strip(im, title='Modo de juego')
    for i, (a, _) in enumerate(MODES): y = 22 + i * 26; plate(im, 4, y, 21, i == on, 100); t(im, 16, y + 4, a, W if i == on else P['name'], limit=78)
    plate(im, 106, 22, 114, False, 236); t(im, 118, 25, MODES[on][0], P['num_on'], 'narrow'); ImageDraw.Draw(im).line((113, 40, 230, 40), fill=P['edge'])
    lines(im, 115, 42, MODES[on][1], limit=116); t(im, 115, 122, 'No se cambia después.', SOFTW, limit=116)
    bar(im, (('A', 'Elegir'), ('B', 'Atrás'))); return im

# --- (a2) the rules a mode lets the player set, before the game begins ---
RULES = [('Vidas', '3'), ('Cláusula de duplicados', 'Sí'), ('Cláusula shiny', 'Sí'), ('Pokémon de regalo', 'Permitidos'), ('Estilo de combate', 'Fijo'), ('Objetos en combate', 'Permitidos')]
def rules(on=0):
    im = ground(); strip(im, title='Nuzlocke: reglas')
    for i, (a, v) in enumerate(RULES): y = 17 + i * 18; plate(im, 4, y, 15, i == on, 236); t(im, 16, y + 1, a, P['num_on'] if i == on else SOFTW); t(im, 228, y + 1, v, W if i == on else P['name'], at='r')
    plate(im, 4, 127, 14, False, 236); t(im, 120, 128, 'Sin vidas, la partida pasa a modo Normal.', W, at='c', limit=232)
    bar(im, (('A', 'Cambiar'), ('START', 'Empezar'), ('B', 'Atrás'))); return im

# --- (b) the visited zones and each one's first encounter ---
def cross(im, x, y, col, n=8):
    d = ImageDraw.Draw(im)
    for k in (0, 1): d.line((x + k, y, x + n + k, y + n), fill=col); d.line((x + n + k, y, x + k, y + n), fill=col)
def arrow(im, x, y, col):
    d = ImageDraw.Draw(im)
    for k in (0, 1): d.line((x, y + 3 + k, x + 6, y + 3 + k), fill=col)
    d.polygon([(x + 5, y), (x + 9, y + 3), (x + 9, y + 4), (x + 5, y + 7)], fill=col)
def small(n):
    """a species' icon at three quarters, as the Pokedex's list draws it"""
    g = icon(n).resize((24, 24), 0); return g.crop(g.getbbox())
def grey(g, k=1.0):
    """its own drawing without its colors"""
    a = np.asarray(g).astype(float); l = (a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11) * k; o = a.copy(); o[..., 0] = o[..., 1] = o[..., 2] = l; return Image.fromarray(o.astype(np.uint8))
def faded(g, k=.4): g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * k))); return g
def corner(im, x, y, st):
    """a small dark disc on the frame's lower right corner with the mark inside"""
    d = ImageDraw.Draw(im); d.ellipse((x, y, x + 10, y + 10), fill=(8, 6, 6), outline=LOST if st == 'beaten' else AWAY)
    if st == 'beaten': cross(im, x + 3, y + 3, LOST, 4)
    else: d.line((x + 2, y + 5, x + 7, y + 5), fill=AWAY); d.line((x + 5, y + 3, x + 7, y + 5), fill=AWAY); d.line((x + 5, y + 7, x + 7, y + 5), fill=AWAY)
def broken_ball(im, x, y, col):
    """13x13: a Poke Ball's outline split by a crack"""
    d = ImageDraw.Draw(im); d.ellipse((x, y, x + 12, y + 12), outline=col); d.line((x, y + 6, x + 12, y + 6), fill=col); d.rectangle((x + 5, y + 5, x + 7, y + 7), fill=P['cell'], outline=col)
    d.line([(x + 8, y - 1), (x + 6, y + 2), (x + 9, y + 4), (x + 7, y + 6)], fill=P['cell'], width=2); d.line([(x + 6, y + 8), (x + 4, y + 10), (x + 6, y + 13)], fill=P['cell'], width=2)
def prints(im, x, y, col):
    """two footprints walking away, 14x12"""
    d = ImageDraw.Draw(im)
    for X, Y in ((x, y + 5), (x + 8, y)): d.ellipse((X + 1, Y + 3, X + 4, Y + 6), fill=col); [d.point((X + i, Y + j), fill=col) for i, j in ((0, 1), (2, 0), (4, 0), (5, 2))]
STATE = {'caught': ('Capturado', GOOD), 'beaten': ('Derrotado', LOST), 'fled': ('Huyó', AWAY), 'none': ('Pendiente', NONE)}
ZONES = [('Ruta 101', 'zigzagoon', 'Zigzagoon', 'caught'), ('Ruta 102', 'ralts', 'Ralts', 'beaten'), ('Ruta 103', 'wingull', 'Wingull', 'caught'),
         ('Bosque Petalia', 'shroomish', 'Shroomish', 'fled'), ('Ruta 116', None, None, 'none')]
def totals(im, T3):
    """the strip above as the count: what the screen is for"""
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 13), fill=P['strip']); x = 6
    for word, n, col in T3: x = t(im, x, 1, word, SOFTW) + 4; x = t(im, x, 1, str(n), col) + 13
def lost_frame(im, x, y, mon, st, kind):
    """the frame of a first encounter that was not caught, in one of the four ways offered. Gives whether the row is dimmed"""
    d = ImageDraw.Draw(im); h = L.hexa(x, y); d.polygon(h, fill=P['cell']); g = small(mon); at = (x + 16 - g.width // 2, y + 11 - g.height // 2); col = LOST if st == 'beaten' else AWAY
    if kind == 1: im.alpha_composite(grey(g, .8), at); corner(im, x + 20, y + 11, st)
    elif kind == 2: im.alpha_composite(g, at)
    elif kind == 3: (broken_ball(im, x + 10, y + 5, col) if st == 'beaten' else prints(im, x + 9, y + 6, col))
    else: im.alpha_composite(faded(grey(g, .9)), at)
    ImageDraw.Draw(im).line(h + [h[0]], fill=P['edge']); return kind == 2
def mark(im, x, y, st):
    """the mark alone, at a row's right end (way 2)"""
    cross(im, x, y, LOST, 6) if st == 'beaten' else arrow(im, x - 2, y, AWAY)
def zone_row(im, j, z, on, kind=1):
    name, mon, species, st = z; y = 17 + j * 25; word, col = STATE[st]; d = ImageDraw.Draw(im); q = [(26, y + 2), (233, y + 2), (233, y + 21), (20, y + 21)]
    d.polygon(q, fill=P['lit'] if on else P['plate']); e = P['lit_e'] if on else P['edge']; d.line(q + [q[0]], fill=e)
    t(im, 46, y + 5, name, W if on else P['name'], limit=78)
    if species: t(im, 130, y + 5, species, P['name'] if st == 'caught' else NONE, limit=52)
    t(im, 228, y + 5, word, col, at='r')
    if st == 'caught': h = L.hexa(4, y); d.polygon(h, fill=P['cell']); g = small(mon); im.alpha_composite(g, (20 - g.width // 2, y + 11 - g.height // 2)); ImageDraw.Draw(im).line(h + [h[0]], fill=GOLD)
    elif mon: lost_frame(im, 4, y, mon, st, kind)
    else: h = L.hexa(4, y); d.polygon(h, fill=P['cell']); t(im, 20, y + 5, '?', NONE, at='c'); ImageDraw.Draw(im).line(h + [h[0]], fill=P['edge'])
def routes(on=1):
    return routes_new(3, on)      # Noom, 28 Dec 2026: way 3 (a ball at the corner), and no 'x de y' on the bar
def routes_old(on=1):
    im = ground(); totals(im, (('Capturados', 7, GOOD), ('Perdidos', 2, LOST), ('Pendientes', 3, W)))
    for j, z in enumerate(ZONES): zone_row(im, j, z, j == on)
    d = ImageDraw.Draw(im); d.rectangle((237, 18, 238, 140), fill=P['cell']); d.rectangle((237, 18, 238, 68), fill=GOLD)
    bar(im, (('SELECT', 'Solo pendientes'), ('B', 'Atrás'))); return im
def lost_ways():
    """the four ways to draw a defeated and a fled first encounter, each pair on a line with its number"""
    im = ground(); strip(im, title='Derrotado y Huyó: cuatro maneras')
    for k in range(4):
        y = 18 + k * 31; t(im, 3, y + 5, str(k + 1), P['num_on'], 'normal')
        for i, (mon, st) in enumerate((('ralts', 'beaten'), ('shroomish', 'fled'))):
            x = 14 + i * 114; word, col = STATE[st]; d = ImageDraw.Draw(im); q = [(x + 22, y + 2), (x + 108, y + 2), (x + 108, y + 21), (x + 16, y + 21)]; d.polygon(q, fill=P['plate']); d.line(q + [q[0]], fill=P['edge'])
            low = lost_frame(im, x, y, mon, st, k + 1); t(im, x + 40, y + 5, word, NONE if low else col)
            if k == 1: mark(im, x + 96, y + 8, st)
    bar(im, left='Elegir por número'); return im

# --- (c) the pause menu's action: the whole team up to two levels under the cap ---
PAUSE = 'previews/menu/menu_pausa_carrusel_real.png'      # a capture of the game: 720x480 a frame, the first at the top left
CARD_LIT, CARD_BAND, CARD_EDGE, INFO = (24, 74, 132), (40, 100, 160), (140, 205, 255), (150, 205, 255)
def pause(): return Image.open(PAUSE).convert('RGBA').crop((0, 0, 720, 480)).resize((240, 160), 0)
def chosen_card(im, name, info):
    """the carousel's middle card drawn again with the new action; its icon is a stand-in (two chevrons), not art"""
    d = ImageDraw.Draw(im); x, y, w, h = 70, 105, 100, 38; q = [(x, y), (x + w - 5, y), (x + w, y + 5), (x + w, y + h), (x, y + h)]; d.polygon(q, fill=CARD_LIT); d.polygon([(x, y), (x + w - 5, y), (x + w, y + 5), (x + w, y + 9), (x, y + 9)], fill=CARD_BAND); d.line(q + [q[0]], fill=CARD_EDGE)
    for k in (0, 9):
        for i in (0, 1): d.line([(x + 8, y + 22 + k - i), (x + 17, y + 13 + k - i), (x + 26, y + 22 + k - i)], fill=(110, 240, 230))
    m.text(im, x + 40, y + 4, name, 'narrow', W, INK); m.text(im, x + 40, y + 20, info, 'small', INFO, INK)
def card_xy(i): return 2 + i % 3 * 80, 8 + i // 3 * 48
TEAM = [(70, None, 0), (68, None, 0), (45, 48, 24334), (5, 48, 102675), (100, None, 0), (33, 48, 93319)]     # level, new level, experience gained (cap 50)
EXP_BLUE = (72, 184, 248)
def tag(im, x, y, word, col):
    """a word on a dark tag, so that it reads over an icon"""
    n = m.width(word, 'small'); ImageDraw.Draw(im).rectangle((x, y, x + n + 3, y + 10), fill=(8, 10, 18), outline=(64, 74, 100)); m.text(im, x + 2, y - 1, word, 'small', col, INK)
def gains(im):
    """over each icon what it gained, and its new level over the old one in the card's head"""
    for i, (lv, new, exp) in enumerate(TEAM):
        x, y = card_xy(i)
        if new:
            a = np.asarray(im.convert('RGB'))[y + 3:y + 13, x + 54:x + 75].reshape(-1, 3); u, n = np.unique(a, axis=0, return_counts=True); col = tuple(int(v) for v in u[n.argmax()])
            ImageDraw.Draw(im).rectangle((x + 54, y + 3, x + 74, y + 12), fill=col); t(im, x + 74, y + 2, 'Lv%d' % new, W, at='r'); m.text(im, x + 4, y + 14, '+%d' % exp, 'small', EXP_BLUE, INK)       # Noom: the experience in blue, the color of its bar      # Noom, 28 Dec 2026: no 'Igual' on those that stay, and no dark tag behind the number
def corner_key(im, key, what):
    """Noom (28 Dec 2026): the action is not a card of the wheel; it goes at the right end of the bar that names the place, as a key"""
    w = m.width(what, 'small'); x = 236 - w; m.text(im, x, 146, what, 'small', W, INK); g = (136, 152, 176); kw = m.width(key, 'small'); kx = x - kw - 8; m.text(im, kx, 146, key, 'small', g, INK); d = ImageDraw.Draw(im)
    for bx, sx in ((kx - 3, 1), (kx + kw + 2, -1)): d.line((bx, 148, bx, 157), fill=g); d.line((bx, 148, bx + sx, 148), fill=g); d.line((bx, 157, bx + sx, 157), fill=g)
def pause_action(): im = pause(); corner_key(im, 'R', 'Nivelar'); return im
def pause_done(): im = pause(); gains(im); return im       # nobody is left under the cap minus two: the key goes away
def learn():
    """what takes over for each one with something pending: the team's own screen, as with a Rare Candy"""
    # a real capture of our party menu (the diagonal one) while a Rare Candy raises a level: its own message box, with the text of this case
    # Noom, 28 Dec 2026: "usar la msgbox que tenemos en overworld": the map's band, from side to side, the screen seen through it
    im = Image.open('previews/menu/equipo_subir_nivel_real.png').convert('RGBA'); a = np.asarray(im).copy().astype(float)
    a[116:160, :, :3] = a[116:160, :, :3] * 3 / 16 + np.array((8, 8, 16)); im = Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA'); d = ImageDraw.Draw(im)
    d.line((0, 118, 239, 118), fill=W); d.line((0, 157, 239, 157), fill=W)
    lines(im, 16, 121, ['Zekrom quiere aprender Trueno,', 'pero ya sabe cuatro. ¿Olvidar uno?'], f='narrow', limit=216, pitch=16); return im
STEPS = [('1', 'Experiencia', 'hasta el nivel del tope menos 2'), ('2', 'Movimientos', 'nivel a nivel, como un caramelo'), ('3', 'Con cuatro', '¿Olvidar uno? Abre el resumen'),
         ('4', 'Evolución', 'su pantalla; con B se detiene'), ('5', 'Otra vez', 'si aún puede evolucionar'), ('6', 'Siguiente', 'el próximo del equipo')]
def order():
    im = ground(); strip(im, title='Nivelar: qué pasa con cada Pokémon')
    for i, (n, a, b_) in enumerate(STEPS): y = 18 + i * 21; plate(im, 4, y, 16, False, 236); t(im, 14, y + 2, n, P['num_on']); t(im, 26, y + 2, a, W); t(im, 228, y + 2, b_, SOFTW, at='r', limit=140)
    bar(im); return im

# --- (d) the box of the fallen: seen, never taken out ---
FALLEN = ['zigzagoon', 'wurmple', 'taillow', 'poochyena', 'lotad', 'marill', 'wingull']
def fallen(on=2):
    im = ground(); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 13), fill=P['strip']); t(im, 6, 1, 'Caja Caídos', P['num_on'])
    for k in range(30):     # thirty places as the Pokedex's frames, six across; the odd rows half a frame to the right
        r, c_ = divmod(k, 6); x = 8 + c_ * 36 + (r % 2) * 12; y = 18 + r * 25; h = L.hexa(x, y); d = ImageDraw.Draw(im); d.polygon(h, fill=P['lit'] if k == on else P['cell'])
        if k < len(FALLEN): g = small(FALLEN[k]); g = g if k == on else grey(g, .8); im.alpha_composite(g, (x + 16 - g.width // 2, y + 11 - g.height // 2))
        ImageDraw.Draw(im).line(h + [h[0]], fill=GOLD if k == on else P['edge'])
    bar(im, (('A', 'Datos'), ('B', 'Atrás')), left='Pico · Nv. 14'); return im

# --- the lost ones again (Noom, 28 Dec 2026: "sigue sin gustarme esos iconos de x y escapo"): six ways with no cross and no arrow ---
def silhouette(g, col):
    a = np.asarray(g).copy(); a[a[..., 3] > 0, :3] = col; return Image.fromarray(a, 'RGBA')
def outline_only(g, col):
    a = np.asarray(g); m_ = a[..., 3] > 0; e = np.zeros_like(m_)
    e[1:, :] |= m_[1:, :] & ~m_[:-1, :]; e[:-1, :] |= m_[:-1, :] & ~m_[1:, :]; e[:, 1:] |= m_[:, 1:] & ~m_[:, :-1]; e[:, :-1] |= m_[:, :-1] & ~m_[:, 1:]
    o = np.zeros_like(a); o[e] = col + (255,); return Image.fromarray(o, 'RGBA')
def ball(im, x, y, kind):
    """a small Poké Ball, 9 across: whole (caught), all grey (defeated), only its outline (fled)"""
    d = ImageDraw.Draw(im); dark = (8, 8, 16)
    if kind == 'caught': d.ellipse((x, y, x + 8, y + 8), fill=(240, 240, 240), outline=dark); d.pieslice((x, y, x + 8, y + 8), 180, 360, fill=(232, 64, 56), outline=dark); d.line((x + 1, y + 4, x + 7, y + 4), fill=dark); d.point((x + 4, y + 4), fill=(240, 240, 240))
    elif kind == 'beaten': d.ellipse((x, y, x + 8, y + 8), fill=(96, 100, 112), outline=dark); d.line((x + 1, y + 4, x + 7, y + 4), fill=dark)
    else: d.ellipse((x, y, x + 8, y + 8), outline=AWAY)
def frame_new(im, x, y, mon, st, kind):
    d = ImageDraw.Draw(im); h = L.hexa(x, y); d.polygon(h, fill=P['cell']); col = {'caught': GOLD, 'beaten': LOST, 'fled': AWAY, 'none': P['edge']}[st]; edge = GOLD if st == 'caught' else P['edge']
    if mon is None: t(im, x + 16, y + 5, '?', NONE, at='c')
    else:
        g = small(mon); at = (x + 16 - g.width // 2, y + 11 - g.height // 2)
        if kind == 1: im.alpha_composite(g, at); edge = col                                              # in color, the frame says it
        elif kind == 2: im.alpha_composite(g if st == 'caught' else grey(g, .85), at); edge = col        # grey, the frame says it
        elif kind == 3: im.alpha_composite(g if st == 'caught' else grey(g, .7), at); ball(im, x + 22, y + 13, st)       # a ball at the corner
        elif kind == 4:                                                                                  # lying down, or leaving the frame
            if st == 'beaten': r = grey(g, .8).rotate(90, expand=True); im.alpha_composite(r, (x + 16 - r.width // 2, y + 13 - r.height // 2))
            elif st == 'fled': f_ = faded(grey(g, .6)); c = f_.crop((0, 0, max(1, f_.width - 6), f_.height)); im.alpha_composite(c, (at[0] + 9, at[1]))
            else: im.alpha_composite(g, at)
        elif kind == 5: im.alpha_composite(g if st == 'caught' else grey(g, .8), at)                     # nothing on the icon: a strip on the row
        else:                                                                                            # a silhouette: filled, or only its outline
            im.alpha_composite(g if st == 'caught' else silhouette(g, (58, 62, 78)) if st == 'beaten' else outline_only(g, (150, 160, 190)), at)
    ImageDraw.Draw(im).line(h + [h[0]], fill=edge)
def routes_new(kind, on=1, zones=None, key='Solo pendientes', lives=2):
    im = ground(); totals(im, (('Capturados', 7, GOOD), ('Perdidos', 2, LOST), ('Pendientes', 3, W))); x = t(im, 234, 1, str(lives), GOLD if lives else LOST, at='r'); t(im, 226, 1, 'Vidas', SOFTW, at='r')
    for j, (name, mon, species, st) in enumerate(zones or ZONES):
        y = 17 + j * 25; word, col = STATE[st]; d = ImageDraw.Draw(im); q = [(26, y + 2), (233, y + 2), (233, y + 21), (20, y + 21)]
        d.polygon(q, fill=P['lit'] if j == on else P['plate']); d.line(q + [q[0]], fill=P['lit_e'] if j == on else P['edge'])
        if kind == 5: d.polygon([(229, y + 3), (232, y + 3), (232, y + 20), (229, y + 20)], fill=col if st != 'none' else P['edge'])
        t(im, 46, y + 5, name, W if j == on else P['name'], limit=78)
        if species: t(im, 130, y + 5, species, P['name'] if st == 'caught' else NONE, limit=52)
        t(im, 226 if kind == 5 else 228, y + 5, word, col, at='r'); frame_new(im, 4, y, mon, st, kind)
    d = ImageDraw.Draw(im); d.rectangle((237, 18, 238, 140), fill=P['cell']); d.rectangle((237, 18, 238, 68), fill=GOLD)
    bar(im, (('SELECT', key), ('B', 'Atrás'))); return im
PENDING = [('Ruta 116', None, None, 'none'), ('Ruta 104', None, None, 'none'), ('Túnel Fervergal', None, None, 'none')]

def no_lives():
    """the last life is gone: the game says so once and goes on as a Normal one"""
    im = routes_new(3, lives=0); KD = (8, 10, 18); d = ImageDraw.Draw(im); d.rectangle((0, 104, 239, 143), fill=KD); d.line((0, 106, 239, 106), fill=W); d.line((0, 141, 239, 141), fill=W)
    lines(im, 8, 110, ['Perdiste tu última vida.', 'La partida sigue en modo Normal.'], f='narrow', limit=224, pitch=15); return im

if __name__ == '__main__':
    fondo(FONDO)
    sheet('desafio_perdidos', [('1. En color; el marco dice el estado', routes_new(1)), ('2. En gris; el marco dice el estado', routes_new(2)),
                               ('3. Una Poké Ball en la esquina', routes_new(3)), ('4. Tumbado, o saliendo del marco', routes_new(4)),
                               ('5. Nada sobre el icono: franja en la fila', routes_new(5)), ('6. Silueta rellena, o solo su contorno', routes_new(6))])
    F = []
    for n, name in enumerate(FONDOS): fondo(name); F.append(('%d. %s' % (n + 1, name), routes()))
    sheet('desafio_fondos', F); fondo(FONDO)
    # Noom, 28 Dec 2026: "cambia el tono del azul otro más estandar, azul gris quizas"
    AZULES = [('azul de ahora', (22, 52, 108), (16, 40, 88)), ('azul gris', (52, 72, 104), (42, 60, 90)), ('azul gris oscuro', (38, 54, 82), (30, 44, 68)),
              ('pizarra', (64, 80, 104), (52, 66, 88)), ('acero claro', (72, 96, 132), (60, 82, 116)), ('marino apagado', (30, 48, 84), (22, 38, 68))]
    F = []
    for n, (name, back, grid) in enumerate(AZULES): P['back'], P['grid'] = back, grid; F.append(('%d. %s' % (n + 1, name), routes()))
    sheet('desafio_azules', F); fondo(FONDO)
    # Noom, 28 Dec 2026: "gris celeste"
    CELESTES = [('gris celeste', (96, 124, 148), (82, 108, 132)), ('gris celeste oscuro', (70, 96, 120), (58, 82, 104)), ('gris celeste claro', (124, 150, 172), (108, 134, 156)),
                ('más gris', (100, 116, 132), (86, 102, 118)), ('más celeste', (84, 128, 164), (70, 112, 146)), ('celeste apagado oscuro', (56, 88, 116), (46, 74, 100))]
    F = []
    for n, (name, back, grid) in enumerate(CELESTES): P['back'], P['grid'] = back, grid; F.append(('%d. %s' % (n + 1, name), routes()))
    sheet('desafio_celestes', F); fondo(FONDO)
    sheet('desafio', [('a. Partida nueva: elegir modo', choose()), ('a2. Reglas del modo (antes de empezar)', rules()),
                      ('b. Zonas visitadas', routes()), ('b2. Solo pendientes (SELECT)', routes_new(3, 0, PENDING, 'Todas')),
                      ('c1. Pausa: la acción, abajo a la derecha', pause_action()), ('c2. Al usarla: lo ganado y el nivel', pause_done()),
                      ('c3. Después: nuestro menú de equipo', learn()), ('c4. El orden, por cada Pokémon', order()),
                      ('d. Caja Caídos: se ven, no salen', fallen()), ('e. Sin vidas: pasa a modo Normal', no_lives())])
    if MISSING: print('letters the font lacks:', MISSING)
