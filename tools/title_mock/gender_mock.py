#!/usr/bin/env python3
"""Sketch of the choice of boy or girl after Tessera Kuronia's (addons/tessera_pokebw2/screens/gender_select), brought
to 240x160 with its own art: the backdrop, a six-sided band behind each of the two, the two figures (lit the one
pointed, dim the other), the question in this hack's message band; and, once chosen, that one alone in the middle
with the question to confirm. Run from the project's root. Sketch only."""
import importlib.util
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('b', 'tools/title_mock/box_mock.py'); bm = importlib.util.module_from_spec(spec); spec.loader.exec_module(bm)
m = bm.m; finish = bm.finish
A = '/home/claude/segovia241/tessera/addons/tessera_pokebw2/art/bw2/ui/gender_select/'

def art(name, size): return Image.open(A + name + '.png').convert('RGBA').resize(size, Image.NEAREST)

def band_text(im, lines):
    d = ImageDraw.Draw(im); d.rectangle((0, 116, 239, 159), fill=(40, 44, 56)); d.line((0, 116, 239, 116), fill=(200, 206, 216)); d.line((0, 118, 239, 118), fill=(90, 98, 116))
    for i, t in enumerate(lines): m.text(im, 12, 120 + i * 16, t, 'small', (255, 255, 255))

# Tessera's own poses, read from the scene running in Godot (its stage is 320x180): for each pose, the figure's center,
# its scale and whether it is lit; and where its band's tip is, the band's height and whether it is lit. Here an x is
# 3/4 of theirs (240 of 320) and nothing else changes: the figures and the bands keep their size and their tops. The
# question is one line on the bar at the foot (30 high, see-through), as theirs.
POSES = {   # figure x, scale, lit, band x, squash, lit
    'boy':  {'open': (96, 1, True, 56, 1, True), 'front': (112, 1, True, 88, 1, True), 'back': (80, 0.75, False, 32, 1, False), 'chosen': (160, 1, True, 224, 0.85, True)},
    'girl': {'open': (224, 1, True, 264, 1, True), 'front': (208, 1, True, 232, 1, True), 'back': (240, 0.75, False, 288, 1, False), 'chosen': (160, 1, True, 96, 0.85, True)}}
BAR, LINE, BUTTON = (8, 24, 41), (117, 142, 152), (27, 41, 58)

def band(im, who, pose):
    _, _, _, x, squash, lit = POSES[who][pose]; h = int(100 * squash); f = art('band_%s%s_b2' % (who, '' if lit else '_dim'), (355, h))
    x0 = round((x + 98) * 0.75) - 355 if who == 'boy' else round((x - 98) * 0.75)          # by its tip
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); layer.paste(f, (x0, 64 - h // 2)); im.alpha_composite(layer)

def figure(im, who, pose):
    x, k, lit = POSES[who][pose][:3]; f = art(who + ('' if lit else '_dim'), (int(128 * k), int(256 * k)))
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); layer.paste(f, (round(x * 0.75) - f.width // 2, 0)); im.alpha_composite(layer)

def screen(boy, girl, text, ask=False):
    im = art('background_b2', (320, 180)).crop((40, 0, 280, 160))
    pair = [(w, p) for w, p in (('boy', boy), ('girl', girl)) if p]; pair.sort(key=lambda q: q[1] != 'back')
    for w, p in pair: band(im, w, p)
    for w, p in pair: figure(im, w, p)
    im.alpha_composite(Image.new('RGBA', (240, 30), BAR + (255 if ask else 204,)), (0, 130)); m.text(im, 8, 137, text, 'small', (246, 246, 246))
    if ask:
        for i, t in enumerate(('YES', 'NO')):
            d = ImageDraw.Draw(im); y = 80 + i * 24; d.rectangle((176, y, 231, y + 21), fill=BUTTON, outline=(246, 246, 246) if i == 0 else LINE); m.text(im, 204 - m.width(t) // 2, y + 4, t, 'small', (246, 246, 246))
    return finish(im)

if __name__ == '__main__':
    ask = 'Are you a boy or a girl?'
    mine = [screen('front', 'back', ask), screen('back', 'front', ask), screen('chosen', None, 'So you are a boy right?', True)]
    theirs = [Image.open('previews/menu/genero_tessera_%s.png' % n).convert('RGB') for n in ('chico', 'chica', 'confirmar')]
    sheet = Image.new('RGB', (3 * 644 + 4, 364 + 324 + 4), (20, 20, 20))
    for i in range(3): sheet.paste(theirs[i], (4 + i * 644, 4)); sheet.paste(mine[i].convert('RGB').resize((480, 320), Image.NEAREST), (84 + i * 644, 368))
    sheet.save('previews/menu/genero_boceto.png')
