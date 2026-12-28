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
SHARE_HEX = (60, 68, 38)                # the same meter on the screen that moves effort between stats: at the left, larger
HEX = (166, 68, 36)                     # the meter: its center and how far its corners are
BAR = (229, 22, 5, 92)                  # the effort bar's inside: x, y, width, height
BAG = (28, 16)                          # where the bag hangs from: the middle of its top
PIC = (78, 80)                          # the Pokémon's picture, its center
ICON = (58, 128, 25)                    # the party's icons: the first one's center, and how far apart
NAMES = ['Saco_Reinicio'] + [f'Saco_{s}_{z}' for s in ('de_PS', 'Ataque', 'Defensa', 'Velocidad', 'ataque_especial', 'Defensa_Especial') for z in 'SML'] + ['Saco_Reinicio', 'Saco_Relax'] + ['token_S', 'token_M', 'token_L']
# the last three give tokens: drawn here over the shape of Noom's plain bag as his own are built (Gimmighoul roaming, in its chest, Gholdengo)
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

# Noom's bags: one flat color per part of a Pokémon's body, its markings as flat marks, and the same light on every bag: the first column and the
# twelfth and thirteenth a tone lighter, the last two lighter still, the rim and the foot's band darker. Three bags are a line of evolutions.
def template():
    a = np.asarray(Image.open(SRC + '/Saco_Reinicio.png').convert('RGBA')).copy(); x0, y0, x1, y1 = Image.fromarray(a).getbbox(); return a[y0:y1, x0:x1]
def built(region, marks=()):
    """region(x, y) gives the body's flat color at a pixel of the 17x47 bag; marks are (x, y, color) painted flat over it"""
    a = template(); line = (40, 40, 40); body = {(184, 200, 216), (144, 160, 184), (224, 232, 240)}; trim = (120, 128, 136); lit = lambda c, k: tuple(min(255, int(v * k) >> 3 << 3) for v in c)
    for y in range(13, 46):
        for x in range(17):
            p = tuple(int(v) for v in a[y, x, :3])
            if not a[y, x, 3] or p == line or (p not in body and p != trim) or (p == trim and (x < 2 or x > 14) and y < 43 and y != 15): continue
            k = 1.0 if 2 <= x <= 11 else 1.25 if x in (1, 12, 13) else 1.5
            if p == trim and (y == 15 or y >= 43): k = .6           # the rim and the band of the foot
            c = region(x, y); a[y, x, :3] = c[:3] if len(c) == 4 else lit(c, k)       # a fourth value: flat, no light on it (the palette has fifteen colors)
    for x, y, c in marks: a[y, x, :3] = c
    return a
def token_bag(z):
    """the three bags that give tokens: Gimmighoul roaming, Gimmighoul in its chest, Gholdengo, from their pictures in graphics/pokemon"""
    EYE, DARK_, GOLD, GOLDD, SILV = (248, 216, 56), (40, 40, 40), (232, 184, 48), (168, 112, 24), (160, 168, 168); row = lambda y, xs, c: [(x, y, c) for x in xs]      # dark and silver are the chain's own
    eyes = lambda y: row(y - 1, (4, 5, 6, 10, 11, 12), DARK_) + row(y, (4, 6, 10, 12), DARK_) + row(y + 1, (4, 5, 6, 10, 11, 12), DARK_) + [(5, y, EYE), (11, y, EYE)]
    coin = lambda cx, cy: [(cx + dx, cy + dy, GOLDD if abs(dx) + abs(dy) == 3 or (abs(dx) == 2 and abs(dy) == 2) else GOLD) for dx in range(-2, 3) for dy in range(-2, 3) if abs(dx) + abs(dy) < 4] + [(cx - 1, cy - 1, (248, 232, 136))]
    if z == 0:      # grey all over, its two yellow eyes in dark sockets, the yellow tips of its antennae above, the coin it carries below
        return built(lambda x, y: (144, 160, 184), eyes(22) + [(3, 17, EYE), (4, 17, EYE), (12, 17, EYE), (13, 17, EYE)] + row(27, (7, 8, 9), (80, 80, 80)) + coin(8, 34))
    if z == 1:      # the chest: dark red between gold trims, its silver lock on the lid; it looks out of the dark between lid and box
        red, trim = (144, 48, 64), (184, 144, 56)
        return built(lambda x, y: trim if y < 18 else red if y < 23 else trim if y < 25 else (40, 40, 40, 1) if y < 31 else trim if y < 33 else red if y < 41 else trim,
                     row(19, (7, 8, 9), SILV) + row(20, (7, 8, 9), SILV) + row(21, (8,), SILV) + [(5, 27, EYE), (6, 27, EYE), (10, 27, EYE), (11, 27, EYE), (5, 28, EYE), (6, 28, EYE), (10, 28, EYE), (11, 28, EYE)] + row(36, (7, 8, 9), trim) + row(37, (7, 8, 9), trim))
    # Gholdengo: gold, its face drawn in orange, orange rings down its body, the black belt with its silver buckle
    gold, ring = (248, 200, 56), (224, 128, 32)
    return built(lambda x, y: (40, 40, 40, 1) if 33 <= y < 36 else ring if y in (29, 31, 38, 41) else gold,
                 row(19, (5, 11), ring) + row(20, (4, 6, 10, 12), ring) + row(21, (4, 6, 10, 12), ring) + row(22, (5, 11), ring) + row(24, (6, 10), ring) + row(25, (7, 8, 9), ring) + row(33, (3, 4), SILV) + row(34, (2, 3, 4, 5), SILV) + row(35, (3, 4), SILV))

def nine(fill, edge, corner=None):
    """nine tiles for a box of any size: its corners, sides and middle, a line of `edge` along the outside; `corner`: marks of that color at the corners"""
    out = []
    for r in range(3):
        for c in range(3):
            t = np.full((8, 8), fill, np.uint8)
            if r == 0: t[0, :] = edge
            if r == 2: t[7, :] = edge
            if c == 0: t[:, 0] = edge
            if c == 2: t[:, 7] = edge
            if corner is not None and r != 1 and c != 1:
                y = 0 if r == 0 else 7; x = 0 if c == 0 else 7; t[y, (slice(0, 5) if c == 0 else slice(3, 8))] = corner; t[(slice(0, 5) if r == 0 else slice(3, 8)), x] = corner
            out.append(t)
    return out
def panel_tiles():
    """the panel of the bags kept, on layer 1: tiles 4 to 12 a box (the tray and the text's), 13 to 21 a cell, 22 to 30 the chosen cell, 31 an empty cell's cross"""
    plus = np.full((8, 8), 8, np.uint8); plus[3, 1:6] = 9; plus[1:6, 3] = 9
    return nine(8, 10) + nine(8, 9) + nine(9, 10, 7) + [plus]
def bag(kind):
    """a bag as 32x64, its hook at the middle of the top row (the source's own first row), in at most fifteen colors"""
    if NAMES[kind].startswith('token'): t = token_bag('SML'.index(NAMES[kind][-1])); a = np.zeros((50, 17, 4), np.uint8); a[1:48] = t
    else: im = Image.open(f'{SRC}/{NAMES[kind]}.png').convert('RGBA'); x0, y0, x1, y1 = im.getbbox(); im = im.crop((x0, 0, x1, 50)); a = np.asarray(im).copy()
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
    order = [np.zeros((8, 8), np.uint8), np.full((8, 8), 8, np.uint8), np.full((8, 8), 15, np.uint8), np.full((8, 8), 9, np.uint8)] + panel_tiles(); seen = {t.tobytes(): n for n, t in enumerate(order)}      # 0 clear, 1 the panel's teal, 2 dark, 3 the chosen cell's light teal
    share = np.asarray(background(hexc=SHARE_HEX, effort=False, tray=False))
    for name, pic in (('bg', px), ('share', np.array([[idx[tuple(int(v) for v in p)] for p in row] for row in share], np.uint8))):       # both grounds out of one set of tiles
        tmap = np.zeros((20, 32), np.uint16)
        for ty in range(20):
            for tx in range(30):
                t = pic[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]; k = t.tobytes()
                if k not in seen: seen[k] = len(order); order.append(t)
                tmap[ty, tx] = seen[k] | 1 << 12
        tmap.astype('<u2').tofile(f'{OUT}/{name}.bin')
    sheet = np.zeros((-(-len(order) // 16) * 8, 128), np.uint8)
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
        '#define KTRAIN_SHARE_HEX_X %d\n#define KTRAIN_SHARE_HEX_Y %d\n#define KTRAIN_SHARE_HEX_R %d' % SHARE_HEX,
        '#define KTRAIN_BAR_X %d\n#define KTRAIN_BAR_Y %d\n#define KTRAIN_BAR_W %d\n#define KTRAIN_BAR_H %d' % BAR,
        '#define KTRAIN_BAG_X %d\n#define KTRAIN_BAG_Y %d' % BAG, '#define KTRAIN_PIC_X %d\n#define KTRAIN_PIC_Y %d' % PIC, '#define KTRAIN_ICON_X %d\n#define KTRAIN_ICON_Y %d\n#define KTRAIN_ICON_STEP %d' % ICON,
        '#define KTRAIN_BAG_KINDS %d' % len(NAMES), '']))
    print(f'{OUT}: {len(order)} tiles')
if __name__ == '__main__': main()
