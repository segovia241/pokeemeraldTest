"""The battle screen with Tessera's Black 2 / White 2 interface pieces, fitted to the GBA's 240x160: a preview.

Usage: battle_mock.py <pokeemerald dir> <Tessera's battle/scene dir> <out dir>"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT, ART, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], ROOT, os.path.join(OUT, 'f0.png'), os.path.join(OUT, 'menu_old')]
os.makedirs(OUT, exist_ok=True); Image.new('RGB', (240, 160)).save(sys.argv[2])
import menu_mock as U  # noqa: E402  (the game's fonts)

W, H = 240, 160
SMALL = U.Font('latin_small', 'gFontSmallLatinGlyphWidths')
art = lambda name: Image.open(os.path.join(ART, 'art/bw2', name + '.png')).convert('RGBA')
INK = (16, 16, 20)


def outlined(im, x, y, text, color=(248, 248, 248), font=None):
    """Text with a dark edge all round, readable over the scene."""
    font = font or SMALL
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)):
        font.draw(im, x + dx, y + dy, text, INK, None)
    font.draw(im, x, y, text, color, None)


def digits(im, x, y, text):
    sheet = art('hp_digits')
    for ch in text:
        i = 10 if ch == '/' else int(ch)
        im.alpha_composite(sheet.crop((i * 8, 0, i * 8 + 8, 8)), (x, y)); x += 7


def fill_bar(im, box, part, name):
    """Fill a gauge from its left: the colors of Tessera's fill tile, stretched."""
    x0, y0, x1, y1 = box
    w = int(round((x1 - x0) * part))
    if w > 0:
        im.alpha_composite(art(name).crop((0, 0, 1, 8)).resize((w, y1 - y0), Image.NEAREST), (x0, y0))


def white_bars(plate):
    """Where the plate's gauges are: its runs of pure white, top one first."""
    a = np.array(plate); m = (a[..., :3] > 240).all(-1) & (a[..., 3] > 200)
    rows = np.nonzero(m.sum(1) > 20)[0]
    groups, start = [], None
    for r in range(plate.height + 1):
        inside = r in rows
        if inside and start is None: start = r
        if not inside and start is not None:
            xs = np.nonzero(m[start:r].any(0))[0]; groups.append((xs.min(), start, xs.max() + 1, r)); start = None
    return groups


def hp_box(im, at, who, name, level, hp, exp=None, hp_text=None):
    plate = art('hpbox_' + who)
    x, y = at
    im.alpha_composite(plate, (x, y + 8))
    bars = white_bars(plate)
    hx = 38 if who == 'foe' else 50                    # where Tessera's own scene puts the gauge: 48 wide
    b = (hx, bars[0][1], hx + 48, bars[0][3])
    color = 'hp_fill_green' if hp > 0.5 else 'hp_fill_yellow' if hp > 0.2 else 'hp_fill_red'
    ImageDraw.Draw(im).rectangle([x + b[0], y + 8 + b[1], x + b[2] - 1, y + 8 + b[3] - 1], fill=(40, 40, 44))
    fill_bar(im, (x + b[0], y + 8 + b[1], x + b[2], y + 8 + b[3]), hp, color)
    if exp is not None and len(bars) > 1:
        e = bars[1]
        ImageDraw.Draw(im).rectangle([x + e[0], y + 8 + e[1], x + e[2] - 1, y + 8 + e[3] - 1], fill=(40, 40, 44))
        fill_bar(im, (x + e[0], y + 8 + e[1], x + e[2], y + 8 + e[3]), exp, 'exp_fill')
    left = 12 if who == 'foe' else 16
    right = x + plate.width - (18 if who == 'foe' else 14)
    lv = f'Lv{level}'
    outlined(im, x + left, y - 3, name)
    outlined(im, right - SMALL.width(lv), y - 3, lv)
    im.alpha_composite(art('gender_male'), (right - SMALL.width(lv) - 10, y - 1))
    if hp_text: digits(im, x + plate.width - 16 - 7 * len(hp_text), y + 21, hp_text)


KUR = lambda name: Image.open(os.path.join(ART, '../../../tessera_kuronia/art/types', name + '.png')).convert('RGBA')
TYPE_COLORS = {'bug': (145, 161, 25), 'dark': (98, 77, 78), 'dragon': (80, 96, 225), 'electric': (250, 192, 0), 'fairy': (239, 112, 239),
               'fighting': (255, 128, 0), 'fire': (230, 40, 41), 'flying': (129, 185, 239), 'ghost': (112, 65, 112), 'grass': (63, 161, 41),
               'ground': (145, 81, 33), 'ice': (61, 206, 243), 'normal': (159, 161, 159), 'poison': (145, 65, 203), 'psychic': (239, 65, 121),
               'rock': (175, 169, 129), 'steel': (96, 161, 184), 'water': (41, 128, 239)}        # Tessera's kuronia_battle_style.tres


def tinted(im, color, alpha=1.0):
    a = np.array(im).astype(float); a[..., :3] = a[..., :3] * np.array(color) / 255; a[..., 3] *= alpha
    return Image.fromarray(a.astype(np.uint8))


def small_icon(typ):
    """A type's symbol at half size, as Tessera's battle boxes show it (8x8)."""
    icon = Image.open(os.path.join(ART, '../../../tessera_kuronia/art/types/icons', typ + '.png')).convert('RGBA')
    return icon.resize((8, 8), Image.LANCZOS)


def type_tabs(im, at, who, types):
    """The Pokémon's types on its box, the way Tessera's Kuronia battle scene builds them from its pieces:
    a tab in each type's color with the type's symbol. The foe's hang at the right end of its plate, one behind
    the other; the player's is one tab at the left end, split in two colors when there are two types."""
    x, y = at
    if who == 'foe':
        spots = [(85, 16), (95, 16)][:len(types)]
        for i in reversed(range(len(types))):                       # the second type's tab is behind the first's
            tx, ty = x + spots[i][0], y + spots[i][1]
            im.alpha_composite(tinted(KUR('back_foe'), TYPE_COLORS[types[i]]), (tx, ty))
            im.alpha_composite(tinted(KUR('mesh_foe'), (0, 0, 0), 0.16), (tx, ty))
            im.alpha_composite(tinted(KUR('edge_foe'), (0, 0, 0), 0.3), (tx, ty))
            im.alpha_composite(KUR('border_foe_last' if i == len(types) - 1 else 'border_foe'), (tx, ty))
            im.alpha_composite(small_icon(types[i]), (tx + 18, ty))
    else:
        tx, ty = x - 14, y + 16
        im.alpha_composite(tinted(KUR('back_player'), TYPE_COLORS[types[0]]), (tx, ty))
        if len(types) > 1:
            im.alpha_composite(tinted(KUR('back_player_low'), TYPE_COLORS[types[1]]), (tx, ty))
            im.alpha_composite(KUR('split_player'), (tx, ty))
            im.alpha_composite(tinted(KUR('split_edge_player'), (0, 0, 0), 0.3), (tx, ty))
        im.alpha_composite(tinted(KUR('mesh_player'), (0, 0, 0), 0.16), (tx, ty))
        im.alpha_composite(tinted(KUR('edge_player'), (0, 0, 0), 0.3), (tx, ty))
        im.alpha_composite(KUR('border_player'), (tx, ty))
        if len(types) > 1:
            im.alpha_composite(small_icon(types[0]), (tx + 2, ty)); im.alpha_composite(small_icon(types[1]), (tx + 8, ty + 5))
        else:
            im.alpha_composite(small_icon(types[0]), (tx + 5, ty + 2))


def shrink(im, w, h):
    """A plate made smaller without squashing its frame: its four corners kept, the middle cut out."""
    W0, H0 = im.size; out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    lw, rw, th, bh = w // 2, w - w // 2, h // 2, h - h // 2
    out.paste(im.crop((0, 0, lw, th)), (0, 0)); out.paste(im.crop((W0 - rw, 0, W0, th)), (lw, 0))
    out.paste(im.crop((0, H0 - bh, lw, H0)), (0, th)); out.paste(im.crop((W0 - rw, H0 - bh, W0, H0)), (lw, th))
    return out


STYLE = 'black'
HUD = 32                       # the height of the band at the bottom
TOP = H - HUD                  # where it starts: the foot of the player's Pokémon stands on this line
plate = lambda name: Image.open(os.path.join(ART, 'art/plate', name + '.png')).convert('RGBA')
PILL = '/tmp/bt/pill1.png'     # Tessera's addons/tessera_pokebw2/art/pbs/ui/pill.png


BASES = '/tmp/bui'             # Emerald's own floors, cut out of graphics/battle_environment/tall_grass


def scene(dim=False):
    """A stand-in battle: one of Tessera's backdrops reduced, Emerald's two floors (the ovals of its tall-grass
    environment, where the game itself puts them), a foe's front sprite and the player's back sprite."""
    back = Image.open(os.path.join(ART, 'backdrops/pbs_bw2_grass.png')).convert('RGB')
    im = back.resize((W, W * back.height // back.width), Image.LANCZOS).resize((W, TOP), Image.LANCZOS)
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 255)); canvas.paste(im, (0, 0))
    far = Image.open(os.path.join(BASES, 'emerald_base_far.png')); near = Image.open(os.path.join(BASES, 'emerald_base_near.png'))
    canvas.alpha_composite(far, (113, 49))                          # Emerald's place for it
    canvas.alpha_composite(near, (5, TOP - near.height))            # the near one stays cut by the band, as in Emerald
    foe = U.keyed('graphics/pokemon/lugia/anim_front.png', (0, 0, 64, 64))
    mine = U.keyed('graphics/pokemon/zekrom/back.png', (0, 0, 64, 64))
    # Where the game itself puts them (src/battle_anim_mons.c, sBattlerCoords): the foe's sprite is centered on
    # (176, 40) and the player's on (72, 80), each moved by its species' own numbers. Lugia: no offset, floats 6 up,
    # shadow of size L at (+2, +17 + 16). Zekrom's back: 3 down. The player's side is 16 lower here, with the band.
    shadows = Image.open(os.path.join(ROOT, 'graphics/battle_interface/enemy_mon_shadows_sized.png')).convert('RGBA')
    sa = np.array(shadows); sa[(sa[..., :3] == sa[0, 0][:3]).all(-1)] = 0
    canvas.alpha_composite(Image.fromarray(sa).crop((0, 16, 64, 24)), (176 + 2 - 32, 40 - 6 + 17 + 16 - 4))
    canvas.alpha_composite(foe, (176 - 32, 40 - 32 + 0 - 6))
    canvas.alpha_composite(mine, (72 - 32, 80 - 32 + 3 + (TOP - 112)))
    type_tabs(canvas, (6, 8), 'foe', ['psychic', 'flying'])
    hp_box(canvas, (6, 8), 'foe', 'Lugia', 66, 0.72)
    type_tabs(canvas, (124, TOP - 40), 'player', ['dragon', 'electric'])
    hp_box(canvas, (124, TOP - 40), 'player', 'Zekrom', 70, 0.46, exp=0.6, hp_text='108/235')
    if dim:
        canvas.alpha_composite(Image.new('RGBA', (W, TOP), (0, 0, 0, 120)))
    return canvas


def band(im, accent=(120, 124, 136)):
    """The band at the bottom: near black with a fine weave like the plates', a lit upper edge with a short
    slanted tab in the accent color at each end, and a dark lower edge."""
    yy, xx = np.mgrid[0:HUD, 0:W]
    g = 20 + 5 * (((xx + yy) % 4 == 0) | ((xx - yy) % 4 == 0)) + 6 * np.clip(1 - yy / 12, 0, 1)
    a = np.stack([g, g, g + 3], -1).astype(np.uint8)
    a[0] = (8, 8, 10); a[1] = (150, 154, 166); a[2] = (60, 62, 70); a[-2:] = (8, 8, 10)
    layer = Image.fromarray(a).convert('RGBA'); d = ImageDraw.Draw(layer)
    for x0, x1, dx in ((0, 34, 1), (W - 35, W - 1, -1)):                                      # the two tabs
        d.polygon([(x0, 1), (x1, 1), (x1 - 3 * dx if dx > 0 else x1, 4), (x0 if dx > 0 else x0 + 3, 4)], fill=accent)
    im.alpha_composite(layer, (0, TOP))


def message(text):
    im = scene(); band(im)
    lines = text.split('\n')
    y = TOP + 3 + (0 if len(lines) > 1 else 7)                  # one line sits in the middle of the band
    for i, line in enumerate(lines):
        U.F.draw(im, 12, y + i * 14, line, (248, 248, 248), (40, 40, 48))
    x, yb = W - 16, TOP + HUD - 11                              # the small arrow that waits for a key
    ImageDraw.Draw(im).polygon([(x, yb), (x + 6, yb), (x + 3, yb + 4)], fill=(232, 72, 64))
    return im


def pill(color, on, w=54):
    """One of Tessera's small plates: its fill in the given color, darker while it is not the chosen one."""
    fill = np.array(plate('plate_fill')).astype(float)
    fill[..., :3] = fill[..., :3] / 255 * np.array(color) * (1.0 if on else 0.5)
    out = Image.fromarray(fill.astype(np.uint8))
    frame = np.array(plate('plate_frame')).astype(float)
    if on: frame[..., :3] = np.minimum(255, frame[..., :3] * 1.9 + 40)
    out.alpha_composite(Image.fromarray(frame.astype(np.uint8)))
    return shrink(out, w, 24)


def centered(im, font, box, text, color, shadow=INK, height=None):
    """Text in the middle of a box, both ways."""
    x0, y0, x1, y1 = box
    h = height or (13 if font is U.F else 10)                    # the height of the letters themselves
    top = 2 if font is U.F else 4                                # where they start inside their line
    font.draw(im, (x0 + x1 + 1 - font.width(text)) // 2, (y0 + y1 - h) // 2 - top + 1, text, color, shadow)


def nine(im, w, h, mx, my):
    """A picture stretched to a size the way Tessera's theme does it: corners kept, edges and middle repeated."""
    W0, H0 = im.size; out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    xs = [(0, mx, 0, mx), (mx, W0 - mx, mx, w - mx), (W0 - mx, W0, w - mx, w)]
    ys = [(0, my, 0, my), (my, H0 - my, my, h - my), (H0 - my, H0, h - my, h)]
    for sx0, sx1, dx0, dx1 in xs:
        for sy0, sy1, dy0, dy1 in ys:
            piece = im.crop((sx0, sy0, sx1, sy1))
            tile = Image.new('RGBA', (dx1 - dx0, dy1 - dy0))
            for tx in range(0, tile.width, piece.width):
                for ty in range(0, tile.height, piece.height): tile.paste(piece, (tx, ty))
            out.paste(tile, (dx0, dy0))
    return out


def command_pill(color, alpha, w=54, h=20):
    """Tessera's own command plate (art/pbs/ui/pill.png): a dark pill with a fine grid and a thin light edge,
    tinted with a color and seen through, exactly as its theme does (color x picture, at part strength)."""
    a = np.array(nine(Image.open(PILL).convert('RGBA'), w, h, 5, 6)).astype(float)
    a[..., :3] = a[..., :3] * np.array(color) / 255
    a[..., 3] *= alpha
    return Image.fromarray(a.astype(np.uint8))


def commands(sel=0):
    """The four commands as Tessera shows them: quiet see-through pills in one row, white letters with a dark edge.
    The one the cursor is on takes its color (red, white, yellow, cyan: Tessera's own); the others are only a shade."""
    names = [('FIGHT', (255, 72, 64)), ('POKéMON', (255, 255, 255)), ('BAG', (255, 232, 72)), ('RUN', (72, 232, 255))]
    im = scene(); band(im)
    for i, (label, color) in enumerate(names):
        on = i == sel
        x, y = 7 + i * 57, TOP + 7
        quiet = command_pill((255, 255, 255), 0.22)
        im.alpha_composite(command_pill(color, 0.9) if on else quiet, (x, y))
        tx = x + 27 - SMALL.width(label) // 2
        outlined(im, tx, y + 4, label, (255, 255, 255) if on else (200, 202, 210))
    return im


def type_icon(typ):
    """Tessera's icon of a type: the 16x16 symbols of its Kuronia addon (addons/tessera_kuronia/art/types/icons)."""
    return Image.open(os.path.join(ART, '../../../tessera_kuronia/art/types/icons', typ + '.png')).convert('RGBA')


def type_color(typ):
    """A type's color: the brightest strongly colored pixel of its lit plate."""
    a = np.array(art(f'move_{typ}_lit')).astype(int); rgb = a[a[..., 3] > 200][:, :3]
    sat = rgb.max(1) - rgb.min(1)
    return tuple(int(v) for v in rgb[np.argmax(sat * 2 + rgb.sum(1) // 3)])


def moves(sel=0):
    """The four moves as in Tessera: its large plates, one per type, two by two over the darkened scene, each with
    just its name. The band tells about the chosen one: its type and its PP."""
    data = [('Bolt Strike', 'electric', 5, 5), ('Dragon Claw', 'dragon', 12, 15), ('Fly', 'flying', 15, 15), ('Crunch', 'dark', 2, 15)]
    name, typ, pp, top_pp = data[sel]
    im = scene(dim=True); band(im, type_color(typ))
    for i, (n, t, _, _) in enumerate(data):
        b = shrink(art(f'move_{t}_' + ('lit' if i == sel else 'normal')), 116, 48)
        x, y = 4 + (i % 2) * 116, 14 + (i // 2) * 50
        im.alpha_composite(b, (x, y))
        centered(im, U.F, (x, y, x + 116, y + 48), n, (248, 248, 248) if i == sel else (190, 190, 198))
    # the band: the type's icon and name, then the PP
    im.alpha_composite(type_icon(typ), (12, TOP + 9))
    U.F.draw(im, 34, TOP + 9, typ.capitalize(), (248, 248, 248), INK)
    low = pp * 4 <= top_pp
    SMALL.draw(im, 112, TOP + 11, 'PP', (150, 154, 166), None)
    U.F.draw(im, 128, TOP + 9, f'{pp}/{top_pp}', (248, 96, 80) if low else (248, 248, 248), INK)
    SMALL.draw(im, W - 12 - SMALL.width('B  Back'), TOP + 11, 'B  Back', (150, 154, 166), None)
    return im


def main():
    shots = [message('A wild Lugia appeared!'), commands(0), moves(0), moves(3)]
    sheet = Image.new('RGB', (2 * (W * 3 + 8) + 8, 2 * (H * 3 + 8) + 8), (16, 16, 24))
    for i, im in enumerate(shots):
        sheet.paste(U.console(im).resize((W * 3, H * 3), Image.NEAREST), (8 + (i % 2) * (W * 3 + 8), 8 + (i // 2) * (H * 3 + 8)))
    sheet.save(os.path.join(OUT, 'batalla_preview.png'))


if __name__ == '__main__':
    main()
