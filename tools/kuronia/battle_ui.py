"""The battle screen's colors, first step of the new interface: dark plates and a dark band in place of
Emerald's cream boxes and red-and-teal text box. Only colors and a few tile pixels change here; the shapes
and where the game draws its text stay as they are.

Run from the project's root: python3 tools/kuronia/battle_ui.py   (it rewrites the files below in place;
the originals are in git)."""
import numpy as np
from PIL import Image

D = 'graphics/battle_interface/'
INK, BAND, PLATE, SLATE, EDGE, LIGHT, WHITE = (8, 8, 10), (24, 25, 30), (34, 36, 42), (60, 63, 72), (96, 100, 112), (150, 154, 166), (248, 248, 248)


def jasc(path, changes):
    lines = open(path).read().split('\n')
    for i, c in changes.items():
        lines[3 + i] = '%d %d %d' % c
    open(path, 'w').write('\n'.join(lines))


def png_palette(path, changes):
    im = Image.open(path); pal = im.getpalette()
    for i, c in changes.items(): pal[i * 3:i * 3 + 3] = list(c)
    im.putpalette(pal); im.save(path)


# The HP boxes (their sprite palette is the one inside ball_status_bar.png; the boxes' own files carry a copy)
box = {1: WHITE,            # the letters
       2: PLATE,            # the inside of the box, and what is behind the letters
       3: INK,              # the letters' shadow, and the soft edge inside the box
       4: SLATE, 5: (44, 46, 54), 6: (28, 29, 35),      # the box's rim and the shadow it casts
       7: INK, 8: EDGE,     # its outline
       9: (0, 200, 248)}    # "EXP"
for name in ('ball_status_bar', 'healthbox_singles_player', 'healthbox_singles_opponent', 'healthbox_singles_opponent_large',
             'healthbox_doubles_player', 'healthbox_doubles_opponent', 'healthbox_safari'):
    png_palette(D + name + '.png', box)

# The text box and the frames of its menus
jasc(D + 'textbox_0.pal', {15: BAND, 13: SLATE, 12: EDGE, 14: (44, 46, 54), 11: (30, 31, 37), 9: INK, 10: PLATE,
                           3: SLATE, 4: EDGE, 7: PLATE, 8: (20, 22, 30)})
jasc(D + 'textbox_1.pal', {1: (30, 31, 37), 2: SLATE, 3: EDGE, 5: BAND, 7: PLATE, 9: SLATE, 10: EDGE, 11: (44, 46, 54)})
im = Image.open(D + 'textbox.png'); a = np.array(im)
a[(a == 1) | (a == 5)] = 15                              # the white insides of the menu frames: the band's own dark
out = Image.fromarray(a, 'P'); out.putpalette(im.getpalette()); out.save(D + 'textbox.png')

# The letters of the menus (they were dark on white)
jasc(D + 'text.pal', {14: BAND, 12: WHITE, 13: WHITE, 15: INK, 11: LIGHT})

# The cursor of the text box's own tiles (tiles 1 and 2): a light arrow on the dark band
t = Image.open(D + 'textbox.png'); b = np.array(t)
cur = b[0:8, 8:24]; cur[cur == 9] = 1; cur[cur == 7] = 12
out = Image.fromarray(b, 'P'); out.putpalette(t.getpalette()); out.save(D + 'textbox.png')
# The menus' frame is graphics/battle_interface/kuronia_frame.png (loaded in src/battle_bg.c, LoadBattleMenuWindowGfx)
