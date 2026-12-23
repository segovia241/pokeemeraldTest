#!/usr/bin/env python3
"""Sketches of the dialogue box, the yes/no box and a list of choices over the field, three ways: Tessera Kuronia's
own (the white pill with the teal edge of its save screen), this hack's dark panels with their slant, and the text
entry's teal lines. Run from the project's root. Sketches only."""
import importlib.util, sys
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('b', 'tools/title_mock/box_mock.py'); bm = importlib.util.module_from_spec(spec); spec.loader.exec_module(bm)
m = bm.m; finish = bm.finish
FIELD = sys.argv[1] if len(sys.argv) > 1 else '/tmp/overworld.png'
LINES = ('Hello! I can give you a team', 'to test with. Do you want it?')
STYLES = {
    'pill':  dict(fill=(248, 248, 248), edge=(40, 200, 170), edge2=(16, 150, 130), ink=(72, 72, 80), soft=(150, 150, 160), lit=(200, 240, 232), radius=10, slant=False, brackets=False),
    'dark':  dict(fill=(20, 24, 40), edge=(86, 122, 210), edge2=(12, 15, 28), ink=(240, 244, 252), soft=(140, 158, 208), lit=(56, 78, 150), radius=4, slant=True, brackets=False),
    'teal':  dict(fill=(14, 24, 40), edge=(40, 190, 160), edge2=(8, 14, 26), ink=(236, 244, 248), soft=(150, 184, 196), lit=(40, 96, 104), radius=3, slant=False, brackets=True),
}

def panel(im, box, s, accent=True):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), s['radius'] + 2, fill=s['edge2']); d.rounded_rectangle((x0 + 1, y0 + 1, x1 - 1, y1 - 1), s['radius'] + 1, fill=s['edge']); d.rounded_rectangle((x0 + 3, y0 + 3, x1 - 3, y1 - 3), s['radius'], fill=s['fill'])
    if s['slant'] and accent:
        d.polygon([(x1 - 30, y0 + 3), (x1 - 3, y0 + 3), (x1 - 3, y1 - 3), (x1 - 46, y1 - 3)], fill=tuple(min(255, v + 10) for v in s['fill'])); d.line([(x1 - 30, y0 + 3), (x1 - 46, y1 - 3)], fill=s['lit'])
    if s['brackets']:
        for (cx, cy, sx, sy) in ((x0 + 5, y0 + 5, 1, 1), (x1 - 5, y0 + 5, -1, 1), (x0 + 5, y1 - 5, 1, -1), (x1 - 5, y1 - 5, -1, -1)):
            d.line((cx, cy, cx + 5 * sx, cy), fill=(190, 240, 255)); d.line((cx, cy, cx, cy + 5 * sy), fill=(190, 240, 255))

def screen(name):
    s = STYLES[name]; im = Image.open(FIELD).convert('RGBA')
    panel(im, (6, 112, 233, 157), s)
    for i, line in enumerate(LINES): m.text(im, 16, 116 + i * 16, line, 'small', s['ink'])
    d = ImageDraw.Draw(im); d.polygon([(218, 146), (226, 146), (222, 151)], fill=(224, 72, 72) if name == 'pill' else s['edge'])
    # yes / no
    panel(im, (176, 68, 233, 109), s, accent=False); d = ImageDraw.Draw(im); d.rounded_rectangle((181, 73, 228, 88), 3, fill=s['lit'])
    m.text(im, 194, 72, 'YES', 'small', s['ink']); m.text(im, 194, 89, 'NO', 'small', s['soft'] if name != 'pill' else s['ink']); d = ImageDraw.Draw(im); d.polygon([(185, 77), (185, 85), (190, 81)], fill=s['ink'])
    # a list of choices
    panel(im, (6, 6, 96, 76), s, accent=False); d = ImageDraw.Draw(im); d.rounded_rectangle((11, 27, 91, 42), 3, fill=s['lit'])
    for i, t in enumerate(('WITHDRAW', 'DEPOSIT', 'MOVE', 'SEE YA!')): m.text(im, 24, 10 + i * 16, t, 'small', s['ink'] if i == 1 or name == 'pill' else s['soft'])
    d = ImageDraw.Draw(im); d.polygon([(15, 31), (15, 39), (20, 35)], fill=s['ink'])
    return finish(im)

# --- after Black 2: whoever speaks does it in a white balloon whose tail points at them; what the game itself says
# (an item found, a sign) comes in a grey band with white letters. Drawn from memory of the game, not from its art.
INK2, EDGE2, SHADE2 = (64, 64, 72), (72, 80, 96), (200, 206, 216)

def balloon(im, box, tail_x=None, tail_up=True):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 8, fill=EDGE2); d.rounded_rectangle((x0 + 1, y0 + 1, x1 - 1, y1 - 1), 7, fill=(255, 255, 255)); d.rounded_rectangle((x0 + 2, y1 - 5, x1 - 2, y1 - 2), 3, fill=SHADE2); d.rounded_rectangle((x0 + 2, y0 + 2, x1 - 2, y1 - 4), 6, fill=(255, 255, 255))
    if tail_x is not None:
        if tail_up: d.polygon([(tail_x - 6, y0 + 1), (tail_x + 6, y0 + 1), (tail_x + 3, y0 - 9)], fill=(255, 255, 255)); d.line([(tail_x - 6, y0), (tail_x + 3, y0 - 9), (tail_x + 6, y0)], fill=EDGE2)
        else: d.polygon([(tail_x - 6, y1 - 1), (tail_x + 6, y1 - 1), (tail_x + 3, y1 + 9)], fill=(255, 255, 255)); d.line([(tail_x - 6, y1), (tail_x + 3, y1 + 9), (tail_x + 6, y1)], fill=EDGE2)

def bw2(kind):
    im = Image.open(FIELD).convert('RGBA')
    if kind == 'talk':
        balloon(im, (6, 114, 233, 157), tail_x=96)
        for i, line in enumerate(LINES): m.text(im, 16, 117 + i * 16, line, 'small', INK2)
        d = ImageDraw.Draw(im); d.polygon([(217, 145), (225, 145), (221, 150)], fill=(224, 64, 64))
        balloon(im, (180, 66, 233, 108)); d = ImageDraw.Draw(im); d.rounded_rectangle((185, 71, 228, 86), 4, fill=(255, 226, 120)); m.text(im, 198, 70, 'YES', 'small', INK2); m.text(im, 198, 87, 'NO', 'small', INK2)
        d = ImageDraw.Draw(im); d.polygon([(189, 75), (189, 83), (194, 79)], fill=INK2)
    elif kind == 'system':
        over = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(over); d.rectangle((0, 116, 239, 159), fill=(40, 44, 56, 216)); d.line((0, 116, 239, 116), fill=(200, 206, 216, 255)); d.line((0, 118, 239, 118), fill=(90, 98, 116, 255)); im.alpha_composite(over)
        m.text(im, 12, 120, 'You found a Potion!', 'small', (255, 255, 255)); m.text(im, 12, 136, 'You put it in the Medicine pocket.', 'small', (255, 255, 255))
        d = ImageDraw.Draw(im); d.polygon([(221, 147), (229, 147), (225, 152)], fill=(255, 255, 255))
    else:
        balloon(im, (6, 6, 233, 49), tail_x=150, tail_up=False)
        m.text(im, 16, 9, 'The balloon moves up when the one', 'small', INK2); m.text(im, 16, 25, 'who speaks is low on the screen.', 'small', INK2)
        balloon(im, (6, 66, 100, 140)); d = ImageDraw.Draw(im); d.rounded_rectangle((11, 87, 95, 102), 4, fill=(255, 226, 120))
        for i, t in enumerate(('WITHDRAW', 'DEPOSIT', 'MOVE', 'SEE YA!')): m.text(im, 25, 70 + i * 16, t, 'small', INK2)
        d = ImageDraw.Draw(im); d.polygon([(15, 91), (15, 99), (20, 95)], fill=INK2)
    return finish(im)

if __name__ == '__main__':
    names = ('talk', 'system', 'top'); sheet = Image.new('RGB', (len(names) * 484 + 4, 324 + 4), (20, 20, 20))
    for i, n in enumerate(names): sheet.paste(bw2(n).resize((480, 320), Image.NEAREST), (4 + i * 484, 4))
    sheet.save('previews/menu/dialogo_bw2_boceto.png')
