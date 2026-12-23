#!/usr/bin/env python3
"""Sketch: the two protagonists by their battle front sprites (Tessera's, Black 2's own: 15 colors) in place of the
large portraits of the boy or girl screen, enlarged only by whole numbers so that every pixel stays square; and in the
professor's scene, at their own size, in place of Emerald's. Run from the project's root. Sketch only."""
import importlib.util, json, sys
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('g', 'tools/title_mock/gender_mock.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
m = g.m; finish = g.finish
F = '/home/claude/segovia241/tessera/addons/tessera_pokebw2/battle/trainers/front/pkmn_trainer_'

def front(who):
    p = F + {'boy': 'nate', 'girl': 'rosa'}[who]; a = json.load(open(p + '/anim.json')); i = a['sequences'][-1]['frames'][0][0]; x, y, w, h = a['frames'][i]['rect']
    f = Image.open(p + '/frames.png').convert('RGBA').crop((x, y, x + w, y + h)); return f.crop(f.getbbox())

def put(im, who, x, k, lit, top):
    f = front(who); f = f.resize((f.width * k, f.height * k), Image.NEAREST)
    if not lit: r, gr, b, al = f.split(); f = Image.merge('RGBA', [c.point(lambda v: int(v * 0.28)) for c in (r, gr, b)] + [al])
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); layer.paste(f, (x - f.width // 2, top)); im.alpha_composite(layer)

def screen(boy, girl, big, small, text, ask=False):
    im = g.art('background_b2', (320, 180)).crop((40, 0, 280, 160)); pair = [(w, p) for w, p in (('boy', boy), ('girl', girl)) if p]; pair.sort(key=lambda q: q[1] != 'back')
    for w, p in pair: g.band(im, w, p)
    for w, p in pair: back = p == 'back'; put(im, w, round(g.POSES[w][p][0] * 0.75), small if back else big, not back, 8)
    im.alpha_composite(Image.new('RGBA', (240, 30), g.BAR + (255 if ask else 204,)), (0, 130)); m.text(im, 8, 137, text, 'small', (246, 246, 246))
    if ask:
        for i, t in enumerate(('YES', 'NO')):
            d = ImageDraw.Draw(im); y = 80 + i * 24; d.rectangle((176, y, 231, y + 21), fill=g.BUTTON, outline=(246, 246, 246) if i == 0 else g.LINE); m.text(im, 204 - m.width(t) // 2, y + 4, t, 'small', (246, 246, 246))
    return finish(im)

def speech(shot, who=None):
    im = Image.open(shot).convert('RGBA').resize((240, 160), Image.NEAREST)
    if who:
        for y in range(32, 116):
            for x in range(96, 138): im.putpixel((x, y), im.getpixel((94, y)))
        f = front(who); im.alpha_composite(f, (117 - f.width // 2, 91 - f.height))
    return im

if __name__ == '__main__':
    print({w: front(w).size for w in ('boy', 'girl')}); ask = 'Are you a boy or a girl?'; yes = 'So you are a boy right?'
    now = Image.open('previews/menu/genero_real.png').convert('RGB'); now = [now.crop((4 + i * 724, 4, 724 + i * 724, 484)).resize((240, 160), Image.NEAREST) for i in range(2)]
    rows = ((*now, None), (screen('front', 'back', 3, 2, ask), screen('back', 'front', 3, 2, ask), screen('chosen', None, 3, 2, yes, True)),
            (screen('front', 'back', 2, 1, ask), screen('back', 'front', 2, 1, ask), screen('chosen', None, 2, 1, yes, True)), (speech(sys.argv[1]), speech(sys.argv[1], 'girl'), speech(sys.argv[1], 'boy')))
    sheet = Image.new('RGB', (3 * 484 + 4, len(rows) * 330), (20, 20, 20))
    for r, row in enumerate(rows):
        for i, s in enumerate(row):
            if s: sheet.paste(s.convert('RGB').resize((480, 320), Image.NEAREST), (4 + i * 484, 4 + r * 330))
    sheet.save('previews/menu/genero_front_boceto.png')
