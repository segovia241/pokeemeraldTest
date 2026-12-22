#!/usr/bin/env python3
"""Preview of the title sequence as pre-rendered film, the way the GBA would play
it: every frame is drawn beforehand with soft light, reflections and haze, then
cut down to what the console's 240x160, 256-color bitmap mode shows (15-bit
color, a fixed dither pattern), at 20 frames per second. The logo and PRESS
START are sprites over the film. Art: the game's own Rayquaza outline and logos;
everything else is computed. No art from Kuronia.
Usage: animate_fmv.py <pokeemerald dir> <out dir> [--neutral] [--rom]
(--neutral: black, white and greys; --rom also writes the film into the game)"""
import sys, os, math, subprocess
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import title_art as A

ROOT, OUT = sys.argv[1], sys.argv[2]
A.use(ROOT)
W, H, S = 240, 160, 2                    # drawn at twice the size, then reduced: smooth edges
FPS, SECONDS = 20, 16
ease = lambda t: 0.0 if t <= 0 else 1.0 if t >= 1 else t * t * (3 - 2 * t)
span = lambda t, a, b: (t - a) / (b - a)
lerp = lambda a, b, k: a + (b - a) * k
rng = np.random.default_rng(7)
blur = lambda a, r: ndimage.gaussian_filter(a, r)


def noise(shape, scale, seed):
    """Smooth noise that repeats at its edges."""
    r = np.random.default_rng(seed).random((max(2, shape[0] // scale), max(2, shape[1] // scale)))
    return ndimage.zoom(r, (shape[0] / r.shape[0], shape[1] / r.shape[1]), order=3, mode='grid-wrap', grid_mode=True)


def fbm(shape, seed):
    n = sum(noise(shape, s, seed + i) * w for i, (s, w) in enumerate(((64, 1.0), (32, 0.5), (16, 0.25), (8, 0.125))))
    return (n - n.min()) / (n.max() - n.min())


# ---- things drawn once ---------------------------------------------------------
BODY, EYES = A.rayquaza_mask()
hx = int(np.nonzero(EYES)[1].mean())
BODY, EYES = (np.roll(m, 120 - hx, 1) for m in (BODY, EYES))
big = lambda m, r: np.clip(blur(np.kron(m, np.ones((S, S))).astype(float), r) * 2 - 0.5, 0, 1)
SIL = big(BODY, 1.2)                      # the outline at double size, its steps smoothed into curves
EYE_SHARP = np.kron(EYES, np.ones((S, S))).astype(float)
HEAD_Y = float(np.nonzero(EYES)[0].mean()) * S
HW, HH = W * S, H * S
yy, xx = np.mgrid[0:HH, 0:HW].astype(float)
CLOUD = fbm((256, 1024), 1)
AURORA = fbm((256, 1024), 20)
RIPPLE = fbm((512, 512), 40)
FLOW = fbm((512, 512), 77)
SPARK = np.random.default_rng(3).random((512, 512))
STARS = [(rng.integers(0, HW), rng.integers(0, HH * 0.6), rng.random() * 6, rng.random() ** 3) for _ in range(140)]
MOTES = [dict(x=rng.random() * HW, y=rng.random() * HH, v=10 + rng.random() * 34, ph=rng.random() * 6,
              r=0.8 + rng.random() ** 2 * 3.5) for _ in range(26)]
LOGO = A.logo(); VERSION = A.keyed(os.path.join(A.T, 'emerald_version.png'))
ps = np.array(Image.open(os.path.join(A.T, 'press_start.png')).convert('RGBA')); ps[(ps[..., :3] == ps[0, 0][:3]).all(-1)] = 0
ink = ps[..., 3] > 0; ps[ink] = np.where((ps[ink][:, :3].sum(1) > 380)[:, None], [255, 255, 255, 255], [0, 56, 48, 255])
PRESS = Image.fromarray(ps.astype(np.uint8)).crop((0, 0, 160, 8))
C = lambda *v: np.array(v, float)


def film(t):
    """One frame of the film, as light (floats), at double size."""
    lit = ease(span(t, 0.6, 2.8))
    hz = lerp(70, 244, ease(span(t, 2.0, 6.4)))           # the horizon, in double-size lines: the view lifts
    cx = HW / 2
    sun = ease(span(t, 3.6, 7.2))
    sy = hz - lerp(-80, 74, sun)
    rise = ease(span(t, 5.0, 8.0))
    dy = int(round(lerp(170, -66, rise) + (4 * math.sin(t * 0.9) if SUBJECT == 'rayquaza' else 0)))
    if SUBJECT == 'eclipse':
        sy, sun = BODY_Y + dy, ease(span(t, 4.6, 7.4))               # the light is behind the dark world and comes up with it
    burst = ease(span(t, 8.3, 8.7)) * (1 - ease(span(t, 8.8, 10.2)))
    d = np.hypot(xx - cx, yy - sy)
    # --- sky
    k = np.clip(yy / hz, 0, 1)
    img = C(14, 6, 44)[None, None] * (1 - k[..., None]) ** 1.3 + C(6, 48, 78)[None, None] * k[..., None] ** 1.6
    img += np.exp(-((yy - hz) / 26) ** 2)[..., None] * C(30, 150, 120) * (0.20 + 0.08 * sun)
    au = AURORA[(yy * 0.5).astype(int) % 256, ((xx * 0.9 + np.sin(yy * 0.012 + t * 0.35) * 46 + t * 9) % 1024).astype(int)]
    curtain = np.clip(au * 2.2 - 0.9, 0, 1) ** 1.5 * np.clip(1 - np.abs(yy - hz * 0.42) / (hz * 0.42), 0, 1)
    img += curtain[..., None] * (C(30, 230, 150) * (1 - k[..., None]) ** 0.5 + C(170, 70, 230) * (1 - k[..., None]) ** 2) * 1.5
    st = np.zeros((HH, HW))
    for sx, sy_, ph, m in STARS:
        if sy_ < hz - 20: st[sy_, sx] = (0.4 + 0.6 * m) * (0.65 + 0.35 * math.sin(t * 2.5 + ph))
    img += (blur(st, 0.8) * 5 + st)[..., None] * C(200, 235, 255) * (1 - curtain[..., None] * 0.6)
    # --- the sun and its beams through the haze
    ang = np.arctan2(yy - sy, xx - cx)
    beams = fbm_line[((ang + math.pi) / (2 * math.pi) * 2048 + t * 14).astype(int) % 2048]
    beams = (np.clip(beams * 1.8 - 0.55, 0, 1) ** 1.3) * np.exp(-d / 260) * sun
    img += beams[..., None] * C(110, 255, 190) * 0.10
    img += np.exp(-(d / 150) ** 2)[..., None] * C(50, 200, 150) * sun * 0.10
    img += np.exp(-(d / 74) ** 2)[..., None] * C(160, 230, 170) * sun * 0.16
    disc = np.clip((50 * (1 + 0.02 * math.sin(t * 3)) - d) / 3, 0, 1) * sun * (0.8 if SUBJECT == 'rayquaza' else 0)
    img = img * (1 - disc[..., None]) + C(150, 200, 170) * disc[..., None]
    # --- clouds low on the horizon, lit from behind
    cl = CLOUD[np.clip((yy - hz + 150) * 0.9, 0, 255).astype(int), ((xx * 0.8 + t * 7) % 1024).astype(int)]
    band = np.clip(1 - np.abs(yy - (hz - 34)) / 52, 0, 1)
    cloud = np.clip(cl * 2.4 - 1.0, 0, 1) * band * lit
    edge = np.clip(cloud - blur(cloud, 3) + 0.04, 0, 1) * 5
    img = img * (1 - cloud[..., None] * 0.82) + cloud[..., None] * C(6, 34, 46)
    img += edge[..., None] * C(120, 255, 205) * (0.25 + 0.75 * sun) * np.exp(-d / 330)[..., None]
    # --- Rayquaza rises in front of the sun: dark body, light wrapping round its edge
    warm = 0
    if rise > 0:
        live = ease(span(t, 6.0, 8.0)) * (SUBJECT == 'rayquaza')      # it comes alive as it clears the water
        py = yy - dy                                                # where each point of the screen is on the figure
        head = np.exp(-(((xx - cx) / 70) ** 2 + ((py - HEAD_Y) / 60) ** 2))
        tail = np.clip((xx - cx - 90) / 90, 0, 1)
        coil = np.clip((cx - 60 - xx) / 110, 0, 1)
        ox = (5 * np.sin(py * 0.030 - t * 1.5) * (1 - head)         # a wave running down the body
              + 12 * np.sin(t * 1.1 + py * 0.02) * tail + 7 * np.sin(t * 0.8) * coil
              + (xx - cx) * 0.035 * math.sin(t * 0.55))             # a slow turn towards and away
        oy = (4 * np.sin(xx * 0.022 - t * 1.3) * (1 - head) + 6 * math.sin(t * 0.9) * head
              + (py - HEAD_Y) * 0.030 * math.sin(t * 1.0))          # breathing
        at = [py + oy * live * 0.6, xx + ox * live * 0.6]
        sil = ndimage.map_coordinates(SIL, at, order=1, mode='constant')
        eye = ndimage.map_coordinates(EYE_SHARP, at, order=1, mode='constant')
        melt = np.clip((hz + 10 - yy) / 60, 0, 1)
        m = sil * melt
        rim = np.clip(blur(m, 5) * 1.6 - m, 0, 1) * np.exp(-d / 210)        # light spilling round the edge
        inner = np.clip(m - blur(m, 4), 0, 1) * np.exp(-d / 150)            # a thin lit edge on the body itself
        img = img * (1 - m[..., None]) + (C(2, 12, 18) + C(10, 60, 52) * np.exp(-d / 120)[..., None]) * m[..., None]
        img += rim[..., None] * C(170, 255, 200) * 0.22 + inner[..., None] * C(70, 255, 190) * 1.3
        if SUBJECT == 'eclipse':                                    # a ring of light round the dark world, and one bead of sun on its edge
            ring = np.clip(1 - np.abs(d - R_BODY) / 2.2, 0, 1) * melt
            img += ring[..., None] * C(230, 255, 240) * 1.1 + np.exp(-((d - R_BODY) / 16) ** 2)[..., None] * C(90, 220, 170) * 0.5 * melt[..., None] * (d > R_BODY - 2)[..., None]
            bx, by = cx + R_BODY * 0.64, sy - R_BODY * 0.77
            db = np.hypot(xx - bx, yy - by); bead = ease(span(t, 7.4, 8.2)) * (0.85 + 0.15 * math.sin(t * 2.2))
            warm = (np.exp(-(db / 5) ** 2) * 2.2 + np.exp(-(db / 22) ** 2) * 0.7
                    + np.exp(-((yy - by) / 1.8) ** 2) * np.exp(-((xx - bx) / 90) ** 2) * 0.9) * bead
        # a texture of light flows over the whole body, two layers at different speeds, and now and then a band sweeps across
        f1 = FLOW[(py * 1.1 - t * 34).astype(int) % 512, (xx * 1.1 + t * 52).astype(int) % 512]
        f2 = FLOW[(py * 0.7 + t * 21 + 190).astype(int) % 512, (xx * 0.7 - t * 17 + 90).astype(int) % 512]
        lines = np.clip(1 - np.abs(f1 - 0.5) * 11, 0, 1) ** 2 + 0.6 * np.clip(1 - np.abs(f2 - 0.5) * 8, 0, 1) ** 2
        sweep = np.exp(-(((xx - cx) + py * 0.5 - ((t * 150) % 1300 - 300)) / 46) ** 2)
        cover = ease(span(t, 5.6, 7.6))
        img += (m * (lines * (0.55 + 0.9 * sweep) + 0.10 * sweep))[..., None] * C(50, 235, 160) * cover
        img += (m * np.clip(lines - 0.75, 0, 1) * 4 * (0.4 + sweep))[..., None] * C(150, 255, 210) * cover
        e = ease(span(t, 7.6, 8.4)) * (0.85 + 0.15 * math.sin(t * 2.4))   # the eyes: two thin slits with a faint glow, nothing more
        img = img * (1 - np.clip(eye, 0, 1)[..., None] * e) + C(214, 255, 170) * np.clip(eye, 0, 1)[..., None] * e
        img += blur(eye, 2.2)[..., None] * C(120, 255, 150) * 1.1 * e * melt[..., None]
    # --- water: the sky upside down, broken by ripples, with the sun's path glittering
    below = yy > hz
    depth = np.where(below, 70.0 / np.maximum(yy - hz, 1), 0)
    travel = 300 * (1 - math.exp(-t / 2.4)) + t * 18
    u = ((xx - cx) * depth * 0.20 + 256) % 512
    v = (depth * 46 + travel * 3) % 512
    rip = RIPPLE[v.astype(int), u.astype(int)] - 0.5
    calm = np.clip((yy - hz) / 40, 0, 1)                          # near the horizon the water lies still
    src_y = np.clip(hz - 14 - (yy - hz) * 1.25 + rip * 40 * calm, 0, HH - 1).astype(int)   # the sky, not the bright line of the horizon
    src_x = (xx + rip * 56 * calm).astype(int) % HW
    refl = np.stack([blur(img[..., i], 1.5) for i in range(3)], -1)[src_y, src_x]
    near = np.clip((yy - hz) / (HH - hz + 1), 0, 1)
    veins = np.clip(1 - np.abs(rip) * 9, 0, 1) ** 2
    water = refl * (0.62 - 0.40 * near[..., None]) + C(2, 16, 30) * (0.3 + 0.7 * near[..., None]) + veins[..., None] * C(20, 150, 110) * (0.15 + 0.5 * near[..., None])
    glit = (SPARK[(v * 2).astype(int) % 512, (u * 3 + t * 31).astype(int) % 512] > 0.93) * np.exp(-((xx - cx) / (30 + (yy - hz) * 0.9)) ** 2)
    water += blur(glit * below, 0.9)[..., None] * C(255, 250, 210) * sun * 0.45
    img = np.where(below[..., None], water, img)
    img += np.exp(-((yy - hz) / 5) ** 2)[..., None] * C(120, 230, 190) * (0.10 + 0.05 * sun)       # the line of the horizon
    img *= lit
    # --- motes of light, near and far, and the streak that opens the scene
    pts = np.zeros((HH, HW))
    for m in MOTES:
        y = (m['y'] - t * m['v']) % HH; x = (m['x'] + 14 * math.sin(t * 0.8 + m['ph'])) % HW
        pts[int(y), int(x)] += m['r'] ** 2 * (0.5 + 0.5 * math.sin(t * 2 + m['ph']))
    img += (blur(pts, 1.0) * 3.5 + blur(pts, 3) * 3)[..., None] * C(130, 255, 205) * lit
    f = ease(span(t, 0.1, 1.0)) * (1 - ease(span(t, 2.4, 4.4)))
    if f > 0:
        img += (np.exp(-((yy - hz) / 2.4) ** 2) * np.exp(-((xx - cx) / lerp(8, 360, f)) ** 2) * 1.4
                + np.exp(-(((xx - cx) / 12) ** 2 + ((yy - hz) / 12) ** 2)) * 1.6 + np.exp(-(((xx - cx) / 60) ** 2 + ((yy - hz) / 26) ** 2)) * 0.5)[..., None] * C(170, 255, 220) * f * 0.6
    # --- bloom, the flash from the sun, darker corners
    bright = np.clip(img - 170, 0, None)
    img += np.stack([blur(bright[..., i], 8) for i in range(3)], -1) * 0.10
    if burst > 0:
        img += np.clip(1.3 * burst - d / 420, 0, 1)[..., None] * 150 * burst
    vig = 1 - 0.34 * (((xx - cx) / cx) ** 2 + ((yy - HH / 2) / (HH / 2)) ** 2)
    img = img * vig[..., None]
    if GRADE == 'cool':                                              # mostly drained of color, night blue in the dark, ice in the light
        g = img @ np.array([0.30, 0.50, 0.20])
        img = (img * 0.30 + g[..., None] * 0.70) * C(0.80, 0.96, 1.22) + C(4, 7, 16)
        img = img + np.asarray(warm)[..., None] * C(255, 214, 150) if np.ndim(warm) else img   # the one warm light
    if GRADE == 'neutral':                                           # black, white and greys, a breath of cold blue in the lights
        g = img @ np.array([0.30, 0.50, 0.20]) * 1.25
        k = np.clip(g / 255, 0, 1)[..., None]
        img = g[..., None] * (C(0.86, 0.92, 1.06) * (1 - k) + C(1.0, 1.0, 1.0) * k)
    return np.clip(img, 0, 255)


fbm_line = fbm((2, 2048), 60)[0]
GRADE = 'cool' if '--cool' in sys.argv else 'neutral' if '--neutral' in sys.argv else 'emerald'
SUBJECT = 'eclipse' if '--eclipse' in sys.argv else 'rayquaza'
R_BODY, BODY_Y = 122, 228                 # the eclipse: a dark world, its size and where its middle is in the figure's own picture
if SUBJECT == 'eclipse':
    SIL = np.clip((R_BODY - np.hypot(xx - HW / 2, yy - BODY_Y)) / 2, 0, 1)
    EYE_SHARP = np.zeros_like(SIL)
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0 - 0.5


def small(img):
    return np.asarray(Image.fromarray(img.astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(float)


def dithered(img):
    """The fixed dither pattern of the film (the same on every frame, so still parts stay still)."""
    return np.clip(img + np.tile(BAYER, (H // 4, W // 4))[..., None] * 14, 0, 255).astype(np.uint8)


LOOP_AT, FADE = 11.5, 1.0                # the film ends in a loop: from LOOP_AT to the end, over and over
LOOP_LEN = SECONDS - LOOP_AT


def overlay(im, t):
    """The logo uncovered behind an edge of light, the version, PRESS START: part of the film's picture.
    From LOOP_AT on everything here repeats with the loop."""
    im = im.convert('RGBA')
    tl = t - LOOP_AT
    if t >= 9.0:
        o = ease(span(t, 9.0, 10.0)); lx, ly = (W - LOGO.size[0]) // 2, 4
        cut = round(LOGO.size[0] * o)
        im.alpha_composite(LOGO.crop((0, 0, cut, LOGO.size[1])), (lx, ly))
        la = np.array(LOGO); cols = np.arange(LOGO.size[0])[None, :] + np.zeros((LOGO.size[1], 1))
        sw = span(tl, 1.2, 1.9)
        band = None
        if o < 1: band = (np.abs(cols - cut) < 5) & (la[..., 3] > 0)
        elif 0 < sw < 1: band = (np.abs(cols + np.arange(LOGO.size[1])[:, None] * 0.6 - sw * (LOGO.size[0] + 50)) < 8) & (la[..., 3] > 0)
        if band is not None:
            sh = np.zeros_like(la); sh[band] = (255, 255, 255, 210); im.alpha_composite(Image.fromarray(sh), (lx, ly))
    if t >= 9.8:
        s = ease(span(t, 9.8, 10.7)); vv = VERSION.copy(); vv.putalpha(vv.getchannel('A').point(lambda p: int(p * s)))
        im.alpha_composite(vv, (round((W - VERSION.size[0]) // 2 + 50 * (1 - s)), 58))
    if tl >= 0 and (tl % 0.9) < 0.6: im.alpha_composite(PRESS, (56, 146))
    return im.convert('RGB')


def main():
    os.makedirs(os.path.join(OUT, 'f'), exist_ok=True)
    for f in os.listdir(os.path.join(OUT, 'f')): os.remove(os.path.join(OUT, 'f', f))
    times = [i / FPS for i in range(FPS * SECONDS)]
    frames = [small(film(t)) for t in times]
    n, first, k = len(frames), int(LOOP_AT * FPS), int(FADE * FPS)
    for i in range(k):                        # the last second melts into the second before the loop: no jump when it repeats
        w = (i + 1) / k
        frames[n - k + i] = frames[n - k + i] * (1 - w) + frames[first - k + i] * w
    pictures = [overlay(Image.fromarray(dithered(f)), t) for t, f in zip(times, frames)]
    sample = np.concatenate([np.asarray(p)[::2, ::2].reshape(-1, 3) for p in pictures[::5]]).astype(int)   # the film's 256 colors
    pal = Image.fromarray(((sample >> 3) * 255 // 31).reshape(-1, 1, 3).astype(np.uint8)).quantize(256, method=Image.MEDIANCUT, dither=Image.NONE)
    indexed = [p.quantize(palette=pal, dither=Image.NONE) for p in pictures]
    shown = [im.convert('RGB') for im in indexed]
    for i, im in enumerate(shown + shown[first:]):          # the preview plays the loop twice
        im.resize((W * 3, H * 3), Image.NEAREST).save(os.path.join(OUT, 'f', f'{i:04d}.png'))
    keys = [0.8, 2.6, 4.6, 6.6, 8.2, 8.6, 9.6, 13.0]
    sheet = Image.new('RGB', (4 * (W * 2 + 6) + 6, 2 * (H * 2 + 6) + 6), (16, 16, 24))
    for i, t in enumerate(keys):
        sheet.paste(shown[int(t * FPS)].resize((W * 2, H * 2), Image.NEAREST), (6 + (i % 4) * (W * 2 + 6), 6 + (i // 4) * (H * 2 + 6)))
    sheet.save(os.path.join(OUT, 'titulo_pelicula_cuadros.png'))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(OUT, 'f', '%04d.png'),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '14', os.path.join(OUT, 'titulo_pelicula.mp4')], check=True)
    print('frames', n, 'at', FPS, 'fps; loop from frame', first)

    if '--rom' in sys.argv:
        # For the game: the 256 colors (15-bit), then every frame as it goes to the screen, one byte per pixel.
        rgb = np.array(pal.getpalette()[:768]).reshape(256, 3) >> 3
        colors = (rgb[:, 0] | (rgb[:, 1] << 5) | (rgb[:, 2] << 10)).astype('<u2')
        d = os.path.join(ROOT, 'graphics/title_film'); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'film.bin'), 'wb') as f:
            f.write(colors.tobytes())
            for im in indexed: f.write(np.asarray(im).astype(np.uint8).tobytes())
        open(os.path.join(ROOT, 'src/data/title_film.h'), 'w').write(
            '// Written by tools/title_mock/animate_fmv.py together with graphics/title_film/film.bin\n'
            f'#define TITLE_FILM_FRAMES {n}\n#define TITLE_FILM_LOOP_START {first}\n'
            f'#define TITLE_FILM_VBLANKS_PER_FRAME {60 // FPS}\n')
        print('film.bin', os.path.getsize(os.path.join(d, 'film.bin')), 'bytes')


if __name__ == '__main__':
    main()
