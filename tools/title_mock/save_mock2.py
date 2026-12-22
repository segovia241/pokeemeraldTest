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
    # the menu's own save icon, flush with the screen's left edge (its cut side)
    ic = Image.open('tools/kuronia/tessera/menu_icons/save_selected.png').convert('RGBA').crop((1, 3, 32, 29)); im.alpha_composite(ic, (0, 0)); d = ImageDraw.Draw(im)
    m.text(im, 36, 4, 'Save', 'narrow', t['ink']); s = 'Day 12   3:17'; m.text(im, 234 - m.width(s), 6, s, 'small', t['soft'])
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
    # choices: two cards like the pause menu's options (a cut corner; the chosen one lit), saying what they do
    if choices:
        for i, (s_, icon) in enumerate((('Save your progress', 'save'), ('Back to your adventure', 'retire'))):
            on = i == chosen; x = 4 + i * 118; y = 138; w = 114; h = 19
            shape = [(x, y), (x + w - 6, y), (x + w, y + 6), (x + w, y + h), (x, y + h)]
            d.polygon([(q[0] + 1, q[1] + 1) for q in shape], fill=(4, 6, 10)); d.polygon(shape, fill=(26, 70, 120) if on else (20, 24, 36))
            if on: d.polygon([(x, y), (x + w - 6, y), (x + w, y + 6), (x, y + 6)], fill=(40, 100, 160))
            d.line(shape + [shape[0]], fill=(140, 205, 255) if on else (64, 74, 100))
            tw = m.width(s_, 'small'); m.text(im, x + (w - tw) // 2, y + 2, s_, 'small', (255, 255, 255) if on else (170, 178, 198))
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

def main():
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(frame('dark', 'Save your adventure so far').resize((720, 480), Image.NEAREST), (8, 8))
    out.paste(frame('dark', 'Save your adventure so far', chosen=1), (736, 8)); out.paste(frame('dark', 'JOAQUIN saved the adventure!', choices=False), (736, 176))
    out.save('previews/menu/guardar_mejorado_boceto.png')

if __name__ == '__main__':
    main()
