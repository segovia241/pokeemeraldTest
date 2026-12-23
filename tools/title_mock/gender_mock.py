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

# Tessera's own measures (its stage is 320x180; here 240x160, so the centers are brought in by 3/4 and the art kept
# at its size): each figure is 128x256 with its top at the screen's top, so only head to waist shows; a band is
# 355x100 around y 64. Open: both, side by side (centers 96 and 224 there). With one in front: that one alone in
# the middle (160), its band off to its side (224 for the boy, 96 for the girl), the other gone.

def figure(im, who, cx, dim=False):
    f = art(who + ('_dim' if dim else ''), (128, 256)); im.alpha_composite(f, (cx - 64, 0))

def plate(im, who, cx, dim=False, squash=1.0):
    h = int(100 * squash); f = art('band_%s%s_b2' % (who, '_dim' if dim else ''), (355, h)); x = cx - 177; src = f.crop((max(0, -x), 0, min(355, 240 - x), h)); im.alpha_composite(src, (max(0, x), 64 - h // 2))

def screen(state):
    im = art('background_b2', (320, 180)).crop((40, 0, 280, 160))
    if state == 0:      # just opened: both
        plate(im, 'boy', 42); plate(im, 'girl', 198); figure(im, 'boy', 60); figure(im, 'girl', 180); band_text(im, ('Are you a boy?', 'Or are you a girl?'))
    elif state == 1:    # the boy in front
        plate(im, 'boy', 168, squash=0.85); figure(im, 'boy', 120); band_text(im, ('Are you a boy?', 'Or are you a girl?'))
    elif state == 2:    # the girl in front
        plate(im, 'girl', 72, squash=0.85); figure(im, 'girl', 120); band_text(im, ('Are you a boy?', 'Or are you a girl?'))
    else:               # chosen: the question, yes or no
        plate(im, 'boy', 168, squash=0.85); figure(im, 'boy', 120); band_text(im, ("So you are a boy are you?",)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((178, 70, 232, 112), 4, fill=(40, 44, 56), outline=(200, 206, 216)); m.text(im, 196, 73, 'YES', 'small', (255, 255, 255)); m.text(im, 196, 90, 'NO', 'small', (255, 255, 255)); d = ImageDraw.Draw(im); d.polygon([(186, 78), (186, 86), (191, 82)], fill=(255, 255, 255))
    return finish(im)

if __name__ == '__main__':
    sheet = Image.new('RGB', (2 * 484 + 4, 2 * 324 + 4), (20, 20, 20))
    for i in range(4): sheet.paste(screen(i).resize((480, 320), Image.NEAREST), (4 + i % 2 * 484, 4 + i // 2 * 324))
    sheet.save('previews/menu/genero_boceto.png')
