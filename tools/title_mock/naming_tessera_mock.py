#!/usr/bin/env python3
"""Sketch: the text entry as Tessera's (addons/tessera_pokebw2/screens/name_input), brought to 240x160 with Tessera's own art.

Tessera's scene is 640x360 with every piece at twice its size, so its true size is 320x180: a head of 36, five rows of keys of 24 and a
foot of 24. Here the head and the foot keep their size and each key loses four lines of its middle (16x20), which is the only cut: 36 +
100 + 24 = 160. The widths are Tessera's, for its thirteen keys already measure 208.

The sheet: Tessera's screen redrawn from its scene (with its fonts), ours as it is in the ROM today, and the proposal in six states.
Run from the project's root; writes previews/menu/motes_tessera_boceto.png. Example data; the pictures of Pokemon are this game's icons."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui_kit
from ui_kit import *

ART = TESSERA + 'art/bw2/ui/name_input/'
FONTS = TESSERA + 'fonts/'
G = lambda n: Image.open(ART + n + '.png').convert('RGBA')
BG, KEY, KEY_LIT, BTN, BTN_LIT, BAR, ARROW, PC = (G(n) for n in ('background', 'key', 'key_lit', 'button', 'button_lit', 'name_bar', 'enter_arrow', 'icon_box'))
CUR = (G('cursor_left'), G('cursor_right')); FRAME = {'grid': G('frame_grid'), 'qwerty': G('frame_qwerty')}
TEXT, SHADE, LABEL = (246, 246, 246), (123, 123, 123), (205, 238, 230)       # the theme's: letters, their shadow, the buttons' letters

# Tessera's pages (addons/tessera_runtime/screens/name_input/pages, bw2_symbols.tres). The symbols are what this game's font has of them.
UPPER = ('ABCDEFGHIJ ,.', "KLMNÑOPQRS '-", 'TUVWXYZ    ¿?', 'ÁÉÍÓÚÜ     ¡!', '0123456789   ')
LOWER = ('abcdefghij ,.', "klmnñopqrs '-", 'tuvwxyz    ¿?', 'áéíóúü     ¡!', '0123456789   ')
SYMBOLS = (',.:;!?¡¿ ♂♀  ', '“”‘’()…·~    ', '%+-×/=&<>    ', 'ºª¥          ', '             ')
SYMBOLS_TESSERA = (',.:;!?¡¿ ♂♀  ', '“”‘’()«»\'"   ', '…·~#%+-*/=&@ ', '♠♣♥♦★○□△◇♪$  ', '_<>[]        ')
QWERTY = (('qwertyuiop', 'asdfghjkl', 'zxcvbnmñ'), ('QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNMÑ'))
TABS = ('ABC', 'abc', '!?…', 'qwe')
CODE["'"], CODE['←'] = 0xB4, 0x7B      # charmap.txt writes them '\\'' and LEFT_ARROW, which ui_kit's reading skips

# --- the adaptation, 240x160 ---------------------------------------------------------------------------------------------------------
KX, KY, KW, KH, FOOT = 16, 36, 16, 20, 136
def short(im, cut=4):
    """a piece of 24 lines without `cut` of its middle"""
    h = im.height; o = Image.new('RGBA', (im.width, h - cut)); o.alpha_composite(im.crop((0, 0, im.width, h // 2 - cut // 2)), (0, 0)); o.alpha_composite(im.crop((0, h // 2 + cut // 2, im.width, h)), (0, h // 2 - cut // 2)); return o
def patch(src, w):
    """the button stretched as its NinePatchRect does: four columns kept at each side"""
    o = Image.new('RGBA', (w, src.height)); o.alpha_composite(src.crop((4, 0, 5, src.height)).resize((w - 8, src.height), 0), (4, 0)); o.alpha_composite(src.crop((0, 0, 4, src.height)), (0, 0)); o.alpha_composite(src.crop((52, 0, 56, src.height)), (w - 4, 0)); return o
def word(im, cx, y, w, f='normal', col=TEXT, sh=SHADE):
    x = cx - (m.width(w, f) - 1) // 2; m.text(im, x, y, w, f, col, sh)
def key(im, x, y, ch, lit=False, tall=False):
    im.alpha_composite((KEY_LIT if lit else KEY) if tall else short(KEY_LIT if lit else KEY), (x, y))
    if ch != ' ': word(im, x + 7, y + (4 if tall else 2), ch)
def button(im, x, w, label, lit=False, y=FOOT, f='narrow', arrow=False):
    near = arrow and w < 56       # the qwerty board's OK: 40 wide, its arrow nearer the edge, as its scene has it
    im.alpha_composite(patch(BTN_LIT if lit else BTN, w), (x, y))
    if m.width(label, f) - 1 > w - 6: print('BUTTON TOO NARROW by', m.width(label, f) - 1 - (w - 6), ':', label)
    word(im, x + (w - 1) // 2 - (5 if near else 0), y + 4, label, f, LABEL if not lit else TEXT, None if not lit else SHADE)
    if arrow: im.alpha_composite(ARROW, (x + w - (15 if near else 18), y + 8))
def cursor(im, x, y, w, h, frame=2):
    """Tessera's two brackets, at the sides of what is chosen: 32 lines made for a key of 24, so a key of 20 takes four from their middle"""
    for i, sheet_ in enumerate(CUR):
        g = sheet_.crop((frame * 32, 0, frame * 32 + 32, 32))
        if h < 24: g = short(g, 24 - h)
        px, py = (x + 7 - 16, y + h // 2 - 3 - g.height // 2) if i == 0 else (x + w - 7 - 16, y + h // 2 - 3 - g.height // 2)
        box = (max(0, -px), max(0, -py), min(32, 240 - px), min(g.height, 160 - py)); im.alpha_composite(g.crop(box), (px + box[0], py + box[1]))
def head(im, prompt, text, limit, picture, slots=None, pitch=14):
    """The banner's picture, the prompt and what is written: a bar per letter up to ten (Tessera's max_slots), or a line of bars with the
    count at the right. `slots` forces one or the other; `pitch` is the bars' step (14 is Tessera's)."""
    im.alpha_composite(picture, (30, 0)); slots = limit <= 10 if slots is None else slots; room = 136 if slots else 136 - m.width('%d/%d' % (len(text), limit), 'small') - 4
    f = 'normal' if m.width(prompt, 'normal') - 1 <= room else 'small'
    if m.width(prompt, f) - 1 > room: print('PROMPT TOO WIDE by', m.width(prompt, f) - 1 - room, ':', prompt)
    m.text(im, 100, -1, prompt, f, TEXT, SHADE)
    if slots:
        if limit * pitch > 142: print('SLOTS TOO WIDE:', limit, 'x', pitch, '=', limit * pitch, '> 142')
        x0 = 168 - limit * pitch // 2
        for i in range(limit):
            b = BAR.crop((48, 0, 64, 8)) if i == len(text) else BAR.crop((0, 0, 16, 8))
            if pitch < 14: b = Image.alpha_composite(Image.new('RGBA', (16, 8)), b); q = Image.new('RGBA', (pitch, 8)); q.alpha_composite(b.crop((0, 0, pitch // 2, 8)), (0, 0)); q.alpha_composite(b.crop((16 - (pitch - pitch // 2), 0, 16, 8)), (pitch // 2, 0)); b = q
            im.alpha_composite(b, (x0 + i * pitch - (1 if pitch == 14 else 0), 25))
            if i < len(text) and text[i] != ' ': word(im, x0 + i * pitch + pitch // 2 - (0 if pitch == 14 else 1), 11, text[i])
    else:
        t(im, 236, 0, '%d/%d' % (len(text), limit), LABEL, 'small', 'r')
        for i in range(8): im.alpha_composite(BAR.crop((0, 0, 16, 8)), (100 + i * 16, 25))
        x = m.text(im, 101, 11, text, 'normal', TEXT, SHADE) if text else 101
        if len(text) < limit: im.alpha_composite(BAR.crop((48, 0, 64, 8)), (x - 1, 25))
def foot(im, page, on=None, tabs=4):
    for i in range(tabs): button(im, KX + i * 24, 24, TABS[i], i == page, f='small')
    button(im, 112, 56, 'BORRAR', on == 'delete'); button(im, 168, 56, 'OK', on == 'ok', arrow=True)
    if on in ('delete', 'ok'): cursor(im, 112 if on == 'delete' else 168, FOOT, 56, 24)
    elif isinstance(on, int): cursor(im, KX + on * 24, FOOT, 24, 24)
def screen(rows, page, prompt, text, limit, picture, at=(0, 0), tabs=4, **k):
    im = BG.crop((0, 0, 240, 160)); f = FRAME['grid']; im.alpha_composite(f.crop((0, 0, 238, 52)), (1, 46)); im.alpha_composite(f.crop((0, 72, 238, 124)), (1, 98))
    head(im, prompt, text, limit, picture, **k)
    for r, line in enumerate(rows):
        for c_, ch in enumerate(line): key(im, KX + c_ * KW, KY + r * KH, ch, at == (r, c_))
    foot(im, page, at if not isinstance(at, tuple) else None, tabs)
    if isinstance(at, tuple): cursor(im, KX + at[1] * KW, KY + at[0] * KH, KW, KH)
    return im
def qwerty(prompt, text, limit, picture, shift=False, at=(1, 3)):
    """Tessera's fourth page, its own board: three rows of whole keys (24 lines: here they fit), Delete and OK at the right, shift and space"""
    im = BG.crop((0, 0, 240, 160)); im.alpha_composite(FRAME['qwerty'], (1, 50)); head(im, prompt, text, limit, picture)
    for r, line in enumerate(QWERTY[shift]):
        for c_, ch in enumerate(line): key(im, 32 + r * 8 + c_ * 16, 40 + r * 32, ch, at == (r, c_), tall=True)
    button(im, 192, 32, '←', y=40, f='normal'); button(im, 184, 40, 'OK', y=72, arrow=True); button(im, 16, 32, 'MAYÚS', shift, y=104, f='small'); button(im, 176, 32, 'MAYÚS', shift, y=104, f='small')
    for i in range(4): button(im, KX + i * 24, 24, TABS[i], i == 3, f='small')
    button(im, 112, 96, 'ESPACIO'); cursor(im, 32 + at[0] * 8 + at[1] * 16, 40 + at[0] * 32, 16, 24); return im

# --- Tessera's own screen, from its scene, at the scene's 640x360 --------------------------------------------------------------------
def tessera(prompt, text, limit, mon, at=(1, 4)):
    im = BG.resize((640, 360), 0); d = ImageDraw.Draw(im); d.fontmode = '1'; F = ImageFont.truetype(FONTS + 'power_clear.ttf', 26); N = ImageFont.truetype(FONTS + 'power_green_narrow.ttf', 24)
    def put(g, x, y): im.alpha_composite(g.resize((g.width * 2, g.height * 2), 0), (x, y))
    def say(cx, cy, w, f=F, col=TEXT, sh=SHADE, left=False):
        b = d.textbbox((0, 0), w, font=f); x = cx if left else cx - (b[2] + b[0]) // 2; y = cy - (f.getmetrics()[0] + f.getmetrics()[1]) // 2
        if sh: d.text((x + 2, y + 2), w, font=f, fill=sh)
        d.text((x, y), w, font=f, fill=col)
    put(mon, 60, 0); say(200, 15, prompt, left=True); x0 = 192 + (256 - limit * 28) // 2
    for i in range(limit):
        put(BAR.crop((48, 0, 64, 8)) if i == len(text) else BAR.crop((0, 0, 16, 8)), x0 + i * 28, 50)
        if i < len(text): say(x0 + i * 28 + 16, 39, text[i])
    put(FRAME['grid'], 82, 92)
    for r, line in enumerate(LOWER):
        for c_, ch in enumerate(line):
            put(KEY_LIT if at == (r, c_) else KEY, 112 + c_ * 32, 72 + r * 48)
            if ch != ' ': say(112 + c_ * 32 + 15, 72 + r * 48 + 23, ch)
    for i, a in enumerate(('ABC', 'abc', '!?♪', 'qwe')): put(patch(BTN_LIT if i == 1 else BTN, 24), 112 + i * 48, 312); say(112 + i * 48 + 24, 334, a, col=LABEL, sh=None)
    put(patch(BTN, 56), 304, 312); say(360, 334, 'BORRAR', N, LABEL, None); put(patch(BTN, 56), 416, 312); say(472, 334, 'OK', N, LABEL, None); put(ARROW, 416 + 112 - 36, 328)
    x, y = 112 + at[1] * 32, 72 + at[0] * 48
    for i, sheet_ in enumerate(CUR): put(sheet_.crop((64, 0, 96, 32)), (x + 14 if i == 0 else x + 32 - 14) - 32, y + 24 - 6 - 32)
    return im

def today():
    """the ROM's screen as it was captured (previews/menu/nombre_real_mote.png, its right half), at 240x160"""
    a = Image.open('previews/menu/nombre_real_mote.png').convert('RGBA'); return a.crop((727, 3, 727 + 720, 3 + 480)).resize((240, 160), 0)

def page_sheet(L, name):
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); G_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
    rows = []; x = y = 0; h = 0; W_ = 1128
    for a, note, i in L:
        if x + i.width > W_: x = 0; y += h; h = 0
        rows.append((x, y, a, note, i)); x += i.width + 8; h = max(h, i.height + 58)
    o = Image.new('RGB', (W_, y + h), '#14161c'); d = ImageDraw.Draw(o)
    for x, y, a, note, i in rows: d.text((x + 6, y + 8), a, font=F, fill='#7fe3b0'); d.text((x + 6, y + 32), note, font=G_, fill='#b8c0cc'); o.paste(i.convert('RGB'), (x, y + 54))
    o.save(f'previews/menu/{name}_boceto.png'); print(name, o.size)

LOST = sorted({ch for line in SYMBOLS_TESSERA for ch in line if ch != ' ' and (ch not in CODE or ch == '$')})      # '$' is the charmap's end of string
if __name__ == '__main__':
    two = lambda im: finish(im).resize((480, 320), 0); mud, zek = icon('mudkip'), icon('zekrom'); hero = person('nate'); P = 'previews/menu/'
    L = [('A. Tessera (su escena, 640×360)', 'Referencia: redibujada desde su escena, con sus fuentes; el icono es el nuestro.', tessera('¿Qué mote le pones a Mudkip?', 'Charco', 10, mud)),
         ('B. Hoy en la ROM', 'Captura real (nombre_real_mote.png).', today().resize((480, 320), 0)),
         ('1. Minúsculas · mote, 12 letras en línea', 'Más de 10 letras: Tessera pasa a línea corrida con contador.', two(screen(LOWER, 1, '¿Mote de Mudkip?', 'Charco', 12, mud, (1, 4)))),
         ('2. Mayúsculas · tu nombre, 7 casillas', 'Hasta 10 letras: una barra por letra, paso 14, centradas.', two(screen(UPPER, 0, '¿Tu nombre?', '', 7, hero, (0, 0)))),
         ('3. Símbolos · caja, 8 casillas', 'Solo los signos que tiene la letra del juego (faltan %d).' % len(LOST), two(screen(SYMBOLS, 2, '¿Nombre de la caja?', 'C(/)=', 8, PC, (2, 4)))),
         ('4. Nombre lleno · el cursor salta a OK', 'Sin barra encendida; otra letra da el pitido de error.', two(screen(LOWER, 1, '¿Mote de Zekrom?', 'Relampaguito', 12, zek, 'ok'))),
         ('5. Alternativa · mote en 12 casillas, paso 11', 'Barras de Tessera recortadas a 11 px; es lo que cabe.', two(screen(UPPER, 0, '¿Mote de Zekrom?', 'NEÚ 7', 12, zek, (4, 7), slots=True, pitch=11))),
         ('6. Página QWERTY (hoy no está)', 'Su tablero propio: teclas enteras de 24, Mayús y Espacio.', two(qwerty('¿Mote de Mudkip?', 'Charco', 12, mud))),
         ('7. Sin QWERTY: tres pestañas', 'Queda un hueco de 24 px antes de Borrar, como en Tessera.', two(screen(UPPER, 0, '¿Nombre del rival?', 'Bruno', 7, person('rival'), 0, tabs=3)))]
    page_sheet(L, 'motes_tessera')
    print('signs of Tessera\'s symbols page the font lacks (%d):' % len(LOST), ''.join(LOST))
    if MISSING: print('letters the font lacks:', MISSING)
