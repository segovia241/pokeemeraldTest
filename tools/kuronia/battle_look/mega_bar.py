#!/usr/bin/env python3
"""The Mega Evolution toggle of the move menu (src/kuronia_battle_mega.c): Tessera's bar (art/pbs/ui/mech_bar.png) made 14 tall, as its left
end, one column of its middle (the game repeats it to the width of the words) and its right end; and the shape all the Mega Stones' item icons
have (14x14), for the rings that leave the bar. Numbers are colors of BG palette 10: 1 to 5 the bar's own, dark to light.
Run from the project's root; writes src/data/kuronia_battle_mega.h."""
import numpy as np
from PIL import Image
H = 14; b = Image.open('tools/kuronia/battle_look/mech_bar.png').convert('RGBA'); bw, bh = b.size; o = Image.new('RGBA', (23, H))
for (sx0, sx1, dx0, dx1) in ((0, 11, 0, 11), (11, bw - 11, 11, 12), (bw - 11, bw, 12, 23)):
    for (sy0, sy1, dy0, dy1) in ((0, 3, 0, 3), (3, bh - 3, 3, H - 3), (bh - 3, bh, H - 3, H)): o.paste(b.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), 0), (dx0, dy0))
a = np.array(o).astype(int); cols = sorted({tuple(p[:3]) for p in a.reshape(-1, 4).tolist() if p[3] > 127}, key=sum); assert len(cols) <= 5, cols; cols += [cols[-1]] * (5 - len(cols))
v = np.zeros((H, 23), int)
for i, c in enumerate(cols): v[(a[..., :3] == c).all(2) & (a[..., 3] > 127)] = i + 1
s = np.array(Image.open('graphics/items/icons/charizardite_x.png'))[5:19, 5:19] != 0
for f in __import__('glob').glob('graphics/items/icons/*ite.png'):
    q = np.array(Image.open(f)); ys, xs = np.where(q != 0)
    if (xs.max() - xs.min(), ys.max() - ys.min()) == (13, 13): assert ((q[5:19, 5:19] != 0) == s).all(), f
row = lambda r: ', '.join(map(str, r))
L = ['// Made by tools/kuronia/battle_look/mega_bar.py: the Mega Evolution toggle\'s bar and the shape of a Mega Stone\'s icon.',
     '#define MEGA_BAR_HEIGHT %d' % H, '#define MEGA_BAR_END 11',
     '// the bar\'s colors, dark to light', 'static const u16 sMegaBarColors[5] = {%s};' % ', '.join('RGB(%d, %d, %d)' % tuple(x >> 3 for x in c) for c in cols),
     'static const u8 sMegaBarLeft[MEGA_BAR_HEIGHT][MEGA_BAR_END] =', '{'] + ['    {%s},' % row(r[:11]) for r in v] + ['};',
     'static const u8 sMegaBarMiddle[MEGA_BAR_HEIGHT] = {%s};' % row(v[:, 11]),
     'static const u8 sMegaBarRight[MEGA_BAR_HEIGHT][MEGA_BAR_END] =', '{'] + ['    {%s},' % row(r[12:]) for r in v] + ['};',
     '// a Mega Stone\'s icon, 14x14: each row\'s pixels as bits (bit 0 the leftmost)', 'static const u16 sMegaStoneShape[14] = {%s};' % ', '.join('0x%04X' % sum(1 << i for i in range(14) if r[i]) for r in s), '']
open('src/data/kuronia_battle_mega.h', 'w').write('\n'.join(L))
