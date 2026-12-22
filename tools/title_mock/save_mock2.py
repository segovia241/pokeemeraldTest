#!/usr/bin/env python3
"""Sketch of the save screen: Black 2 / White 2's layout as the base, bettered with what Tessera's Kuronia save
screen does (a title with its icon, captions beside values, a stand under each party icon, choices that say what
they do, a slanted backdrop with a watermark). Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('k', 'tools/title_mock/pause_dock_mock.py'); k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
m = k.m; S = 'tools/kuronia/tessera/save/'
THEMES = {
    'dark': dict(back=(14, 18, 30), back2=(20, 28, 46), slant=(60, 150, 230), grid=(20, 25, 40), panel=(24, 30, 46), edge=(70, 84, 116), ink=(236, 240, 248), soft=(140, 152, 176),
                 box=(20, 24, 36), box_ink=(236, 240, 248), pill=(30, 36, 54), pill_ink=(200, 206, 220), chosen=(34, 104, 170), chosen_ink=(255, 255, 255), band=(34, 42, 62), mark=0.10, foot=(8, 10, 18)),
    'light': dict(back=(240, 240, 249), back2=(217, 236, 250), slant=(34, 167, 253), grid=(226, 228, 240), panel=(255, 255, 255), edge=(150, 190, 230), ink=(40, 44, 60), soft=(120, 128, 150),
                  box=(255, 255, 255), box_ink=(40, 44, 60), pill=(255, 255, 255), pill_ink=(60, 66, 84), chosen=(10, 14, 20), chosen_ink=(255, 255, 255), band=(232, 242, 252), mark=0.16, foot=(200, 222, 244)),
}

def pill(d, x, y, w, h, fill, edge):
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=fill, outline=edge)

def frame(theme, message, chosen=0, choices=True):
    t = THEMES[theme]; im = Image.new('RGBA', (240, 160), t['back'] + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, 240, 6): d.line((x, 0, x, 160), fill=t['grid'])
    for y in range(0, 160, 6): d.line((0, y, 240, y), fill=t['grid'])
    d.polygon([(168, 0), (240, 0), (240, 160), (104, 160)], fill=t['back2']); d.line((168, 0, 104, 160), fill=t['slant'], width=2)
    mark = Image.open(S + 'k_watermark.png').convert('RGBA').resize((112, 112), Image.BILINEAR); a = np.asarray(mark).copy(); a[..., 3] = (a[..., 3] * t['mark']).astype(np.uint8)
    im.alpha_composite(Image.fromarray(a), (150, 70)); d = ImageDraw.Draw(im)
    # title
    ic = Image.open(S + 'k_icon.png').convert('RGBA').resize((24, 24), Image.NEAREST); im.alpha_composite(ic, (5, 1)); d = ImageDraw.Draw(im)
    m.text(im, 33, 4, 'Save', 'narrow', t['ink']); s = 'Day 12   3:17'; m.text(im, 234 - m.width(s), 6, s, 'small', t['soft'])
    # message
    d.rounded_rectangle((5, 27, 234, 46), 4, fill=t['box'], outline=t['slant']); m.text(im, 12, 28, message, 'narrow', t['box_ink'])
    # report: the party on its stands, then captions beside values
    d.rounded_rectangle((5, 50, 234, 134), 5, fill=t['panel'], outline=t['edge'])
    d.rectangle((6, 54, 233, 88), fill=t['band'])
    slot = Image.open(S + 'k_ball_slot.png').convert('RGBA')
    for i, (name, pal, lv, hp, mx, state, t1, t2) in enumerate(k.TEAM):
        x = 11 + i * 37; im.alpha_composite(slot, (x, 72)); icn = m.mon_icon(name, pal); im.alpha_composite(icn, (x, 52))
    d = ImageDraw.Draw(im)
    rows = [(12, 91, 'Location', 'LITTLEROOT TOWN'), (12, 105, 'Play time', '0:03'), (12, 119, 'Last saved', '0:01'), (136, 105, 'Badges', '0'), (136, 119, 'Pokédex', '2')]
    for x, y, cap, val in rows:
        m.text(im, x, y, cap, 'small', t['soft']); m.text(im, x + (62 if x < 100 else 50), y, val, 'small', t['ink'])
    # choices: they say what they do
    if choices:
        for i, s in enumerate(('Save your progress', 'Back to your adventure')):
            on = i == chosen; x = 5 + i * 117
            pill(d, x, 139, 112, 17, t['chosen'] if on else t['pill'], t['slant'] if on else t['edge'])
            if on: cur = Image.open(S + 'k_cursor.png').convert('RGBA').resize((8, 12), Image.NEAREST); im.alpha_composite(cur, (x + 5, 142)); d = ImageDraw.Draw(im)
            m.text(im, x + (16 if on else 10), 139, s, 'small', t['chosen_ink'] if on else t['pill_ink'])
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 * 2 + 24, 480 + 40), (18, 18, 22)); dd = ImageDraw.Draw(out)
    dd.text((8, 6), 'A: oscuro, como el menu de pausa', fill=(240, 240, 240)); dd.text((736, 6), 'B: claro, como el de Tessera Kuronia', fill=(240, 240, 240))
    out.paste(frame('dark', 'Save your adventure so far').resize((720, 480), Image.NEAREST), (8, 28)); out.paste(frame('light', 'Save your adventure so far').resize((720, 480), Image.NEAREST), (736, 28))
    out.save('previews/menu/guardar_mejorado_boceto.png')

if __name__ == '__main__':
    main()
