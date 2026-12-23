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
                           7: PLATE, 8: (20, 22, 30),
                           2: (255, 72, 64), 3: (255, 232, 72), 4: (72, 232, 255), 5: (200, 202, 210)})   # the pills: red, yellow, cyan, quiet letters
jasc(D + 'textbox_1.pal', {1: (30, 31, 37), 2: SLATE, 3: EDGE, 5: BAND, 7: PLATE, 9: SLATE, 10: EDGE, 11: (44, 46, 54)})
im = Image.open(D + 'textbox.png'); a = np.array(im)
keep = a[0:8, 8:24].copy()                               # tiles 1 and 2 are the cursor: its arrow stays light (see below)
a[(a == 1) | (a == 5)] = 15                              # the white insides of the menu frames: the band's own dark
if (keep == 9).sum() == 0: a[0:8, 8:24] = keep            # (already redrawn by an earlier run)
out = Image.fromarray(a, 'P'); out.putpalette(im.getpalette()); out.save(D + 'textbox.png')

# The letters of the menus (they were dark on white)
jasc(D + 'text.pal', {14: BAND, 12: WHITE, 13: WHITE, 15: INK, 11: LIGHT})

# The cursor of the text box's own tiles (tiles 1 and 2): a light arrow on the dark band
t = Image.open(D + 'textbox.png'); b = np.array(t)
cur = b[0:8, 8:24]; cur[cur == 9] = 1; cur[cur == 7] = 12
out = Image.fromarray(b, 'P'); out.putpalette(t.getpalette()); out.save(D + 'textbox.png')
# The menus' frame is graphics/battle_interface/kuronia_frame.png (loaded in src/battle_bg.c, LoadBattleMenuWindowGfx)


# ---- The four commands as small pills (Tessera's art/pbs/ui/pill.png, see tools/title_mock/battle_mock.py):
# each drawn twice, quiet and chosen, as 56x24 pictures in the text box's own palette, for the game to put
# into its two command windows. Order: FIGHT, POKéMON, BAG, RUN; quiet then chosen.
def pills(pill_png, root='.'):
    import os, sys
    sys.path.insert(0, os.path.join(root, 'tools/title_mock'))
    sys.argv = [sys.argv[0], root, '/tmp/_f0.png', '/tmp/_menu_old']; Image.new('RGB', (240, 160)).save('/tmp/_f0.png')
    import menu_mock as U
    small = U.Font('latin_small', 'gFontSmallLatinGlyphWidths')
    BODY, GRID, QUIET, LABEL_QUIET, WHITE_I, INK_I, CLEAR = 11, 14, 13, 5, 1, 9, 15
    src = Image.open(pill_png).convert('RGBA')

    def nine(im, w, h, mx, my):
        W0, H0 = im.size; out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        xs = [(0, mx, 0, mx), (mx, W0 - mx, mx, w - mx), (W0 - mx, W0, w - mx, w)]
        ys = [(0, my, 0, my), (my, H0 - my, my, h - my), (H0 - my, H0, h - my, h)]
        for sx0, sx1, dx0, dx1 in xs:
            for sy0, sy1, dy0, dy1 in ys:
                piece = im.crop((sx0, sy0, sx1, sy1)); tile = Image.new('RGBA', (dx1 - dx0, dy1 - dy0))
                for tx in range(0, tile.width, piece.width):
                    for ty in range(0, tile.height, piece.height): tile.paste(piece, (tx, ty))
                out.paste(tile, (dx0, dy0))
        return out

    # Tessera's theme draws the pill tinted with a color and seen through: the chosen one in its command's color
    # at 0.9, the others in white at 0.22. Here that is done over the band's own dark, and the picture's four
    # tones (inside, grid, the corners' middle tone, edge) become four colors of the text box's palette:
    # 11, 14, 10, 13 for a quiet pill (fixed) and 3, 4, 7, 8 for the chosen one (the game sets them for the command).
    shape = np.array(nine(src, 54, 20, 5, 6)).astype(int)
    lum, solid = shape[..., 0], shape[..., 3] > 127
    tone = np.zeros((20, 54), int); tone[lum > 45] = 1; tone[lum > 100] = 2; tone[lum > 200] = 3
    TONES = (33, 57, 128, 255); Q, C = (11, 14, 10, 13), (3, 4, 7, 8)
    mix = lambda tint, alpha, t: tuple(int(round(TONES[t] / 255 * tint[k] * alpha + BAND[k] * (1 - alpha))) for k in range(3))
    jasc(os.path.join(root, D, 'textbox_0.pal'), {**{Q[t]: mix((255, 255, 255), 0.22, t) for t in range(4)}, 2: (232, 72, 64)})
    out = bytearray(); table = []
    for label, tint in (('FIGHT', (255, 72, 64)), ('POKéMON', (255, 255, 255)), ('BAG', (255, 232, 72)), ('RUN', (72, 232, 255))):
        table.append('{' + ', '.join('RGB(%d, %d, %d)' % tuple(v >> 3 for v in mix(tint, 0.9, t)) for t in range(4)) + '}')
        for chosen in (False, True):
            a = np.full((24, 56), CLEAR, np.uint8)
            body = np.full((20, 54), CLEAR, np.uint8)
            for t in range(4): body[solid & (tone == t)] = (C if chosen else Q)[t]
            a[2:22, 1:55] = body
            ink = Image.new('RGBA', (56, 24), (0, 0, 0, 0))
            x = 1 + 27 - small.width(label) // 2
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)): small.draw(ink, x + dx, 6 + dy, label, (255, 0, 0), None)
            small.draw(ink, x, 6, label, (0, 255, 0), None)
            t = np.array(ink)
            a[(t[..., 0] > 127) & (t[..., 3] > 127)] = INK_I
            a[(t[..., 1] > 127) & (t[..., 3] > 127)] = WHITE_I if chosen else LABEL_QUIET
            for ty in range(0, 24, 8):
                for tx in range(0, 56, 8):
                    tile = a[ty:ty + 8, tx:tx + 8]
                    out += (tile[:, 0::2] | tile[:, 1::2] << 4).astype(np.uint8).tobytes()
    open(os.path.join(root, 'src/data/kuronia_pills.h'), 'w').write(
        '// Written by tools/kuronia/battle_ui.py: the four colors of the chosen command pill (palette colors 3, 4, 7, 8),\n'
        '// in the row\'s order: FIGHT, POKéMON, BAG, RUN\nstatic const u16 sKuroniaPillColors[4][4] =\n{\n    ' + ',\n    '.join(table) + ',\n};\n')
    open(os.path.join(root, D, 'kuronia_pills.bin'), 'wb').write(bytes(out))


if __name__ == '__main__':
    import sys
    pills(sys.argv[1] if len(sys.argv) > 1 else 'tools/kuronia/tessera/pill.png')


# ---- The move menu: Tessera's large plate (one drawing; the game colors its frame by the move's type), the
# types' colors (Tessera's kuronia_battle_style.tres) and the types' 16x16 symbols (Tessera's Kuronia addon).
TYPE_COLORS = {'BUG': (145, 161, 25), 'DARK': (98, 77, 78), 'DRAGON': (80, 96, 225), 'ELECTRIC': (250, 192, 0), 'FAIRY': (239, 112, 239),
               'FIGHTING': (255, 128, 0), 'FIRE': (230, 40, 41), 'FLYING': (129, 185, 239), 'GHOST': (112, 65, 112), 'GRASS': (63, 161, 41),
               'GROUND': (145, 81, 33), 'ICE': (61, 206, 243), 'NORMAL': (159, 161, 159), 'POISON': (145, 65, 203), 'PSYCHIC': (239, 65, 121),
               'ROCK': (175, 169, 129), 'STEEL': (96, 161, 184), 'WATER': (41, 128, 239)}


def tiles4(idx):
    out = bytearray()
    for ty in range(0, idx.shape[0], 8):
        for tx in range(0, idx.shape[1], 8):
            t = idx[ty:ty + 8, tx:tx + 8]
            out += (t[:, 0::2] | t[:, 1::2] << 4).astype(np.uint8).tobytes()
    return bytes(out)


def move_menu(root='.'):
    import os
    T = os.path.join(root, 'tools/kuronia/tessera')
    # the plate, 112x48 (its middle cut out): 0 clear, 1 frame, 2 outline, 3 and 5 its woven inside (the dark and the
    # light thread), 4 the frame's shaded side
    im = Image.open(os.path.join(T, 'move_plate.png')).convert('RGBA'); W0, H0 = im.size
    cut = Image.new('RGBA', (112, 48)); cut.paste(im.crop((0, 0, 56, 48)), (0, 0)); cut.paste(im.crop((W0 - 56, 0, W0, 48)), (56, 0))
    a = np.array(cut).astype(int); rgb = a[..., :3]; solid = a[..., 3] > 127
    sat, val = rgb.max(2) - rgb.min(2), rgb.max(2)
    idx = np.zeros((48, 112), np.uint8)
    idx[solid] = 3; idx[solid & (val < 40)] = 2
    idx[solid & (sat > 70)] = 4; idx[solid & (sat > 70) & (val > 200)] = 1
    yy, xx = np.mgrid[0:48, 0:112]                            # the weave: Tessera's own grid of three, kept whole across the cut
    light = (idx == 3) & (val > 63)
    px, py = max(((light[:, :56] & ((xx[:, :56] % 3 == i) | (yy[:, :56] % 3 == j))).sum(), i, j) for i in range(3) for j in range(3))[1:]
    idx[(idx == 3) & ((xx % 3 == px) | (yy % 3 == py))] = 5
    open(os.path.join(root, D, 'kuronia_move_plate.bin'), 'wb').write(tiles4(idx))
    # the types: color, symbol and the symbol's colors, by the game's own names for the types
    lines = ['// Written by tools/kuronia/battle_ui.py: the types\' colors and 16x16 symbols for the battle screen (from Tessera)', '',
             'static const u16 sKuroniaTypeColors[NUMBER_OF_MON_TYPES] =', '{']
    for name, c in TYPE_COLORS.items(): lines.append(f'    [TYPE_{name}] = RGB({c[0] >> 3}, {c[1] >> 3}, {c[2] >> 3}),')
    lines += ['};', '', 'static const u16 sKuroniaTypeIconPals[NUMBER_OF_MON_TYPES][16] =', '{']
    gfx = ['// each symbol is in a 24x24 square (nine tiles), four to the right and one down', 'static const u32 sKuroniaTypeIconGfx[NUMBER_OF_MON_TYPES][72] =', '{']
    for name in TYPE_COLORS:
        icon = Image.open(os.path.join(T, 'type_icons', name.lower() + '.png')).convert('RGBA'); a = np.array(icon); solid = a[..., 3] > 127
        q = Image.fromarray(a[..., :3]).quantize(14, method=Image.MEDIANCUT, dither=Image.NONE)
        ix = np.where(solid, np.asarray(q).astype(int) + 1, 15).astype(np.uint8)      # around the symbol: color 15, the band's dark
        rgb = np.array(q.getpalette()[:42]).reshape(-1, 3) >> 3
        pal = ([0] + [int(r | g << 5 | b << 10) for r, g, b in rgb] + [0] * 15)[:15] + [3 | 3 << 5 | 3 << 10]
        lines.append(f'    [TYPE_{name}] = {{' + ', '.join('0x%04X' % v for v in pal) + '},')
        big = np.full((24, 24), 15, np.uint8); big[1:17, 4:20] = ix
        words = np.frombuffer(tiles4(big), '<u4')
        gfx.append(f'    [TYPE_{name}] = {{' + ', '.join('0x%08X' % v for v in words) + '},')
    lines += ['};', ''] + gfx + ['};', '']
    open(os.path.join(root, 'src/data/kuronia_battle_ui.h'), 'w').write('\n'.join(lines))
    # the band is one plain box on every page of the text box's tile map (the menus had frames of their own)
    p = os.path.join(root, D, 'textbox_map.bin'); m = np.fromfile(p, dtype='<u2').reshape(-1, 32)
    for page in (20, 40):
        m[14 + page:20 + page] = m[14:20]; m[13 + page] = 0
    m.tofile(p)


if __name__ == '__main__':
    move_menu()


# ---- A lower band: 32 pixels instead of 48, so the scene is 16 pixels taller and the player's side stands 16 lower.
KURONIA_ENVIRONMENTS = ('plain', 'tall_grass')


def low_band(root='.'):
    import os
    # the text box's tile map: on each of its three pages, two clear rows and four plain rows of the band's dark
    p = os.path.join(root, D, 'textbox_map.bin'); m = np.fromfile(p, dtype='<u2').reshape(-1, 32)
    for page in (0, 20, 40):
        m[page + 13:page + 16] = 0
        m[page + 16:page + 20] = 0x00A
    m.tofile(p)
    # the battle environments: the player's floor (rows 12 and 13 of each screen) goes down two rows, and the
    # two rows it leaves take the look of the row above them
    env = os.path.join(root, 'graphics/battle_environment')
    for name in sorted(os.listdir(env)):
        for f, screens in (('map.bin', 2), ('anim_map.bin', 1)):
            p = os.path.join(env, name, f)
            if not os.path.exists(p): continue
            if f == 'map.bin' and name in KURONIA_ENVIRONMENTS: continue                  # drawn whole by environment()
            m = np.fromfile(p, dtype='<u2').reshape(screens, 32, 32)
            if (m[:, 14:16] != m[:, 16:18]).any() and f == 'anim_map.bin': continue      # an entry animation that already uses those rows
            if (m[:, 12] == m[:, 11]).all() and (m[:, 13] == m[:, 11]).all(): continue   # done by an earlier run
            m[:, 14:16] = m[:, 12:14]
            m[:, 12] = m[:, 11]; m[:, 13] = m[:, 11]
            m.tofile(p)


if __name__ == '__main__':
    low_band()


# ---- The HP boxes in the shape of Tessera's plates: the name and level stand free above a dark plate with
# slanted ends; the plate holds the HP gauge and, for the player, the HP numbers and the EXP bar.
# Colors (see the top of this file): 2 the plate, 6 its weave, 7 outline, 9 "EXP", 11 the EXP bar's fill.
def health_boxes(root='.'):
    import os
    P, WEAVE, INK_I, CYAN = 2, 6, 7, 9

    def plate(w, h, top, bottom, left, right):
        """left(y), right(y): the plate's edges on each row. Returns indices: outline, weave at both ends, plain middle."""
        a = np.zeros((h, w), np.uint8)
        for y in range(top, bottom + 1):
            x0, x1 = int(round(left(y))), int(round(right(y)))
            for x in range(x0, x1 + 1):
                edge = y in (top, bottom) or x - x0 < 1 or x1 - x < 1
                a[y, x] = INK_I if edge else (WEAVE if (x < x0 + 22 or x > x1 - 14) and (x + y) % 2 == 0 else P)
        for y in range(top + 1, bottom):                            # the slanted ends need a whole outline
            for x in range(w):
                if a[y, x] and (a[y - 1, x] == 0 or a[y + 1, x] == 0): a[y, x] = INK_I
        return a

    def save(name, a):
        p = os.path.join(root, D, name); im = Image.open(p)
        out = Image.fromarray(a, 'P'); out.putpalette(im.getpalette()); out.save(p)

    # the player's: rows 16..39; left end slanted, right end pointed
    a = plate(128, 64, 16, 39, lambda y: 4 + (39 - y) * 14 / 23, lambda y: 113 - abs(y - 27.5) * 9 / 11.5)
    t = np.array(Image.open(os.path.join(root, 'tools/kuronia/tessera/hpbox_player.png')).convert('RGBA')).astype(int)
    cy = (t[..., 2] > 200) & (t[..., 1] > 150) & (t[..., 0] < 90) & (t[..., 3] > 127)        # Tessera's "EXP" letters
    ys, xs = np.nonzero(cy[:, :40])
    if len(xs):
        letters = cy[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        y0 = 39 - 2 - letters.shape[0]
        region = a[y0:y0 + letters.shape[0], 11:11 + letters.shape[1]]
        region[region != 0] = P; region[letters & (region != 0)] = CYAN
    save('healthbox_singles_player.png', a)
    # the foe's: rows 16..27; left end pointed, right end slanted
    b = plate(128, 32, 16, 27, lambda y: 2 + abs(y - 21.5) * 8 / 5.5, lambda y: 96 + (y - 16) * 8 / 11)
    save('healthbox_singles_opponent.png', b)
    # the EXP bar's nine tiles (0 to 8 pixels full), drawn over the plate's last rows
    p = os.path.join(root, D, 'expbar.png'); im = Image.open(p); e = np.zeros((8, 72), np.uint8)
    for n in range(9):
        t8 = np.full((8, 8), P, np.uint8)
        t8[2] = INK_I; t8[5] = INK_I; t8[3:5] = WEAVE; t8[3:5, :n] = 11; t8[7] = INK_I
        e[:, n * 8:n * 8 + 8] = t8
    out = Image.fromarray(e, 'P'); out.putpalette(im.getpalette()); out.save(p)
    # the HP gauge (its own palette, the one inside ball_display.png): white "HP" on dark, white frame, dark slot
    png_palette(os.path.join(root, D, 'ball_display.png').replace(os.path.join(root, ''), '') if False else D + 'ball_display.png',
                {3: (20, 20, 24), 6: (20, 20, 24), 5: (52, 54, 62), 7: (248, 248, 248), 8: (232, 232, 236), 9: (206, 208, 214)})


if __name__ == '__main__':
    health_boxes()


# The third palette of an environment is not the background's: the animation that slides in at the start of a battle
# uses it, and the game's flashes of the background leave it alone. It is kept as it was.
ENTRY_COLORS = {'plain': [(0, 0, 0), (74, 189, 65), (172, 230, 172), (106, 205, 90), (131, 213, 115), (156, 213, 148), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)]}


# ---- A battle environment's background: Tessera's sky-and-grass backdrop with Emerald's own two floors on it
# (the far one where Emerald has it, the near one two tile rows lower, with the low band).
# Two palettes of 15 colors (the game's two for a background), each for a run of tile rows.
def environment(name='plain', root='.'):
    import os
    T = os.path.join(root, 'tools/kuronia/tessera')
    back = np.asarray(Image.open(os.path.join(T, 'backdrop_grass.png')).convert('RGB')).astype(float)
    back = np.repeat(back.mean(1, keepdims=True), 256, axis=1)                # the same all along each line
    canvas = Image.fromarray(back.astype(np.uint8)).convert('RGBA')
    far = Image.open(os.path.join(T, 'emerald_floor_far.png')); near = Image.open(os.path.join(T, 'emerald_floor_near.png'))
    canvas.alpha_composite(far, (113, 49)); canvas.alpha_composite(near, (5, 128 - near.height))
    rgb = np.asarray(canvas.convert('RGB')).astype(float)
    # Two palettes of 15 colors, each for a run of tile rows. Where the run is cut is chosen so that the colors
    # fit best; every pixel then takes its nearest color.
    def fit(y0, y1):
        part = rgb[y0:y1]
        q = Image.fromarray(part.astype(np.uint8)).quantize(15, method=Image.MEDIANCUT, dither=Image.NONE, kmeans=8)
        pal = np.array((q.getpalette() + [0] * 45)[:45]).reshape(15, 3).astype(float); used = max(1, len(q.getpalette()) // 3)
        pal[used:] = pal[0]
        d = ((part[:, :, None, :] - pal[None, None]) ** 2).sum(-1)
        return pal, d.argmin(-1) + 1, np.sqrt(d.min(-1)).sum()
    best = None
    for a in range(2, 12):
        parts = [fit(0, a * 8), fit(a * 8, 128)]
        err = sum(p[2] for p in parts)
        if best is None or err < best[0]: best = (err, a, parts)
    _, cut_a, parts = best; cut_b = 16
    idx = np.zeros((128, 256), np.uint8); pals = []
    for (pal, ix, _), (y0, y1) in zip(parts, ((0, cut_a * 8), (cut_a * 8, 128))):
        idx[y0:y1] = ix; pals.append(np.vstack([[0, 0, 0], pal]))
    if name in ENTRY_COLORS:
        third = ENTRY_COLORS[name]
    else:                                                        # still in the file: this tool always writes it back as it was
        old = open(os.path.join(root, 'graphics/battle_environment', name, 'palette.pal')).read().replace('\r', '').split('\n')
        third = [tuple(int(v) for v in l.split()) for l in old[3 + 32:3 + 48]]
    pals.append(np.array(third, float))                          # the third palette stays the entry animation's
    seen = {bytes(64): 0}; tiles = [np.zeros((8, 8), np.uint8)]; m = np.zeros((2, 32, 32), '<u2')
    for ty in range(16):
        band = 0 if ty < cut_a else 1 if ty < cut_b else 2
        for tx in range(32):
            t = idx[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
            if t.tobytes() not in seen: seen[t.tobytes()] = len(tiles); tiles.append(t)
            m[:, ty, tx] = seen[t.tobytes()] | (2 + band) << 12
    # The second screen has no floors: it is what passes while the two sides slide in, and a floor of its own there
    # was seen going by before the opponent's.
    m[1, :12] = m[0, :12, :1]; m[1, 12:] = m[0, 12:, 31:]
    rows = (len(tiles) + 15) // 16
    sheet = np.zeros((rows * 8, 128), np.uint8)
    for i, t in enumerate(tiles): sheet[(i // 16) * 8:(i // 16) * 8 + 8, (i % 16) * 8:(i % 16) * 8 + 8] = t
    d = os.path.join(root, 'graphics/battle_environment', name)
    out = Image.fromarray(sheet, 'P'); out.putpalette([int(v) for v in pals[0].flatten()] + [0] * (768 - 48)); out.save(os.path.join(d, 'tiles.png'))
    m.tofile(os.path.join(d, 'map.bin'))
    lines = ['JASC-PAL', '0100', '48'] + ['%d %d %d' % tuple(int(v) for v in c) for p in pals for c in p]
    open(os.path.join(d, 'palette.pal'), 'w').write('\r\n'.join(lines) + '\r\n')
    print(name, len(tiles), 'tiles; the palette changes at tile row', cut_a, '; mean error', round(best[0] / (128 * 256), 2))


if __name__ == '__main__':
    for _name in KURONIA_ENVIRONMENTS: environment(_name)


# ---- The band's lit upper edge, as sprites over the text: three 32x8 pieces (the tab's start, its slanted end, the
# plain line). Colors: 1 the accent (grey, or the chosen move's type), 2 the light line, 3 the line under it, 4 the dark rim.
def band_edge(root='.'):
    import os
    from PIL import ImageDraw
    strip = Image.new('P', (96, 8), 0); d = ImageDraw.Draw(strip)
    d.line([(0, 0), (95, 0)], fill=4); d.line([(0, 1), (95, 1)], fill=2); d.line([(0, 2), (95, 2)], fill=3)
    d.polygon([(0, 1), (34, 1), (31, 4), (0, 4)], fill=1)
    a = np.asarray(strip).copy(); a[:, 64:] = a[:, 60:64].repeat(8, axis=1)       # the third piece: the line alone
    out = Image.fromarray(a, 'P')
    out.putpalette([0, 0, 0, 120, 124, 136, 150, 154, 166, 60, 62, 70, 8, 8, 10] + [0] * (768 - 15))
    out.save(os.path.join(root, D, 'kuronia_band_edge.png'))


if __name__ == '__main__':
    band_edge()


# ---- The message's letters get a dark shadow (it was a lilac one), and the arrow that waits for a key is a plain
# red triangle, as in Tessera.
def message_details(root='.'):
    import os
    from PIL import ImageDraw
    jasc(os.path.join(root, D, 'textbox_0.pal'), {6: (40, 40, 48)})
    p = os.path.join(root, 'graphics/fonts/down_arrow_alt.png'); im = Image.open(p)
    a = np.zeros((48, 8), np.uint8)
    for frame in range(3):
        cell = Image.new('P', (8, 16), 0)
        ImageDraw.Draw(cell).polygon([(1, 5), (7, 5), (4, 9)], fill=2)
        a[frame * 16:frame * 16 + 16] = np.asarray(cell)
    out = Image.fromarray(a, 'P'); out.putpalette(im.getpalette()); out.save(p)


if __name__ == '__main__':
    message_details()


# ---- The HP boxes with Tessera's own plates (this replaces what health_boxes() drew).
# The plate's picture goes into the box's sprite as it is; the name, level and gender stand free above it.
#   player: 128x64 sheet, plate at (6, 11)      foe: 128x32 sheet, plate at (2, 11)
# so that the HP line (the plate's row 10) is row 21 of the sheet for both, the player's numbers fill the tile
# row 24..31 and the EXP line is in the tile row under it, starting on a tile's edge.
# The box palette: 1 white, 3 near black, 6 the mesh's dark, 11 its light, 8 grey, 4 the plate's shadow,
# 9 and 14 the two blues, 5 an empty gauge, 10 and 15 the two reds (the female sign).
# (12 and 13 are left alone: the game recolors them for the status marks of the two battlers.)
BOX_COLORS = {(246, 246, 246): 1, (16, 16, 16): 3, (24, 24, 24): 6, (49, 49, 49): 11, (156, 148, 156): 8, (74, 82, 82): 4,
              (0, 189, 246): 9, (0, 123, 156): 14, (255, 49, 65): 10, (148, 32, 49): 15}
# colors the game's own drawing has to itself, so that it can tell them from the plate's: the name's white, the
# yellow of "Lv.", the dark edge round the letters
BOX_OWN_COLORS = {2: (246, 246, 246), 5: (247, 232, 48), 7: (16, 16, 16)}
PLAYER_PLATE_AT, FOE_PLATE_AT = (6, 11), (2, 11)


def tessera_boxes(root='.'):
    import os
    T = os.path.join(root, 'tools/kuronia/tessera')
    rgba = lambda n: np.array(Image.open(os.path.join(T, n + '.png')).convert('RGBA')).astype(int)

    def indexed(a):
        out = np.zeros(a.shape[:2], np.uint8)
        for y in range(a.shape[0]):
            for x in range(a.shape[1]):
                if a[y, x, 3] > 127: out[y, x] = BOX_COLORS[tuple(a[y, x, :3])]
        return out

    for name in ('ball_status_bar', 'healthbox_singles_player', 'healthbox_singles_opponent', 'healthbox_singles_opponent_large',
                 'healthbox_doubles_player', 'healthbox_doubles_opponent', 'healthbox_safari'):
        png_palette(os.path.join(root, D, name + '.png'), {**{i: c for c, i in BOX_COLORS.items()}, **BOX_OWN_COLORS})

    def sheet(name, plate, at, h):
        a = np.zeros((h, 128), np.uint8); p = indexed(rgba(plate))
        assert not p[h - at[1]:].any(), 'the plate does not fit the sheet'; p = p[:h - at[1]]
        a[at[1]:at[1] + p.shape[0], at[0]:at[0] + p.shape[1]] = p
        f = os.path.join(root, D, name); im = Image.open(f)
        out = Image.fromarray(a, 'P'); out.putpalette(im.getpalette()); out.save(f)
        return a

    player = sheet('healthbox_singles_player.png', 'hpbox_player', PLAYER_PLATE_AT, 64)
    sheet('healthbox_singles_opponent.png', 'hpbox_foe', FOE_PLATE_AT, 32)

    # the EXP bar: ten tiles of the sheet's row 32..39, from x = 32. Its nine pictures (0 to 8 pixels full) are the
    # plate's own column there with the two rows of the line drawn, full or empty.
    px, py = PLAYER_PLATE_AT
    column = player[32:40, 40].copy()
    assert (player[32:40, 32:112] == column[:, None]).all(), 'the EXP bar is not the same all along'
    line = [r for r in range(8) if column[r] == 1]; assert len(line) == 2, line
    e = np.zeros((8, 72), np.uint8)
    for n in range(9):
        t8 = np.repeat(column[:, None], 8, axis=1)
        # empty: the plate's own white line; full: Tessera's own fill, dark and bright blue by turns along the line
        for x in range(n):
            t8[line[0], x] = t8[line[1], x] = 9 if x % 2 else 14
        e[:, n * 8:n * 8 + 8] = t8
    f = os.path.join(root, D, 'expbar.png'); im = Image.open(f)
    out = Image.fromarray(e, 'P'); out.putpalette(im.getpalette()); out.save(f)

    # the HP gauge: its sprite lies over the plate, so its tiles hold the one line of the gauge and nothing else
    # (no "HP" letters and no frame of their own: those are the plate's). Row 5 of the tile = row 21 of the sheet.
    row = py + 10 - 16
    fills = {}
    for n in ('green', 'yellow', 'red'):
        fills[n] = [tuple(int(v) for v in rgba('hp_fill_' + n)[r, 0, :3]) for r in (3, 4)]      # the edge rows, the middle row
    png_palette(os.path.join(root, D, 'ball_display.png'), {11: fills['green'][0], 10: fills['green'][1], 13: fills['yellow'][0],
                                                            12: fills['yellow'][1], 15: fills['red'][0], 14: fills['red'][1]})
    # three rows as Tessera's fill has them (dark, bright, dark); where the gauge is empty the tile is clear and the
    # plate's own line shows (grey, white, grey)
    for name, colors, lead in (('hpbar.png', (10,), 3), ('hpbar_anim.png', (12, 14), 0)):
        f = os.path.join(root, D, name); im = Image.open(f); a = np.zeros((8, im.width), np.uint8)
        for k, c in enumerate(colors):
            for n in range(9):
                x = (lead + k * 9 + n) * 8
                a[row - 1, x:x + n] = c + 1; a[row, x:x + n] = c; a[row + 1, x:x + n] = c + 1
        pal = Image.open(os.path.join(root, D, 'ball_display.png')).getpalette()
        out = Image.fromarray(a, 'P'); out.putpalette(pal); out.save(f)

    # what the code draws itself: the HP numbers, the gender sign, the type tabs
    def c_bytes(a): return ', '.join(str(int(v)) for v in np.asarray(a).flatten())
    lines = ['// Written by tools/kuronia/battle_ui.py: pieces of the HP boxes that the game draws itself (from Tessera)', '',
             '#define KURONIA_PLAYER_PLATE_X %d' % px, '#define KURONIA_PLAYER_PLATE_Y %d' % py,
             '#define KURONIA_FOE_PLATE_X %d' % FOE_PLATE_AT[0], '#define KURONIA_FOE_PLATE_Y %d' % FOE_PLATE_AT[1], '']
    d = indexed(rgba('hp_digits'))
    lines += ['// the HP numbers: 0 to 9 and the slash, 8x8 each, in the box palette', 'static const u8 sKuroniaHpDigits[11][64] =', '{']
    lines += ['    {' + c_bytes(d[:, i * 8:i * 8 + 8]) + '},' for i in range(11)] + ['};', '']
    lines += ['// the gender signs, 8x10: male, female', 'static const u8 sKuroniaGender[2][80] =', '{']
    lines += ['    {' + c_bytes(indexed(rgba('gender_' + n))) + '},' for n in ('male', 'female')] + ['};', '']
    # the player's numbers stand on the sheet's tile row 24..31: that row as it is with no numbers, to put back
    def tile_words(t8): return '{' + ', '.join('0x%08X' % sum(int(t8[r, c]) << (4 * c) for c in range(8)) for r in range(8)) + '}'
    lines += ['// the player\'s box, row 24 to 31, with no numbers on it (16 tiles of 4bpp)', 'static const u32 sKuroniaPlayerNumberRow[16][8] =', '{']
    lines += ['    ' + tile_words(player[24:32, tx * 8:tx * 8 + 8]) + ',' for tx in range(16)] + ['};', '']
    # a status mark covers the plate's "HP" letters (three tiles of the row 16..23): those tiles as they are without it
    foe = np.asarray(Image.open(os.path.join(root, D, 'healthbox_singles_opponent.png')))
    # the name and the level stand right over the plate (their line ends at row 17) and their tails and dark edge
    # reach the plate's first rows: those rows as the plate has them, to put back
    assert not player[:18].any() and not foe[:18].any(), 'something of a plate is where the name goes'
    lines += ['// rows 18 to 20 of the boxes as the plates have them: the player\'s, the foe\'s', 'static const u8 sKuroniaPlateRows[2][3][128] =', '{']
    lines += ['    {' + ', '.join('{' + c_bytes(sh[r]) + '}' for r in (18, 19, 20)) + '},' for sh in (player, foe)] + ['};', '']
    lines += ['#define KURONIA_PLAYER_STATUS_TILE (2 * 8 + 4)', '#define KURONIA_FOE_STATUS_TILE (2 * 8 + 2)',
              '// the three tiles a status mark covers, without it: the player\'s, the foe\'s', 'static const u32 sKuroniaStatusTiles[2][3][8] =', '{']
    lines += ['    {' + ', '.join(tile_words(sh[16:24, x:x + 8]) for x in range(x0, x0 + 24, 8)) + '},' for sh, x0 in ((player, 32), (foe, 16))] + ['};', '']
    # the status marks' letters: white (they were the old box's light inside, color 2)
    for name in ('status', 'status2', 'status3', 'status4'):
        f = os.path.join(root, D, name + '.png')
        if not os.path.exists(f): continue
        im = Image.open(f); sa = np.asarray(im).copy()
        if im.mode == 'P' and (sa == 2).any():
            sa[sa == 2] = 1; out = Image.fromarray(sa, 'P'); out.putpalette(im.getpalette()); out.save(f)

    # the type tabs. A pixel of a tab: 0 nothing, 1 near black, 2 the shadow's grey, 3 to 6 the first type's color in
    # four shades (plain, under the mesh, at the edge, both), 7 to 10 the second type's (the player's split tab).
    TB = os.path.join(T, 'type_tabs'); piece = lambda n: np.array(Image.open(os.path.join(TB, n + '.png')).convert('RGBA')).astype(int)
    SHADES = [1.0, 0.84, 0.7, 0.84 * 0.7]

    def tab(back, low, mesh, edge, border, split=None, split_edge=None):
        a = np.zeros((16, 32), np.uint8)
        factor = np.ones((16, 32)); slot = np.zeros((16, 32), int) - 1
        slot[piece(back)[..., 3] > 127] = 0
        if low: slot[piece(low)[..., 3] > 127] = 1
        dark = np.zeros((16, 32), bool)
        if split: dark |= piece(split)[..., 3] > 127
        if split_edge: factor[piece(split_edge)[..., 3] > 127] *= 0.7
        factor[piece(mesh)[..., 3] > 127] *= 0.84; factor[piece(edge)[..., 3] > 127] *= 0.7
        for y in range(16):
            for x in range(32):
                if slot[y, x] >= 0:
                    shade = int(np.argmin([abs(factor[y, x] - s) for s in SHADES]))
                    a[y, x] = 3 + 4 * slot[y, x] + shade
                if dark[y, x]: a[y, x] = 1
        b = piece(border)
        a[(b[..., 3] > 127) & (b[..., 0] < 40)] = 1; a[(b[..., 3] > 127) & (b[..., 0] >= 40)] = 2
        return a

    tabs = [tab('back_foe', None, 'mesh_foe', 'edge_foe', 'border_foe'), tab('back_foe', None, 'mesh_foe', 'edge_foe', 'border_foe_last'),
            tab('back_player', None, 'mesh_player', 'edge_player', 'border_player'),
            tab('back_player', 'back_player_low', 'mesh_player', 'edge_player', 'border_player', 'split_player', 'split_edge_player')]
    lines += ['// the tabs, 32x16: the foe\'s (with another behind it), the foe\'s last, the player\'s of one type, the player\'s split in two',
              'static const u8 sKuroniaTypeTabs[4][16 * 32] =', '{'] + ['    {' + c_bytes(t) + '},' for t in tabs] + ['};', '',
              '// the four shades of a tab, in 256ths of the type\'s color', 'static const u16 sKuroniaTabShades[4] = {%s};' % ', '.join(str(int(round(s * 256))) for s in SHADES), '']
    small = ['// a type\'s symbol at half size, 8x8: 0 nothing, 1 and 2 its two colors, 3 white', 'static const u8 sKuroniaSmallIcons[NUMBER_OF_MON_TYPES][64] =', '{']
    pals = ['static const u16 sKuroniaSmallIconColors[NUMBER_OF_MON_TYPES][2] =', '{']
    cols = ['static const u16 sKuroniaTabTypeColors[NUMBER_OF_MON_TYPES] =', '{']
    for name, c in TYPE_COLORS.items():
        icon = Image.open(os.path.join(T, 'type_icons', name.lower() + '.png')).convert('RGBA').resize((8, 8), Image.LANCZOS)
        ia = np.array(icon).astype(int); solid = ia[..., 3] > 110
        # the symbol as it looks on the tab: laid over the type's color, as the scene does
        over = ia[..., :3] * (ia[..., 3:] / 255.0) + np.array(c) * (1 - ia[..., 3:] / 255.0)
        px = over[solid]; white = (px.min(1) > 200)
        val = np.zeros(len(px), int); val[white] = 3; rest = px[~white]; qp = [0] * 6
        if len(rest):
            lum = rest.sum(1); cutoff = np.median(lum); hi = lum > cutoff
            if hi.all() or not hi.any(): hi = np.zeros(len(rest), bool)
            val[~white] = np.where(hi, 2, 1)
            lo_c = rest[~hi].mean(0); hi_c = rest[hi].mean(0) if hi.any() else lo_c
            qp = [int(v) for v in lo_c] + [int(v) for v in hi_c]
        grid = np.zeros((8, 8), int); grid[solid] = val
        small.append(f'    [TYPE_{name}] = {{' + c_bytes(grid) + '},')
        pals.append(f'    [TYPE_{name}] = {{RGB({qp[0] >> 3}, {qp[1] >> 3}, {qp[2] >> 3}), RGB({qp[3] >> 3}, {qp[4] >> 3}, {qp[5] >> 3})}},')
        cols.append(f'    [TYPE_{name}] = RGB({c[0] >> 3}, {c[1] >> 3}, {c[2] >> 3}),')
    lines += small + ['};', ''] + pals + ['};', ''] + cols + ['};', '']
    open(os.path.join(root, 'src/data/kuronia_healthbox.h'), 'w').write('\n'.join(lines))


if __name__ == '__main__':
    tessera_boxes()


# ---- The move plates exactly as Tessera's: its plate pictures (one per type, quiet and lit; all the same picture in
# other colors) made 116x48 by cutting out the middle, two by two with no gap: at (4, 14), (120, 14), (4, 64), (120, 64).
# On the 8-pixel grid that is four different cells of tiles; their tiles are stored once (many repeat).
# Colors 1 to 7 of a plate's palette are the picture's own seven, per type and state.
def exact_plates(root='.'):
    import os
    T = os.path.join(root, 'tools/kuronia/tessera/move_plates')

    def cut(name):
        im = Image.open(os.path.join(T, name + '.png')).convert('RGBA'); W0, H0 = im.size; out = Image.new('RGBA', (116, 48))
        out.paste(im.crop((0, 0, 58, 24)), (0, 0)); out.paste(im.crop((W0 - 58, 0, W0, 24)), (58, 0))
        out.paste(im.crop((0, H0 - 24, 58, H0)), (0, 24)); out.paste(im.crop((W0 - 58, H0 - 24, W0, H0)), (58, 24))
        return np.array(out).astype(int)

    ref = cut('move_electric_normal')
    colors, inv = np.unique(ref.reshape(-1, 4), axis=0, return_inverse=True); idx = inv.reshape(48, 116).astype(np.uint8)
    assert len(colors) == 8 and colors[0][3] == 0
    spots = [tuple(np.argwhere(idx == i)[0]) for i in range(1, 8)]                     # one pixel of each color

    tiles, order, maps = {}, [], {}
    for key, (h, ox, oy) in (('TopLeft', (56, 4, 6)), ('TopRight', (56, 0, 6)), ('BottomLeft', (48, 4, 0)), ('BottomRight', (48, 0, 0))):
        cell = np.zeros((h, 120), np.uint8); cell[oy:oy + 48, ox:ox + 116] = idx; m = []
        for ty in range(h // 8):
            for tx in range(15):
                t = cell[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
                if t.tobytes() not in tiles: tiles[t.tobytes()] = len(order); order.append(t)
                m.append(tiles[t.tobytes()])
        maps[key] = m
    sheet = np.zeros((8, 8 * len(order)), np.uint8)
    for i, t in enumerate(order): sheet[:, i * 8:i * 8 + 8] = t
    open(os.path.join(root, D, 'kuronia_move_plate.bin'), 'wb').write(tiles4(sheet))

    lines = ['', '// The move plates (tools/kuronia/battle_ui.py, exact_plates): the tiles of each of the four cells, and the',
             '// seven colors of each type\'s plate, quiet and lit.', '#define KURONIA_PLATE_TILES %d' % len(order)]
    for key, m in maps.items():
        lines += ['static const u8 sKuroniaPlateMap_%s[] = {%s};' % (key, ', '.join(map(str, m)))]
    lines += ['static const u16 sKuroniaPlatePals[NUMBER_OF_MON_TYPES][2][7] =', '{']
    for name in ['NONE', 'MYSTERY', 'STELLAR'] + list(TYPE_COLORS):
        art = 'none' if name in ('NONE', 'MYSTERY', 'STELLAR') else name.lower(); row = []
        for state in ('normal', 'lit'):
            a = cut('move_%s_%s' % (art, state))
            row.append('{' + ', '.join('RGB(%d, %d, %d)' % tuple(int(v) >> 3 for v in a[y, x, :3]) for y, x in spots) + '}')
        lines.append('    [TYPE_%s] = {%s},' % (name, ', '.join(row)))
    lines += ['};', '']
    f = os.path.join(root, 'src/data/kuronia_battle_ui.h'); s = open(f).read()
    open(f, 'w').write(s.split('\n// The move plates (tools/kuronia/battle_ui.py, exact_plates)')[0].rstrip('\n') + '\n' + '\n'.join(lines))
    print('plates:', len(order), 'tiles')


if __name__ == '__main__':
    exact_plates()


# ---- Tessera's battle status menu and the move band's category mark: what the game draws from.
# The menu's windows use one palette (BG palette 10) that the game fills: 1 white, 2 near black, 3 the panel,
# 4 the lighter row, 5 yellow, 6 a middle grey, 7 red, 8 blue, 9 and 10 the HP gauge (full, empty), 11 and 12 the first
# type label's two colors, 13 and 14 the second's, 15 the status mark's.
def status_menu(root='.'):
    import os
    from PIL import ImageDraw
    T = os.path.join(root, 'tools/kuronia/tessera')
    rgba = lambda *p: np.array(Image.open(os.path.join(T, *p) + '.png').convert('RGBA')).astype(int)
    c_bytes = lambda a: ', '.join(str(int(v)) for v in np.asarray(a).flatten())
    rgb5 = lambda c: 'RGB(%d, %d, %d)' % tuple(int(v) >> 3 for v in c[:3])
    lines = ['// Written by tools/kuronia/battle_ui.py (status_menu): pieces of the battle status menu, from Tessera', '']

    # a type's label, 32x12: 0 nothing, 1 white, 2 its color, 3 its darker color, 6 the grey rim
    def label(a):
        out = np.zeros(a.shape[:2], np.uint8); cols = np.unique(a[a[..., 3] > 127][:, :3], axis=0)
        own = sorted([tuple(c) for c in cols if not (c > 240).all() and not (abs(c - 82) < 6).all()], key=sum)
        dark, body = (own[0], own[-1]) if own else ((60, 60, 60), (120, 120, 120))
        for y in range(a.shape[0]):
            for x in range(a.shape[1]):
                p = a[y, x]
                if p[3] <= 127: continue
                c = tuple(p[:3])
                out[y, x] = 1 if min(c) > 240 else 6 if max(abs(v - 82) for v in c) < 6 else 2 if sum(abs(c[k] - body[k]) for k in range(3)) <= sum(abs(c[k] - dark[k]) for k in range(3)) else 3
        return out, body, dark

    import sys
    sys.argv = [sys.argv[0], root, '/tmp/_f0.png', '/tmp/_unused']; Image.new('RGB', (240, 160)).save('/tmp/_f0.png')
    sys.path.insert(0, os.path.join(root, 'tools/title_mock'))
    import menu_mock as U
    small = U.Font('latin_small_narrow', 'gFontSmallNarrowLatinGlyphWidths') if os.path.exists(os.path.join(root, 'graphics/fonts/latin_small_narrow.png')) else U.Font('latin_small', 'gFontSmallLatinGlyphWidths')
    gfx = ['static const u8 sKuroniaTypeLabels[NUMBER_OF_MON_TYPES][12 * 32] =', '{']
    cols = ['// a label\'s color and its darker one', 'static const u16 sKuroniaTypeLabelColors[NUMBER_OF_MON_TYPES][2] =', '{']
    for name, c in TYPE_COLORS.items():
        f = os.path.join(T, 'type_labels', name.lower() + '.png')
        if os.path.exists(f) and os.path.getsize(f) > 0:
            ix, body, dark = label(rgba('type_labels', name.lower()))
        else:                                   # Tessera's set is Black 2's, with no Fairy: the same frame, the type's color
            ix, _, _ = label(rgba('type_labels', 'normal')); ix[ix == 1] = 2
            body, dark = c, tuple(int(v * 0.6) for v in c)
            t = Image.new('RGBA', (32, 12), (0, 0, 0, 0)); w = small.width(name)
            small.draw(t, (32 - w) // 2, -1, name, (255, 255, 255), None)
            ta = np.array(t); ix[(ta[..., 3] > 127)] = 1
        gfx.append(f'    [TYPE_{name}] = {{' + c_bytes(ix) + '},')
        cols.append(f'    [TYPE_{name}] = {{{rgb5(body)}, {rgb5(dark)}}},')
    lines += ['// a type\'s label, 32x12: 0 nothing, 1 white, 2 the type\'s color, 3 its darker color, 6 the rim'] + gfx + ['};', ''] + cols + ['};', '']

    # the status marks, 32x8: 0 nothing, 1 white, 2 near black (the mark's dark rim), 15 its color
    order = ('brn', 'frz', 'par', 'psn', 'slp', 'tox', 'fnt')
    lines += ['// the status marks, 32x8, in this order: ' + ', '.join(order), 'static const u8 sKuroniaStatusMarks[%d][8 * 32] =' % len(order), '{']
    scol = []
    for s in order:
        a = rgba('status', s); out = np.zeros(a.shape[:2], np.uint8); solid = a[..., 3] > 127
        own = sorted({tuple(p[:3]) for p in a[solid] if min(p[:3]) < 240}, key=sum)
        for y in range(a.shape[0]):
            for x in range(a.shape[1]):
                if not solid[y, x]: continue
                c = tuple(a[y, x, :3]); out[y, x] = 1 if min(c) > 240 else 15 if c == own[-1] else 2
        lines.append('    {' + c_bytes(out) + '},'); scol.append(rgb5(own[-1]))
    lines += ['};', 'static const u16 sKuroniaStatusMarkColors[] = {' + ', '.join(scol) + '};', '']

    g = rgba('hp_gauge'); out = np.zeros(g.shape[:2], np.uint8)
    out[(g[..., 3] > 127)] = 6; out[(g[..., 3] > 127) & (g[..., 0] > 200)] = 1; out[(g[..., 3] > 127) & (g[..., 0] < 60)] = 2
    lines += ['// the HP gauge\'s frame, 50x5', 'static const u8 sKuroniaStatusGauge[5 * 50] = {' + c_bytes(out) + '};', '']
    lines += ['// the gender signs, 8x10 (male, female): 0 nothing, 2 near black, 7 red, 8 blue', 'static const u8 sKuroniaStatusGender[2][80] =', '{']
    for n, light in (('male', 8), ('female', 7)):
        a = rgba('gender_' + n); out = np.zeros(a.shape[:2], np.uint8); solid = a[..., 3] > 127
        out[solid] = light; out[solid & (a[..., :3].sum(-1) < 120)] = 2
        lines.append('    {' + c_bytes(out) + '},')
    lines += ['};', '']
    open(os.path.join(root, 'src/data/kuronia_status.h'), 'w').write('\n'.join(lines))

    # the category icons of the move band: the game's own (graphics/interface/category_icons.png: physical, special,
    # status, 16x16 each), as four tiles each with a palette of their own. Their clear color becomes the band's dark
    # (a tile's color 0 would show the scene), so their fifteen colors are brought down to fourteen.
    im = Image.open(os.path.join(root, 'graphics/interface/category_icons.png')); a = np.asarray(im)
    pal0 = np.array(im.getpalette()[:48]).reshape(16, 3)
    rgb = pal0[a]; rgb[a == 0] = BAND
    q = Image.fromarray(rgb.astype(np.uint8)).quantize(15, method=Image.MEDIANCUT, dither=Image.NONE, kmeans=4)
    qa = np.asarray(q) + 1; qp = (q.getpalette() + [0] * 45)[:45]
    out = bytearray()
    for k in range(3): out += tiles4(qa[k * 16:k * 16 + 16])
    open(os.path.join(root, 'src/data/kuronia_category.h'), 'w').write(
        '// Written by tools/kuronia/battle_ui.py: the palette of the move band\'s category icons\nstatic const u16 sKuroniaCategoryPal[16] =\n{\n    0, '
        + ', '.join('RGB(%d, %d, %d)' % (qp[i * 3] >> 3, qp[i * 3 + 1] >> 3, qp[i * 3 + 2] >> 3) for i in range(15)) + ',\n};\n')
    open(os.path.join(root, D, 'kuronia_categories.bin'), 'wb').write(bytes(out))


if __name__ == '__main__':
    status_menu()
