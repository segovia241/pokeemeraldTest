#!/usr/bin/env python3
"""The message box as a black band with white letters, a white line near each edge, and the frame of the other windows to go with it.
On the map the band lets a fifth of what is behind through: src/kuronia_dialog.c.

Writes to graphics/kuronia/dialog/:
  band.png    56x16, in the place of graphics/text_window/message_box.png: seven tiles by two, of which the game uses
              1, 3, 4, 5, 6 (the box's top row), 7, 9, 10 (its sides and inside) and 8 (the row under it, Kuronia's). Its palette is the message box's:
              1 the fill, 2 the letters, 3 their shadow, 4-9 red, green and blue with theirs, as the game's text colors.
  frame.png   24x24, a window's frame as nine tiles: a pale line, then the band's dark."""
import os
from PIL import Image, ImageDraw

OUT = 'graphics/kuronia/dialog/'
FILL, LINE, MID = (40, 44, 56), (200, 206, 216), (90, 98, 116)
PAL = [(255, 0, 255), (0, 0, 0), (255, 255, 255), (16, 18, 26), (255, 104, 104), (84, 24, 28), (128, 228, 128), (24, 70, 30),
       (128, 176, 255), (24, 40, 92), (248, 248, 248), LINE, MID, (0, 248, 152), (0, 200, 184), (72, 112, 160)]


def save(im, name, pal):
    im.putpalette([v for c in pal for v in c]); im.save(OUT + name)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    band = Image.new('P', (56, 16), 1); d = ImageDraw.Draw(band)
    d.rectangle((0, 0, 55, 3), fill=0); d.line((0, 6, 55, 6), fill=2); d.line((8, 13, 15, 13), fill=2)      # the line on the band's third row (tiles of the top) and on the third from the end (tile 8)
    d.rectangle((0, 0, 7, 7), fill=0); d.rectangle((16, 0, 23, 7), fill=0)                                # 0 and 2: unused, clear
    save(band, 'band.png', PAL)
    frame = Image.new('P', (24, 24), 0); d = ImageDraw.Draw(frame)
    d.rounded_rectangle((2, 2, 21, 21), 4, fill=1, outline=2); d.rounded_rectangle((3, 3, 20, 20), 3, outline=3)
    save(frame, 'frame.png', [(255, 0, 255), FILL, LINE, MID] + [(0, 0, 0)] * 12)
