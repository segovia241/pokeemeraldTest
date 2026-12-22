#!/usr/bin/env python3
"""Preview of the planned title animation, at the GBA's size (240x160) and using
only what the console can do: layers that scroll at different speeds, blending
between layers, one layer scaled by the hardware, sprites, per-line effects and
15-bit color. Art: Kuronia's night title (Tessera, art/title_night).
Usage: animate.py <kuronia art dir> <pokeemerald dir> <out dir>"""
import sys, os, math, random, subprocess
import numpy as np
from PIL import Image

ART, ROOT, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS, SECONDS = 240, 160, 30, 13
N = lambda f: Image.open(os.path.join(ART, 'title_night', f)).convert('RGBA')
ease = lambda t: 0 if t <= 0 else 1 if t >= 1 else t * t * (3 - 2 * t)
span = lambda t, a, b: (t - a) / (b - a)


def hard(im, cut=100):
    a = np.array(im); a[..., 3] = np.where(a[..., 3] >= cut, 255, 0); return Image.fromarray(a)


def fit(im, width, flt=Image.LANCZOS):
    return im.resize((width, max(1, round(im.size[1] * width / im.size[0]))), flt)


def screen_layer(f):
    im = N(f); w = round(im.size[0] * H / im.size[1]); im = im.resize((w, H), Image.LANCZOS)
    return hard(im.crop(((w - W) // 2, 0, (w - W) // 2 + W, H)))


def faded(im, k):
    if k >= 1: return im
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * max(0, k)))); return im


# ---- the layers, drawn once
sky = N('sky_valley.png'); sw = round(sky.size[0] * 256 / sky.size[1])
sky = sky.resize((sw, 256), Image.LANCZOS).crop((sw - 240 - 70, 0, sw - 70, 256)).convert('RGB').quantize(96, dither=Image.NONE).convert('RGBA')
clouds = [hard(fit(N('cloud_bank_a.png'), 190)), hard(fit(N('cloud_bank_b.png'), 190))]
branch = Image.alpha_composite(screen_layer('trunk.png'), screen_layer('leaves.png'))
grass = screen_layer('grass.png')
LW = 214
plate, streak, logo = fit(N('logo_plate.png'), LW), fit(N('logo_streak.png'), LW), hard(fit(N('logo.png'), LW), 110)
pokemon = hard(fit(N('pokemon.png'), 104), 110)
lv = N('falling_leaves.png'); fw = lv.size[0] // 5
leaf = [hard(lv.crop((i * fw, 0, (i + 1) * fw, lv.size[1])).resize((12, 12), Image.LANCZOS)) for i in range(5)]
ps = Image.open(os.path.join(ROOT, 'graphics/title_screen/press_start.png')).convert('RGBA')
a = np.array(ps); a[(a[..., :3] == a[0, 0][:3]).all(-1)] = 0; ink = a[..., 3] > 0
a[ink] = np.where((a[ink][:, :3].sum(1) > 380)[:, None], [255, 255, 255, 255], [16, 32, 96, 255])
press = Image.fromarray(a.astype(np.uint8)).crop((0, 0, 160, 8))
rng = random.Random(3)
leaves = [dict(x=rng.uniform(0, W), y=rng.uniform(-160, 0), v=rng.uniform(14, 26), sway=rng.uniform(6, 16), ph=rng.uniform(0, 6)) for _ in range(9)]
stars = [(rng.randrange(W), rng.randrange(0, 150), rng.uniform(0, 6)) for _ in range(26)]


def frame(t):
    im = Image.new('RGBA', (W, H), (0, 0, 8, 255))
    # the sky: fades in while the view tilts down from the stars to the valley
    tilt = ease(span(t, 1.5, 5.2)); y_off = round(96 * tilt)
    im.alpha_composite(faded(sky.crop((0, y_off, W, y_off + H)), ease(span(t, 1.2, 3.0))))
    for sx, sy, ph in stars:                       # twinkling lights: palette cycling
        yy = sy - y_off + 60
        if 0 <= yy < 70 and math.sin(t * 3 + ph) > 0.55: im.putpixel((sx, yy), (200, 230, 255, 255))
    k = ease(span(t, 2.0, 4.0)) * 0.6              # clouds: blended, drifting at two speeds
    for i, c in enumerate(clouds):
        x = (-60 + 150 * i + t * (5 + 4 * i)) % (W + 190) - 190
        im.alpha_composite(faded(c, k), (int(x), 10 + 26 * i + 40 - round(40 * tilt)))
    # the near things slide in: the branch from the left, the grass from below
    b = ease(span(t, 4.2, 6.0))
    im.alpha_composite(branch, (round(-110 * (1 - b)), round(-30 * (1 - b))))
    im.alpha_composite(grass, (0, round(60 * (1 - ease(span(t, 4.6, 6.2))))))
    # leaves fall all the time
    for l in leaves:
        y = (l['y'] + t * l['v']) % (H + 40) - 20
        x = (l['x'] + math.sin(t * 1.3 + l['ph']) * l['sway']) % W
        im.alpha_composite(leaf[int(t * 6 + l['ph']) % 5], (int(x), int(y)))
    # the logo: a streak of light, a flash, then the name zooms in (the layer the GBA can scale)
    lx, ly = (W - LW) // 2 + 4, 38
    if t >= 6.0:
        s = ease(span(t, 6.0, 6.35))
        st = streak.resize((max(1, round(LW * s)), streak.size[1]), Image.NEAREST)
        im.alpha_composite(faded(st, 1.0 if t < 9 else 0.75 + 0.25 * math.sin(t * 2)), (lx + LW - st.size[0] if s < 1 else lx, ly))
        im.alpha_composite(faded(plate, 0.8 * ease(span(t, 6.2, 7.0))), (lx, ly))
    if t >= 6.3:
        z = 1 + 2.2 * (1 - ease(span(t, 6.3, 7.1)))
        big = logo.resize((round(LW * z), round(logo.size[1] * z)), Image.NEAREST)
        cx, cy = lx + LW // 2, ly + logo.size[1] // 2
        im.alpha_composite(faded(big, ease(span(t, 6.3, 6.8))), (cx - big.size[0] // 2, cy - big.size[1] // 2))
        sweep = span(t % 3.5, 0.6, 1.3) if t > 7.4 else -1   # a band of light crosses the letters now and then
        if 0 < sweep < 1:
            la = np.array(logo); xs = np.arange(LW)[None, :] + np.arange(logo.size[1])[:, None] * 0.5
            band = (np.abs(xs - sweep * (LW + 40)) < 9) & (la[..., 3] > 0)
            sh = np.zeros_like(la); sh[band] = (255, 255, 255, 150)
            im.alpha_composite(Image.fromarray(sh), (lx, ly))
    if t >= 7.2:
        p = ease(span(t, 7.2, 8.0))
        im.alpha_composite(faded(pokemon, p), ((W - 104) // 2, round(12 - 24 * (1 - p))))
    a = np.array(im).astype(float)
    flash = max(0, 1 - abs(t - 6.3) / 0.25)        # white flash: brightness blend
    if flash > 0: a[..., :3] += (255 - a[..., :3]) * flash * 0.85
    bars = round(18 * (1 - ease(span(t, 8.0, 8.7))))   # cinema bars: the window feature
    if bars: a[:bars, :, :3] = 0; a[H - bars:, :, :3] = 0
    out = Image.fromarray(((a[..., :3].astype(int) >> 3) * 255 // 31).astype(np.uint8)).convert('RGBA')
    if t >= 8.8 and int(t * 1.6) % 2 == 0: out.alpha_composite(press, (56, 140))
    return out.convert('RGB')


os.makedirs(os.path.join(OUT, 'f'), exist_ok=True)
for i in range(FPS * SECONDS):
    frame(i / FPS).resize((W * 3, H * 3), Image.NEAREST).save(os.path.join(OUT, 'f', f'{i:04d}.png'))
keys = [0.9, 2.6, 4.4, 5.8, 6.3, 6.6, 7.6, 10.4]
sheet = Image.new('RGB', (4 * (W * 2 + 6) + 6, 2 * (H * 2 + 6) + 6), (16, 16, 24))
for i, t in enumerate(keys):
    sheet.paste(frame(t).resize((W * 2, H * 2), Image.NEAREST), (6 + (i % 4) * (W * 2 + 6), 6 + (i // 4) * (H * 2 + 6)))
sheet.save(os.path.join(OUT, 'title_animacion_cuadros.png'))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(OUT, 'f', '%04d.png'),
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', os.path.join(OUT, 'title_animacion.mp4')], check=True)
