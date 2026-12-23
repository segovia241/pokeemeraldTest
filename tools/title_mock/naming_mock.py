#!/usr/bin/env python3
"""Sketch of the text entry after Tessera Kuronia's (addons/tessera_pokebw2/screens/name_input), brought to 240x160:
its backdrop, banner with the picture of what is named, the prompt, one bar per character, thirteen keys by five
(16x20 here; 16x24 there), the pages as tabs at the lower left, Delete and OK at the lower right. One screen for
every text the game asks: the player's name, a nickname, a box's name, Walda's phrase.
Run from the project's root. Sketch only: the sketch's font lacks the accented letters the pages have."""
import importlib.util
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('b', 'tools/title_mock/box_mock.py'); bm = importlib.util.module_from_spec(spec); spec.loader.exec_module(bm)
m = bm.m; finish = bm.finish; icon = bm.icon
A = '/home/claude/segovia241/tessera/addons/tessera_pokebw2/art/bw2/ui/name_input/'
PAGES = {'ABC': ("ABCDEFGHIJ ,.", "KLMN OPQRS '-", "TUVWXYZ     ?", "             ", "0123456789   "),
         'abc': ("abcdefghij ,.", "klmn opqrs '-", "tuvwxyz     ?", "             ", "0123456789   "),
         '!?': (",.:;!?       ", "()'\"         ", "#%+-*/=&@    ", "$            ", "_<>[]        ")}
TABS = ('ABC', 'abc', '!?', 'qwe')
TEAL, FILL, PALE, INK = (40, 190, 160), (22, 38, 56), (150, 184, 196), (236, 244, 248)

def key(im, x, y, ch, lit):
    src = Image.open(A + ('key_lit.png' if lit else 'key.png')).convert('RGBA'); im.alpha_composite(src.crop((0, 0, 16, 10)), (x, y)); im.alpha_composite(src.crop((0, 14, 16, 24)), (x, y + 10))
    if ch != ' ':
        try: m.text(im, x + 8 - m.width(ch) // 2, y + 2, ch, 'small', (20, 30, 50) if lit else INK)
        except Exception: pass

def corners(im, x, y, w, h):
    d = ImageDraw.Draw(im); c = (190, 240, 255)
    for (cx, cy, sx, sy) in ((x - 2, y - 2, 1, 1), (x + w + 1, y - 2, -1, 1), (x - 2, y + h + 1, 1, -1), (x + w + 1, y + h + 1, -1, -1)):
        d.line((cx, cy, cx + 4 * sx, cy), fill=c); d.line((cx, cy, cx, cy + 4 * sy), fill=c); d.line((cx, cy + sy, cx + 4 * sx, cy + sy), fill=c); d.line((cx + sx, cy, cx + sx, cy + 4 * sy), fill=c)

def screen(prompt, text, maxlen, page, cursor, picture):
    im = Image.open(A + 'background.png').convert('RGBA').crop((0, 0, 240, 160)); d = ImageDraw.Draw(im)
    # the picture of what is named, on the banner
    if picture == 'box': im.alpha_composite(Image.open(A + 'icon_box.png').convert('RGBA'), (30, 1))
    else: im.alpha_composite(icon(picture, 1), (30, 1))
    m.text(im, 100, -1, prompt, 'small', INK); count = '%d/%d' % (len(text), maxlen); m.text(im, 236 - m.width(count), -1, count, 'small', PALE)
    # one bar per character; the next one to write is lit
    pitch = 16 if maxlen <= 8 else 11; bar = Image.open(A + 'name_bar.png').convert('RGBA')
    for i in range(maxlen):
        x = 100 + i * pitch; frame = 3 if i == len(text) else 0; im.alpha_composite(bar.crop((frame * 16, 0, frame * 16 + 16, 8)).crop((2, 0, 2 + min(12, pitch - 1), 8)), (x, 26))
        if i < len(text): m.text(im, x + min(12, pitch - 1) // 2 - m.width(text[i]) // 2, 12, text[i], 'small', (255, 255, 255))
    # the keys, between brackets
    d = ImageDraw.Draw(im)
    for x0, sg in ((9, 1), (230, -1)): d.line((x0, 44, x0, 150), fill=PALE); d.line((x0, 44, x0 + 4 * sg, 40), fill=PALE); d.line((x0, 150, x0 + 4 * sg, 154), fill=PALE)
    rows = PAGES.get(page, PAGES['ABC'])
    for r in range(5):
        for c in range(13): key(im, 16 + c * 16, 36 + r * 20, rows[r][c], cursor == (r, c))
    if isinstance(cursor, tuple): corners(im, 16 + cursor[1] * 16, 36 + cursor[0] * 20, 16, 20)
    # the pages' tabs, Delete and OK
    for i, t in enumerate(TABS):
        x = 16 + i * 26; on = t == page; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 138, x + 24, 157), 3, fill=(40, 96, 104) if on else FILL, outline=INK if on else TEAL); m.text(im, x + 12 - m.width(t) // 2, 139, t, 'small', INK if on else PALE)
    for i, t in enumerate(('Delete', 'OK')):
        x = 124 + i * 51; on = cursor == t; d = ImageDraw.Draw(im); d.rounded_rectangle((x, 138, x + 49, 157), 3, fill=(150, 170, 200) if on else FILL, outline=PALE); m.text(im, x + 25 - m.width(t) // 2, 139, t, 'small', (20, 30, 50) if on else INK)
        if on: corners(im, x, 138, 50, 20)
    return finish(im)

if __name__ == '__main__':
    shots = (screen('Your name?', 'JOAQ', 7, 'ABC', (1, 3), 'pikachu'), screen("Box's name?", 'Favorit', 8, 'abc', (0, 4), 'box'), screen("Gardevoir's nickname?", 'Luna', 12, '!?', 'OK', 'gardevoir'))
    sheet = Image.new('RGB', (3 * 484 + 4, 324 + 4), (20, 20, 20))
    for i, s in enumerate(shots): sheet.paste(s.resize((480, 320), Image.NEAREST), (4 + i * 484, 4))
    sheet.save('previews/menu/nombre_boceto.png')
