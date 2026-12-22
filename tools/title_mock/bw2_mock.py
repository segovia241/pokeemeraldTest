"""Title screen and main menu in the manner of Black 2 / White 2: a preview, nothing goes into the game.

What is taken from those games is the arrangement and the motion (a black scene, cold light rising from
below, a large figure in the middle, the logo over it; a menu of wide bars under each other with the
saved game opened up in the first one). The art is this project's own: the logo and sprites the game
already has, and Tessera's protagonist.

Usage: bw2_mock.py <pokeemerald dir> <out dir> <trainer frames.png> <walking sprite sheet>"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ARGS = list(sys.argv)
ROOT, OUT, HERO_PNG, WALK = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], ROOT, os.path.join(OUT, 'film'), '--cool', '--eclipse']
import animate_fmv as M  # noqa: E402
import title_live as L   # noqa: E402
sys.argv = [sys.argv[0], ROOT, os.path.join(OUT, 'f0.png'), os.path.join(OUT, 'menu_old'), HERO_PNG]
Image.new('RGB', (240, 160)).save(sys.argv[2])
import menu_mock as U    # noqa: E402  (its font and its helpers)
U.SMALL = U.Font('latin_small', 'gFontSmallLatinGlyphWidths')
U.TEAM = [('zekrom', 70), ('kyurem', 68), ('lugia', 66), ('ho_oh', 66), ('kyurem/black', 72), ('mewtwo', 75)]

W, H = 240, 160
ICE = np.array([150, 215, 255.0])
yy, xx = np.mgrid[0:H, 0:W].astype(float)


def flames(t, seed=0):
    """Cold light rising from the bottom: the two scrolling textures again, stronger near the bottom edge."""
    a = L.texture(11 + seed, 5.5)[(yy.astype(int) + int(t * 34)) % L.TEX, (xx.astype(int) + int(t * 6)) % L.TEX] / 15
    b = L.texture(23 + seed, 4.5)[(yy.astype(int) + int(t * 19) + 40) % L.TEX, (xx.astype(int) - int(t * 4)) % L.TEX] / 15
    rise = np.clip((yy - 40) / 120, 0, 1) ** 1.6
    return np.clip(a + 0.7 * b, 0, 1) * rise


def title(figure, t=3.0):
    img = np.zeros((H, W, 3))
    img += (np.clip((yy - 70) / 90, 0, 1) ** 2)[..., None] * ICE * 0.20                 # a glow at the bottom of the black
    img += flames(t)[..., None] * ICE * 0.85
    cx, cy = 120, 74
    if figure == 'world':                                                               # this project's dark world, lit from below
        d = np.hypot(xx - cx, yy - cy); r = 58
        inside = np.clip(r - d, 0, 1)
        img = img * (1 - inside[..., None]) + inside[..., None] * (np.array([4, 8, 16.0]) + flames(t, 5)[..., None] * ICE * 0.35)
        under = np.clip((yy - cy + 10) / 60, 0, 1)                                      # the lit edge is the lower one
        img += (np.clip(1 - np.abs(d - r) / 1.6, 0, 1) * (0.25 + under))[..., None] * np.array([220, 240, 255.0])
        img += (np.exp(-((d - r) / 9) ** 2) * (d > r) * under)[..., None] * ICE * 0.5
    else:                                                                               # a sprite the game already has, at twice its size
        sp = Image.open(os.path.join(ROOT, figure)).convert('RGBA').crop((0, 0, 64, 64))
        a = np.array(sp); a[(a[..., :3] == a[0, 0][:3]).all(-1)] = 0
        big = Image.fromarray(a).resize((128, 128), Image.NEAREST)
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); layer.alpha_composite(big, (cx - 64, cy - 62))
        la = np.array(layer).astype(float); m = la[..., 3:] / 255
        lit = np.clip((yy - 20) / 110, 0, 1)[..., None]                                 # dark at the top, its colors showing lower down
        body = la[..., :3] * (0.18 + 0.62 * lit) * np.array([0.75, 0.9, 1.1])
        halo = np.asarray(layer.getchannel('A').filter(ImageFilter.GaussianBlur(5))).astype(float)[..., None] / 255
        img += np.clip(halo * 1.5 - m, 0, 1) * ICE * 0.55
        img = img * (1 - m) + body * m
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
    im.alpha_composite(M.LOGO, ((W - M.LOGO.size[0]) // 2, 62))                          # the logo low over the figure
    im.alpha_composite(M.VERSION, ((W - M.VERSION.size[0]) // 2, 112))
    im.alpha_composite(M.PRESS, (56, 148))
    return U.console(im)


GREY, CYAN, WHITE, BLUE = (168, 170, 178), (64, 232, 220), (248, 248, 248), (104, 176, 255)
SOFT, INK = (206, 208, 214), (8, 8, 10)
NARROW = U.Font('latin_narrow', 'gFontNarrowLatinGlyphWidths')


def scene():
    """Black with the fine lines of a screen, and a big ball coming in from the left: drawn large and reduced, so its
    edge is smooth; a line of red light runs on from its band across the screen."""
    S = 4
    yy, xx = np.mgrid[0:H * S, 0:W * S].astype(float) / S
    img = np.zeros((H * S, W * S, 3))
    cx, cy, r = -26.0, 70.0, 112.0
    d = np.hypot(xx - cx, yy - cy)
    light = np.clip(1.15 - np.hypot(xx - (cx + 50), yy - (cy - 62)) / 150, 0.35, 1.0)          # lit from the upper right
    red = np.array([205, 30, 44.0]) * light[..., None]
    white = np.array([232, 234, 240.0]) * (0.55 + 0.45 * light)[..., None]
    ball = np.where((yy < cy)[..., None], red, white)
    ball = np.where((np.abs(yy - cy) < 8)[..., None], np.array([18, 18, 22.0]), ball)
    ball = np.where((d < 30)[..., None], np.array([18, 18, 22.0]), ball)
    ball = np.where((d < 22)[..., None], np.array([226, 228, 234.0]) * (0.6 + 0.4 * light)[..., None], ball)
    ball = np.where((d < 13)[..., None], np.array([150, 152, 160.0]), ball)
    ball = np.where(((d > r - 3) & (d < r))[..., None], np.array([10, 10, 12.0]), ball)        # its dark rim
    img = np.where((d < r)[..., None], ball, img)
    out = (d >= r)
    img += (np.exp(-((yy - cy) / 1.3) ** 2) * out)[..., None] * np.array([190, 30, 44.0]) * np.clip(1.2 - (xx - 80) / 190, 0.25, 1)[..., None]
    img += (np.exp(-((yy - cy) / 9.0) ** 2) * out)[..., None] * np.array([70, 8, 14.0]) * np.clip(1.1 - (xx - 80) / 170, 0, 1)[..., None]
    img += (np.exp(-((d - r) / 7.0) ** 2) * out)[..., None] * np.array([60, 10, 16.0])          # the ball glows a little on the black
    small = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(float)
    lines = (np.arange(H) % 2)[:, None, None]
    small = small * (1 - 0.16 * lines) + 7 * (1 - lines)                                       # the fine lines, over everything
    return Image.fromarray(np.clip(small, 0, 255).astype(np.uint8)).convert('RGBA')


def button(im, box, name, on):
    """One entry of the list: a flat plate, lighter at the top, in a thin frame (bright cyan when chosen), a notch in its corner."""
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    if on:
        glow = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow).rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], outline=CYAN + (150,), width=2)
        im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(1.6)))
        d = ImageDraw.Draw(im)
    d.rectangle(box, fill=INK, outline=CYAN if on else GREY)
    for y in range(y0 + 2, y1 - 1):
        k = (y - y0 - 2) / max(1, y1 - y0 - 4)
        base = np.array([78, 82, 90]) if on else np.array([58, 60, 66])
        d.line([x0 + 2, y, x1 - 2, y], fill=tuple((base * (1 - 0.45 * k)).astype(int)))
    d.line([x0 + 2, y0 + 2, x1 - 2, y0 + 2], fill=(118, 122, 132) if on else (88, 90, 98))    # a lit upper edge
    d.polygon([(x1 - 3, y1 - 8), (x1 - 3, y1 - 3), (x1 - 8, y1 - 3)], fill=CYAN if on else (112, 114, 122))
    U.F.draw(im, x0 + 12, y0 + 1, name, WHITE if on else SOFT, INK)


def panel(im, box, title, on=True):
    """The saved game's card. It is the first entry of the menu: chosen, its frame is the bright cyan one."""
    edge = CYAN if on else GREY
    if on:
        glow = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow).rounded_rectangle([box[0] - 1, box[1] - 1, box[2] + 1, box[3] + 1], 7, outline=CYAN + (150,), width=2)
        im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(1.6)))
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle([box[0] + 1, box[1] + 2, box[2] + 1, box[3] + 2], 6, fill=(0, 0, 0, 150))    # its shadow
    d.rounded_rectangle(box, 6, fill=(74, 78, 86, 255) if on else (54, 56, 62, 255), outline=edge + (255,), width=2 if on else 1)
    d.rounded_rectangle([box[0] + 3, box[1] + 15, box[2] - 3, box[3] - 3], 4, fill=(10, 10, 12, 255))
    x, y = box[2] - 5, box[3] - 5
    d.polygon([(x, y - 5), (x, y), (x - 5, y)], fill=edge + (255,))
    im.alpha_composite(layer)
    U.F.draw(im, box[0] + 12, box[1] + 0, title, WHITE if on else SOFT, INK)


def menu(sel=0, team=None, saved=True, chrome=False):
    team = U.TEAM if team is None else team
    """One screen for what those games spread over two. The saved game is a card across the whole screen, and
    choosing it continues; under it the other entries, and the team along the bottom."""
    im = scene()
    names = ['NEW GAME', 'OPTION']
    M0, M1 = 14, 225                                   # the same left and right edge for everything
    top = 84 if saved else 10
    for i, name in enumerate(names):
        button(im, [M0, top + i * 21, M1, top + 16 + i * 21], name, i + (1 if saved else 0) == sel)
    if not saved:
        return U.console(im)

    on = sel == 0
    panel(im, [M0, 4, M1, 78], 'CONTINUE', on)
    d = ImageDraw.Draw(im)
    walk = Image.open(WALK).convert('RGBA').crop((0, 0, 32, 32))
    if not chrome:                                       # what the game draws itself: the sprite, the name, the place
        im.alpha_composite(walk if on else U.dimmed(walk, 0.6), (M0 + 3, 17))
        U.F.draw(im, M0 + 35, 20, 'JOAQUIN', BLUE if on else (70, 110, 160), INK)
        U.small_text(im, M0 + 35, 34, 'Littleroot Town', SOFT if on else (130, 132, 140))
    d.line([M0 + 8, 49, M0 + 104, 49], fill=(70, 72, 80))
    for i, (k, v) in enumerate((('Time', '12:34'), ('Pokédex', '23'))):
        y = 52 + i * 11
        U.small_text(im, M0 + 9, y, k, (150, 154, 166) if on else (100, 102, 112))
        if not chrome: U.small_text(im, M0 + 104 - U.SMALL.width(v), y, v, WHITE if on else (150, 152, 160))
    d.line([M0 + 110, 23, M0 + 110, 71], fill=(70, 72, 80))
    # the team inside the card: its icons, three by two
    for i in range(0 if chrome else 6):
        x, y = M0 + 113 + (i % 3) * 32, 17 + (i // 3) * 27
        if i < len(team):
            icon = U.keyed(f'graphics/pokemon/{team[i][0]}/icon.png', (0, 0, 32, 32))
            im.alpha_composite(icon if on else U.dimmed(icon, 0.6), (x, y))
        else:
            d.ellipse([x + 11, y + 14, x + 20, y + 23], outline=(70, 72, 80))
    return U.console(im)


def write_rom():
    """For the game: the menu without what the game draws itself, in each of its states. One set of tiles and one
    palette (colors 1..223) per case (with a saved game: 3 states; without: 2), and a tile map per state."""
    import numpy as np
    d = os.path.join(ROOT, 'graphics/kuronia_menu'); os.makedirs(d, exist_ok=True)
    walk = Image.open(WALK).convert('RGBA')
    for case, states in (('saved', [menu(i, chrome=True) for i in range(3)]), ('new', [menu(i, saved=False, chrome=True) for i in range(2)])):
        strip = Image.new('RGB', (W, H * len(states)))
        for i, im in enumerate(states): strip.paste(im, (0, i * H))
        q = strip.quantize(223, method=Image.MEDIANCUT, dither=Image.NONE)
        idx = np.asarray(q).astype(np.uint8) + 1
        pal = np.zeros(256, '<u2'); rgb = np.array(q.getpalette()[:223 * 3]).reshape(-1, 3) >> 3
        pal[1:1 + len(rgb)] = rgb[:, 0] | rgb[:, 1] << 5 | rgb[:, 2] << 10
        seen, tiles, maps = {}, bytearray(), []
        for i in range(len(states)):
            m = np.zeros((32, 32), '<u2')
            for ty in range(20):
                for tx in range(30):
                    t = idx[i * H + ty * 8:i * H + ty * 8 + 8, tx * 8:tx * 8 + 8].tobytes()
                    if t not in seen: seen[t] = len(seen); tiles += t
                    m[ty, tx] = seen[t]
            maps.append(m.tobytes())
        assert len(seen) <= 960, len(seen)
        open(os.path.join(d, f'{case}_tiles.bin'), 'wb').write(bytes(tiles))
        open(os.path.join(d, f'{case}_maps.bin'), 'wb').write(b''.join(maps))
        open(os.path.join(d, f'{case}.pal.bin'), 'wb').write(pal.tobytes())
        print(case, len(seen), 'tiles')
    for name, sheet in (('nate', WALK), ('rosa', WALK.replace('nate', 'rosa'))):          # the walking sprite, facing the viewer
        im = Image.open(sheet).convert('RGBA').crop((0, 0, 32, 32)); a = np.array(im); solid = a[..., 3] > 127
        q = Image.fromarray(a[..., :3]).quantize(15, method=Image.MEDIANCUT, dither=Image.NONE)
        ix = (np.asarray(q).astype(int) + 1) * solid
        pal = np.zeros(16, '<u2'); rgb = np.array(q.getpalette()[:45]).reshape(-1, 3) >> 3
        pal[1:1 + len(rgb)] = rgb[:, 0] | rgb[:, 1] << 5 | rgb[:, 2] << 10
        open(os.path.join(d, f'{name}.4bpp.bin'), 'wb').write(L.tiles4(ix)); open(os.path.join(d, f'{name}.pal.bin'), 'wb').write(pal.tobytes())


def main():
    shots = [menu(0), menu(1, U.TEAM[:4]), menu(0, saved=False)]            # the team shown is U.TEAM, set at the top
    sheet = Image.new('RGB', (2 * (W * 3 + 8) + 8, 2 * (H * 3 + 8) + 8), (16, 16, 24))
    for i, im in enumerate(shots):
        sheet.paste(im.resize((W * 3, H * 3), Image.NEAREST), (8 + (i % 2) * (W * 3 + 8), 8 + (i // 2) * (H * 3 + 8)))
    sheet.save(os.path.join(OUT, 'menu_bw2_preview.png'))


if __name__ == '__main__':
    main()
    if '--rom' in ARGS: write_rom()
