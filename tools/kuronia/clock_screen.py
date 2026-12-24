#!/usr/bin/env python3
"""Builds the wall clock's pictures (src/kuronia_clock.c), from the project's root: src/data/kuronia_clock_backdrop.h (all that never changes: the
bag's backdrop with a clock for its icon, the dial, both panels, the bar) and graphics/kuronia/clock/digits.png (0 to 9 and the colon, the
game's normal letter twice as large, 16x32 each, in the bag's palette). The sketch is tools/title_mock/ui_mocks.py's "reloj"."""
import math, os, sys
sys.argv = sys.argv[:1]; sys.path.insert(0, 'tools/title_mock'); sys.path.insert(0, 'tools/kuronia')
import numpy as np
from PIL import Image, ImageDraw
import ui_kit as k, bag_screen as bag
CX, CY, R = 70, 87, 50
def backdrop():
    im = k.b.backdrop(); d = ImageDraw.Draw(im); b = k.b; cy = (140, 240, 250)
    d.ellipse((9, 6, 27, 24), outline=cy, width=2); d.line((18, 15, 18, 10), fill=cy); d.line((18, 15, 22, 17), fill=cy)
    d.ellipse((CX - R + 2, CY - R + 2, CX + R + 2, CY + R + 2), fill=(4, 6, 10)); d.ellipse((CX - R, CY - R, CX + R, CY + R), fill=(20, 26, 42), outline=b.EDGE_ON, width=2); d.ellipse((CX - R + 5, CY - R + 5, CX + R - 5, CY + R - 5), outline=(38, 52, 84))
    for i in range(60):
        r0, col = (R - 11, k.W) if i % 15 == 0 else (R - 9, k.LINE) if i % 5 == 0 else (R - 6, (60, 74, 104)); q = i * math.pi / 30; d.line((CX + r0 * math.sin(q), CY - r0 * math.cos(q), CX + (R - 5) * math.sin(q), CY - (R - 5) * math.cos(q)), fill=col, width=2 if i % 5 == 0 else 1)
    k.panel(im, 132, 44, 232, 92, 17); k.panel(im, 132, 98, 232, 132); d = ImageDraw.Draw(im); d.rectangle((0, 144, 239, 159), fill=k.BACK); d.line((0, 144, 239, 144), fill=k.LINE); return im.convert('RGB')
def digits():
    o = np.zeros((32, 176), np.uint8)
    for i, ch in enumerate('0123456789:'):
        im = Image.new('RGBA', (16, 16)); k.m.text(im, 0, 0, ch, 'normal', k.W, k.INK); a = np.asarray(im); p = np.where(a[..., 3] == 0, 0, np.where(a[..., 0] > 128, bag.WHITE, bag.SHADOW)).astype(np.uint8)[:, :8]
        o[:, i * 16:i * 16 + 16] = p.repeat(2, 0).repeat(2, 1)
    im = Image.fromarray(o, 'P'); im.putpalette([v for c in bag.UI for v in c]); os.makedirs('graphics/kuronia/clock', exist_ok=True); im.save('graphics/kuronia/clock/digits.png')
def main():
    digits(); tiles, tmap, pals = bag.pack(backdrop()); print(len(tiles), 'tiles', len(pals), 'palettes'); assert len(pals) <= len(bag.SLOTS)
    with open('src/data/kuronia_clock_backdrop.h', 'w') as f:
        f.write('// Made by tools/kuronia/clock_screen.py\n\nstatic const u32 sBackdropTiles[] =\n{\n')
        for t in tiles: f.write('    ' + ' '.join('0x' + ''.join('%X' % v for v in reversed(r)) + ',' for r in t) + '\n')
        w = [0 if e == 0 else e[0] | bag.SLOTS[e[1]] << 12 for e in tmap]
        f.write('};\n\nstatic const u16 sBackdropMap[32 * 20] =\n{\n' + ''.join('    ' + ' '.join('0x%04X,' % v for v in w[r * 32:r * 32 + 32]) + '\n' for r in range(20)))
        f.write('};\n\nstatic const u8 sBackdropPalSlots[] = {' + ', '.join(str(bag.SLOTS[i]) for i in range(len(pals))) + '};\n\nstatic const u16 sBackdropPals[][16] =\n{\n')
        for q in pals: f.write('    {' + ', '.join('RGB(%d, %d, %d)' % c for c in [(0, 0, 0)] + q) + '},\n')
        f.write('};\n')
if __name__ == '__main__': main()
