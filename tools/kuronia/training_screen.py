#!/usr/bin/env python3
"""Art of the base training (src/kuronia_training.c): X/Y and Omega Ruby/Alpha Sapphire's Super Training as its lower screen shows it, redrawn
for 240x160: the blue field with its grid and crosses, the grey frame above with the name's teal plate, the six-sided meter at the right with the
effort bar beside it, the party's tray below with the round green button of the bags. The bags are Noom's (graphics/kuronia/training/src).
Run from the project's root. Writes graphics/kuronia/training/{bg.png,bg.pal,bg.bin,bags.png,bag_NN.pal,cursor.png} and src/data/kuronia_training.h.

Palettes. The ground (BG palette 1), sixteen colors: 0 the field's blue (also the screen's backdrop), then its grid, crosses and shade, four
greys of the frame, three teals, two of the meter, two greens, the bar's near-black. The window's (palette 0) is listed in TEXT below.
Each bag has its own sixteen colors (0 clear): one OBJ palette for the one that hangs, a BG palette for each of the twelve kept in the panel."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
OUT, SRC = 'graphics/kuronia/training', 'graphics/kuronia/training/src'
B0, B1, B2, B3 = (24, 120, 216), (64, 160, 240), (136, 208, 248), (16, 96, 184)
G0, G1, G2, G3 = (40, 44, 56), (80, 88, 104), (128, 136, 152), (192, 200, 208)
T0, T1, T2 = (16, 152, 144), (56, 200, 184), (160, 240, 224)
H0, H1 = (48, 176, 200), (120, 224, 232)
L0, L1 = (112, 200, 24), (192, 240, 80)
DARK = (8, 8, 16)
BG = [B0, B1, B2, B3, G0, G1, G2, G3, T0, T1, T2, H0, H1, L0, L1, DARK]
# the window: 0 clear, 1 white, 2 a key's grey, 3 the letters' dark edge, 4 the base stats' green, 5 the effort's yellow, 6 the shapes' light edge,
# 7 HP's lime, 8 Attack's yellow, 9 Defense's orange, 10 Speed's magenta, 11 the special ones' blue, 12 the bar, 13 its line, 14 the effort bar's fill, 15 its empty part and the panel's dark teal
TEXT = [B0, (248, 248, 248), (136, 152, 176), DARK, (16, 144, 96), (224, 240, 96), (208, 255, 176), (168, 232, 56), (248, 216, 48), (248, 152, 40), (240, 104, 224), (112, 176, 255), (8, 8, 16), (56, 144, 224), (120, 224, 80), (16, 72, 96)]
HEX = (166, 68, 36)                     # the meter: its center and how far its corners are
BAR = (229, 22, 5, 92)                  # the effort bar's inside: x, y, width, height
BAG = (28, 16)                          # where the bag hangs from: the middle of its top
PIC = (78, 80)                          # the Pokémon's picture, its center
ICON = (58, 128, 25)                    # the party's icons: the first one's center, and how far apart
NAMES = ['Saco_Reinicio'] + [f'Saco_{s}_{z}' for s in ('de_PS', 'Ataque', 'Defensa', 'Velocidad', 'ataque_especial', 'Defensa_Especial') for z in 'SML'] + ['Saco_Reinicio', 'Saco_Relax']
# kind 0 is the empty bag everyone has (the reset one's shape in slate); then HP, Attack, Defense, Speed, Sp. Atk, Sp. Def in S, M, L (the game's order of stats); then reset, soothing

def corner(k, v=1.0, c=HEX): return (c[0] + c[2] * v * math.sin(k * math.pi / 3), c[1] - c[2] * v * math.cos(k * math.pi / 3))
def background(hexc=HEX, effort=True, tray=True):
    """the ground; the sketches of other layouts ask for the meter elsewhere (or nowhere: None), no effort bar, no tray"""
    im = Image.new('RGB', (240, 160), B0); d = ImageDraw.Draw(im)
    d.rectangle((0, 100, 239, 143), fill=B3)                                   # the field darkens toward the tray

    for x in range(8, 240, 16): d.line((x, 16, x, 143), fill=B1)
    for y in range(24, 144, 16): d.line((0, y, 239, y), fill=B1)
    for x in range(8, 240, 32):
        for y in range(24, 144, 32): d.line((x - 3, y, x + 3, y), fill=B2); d.line((x, y - 3, x, y + 3), fill=B2)
    # the meter
    if hexc:
        q = [corner(k, 1, hexc) for k in range(6)]; d.polygon(q, fill=H0)
        for k in range(6): d.line((hexc[0], hexc[1]) + corner(k, 1, hexc), fill=H1)
        h = [corner(k, .5, hexc) for k in range(6)]; d.line(h + [h[0]], fill=H1); d.line(q + [q[0]], fill=H1)
    # the effort bar's case
    x, y, w, hh = BAR
    if effort: d.rectangle((x - 2, y - 2, x + w + 1, y + hh + 1), fill=G0); d.rectangle((x - 1, y - 1, x + w, y + hh), fill=G2); d.rectangle((x, y, x + w - 1, y + hh - 1), fill=DARK)
    # the frame above: grey, with the name's plate in the middle, a grey plate at its left and the level's teal one at its right
    d.polygon([(0, 0), (239, 0), (239, 10), (228, 16), (188, 16), (180, 20), (60, 20), (52, 16), (12, 16), (0, 10)], fill=G0)
    d.line([(0, 10), (12, 16), (52, 16), (60, 20), (180, 20), (188, 16), (228, 16), (239, 10)], fill=G2)
    d.polygon([(70, 2), (170, 2), (164, 17), (76, 17)], fill=T0); d.line([(70, 2), (170, 2)], fill=T2); d.line([(76, 17), (164, 17)], fill=T1); d.line([(70, 2), (76, 17)], fill=T1); d.line([(170, 2), (164, 17)], fill=T1)
    d.polygon([(16, 2), (64, 2), (69, 13), (20, 13)], fill=G1); d.line([(16, 2), (64, 2)], fill=G3); d.line([(24, 7), (44, 7)], fill=G2)
    d.polygon([(176, 2), (224, 2), (220, 13), (171, 13)], fill=T0); d.line([(176, 2), (224, 2)], fill=T2)
    d.rectangle((BAG[0] - 3, 14, BAG[0] + 3, 17), fill=G2); d.rectangle((BAG[0] - 1, 15, BAG[0] + 1, 16), fill=G0)        # the hook
    if tray:
        # the tray below, with the round button of the bags at its right
        d.polygon([(0, 124), (20, 124), (36, 134), (204, 134), (220, 124), (239, 124), (239, 143), (0, 143)], fill=G0)
        d.line([(0, 124), (20, 124), (36, 134), (204, 134), (220, 124), (239, 124)], fill=G2)
        d.polygon([(44, 118), (196, 118), (186, 140), (54, 140)], fill=T0); d.line([(44, 118), (196, 118)], fill=T2); d.line([(54, 140), (186, 140)], fill=T1); d.line([(44, 118), (54, 140)], fill=T1); d.line([(196, 118), (186, 140)], fill=T1)
        cx, cy = 218, 128; d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=G0); d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=L0); d.arc((cx - 10, cy - 10, cx + 10, cy + 10), 190, 300, fill=L1, width=2)
        d.line((cx, cy - 9, cx, cy - 6), fill=G0); d.rounded_rectangle((cx - 4, cy - 6, cx + 4, cy + 8), 2, fill=G0); d.line((cx - 2, cy - 1, cx + 2, cy - 1), fill=L1)          # a bag
    d.rectangle((0, 144, 239, 159), fill=DARK)
    return im

def bag(kind):
    """a bag as 32x64, its hook at the middle of the top row (the source's own first row), in at most fifteen colors"""
    im = Image.open(f'{SRC}/{NAMES[kind]}.png').convert('RGBA'); x0, y0, x1, y1 = im.getbbox(); im = im.crop((x0, 0, x1, 50)); a = np.asarray(im).copy()
    if kind == 0:                       # the empty bag: the reset one's shape in slate
        v = a[..., :3].astype(float); g = v @ [.3, .59, .11]; a[..., 0] = (g * .50 + 14).clip(0, 255); a[..., 1] = (g * .56 + 18).clip(0, 255); a[..., 2] = (g * .72 + 30).clip(0, 255)
    o = np.zeros((64, 32, 4), np.uint8); w = a.shape[1]; o[:50, 16 - w // 2:16 - w // 2 + w] = a; o[o[..., 3] < 128] = 0; return o
def indexed(a):
    cols = sorted({tuple(int(v) for v in p[:3]) for p in a.reshape(-1, 4) if p[3]}); assert len(cols) <= 15, len(cols); n = {c: i + 1 for i, c in enumerate(cols)}
    return np.array([[n[tuple(int(v) for v in p[:3])] if p[3] else 0 for p in row] for row in a], np.uint8), [(255, 0, 255)] + cols + [(0, 0, 0)] * (15 - len(cols))
def jasc(path, pal): open(path, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % tuple(c) for c in pal))
q5 = lambda c: tuple(v >> 3 for v in c)

def main():
    os.makedirs(OUT, exist_ok=True); a = np.asarray(background()); idx = {c: i for i, c in enumerate(BG)}
    px = np.array([[idx[tuple(int(v) for v in p)] for p in row] for row in a], np.uint8)
    order = [np.zeros((8, 8), np.uint8), np.full((8, 8), 8, np.uint8), np.full((8, 8), 15, np.uint8), np.full((8, 8), 9, np.uint8)]; seen = {t.tobytes(): n for n, t in enumerate(order)}      # 0 clear, 1 the panel's teal, 2 dark, 3 the chosen cell's light teal
    tmap = np.zeros((20, 32), np.uint16)
    for ty in range(20):
        for tx in range(30):
            t = px[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]; k = t.tobytes()
            if k not in seen: seen[k] = len(order); order.append(t)
            tmap[ty, tx] = seen[k] | 1 << 12
    tmap.astype('<u2').tofile(OUT + '/bg.bin'); sheet = np.zeros((-(-len(order) // 16) * 8, 128), np.uint8)
    for n, t in enumerate(order): sheet[n // 16 * 8:n // 16 * 8 + 8, n % 16 * 8:n % 16 * 8 + 8] = t
    i = Image.fromarray(sheet, 'P'); i.putpalette([v for c in BG for v in c]); i.save(OUT + '/bg.png', bits=4); jasc(OUT + '/bg.pal', BG)
    # the bags: one sheet of 21 pieces of 32x64, each with its own palette
    big = np.zeros((64, 32 * len(NAMES)), np.uint8); pals = []
    for k in range(len(NAMES)): p, pal = indexed(bag(k)); big[:, k * 32:k * 32 + 32] = p; pals.append(pal); jasc(f'{OUT}/bag_{k:02d}.pal', pal)
    i = Image.fromarray(big, 'P'); i.putpalette([v for c in pals[1] for v in c]); i.save(OUT + '/bags.png', bits=4)
    # the panel's cursor: a white arrow pointing down, dark around
    c = np.zeros((16, 16), np.uint8); rows = ['..XXXXXXXXXX....', '..XOOOOOOOOX....', '...XOOOOOOX.....', '....XOOOOX......', '.....XOOX.......', '......XX........']
    for y, r in enumerate(rows):
        for x, ch in enumerate(r): c[y + 4, x] = {'.': 0, 'X': 2, 'O': 1}[ch]
    i = Image.fromarray(c, 'P'); i.putpalette([255, 0, 255, 248, 248, 248, 8, 8, 16] + [0] * 39); i.save(OUT + '/cursor.png', bits=4)
    rgb = lambda c: 'RGB(%d, %d, %d)' % q5(c)
    open('src/data/kuronia_training.h', 'w').write('\n'.join([
        '// Made by tools/kuronia/training_screen.py: the base training\'s colors and places. Do not edit.',
        '// the window: 0 clear (the field\'s blue), 1 white, 2 a key\'s grey, 3 dark, 4 the base stats\' green, 5 the effort\'s yellow, 6 the shapes\' edge, 7 to 11 the stats\' letters (HP, Attack, Defense, Speed, the special ones), 12 the bar, 13 its line, 14 the effort bar\'s fill, 15 dark teal',
        'static const u16 sKTrainTextPal[16] = {%s};' % ', '.join(rgb(c) for c in TEXT),
        '#define KTRAIN_HEX_X %d\n#define KTRAIN_HEX_Y %d\n#define KTRAIN_HEX_R %d' % HEX,
        '#define KTRAIN_BAR_X %d\n#define KTRAIN_BAR_Y %d\n#define KTRAIN_BAR_W %d\n#define KTRAIN_BAR_H %d' % BAR,
        '#define KTRAIN_BAG_X %d\n#define KTRAIN_BAG_Y %d' % BAG, '#define KTRAIN_PIC_X %d\n#define KTRAIN_PIC_Y %d' % PIC, '#define KTRAIN_ICON_X %d\n#define KTRAIN_ICON_Y %d\n#define KTRAIN_ICON_STEP %d' % ICON,
        '#define KTRAIN_BAG_KINDS %d' % len(NAMES), '']))
    print(f'{OUT}: {len(order)} tiles')
if __name__ == '__main__': main()
