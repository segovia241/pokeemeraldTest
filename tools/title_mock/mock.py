#!/usr/bin/env python3
"""Picture of the planned title screen at the GBA's size (240x160), composed from
Kuronia's own title art (Tessera, addons/tessera_kuronia/art/title_night) and cut
down to what the GBA can show: 15-bit color, 256 background colors in all.
Usage: mock.py <kuronia art dir> <out.png>"""
import sys, os
import numpy as np
from PIL import Image

ART, OUT = sys.argv[1], sys.argv[2]
W, H = 240, 160
N = lambda f: Image.open(os.path.join(ART, 'title_night', f)).convert('RGBA')


def full(im):
    """A 16:9 layer of the title: same height as the screen, sides cut."""
    w = round(im.size[0] * H / im.size[1])
    im = im.resize((w, H), Image.LANCZOS)
    return im.crop(((w - W) // 2, 0, (w - W) // 2 + W, H))


def fit(im, width):
    return im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS)


def hard_alpha(im, cut=96):
    """GBA tiles have no soft edges: a pixel is there or it is not."""
    a = np.array(im); a[..., 3] = np.where(a[..., 3] >= cut, 255, 0)
    return Image.fromarray(a)


def gba_colors(im, colors):
    q = im.convert('RGB').quantize(colors, method=Image.MEDIANCUT, dither=Image.NONE).convert('RGB')
    a = np.array(q).astype(int)
    return Image.fromarray(((a >> 3) * 255 // 31).astype(np.uint8))


scene = Image.new('RGBA', (W, H), (0, 0, 0, 255))
scene.alpha_composite(full(N('sky_valley.png')))
for f, y, x in (('cloud_bank_a.png', 6, -40), ('cloud_bank_b.png', 30, 90)):
    c = hard_alpha(fit(N(f), 190)); c.putalpha(c.getchannel('A').point(lambda v: v * 150 // 255))   # blended layer
    scene.alpha_composite(c, (x, y))
for f in ('trunk.png', 'leaves.png', 'grass.png'):
    scene.alpha_composite(hard_alpha(full(N(f))))
logo_w = 214
x, y = (W - logo_w) // 2 + 4, 38
plate = fit(N('logo_plate.png'), logo_w); plate.putalpha(plate.getchannel('A').point(lambda v: v * 200 // 255))
scene.alpha_composite(plate, (x, y))
scene.alpha_composite(fit(N('logo_streak.png'), logo_w), (x, y))
scene.alpha_composite(hard_alpha(fit(N('logo.png'), logo_w), 110), (x, y))
pk = hard_alpha(fit(N('pokemon.png'), 104), 110)
scene.alpha_composite(pk, ((W - 104) // 2, 12))
leaves = N('falling_leaves.png'); fw = leaves.size[0] // 5
for i, (lx, ly) in enumerate(((46, 96), (214, 34), (205, 112), (96, 132), (18, 58))):
    scene.alpha_composite(hard_alpha(leaves.crop((i * fw, 0, (i + 1) * fw, leaves.size[1])).resize((12, 12), Image.LANCZOS)), (lx, ly))
out = gba_colors(scene, 240)

# PRESS START in the game's own letters
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'intro_mock'))
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
ps = Image.open(os.path.join(root, 'graphics/title_screen/press_start.png')).convert('RGBA')
a = np.array(ps); bg = a[0, 0].copy(); a[(a[..., :3] == bg[:3]).all(-1)] = 0
ink = a[..., 3] > 0
a[ink] = np.where((a[ink][:, :3].sum(1) > 380)[:, None], [255, 255, 255, 255], [16, 32, 96, 255])
ps = Image.fromarray(a.astype(np.uint8)).crop((0, 0, 160, 8))
out = out.convert('RGBA'); out.alpha_composite(ps, (56, 140))
out.convert('RGB').save(OUT)
print('colors:', len(out.convert('RGB').getcolors(100000)))
