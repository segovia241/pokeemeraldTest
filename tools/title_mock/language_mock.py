#!/usr/bin/env python3
"""Sketches: the screen that asks for the language when the game starts (src/kuronia_lang.c). Today's (a capture of the game,
previews/menu/idioma_real.png, from tools/kuronia/eventos/ui_fotos.py idioma) and four other ways, each a whole screen: two large plates
with a drawn flag, the leaning list of the challenge modes with a sample at its side, cards side by side that speak their language, and
one line over the title's sky. The game has no language yet when it asks: every word on the screen is in the language under the cursor.
Run from the project's root; writes previews/menu/idioma_boceto.png. Sketches only; the flags and the globe are drawn here, from memory."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui_kit
from ui_kit import *
import challenge_mock as C
from challenge_mock import P, GOLD, SOFTW, NONE, ground, strip, plate, fondo, lines

# what each language says, in its own tongue: name, heading, the key's action, a sample of the game's text, the line under it
LANGS = [dict(code='EN', name='English', head='Language', pick='Choose', flag='uk',
              sample=['Hello! Welcome to the', 'world of Pokémon!'], note='Change it later in Options.'),
         dict(code='ES', name='Español', head='Idioma', pick='Elegir', flag='es',
              sample=['¡Hola! ¡Te doy la bienvenida', 'al mundo de los Pokémon!'], note='Cámbialo en Opciones.')]
MORE = ['Français', 'Italiano', 'Deutsch', 'Português']        # not in the game: only to show where a third and a fourth would go
RED, NAVY, GOLDF = (200, 40, 48), (28, 44, 120), (248, 200, 40)

def flag(im, x, y, kind, w=30, h=20):
    """a flag drawn here, w x h with a dark edge: the United Kingdom's or Spain's. No reference art: lines and bands only"""
    f = Image.new('RGBA', (w, h), NAVY + (255,)); d = ImageDraw.Draw(f)
    if kind == 'uk':
        big_ = w >= 40; c = 3 if big_ else 2
        for wd, col in ((5, W), (1, RED)) if big_ else ((2, W),): d.line((0, 0, w - 1, h - 1), fill=col, width=wd); d.line((0, h - 1, w - 1, 0), fill=col, width=wd)
        d.rectangle((w // 2 - c, 0, w // 2 + c - 1, h), fill=W); d.rectangle((0, h // 2 - c, w, h // 2 + c - 1), fill=W)
        d.rectangle((w // 2 - c + 1, 0, w // 2 + c - 2, h), fill=RED); d.rectangle((0, h // 2 - c + 1, w, h // 2 + c - 2), fill=RED)
    else:
        d.rectangle((0, 0, w, h), fill=RED); d.rectangle((0, h // 4, w, h - h // 4 - 1), fill=GOLDF); d.rectangle((w // 4, h // 2 - 2, w // 4 + 2, h // 2 + 1), fill=(170, 60, 40))
    im.alpha_composite(f, (x, y)); ImageDraw.Draw(im).rectangle((x - 1, y - 1, x + w, y + h), outline=(8, 8, 16))
def globe(im, x, y, r=7, col=W):
    """a globe as lines: its outline, the equator and two meridians"""
    d = ImageDraw.Draw(im); d.ellipse((x - r, y - r, x + r, y + r), outline=col); d.line((x - r, y, x + r, y), fill=col); d.ellipse((x - r // 2, y - r, x + r // 2, y + r), outline=col); d.line((x, y - r, x, y + r), fill=col)
    d.arc((x - r + 1, y - r - 3, x + r - 1, y - 1), 20, 160, fill=col); d.arc((x - r + 1, y + 1, x + r - 1, y + r + 3), 200, 340, fill=col)
def foot(im, on): bar(im, (('A', LANGS[on]['pick']),))       # nothing lies behind this screen: no B. The word follows the cursor
def head(im, on): strip(im, title=LANGS[on]['head']); globe(im, 8, 7, 5, P['num_on'])
def arrow(d, x, y, way, col):
    d.polygon([(x, y), (x + 4 * way, y - 4), (x + 4 * way, y + 4)], fill=col)

# --- 1. two large plates, each with its flag ---
def big(on=1):
    im = ground(); head(im, on); d = ImageDraw.Draw(im)
    for i, l in enumerate(LANGS):
        x = 12 + i * 114; lit = i == on; q = [(x + 8, 26), (x + 108, 26), (x + 100, 118), (x, 118)]
        d.polygon(q, fill=P['lit'] if lit else P['plate']); d.line(q + [q[0]], fill=P['lit_e'] if lit else P['edge'])
        if lit: d.line([(x + 9, 28), (x + 105, 28)], fill=P['lit_e'])
        flag(im, x + 24, 40, l['flag'], 60, 40); t(im, x + 54, 90, l['name'], W if lit else P['name'], 'normal', at='c', limit=84)
    t(im, 120, 126, LANGS[on]['note'], W, at='c', limit=228); foot(im, on); return im

# --- 2. the leaning list, as the challenge modes', with what the chosen one sounds like at its side ---
def column(on=1, extra=0):
    im = ground(); head(im, on); names = [l['name'] for l in LANGS] + MORE[:extra]
    for i, a in enumerate(names):
        y = 22 + i * 26; plate(im, 4, y, 21, i == on, 100); col = W if i == on else P['name'] if i < len(LANGS) else NONE; t(im, 16, y + 4, a, col, limit=78)
    l = LANGS[on]; plate(im, 106, 22, 114, False, 236); flag(im, 118, 28, l['flag'], 18, 12); t(im, 142, 26, l['name'], P['num_on'], 'narrow'); ImageDraw.Draw(im).line((113, 44, 230, 44), fill=P['edge'])
    lines(im, 115, 48, l['sample'], limit=118); t(im, 115, 122, l['note'], SOFTW, limit=118)
    foot(im, on); return im

# --- 3. cards side by side: each one speaks its language ---
def cards(on=1):
    im = ground(); head(im, on); d = ImageDraw.Draw(im)
    for i, l in enumerate(LANGS):
        x = 5 + i * 117; lit = i == on; d.rectangle((x, 20, x + 112, 136), fill=P['lit'] if lit else P['plate'], outline=P['lit_e'] if lit else P['edge'])
        d.rectangle((x + 1, 21, x + 111, 38), fill=P['cell']); d.line((x + 1, 39, x + 111, 39), fill=P['lit_e'] if lit else P['edge'])
        t(im, x + 7, 23, l['name'], P['num_on'] if lit else P['name'], 'narrow'); t(im, x + 106, 24, l['code'], P['num_on'] if lit else NONE, at='r')
        words = {'EN': ['Hello! Welcome', 'to the world of', 'Pokémon!'], 'ES': ['¡Hola! ¡Te doy la', 'bienvenida al mundo', 'de los Pokémon!']}[l['code']]
        lines(im, x + 7, 46, words, W if lit else NONE, limit=100, pitch=13)
        d.line((x + 6, 92, x + 106, 92), fill=P['edge']); menu_words = {'EN': ['Pokémon · Bag', 'Save · Options'], 'ES': ['Pokémon · Mochila', 'Guardar · Opciones']}[l['code']]
        lines(im, x + 7, 97, menu_words, SOFTW if lit else NONE, limit=100, pitch=13)
        if lit: d.rectangle((x - 1, 19, x + 113, 137), outline=P['lit_e'])
    foot(im, on); return im

# --- 4. one line over the title's sky: nothing else on the screen ---
SKY = 'previews/menu/idioma_fondo_titulo.png'       # a capture of the game, kept by ui_fotos.py idioma
def sky():
    a = np.asarray(Image.open(SKY).convert('RGB')).astype(float); k = np.linspace(0, 1, 64)[:, None, None]       # the logo's edge was coming in at the right:
    a[42:106, 196:] = a[41:42, 196:] * (1 - k) + a[106:107, 196:] * k; return Image.fromarray(a.astype('uint8')).convert('RGBA')     # those rows are filled from the sky above and below them
def minimal(on=1, total=None):
    im = sky(); a = np.asarray(im).copy().astype(float); a[96:132, :, :3] = a[96:132, :, :3] * 3 / 16 + np.array((8, 8, 16)) * 13 / 16      # the map's band: black, a fifth of what is behind shows through
    im = Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA'); d = ImageDraw.Draw(im); d.line((0, 98, 239, 98), fill=W); d.line((0, 129, 239, 129), fill=W)
    l = LANGS[on]; t(im, 120, 100, l['head'], (150, 205, 255), at='c'); t(im, 120, 111, l['name'], W, 'normal', at='c', limit=120)
    arrow(d, 62, 119, 1, W); arrow(d, 177, 119, -1, W); n = total or len(LANGS)
    for i in range(n): x = 120 - (n - 1) * 4 + i * 8; d.rectangle((x - 1, 135, x + 1, 137), fill=W if i == on else (70, 100, 140))
    bar(im, (('A', l['pick']),)); return im

def today(k=0): return Image.open('previews/menu/idioma_real.png').convert('RGBA').crop((k % 2 * 728, 38 + k // 2 * 520, k % 2 * 728 + 720, 518 + k // 2 * 520)).resize((240, 160), 0)

if __name__ == '__main__':
    fondo(C.FONDO)
    sheet('idioma', [('Hoy (captura real)', today(0)), ('1. Placas grandes con bandera', big(1)),
                     ('2. Lista inclinada + muestra', column(1)), ('3. Tarjetas que hablan su idioma', cards(1)),
                     ('4. Una línea sobre el título', minimal(1)), ('2 con el cursor en English', column(0)),
                     ('2 con cuatro idiomas', column(1, 2)), ('4 con seis idiomas', minimal(1, 6))], z=2)
    if MISSING: print('letters the font lacks:', MISSING)
