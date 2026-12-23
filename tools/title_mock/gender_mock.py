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

def screen(state):
    im = art('background_b2', (320, 180)).crop((40, 10, 280, 170)); W, H = 128, 36        # a band, from 355x100
    if state < 2:
        for i, who in enumerate(('boy', 'girl')):
            on = i == state; cx = 66 + i * 108
            im.alpha_composite(art('band_%s%s_b2' % (who, '' if on else '_dim'), (W, H if on else 30)), (cx - W // 2, 40 - (H if on else 30) // 2))
        for i, who in enumerate(('boy', 'girl')):
            on = i == state; cx = 66 + i * 108; fig = art(who + ('' if on else '_dim'), (64, 128) if on else (56, 112)); im.alpha_composite(fig, (cx - fig.width // 2, 118 - fig.height))
        band_text(im, ('Are you a boy?', 'Or are you a girl?'))
    else:
        im.alpha_composite(art('band_boy_b2', (W, H)), (120 - W // 2, 40 - H // 2)); im.alpha_composite(art('boy', (64, 128)), (88, -10))
        band_text(im, ("So, you're a boy, are you?",)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((178, 70, 232, 112), 4, fill=(40, 44, 56), outline=(200, 206, 216)); m.text(im, 196, 73, 'YES', 'small', (255, 255, 255)); m.text(im, 196, 90, 'NO', 'small', (255, 255, 255)); d = ImageDraw.Draw(im); d.polygon([(186, 78), (186, 86), (191, 82)], fill=(255, 255, 255))
    return finish(im)

if __name__ == '__main__':
    a = Image.open(A + 'boy.png').convert('RGBA'); print('doubled art:', a.resize((64, 128), Image.NEAREST).resize((128, 256), Image.NEAREST).tobytes() == a.tobytes(), len(a.getcolors(4096)))
    sheet = Image.new('RGB', (3 * 484 + 4, 324 + 4), (20, 20, 20))
    for i in range(3): sheet.paste(screen(i).resize((480, 320), Image.NEAREST), (4 + i * 484, 4))
    sheet.save('previews/menu/genero_boceto.png')
