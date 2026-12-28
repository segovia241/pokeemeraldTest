#!/usr/bin/env python3
"""Sketches: the Wonder Trade played alone (docs/prodigioso.md) and the Mystery Gift without a link. For the trade: choosing what is sent,
confirming, the search for a partner, the partner found, where the trade's own scene goes (the other agent's, over the evolution's room) and the
card of what came. For the gift: the delivery man in the Pokemon Center (and the main menu's entry as the other way in), the gifts waiting, a
code typed on our keyboard, the gift's card (bags and tokens; a Pokemon), and nothing left.
The look is the challenge screens' (challenge_mock.py): Noom's sky-blue ground, leaning plates, the common bar. Four panels are captures of the
game drawn over: the Center (previews/mapa/centro_con_tienda_real.png), the main menu (previews/menu_principal/menu_bw2_preview.png), the
keyboard (previews/menu/nombre_real_letras.png) and the evolution's room (previews/menu/evolucion_real.png).
Run from the project's root; writes previews/menu/prodigioso_regalo_boceto.png. Sketches only; example data."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, 'tools/kuronia'); sys.path.insert(0, 'tools/kuronia/bw_people')
import ui_kit
from ui_kit import *
import dex_pages_designs as D
from dex_pages_designs import P, GOLD, SOFTW, NONE, ground, strip, plate
import challenge_mock as CH
import training_screen as TR
import bw_people as BW
L = D.L
GOOD, LOST, AWAY = CH.GOOD, CH.LOST, CH.AWAY
KD = (8, 10, 18)

def lines(im, x, y, words, col=W, f='small', limit=None, pitch=11):
    for i, a in enumerate(words): t(im, x, y + i * pitch, a, col, f, limit=limit)
def small(n): g = icon(n).resize((24, 24), 0); return g.crop(g.getbbox())
def hexframe(im, x, y, g=None, on=False, word=None):
    """the Pokedex's six-sided frame, 32x23, with a picture kept inside it"""
    d = ImageDraw.Draw(im); h = L.hexa(x, y); d.polygon(h, fill=P['lit'] if on else P['cell'])
    if g is not None: im.alpha_composite(g, (x + 16 - g.width // 2, y + 11 - g.height // 2))
    if word: t(im, x + 16, y + 5, word, NONE, at='c')
    ImageDraw.Draw(im).line(h + [h[0]], fill=GOLD if on else P['edge'])
def band(im, words, y0=116, y1=160):
    """the map's band: black, the map seen through it, two white lines; two lines of the narrow font. Over a menu it ends where the bar begins"""
    a = np.asarray(im).copy().astype(float); a[y0:y1, :, :3] = a[y0:y1, :, :3] * (3 / 16 if y1 == 160 else 0) + np.array(KD); im = Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA'); d = ImageDraw.Draw(im)
    d.line((0, y0 + 2, 239, y0 + 2), fill=W); d.line((0, y1 - 3, 239, y1 - 3), fill=W); lines(im, 16, y0 + 5, words, f='narrow', limit=216, pitch=16); return im
def bag(kind, cut=50):
    g = Image.fromarray(TR.bag(kind), 'RGBA').crop((0, 0, 32, cut)); return g.crop(g.getbbox())
def fit(g, w, h):
    """a picture made to fit a box, by whole halves only"""
    while g.width > w or g.height > h: g = g.resize((max(1, g.width // 2), max(1, g.height // 2)), 0)
    return g
def person(kind, frame=0): return Image.fromarray(BW.cuadros(kind)[frame], 'RGBA')

# ---------------------------------------------------------------- the Wonder Trade
TEAM = [('mudkip', 'Mudkip', 14, None), ('zigzagoon', 'Zigzagoon', 11, None), ('taillow', 'Taillow', 12, None),
        ('egg', 'Huevo', None, 'Los huevos no'), ('ralts', 'Ralts', 9, None), ('wurmple', 'Wurmple', 5, None)]
def choose(on=0, left='Hoy quedan 2', dimmed=False):
    """what is sent: the team, two across; whoever cannot go is put out and says why"""
    im = ground(); strip(im, title='Intercambio Prodigioso')
    for i, (mon, name, lv, why) in enumerate(TEAM):
        x, y = 4 + i % 2 * 118, 19 + i // 2 * 30; lit = i == on and not dimmed
        plate(im, x + 14, y + 1, 23, lit, x + 114); g = small(mon) if mon != 'egg' else None
        if why or dimmed: g = CH.grey(small('zigzagoon' if mon == 'egg' else mon), .8) if mon != 'egg' else None
        hexframe(im, x, y, g, lit, '?' if mon == 'egg' else None)
        t(im, x + 37, y + 1, name, NONE if why or dimmed else W if lit else P['name'], limit=74)
        t(im, x + 37, y + 11, why or 'Nv. %d' % lv, LOST if why else NONE if dimmed else P['num_on'] if lit else SOFTW, limit=74)
    plate(im, 4, 112, 28, False, 236); lines(im, 14, 114, ['Lo que envíes no vuelve. Recibes uno al azar,', 'de su mismo nivel, de otro entrenador.'], SOFTW, limit=220)
    bar(im, (('SELECT', 'Cajas'), ('B', 'Atrás')), left=left); return im
def confirm():
    """the one chosen, and the question with Black 2's buttons"""
    im = ground(); strip(im, title='Intercambio Prodigioso'); D.left(im, 'mudkip', 258, 'Mudkip', ['water'])
    x = 100; plate(im, x, 18, 14, False, 236); t(im, x + 10, 19, '¿Enviar a Mudkip?', P['num_on']); t(im, 230, 19, 'Nv. 14', W, at='r')
    plate(im, x - 2, 36, 50, False, 236); lines(im, x + 6, 38, ['Se va para siempre, con', 'el objeto que lleve.', 'Lleva: Baya Aranja', 'Llegará otro de nivel 14.'], limit=128)
    t(im, x + 6, 60, 'Lleva: Baya Aranja', P['num_on'])
    button(im, 160, 104, 80, 20, 'Enviar', True); button(im, 160, 124, 80, 20, 'No enviar', False)
    bar(im, left='Hoy quedan 2'); return im
def link(im, y, a, b, k=None, found=False):
    """the two ends and the dotted line between them; a ball of light on its way (no reference: drawn anew)"""
    d = ImageDraw.Draw(im)
    for x in range(64, 178, 6): d.rectangle((x, y + 10, x + 2, y + 11), fill=GOLD if found else P['edge'])
    if k is not None:
        x = 64 + k; d.ellipse((x - 4, y + 6, x + 4, y + 14), fill=(200, 240, 255), outline=W); d.ellipse((x - 7, y + 3, x + 7, y + 17), outline=(150, 205, 255))
    hexframe(im, 26, y, a, True); hexframe(im, 182, y, b, found, None if b is not None else '?')
def searching():
    im = ground(); strip(im, title='Intercambio Prodigioso'); link(im, 40, small('mudkip'), None, k=58)
    t(im, 42, 66, 'Mudkip', W, at='c'); t(im, 42, 77, 'Nv. 14', SOFTW, at='c'); t(im, 198, 66, '???', NONE, at='c')
    plate(im, 30, 100, 18, False, 210); t(im, 120, 103, 'Buscando compañero...', W, at='c')
    bar(im); return im
def found():
    """the partner: a name and a place out of two lists. What comes is not said yet: the trade's scene shows it"""
    im = ground(); strip(im, title='Intercambio Prodigioso'); g = person('LASS'); link(im, 40, small('mudkip'), g.crop(g.getbbox()).crop((0, 0, 20, 21)) if False else None, found=True)
    im.alpha_composite(g, (182, 34)); t(im, 42, 66, 'Mudkip', W, at='c'); t(im, 42, 77, 'Nv. 14', SOFTW, at='c')
    t(im, 198, 66, 'Aiko', W, at='c'); t(im, 198, 77, 'Kanto', SOFTW, at='c')
    plate(im, 30, 96, 30, True, 210); t(im, 120, 98, '¡Compañero encontrado!', P['num_on'], at='c'); t(im, 120, 110, 'Aiko, de Ciudad Azulona', W, at='c', limit=170)
    bar(im, ()); return im
def scene():
    """where the trade's own scene goes: the other agent's, over the evolution's room. A capture of that room, its band written anew"""
    im = Image.open('previews/menu/evolucion_real.png').convert('RGBA').crop((488, 0, 968, 320)).resize((240, 160), 0); d = ImageDraw.Draw(im)
    d.rectangle((0, 120, 239, 156), fill=(8, 16, 28)); lines(im, 12, 124, ['¡Adiós, Mudkip!', 'Aiko te envía a Ralts.'], f='narrow', limit=216, pitch=16)
    d.rectangle((0, 0, 239, 13), fill=(8, 10, 18)); t(im, 120, 1, 'Aquí va la escena del intercambio', P['num_on'], at='c'); return im
def got():
    """what came: the Pokedex's left side with the picture, and what a trade tells of it"""
    im = ground(); strip(im, title='¡Llegó Ralts!'); D.left(im, 'ralts', 280, 'Ralts', ['psychic', 'fairy'])
    R = [('Nivel', '14'), ('Entrenador', 'Aiko'), ('Viene de', 'Ciudad Azulona'), ('Lleva', 'Baya Zidra'), ('Habilidad', 'Rastro'), ('Naturaleza', 'Modesta')]
    for i, (a, b_) in enumerate(R):
        y = 18 + i * 17; x = D.rowx(y, 14); plate(im, x, y, 14, False, 236); t(im, x + 9, y + 1, a, SOFTW); t(im, 230, y + 1, b_, W, at='r', limit=228 - x - 60)
    y = 18 + 6 * 17; x = D.rowx(y, 14); plate(im, x, y, 14, True, 236); t(im, x + 9, y + 1, 'Sabe un movimiento huevo', P['num_on'], limit=226 - x)
    bar(im, (('A', 'Datos'), ('B', 'Atrás')), left='Hoy queda 1'); return im
def none_left():
    """the odd states: no trades left today (and, in a challenge mode, closed), said on the map's band over the screen put out"""
    im = choose(on=0, left='Hoy quedan 0', dimmed=True); return band(im, ['Hoy ya hiciste tus tres intercambios.', 'Vuelve mañana.'], 104, 144)

# ---------------------------------------------------------------- the Mystery Gift
CENTER = 'previews/mapa/centro_con_tienda_real.png'
def center():
    """the way in proposed: a delivery man by the Center's counter. A capture of our Center with him added and the map's band and menu drawn"""
    im = Image.open(CENTER).convert('RGBA').crop((0, 0, 720, 480)).resize((240, 160), 0); im.alpha_composite(person('MYSTERY_GIFT_MAN'), (144, 62))
    im = band(im, ['¡Reparto para ti! Tengo 2 regalos.', '¿Qué hacemos?'])
    for i, a in enumerate(('Recoger regalos', 'Escribir código', 'Salir')): button(im, 4, 8 + i * 18, 96, 18, a, i == 0)
    return im
def main_menu():
    """the other way in: a fourth entry on the main menu. A capture of our menu; the new entry is the last button copied down and written anew"""
    im = Image.open('previews/menu_principal/menu_bw2_preview.png').convert('RGBA').crop((8, 8, 728, 488)).resize((240, 160), 0); a = np.asarray(im).copy()
    y0, y1, pitch = 104, 126, 21; a[y0 + pitch:y1 + pitch, 12:234] = a[y0:y1, 12:234]; cl = a[y0 + pitch + 5:y1 + pitch - 5, 110:111].copy(); a[y0 + pitch + 5:y1 + pitch - 5, 24:110] = cl
    a[21:35, 47:94] = a[28, 96]; im = Image.fromarray(a, 'RGBA').copy(); m.text(im, 50, 20, 'NOOM', 'narrow', (88, 150, 232), INK); m.text(im, 27, y0 + pitch + 4, 'MYSTERY GIFT', 'narrow', W, INK); return im
GIFTS = [('bag', 20, 'Premio de la Medalla Piedra', 'Historia'), ('mon', 'beldum', 'Aniversario de Kuronia', 'Fecha'), ('item', 'rare_candy', 'Gracias por jugar', 'Código')]
def gift_pic(kind, what, w=28, h=21):
    if kind == 'mon': return small(what)
    if kind == 'bag': g = Image.fromarray(TR.bag(what), 'RGBA').crop((0, 10, 32, 48)); g = g.crop(g.getbbox()); return g.resize((g.width // 2, g.height // 2), 0)
    g = item(what); return fit(g.crop(g.getbbox()), w, h)
def gifts(on=0, taken=(), empty=False):
    """the gifts waiting, each with where it comes from; those already taken stay, put out"""
    im = ground(); strip(im, title='Regalo Misterioso')
    for i, (kind, what, name, src) in enumerate(GIFTS):
        y = 18 + i * 27; done = empty or i in taken; lit = i == on and not empty
        plate(im, 20, y + 2, 21, lit, 236); g = gift_pic(kind, what); hexframe(im, 4, y, CH.grey(g, .8) if done else g, lit)
        t(im, 44, y + 5, name, NONE if done else W if lit else P['name'], limit=136); t(im, 230, y + 5, 'Recibido' if done else src, NONE if done else P['num_on'] if lit else SOFTW, at='r')
    if empty: plate(im, 4, 106, 30, False, 236); lines(im, 14, 109, ['Ya no quedan regalos. Llegan más con la historia,', 'en fechas señaladas y con códigos.'], W, limit=220)
    else: plate(im, 4, 112, 26, False, 236); lines(im, 14, 113, ['Tres sacos de entreno M y un Saco Relax.', 'Van a tus sacos guardados.'], SOFTW, limit=220)
    bar(im, (('A', 'Recoger'), ('B', 'Atrás')) if not empty else (('B', 'Atrás'),)); return im
def code():
    """our keyboard as it is in the game (the capture's first frame), with the code's own head: eleven letters, the delivery man on the banner"""
    im = Image.open('previews/menu/nombre_real_letras.png').convert('RGBA').crop((4, 4, 724, 484)).resize((240, 160), 0); a = np.asarray(im).copy()
    a[1:34, 97:239] = a[20:21, 97:239].mean(axis=0).astype(np.uint8) * 0 + np.array((9, 24, 40, 255), np.uint8); a[6:28, 26:64] = a[8, 20]; im = Image.fromarray(a, 'RGBA').copy(); d = ImageDraw.Draw(im)
    g = person('MYSTERY_GIFT_MAN'); im.alpha_composite(g, (30, 0)); t(im, 100, 3, 'Escribe el código:', (150, 190, 200)); t(im, 236, 3, '7/11', (120, 160, 175), at='r')
    for i in range(11):
        x = 100 + i * 12; d.line((x, 30, x + 8, 30), fill=(200, 240, 240) if i == 7 else (40, 100, 120), width=2)
        if i < 7: t(im, x + 1, 16, 'KURONIA'[i], W)
    return im
def card_bags():
    """a gift's card: what it is, who sends it and where it went. Bags and tokens"""
    im = ground(); strip(im, title='Regalo Misterioso'); d = ImageDraw.Draw(im)
    plate(im, 4, 18, 16, True, 236); t(im, 16, 20, 'Premio de la Medalla Piedra', P['num_on'], limit=210)
    plate(im, 4, 38, 62, False, 236)
    for i, (k, n, a) in enumerate(((5, 3, 'Saco Ataque M'), (20, 1, 'Saco Relax'), (22, 1, 'Saco de fichas M'))):
        X = 46 + i * 74; g = bag(k); im.alpha_composite(g, (X - 8 - g.width // 2, 41)); t(im, X + 6, 74, '×%d' % n, W); t(im, X, 88, a, SOFTW, at='c', limit=72)
    plate(im, 4, 104, 37, False, 236); lines(im, 14, 106, ['', 'Para que tu equipo siga creciendo.', 'Guardado en tus sacos de entreno.'], limit=220)
    t(im, 14, 106, 'De: Liga Pokémon de Hoenn', P['num_on'])
    bar(im, (('A', 'Siguiente'), ('B', 'Atrás'))); return im
def card_mon():
    """a gift's card for a Pokemon: the Pokedex's left side, and what a gift tells of it"""
    im = ground(); strip(im, title='Regalo Misterioso'); D.left(im, 'beldum', 374, 'Beldum', ['steel', 'psychic'])
    R = [('Aniversario de Kuronia', None), ('Nivel', '5'), ('Lleva', 'Caramelo Raro'), ('Entrenador', 'Kuronia')]
    for i, (a, b_) in enumerate(R):
        y = 18 + i * 17; x = D.rowx(y, 14); plate(im, x, y, 14, i == 0, 236); t(im, x + 9, y + 1, a, P['num_on'] if i == 0 else SOFTW, limit=226 - x if i == 0 else None)
        if b_: t(im, 230, y + 1, b_, W, at='r')
    x = D.rowx(87, 24); plate(im, x, 87, 24, False, 236); lines(im, x + 9, 88, ['Equipo lleno: va a la caja 1.', '¿Ponerle un mote?'], limit=226 - x)
    button(im, 200, 112, 40, 16, 'Sí', True); button(im, 200, 128, 40, 16, 'No', False)
    bar(im); return im
def wrong():
    """the odd states of a code: wrong, or used already, said on the map's band when the keyboard closes"""
    im = Image.open(CENTER).convert('RGBA').crop((0, 0, 720, 480)).resize((240, 160), 0); im.alpha_composite(person('MYSTERY_GIFT_MAN'), (144, 62))
    return band(im, ['Ese código ya lo usaste.', 'Prueba con otro.'])

if __name__ == '__main__':
    CH.fondo(CH.FONDO)
    sheet('prodigioso_regalo', [('P1. Prodigioso: qué envías', choose()), ('P2. Confirmar', confirm()),
                                ('P3. Buscando compañero', searching()), ('P4. Compañero encontrado', found()),
                                ('P5. El intercambio (su escena)', scene()), ('P6. Lo recibido', got()),
                                ('P7. Sin intercambios hoy', none_left()), ('R1. Regalo: repartidor del Centro', center()),
                                ('R1b. Otra entrada: menú principal', main_menu()), ('R2. Regalos que esperan', gifts()),
                                ('R3. Escribir un código', code()), ('R4. Tarjeta: sacos y fichas', card_bags()),
                                ('R5. Tarjeta: un Pokémon', card_mon()), ('R6. Ya no quedan regalos', gifts(empty=True)),
                                ('R7. Código usado o desconocido', wrong())], z=2)
    if MISSING: print('letters the font lacks:', MISSING)
