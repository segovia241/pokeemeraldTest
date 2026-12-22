#!/usr/bin/env python3
"""Preview of a title sequence that pushes the GBA: a ground plane in perspective
(the scaled layer with new parameters on every screen line), a sun of light on
the horizon (a window reshaped on every line) with turning beams, light added on
top of the picture (blending), a sky that is one color per line, and the game's
own title art (Rayquaza's outline, wavering as it rises; the logo). No art from
Kuronia.
Usage: animate_emerald.py <pokeemerald dir> <out dir>"""
import sys, os, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw

ROOT, OUT = sys.argv[1], sys.argv[2]
W, H, FPS, SECONDS = 240, 160, 30, 15
T = os.path.join(ROOT, 'graphics/title_screen')
ease = lambda t: 0.0 if t <= 0 else 1.0 if t >= 1 else t * t * (3 - 2 * t)
span = lambda t, a, b: (t - a) / (b - a)
lerp = lambda a, b, k: a + (b - a) * k


def jasc(f):
    l = open(os.path.join(T, f)).read().split('\n'); n = int(l[2])
    return [tuple(int(v) for v in x.split()) for x in l[3:3 + n]]


# ---- the game's own title art -------------------------------------------------
def rayquaza_mask():
    t = np.array(Image.open(os.path.join(T, 'rayquaza.png')))
    m = np.frombuffer(open(os.path.join(T, 'rayquaza.bin'), 'rb').read(), '<u2').reshape(32, 32)
    idx = np.zeros((256, 256), np.uint8)
    for y in range(32):
        for x in range(32):
            e = int(m[y, x]); ti = e & 0x3FF
            px = t[(ti // 16) * 8:(ti // 16) * 8 + 8, (ti % 16) * 8:(ti % 16) * 8 + 8]
            if e & 0x400: px = px[:, ::-1]
            if e & 0x800: px = px[::-1]
            idx[y * 8:y * 8 + 8, x * 8:x * 8 + 8] = px
    idx = idx[:160, :240]
    body = idx == idx[100, 50]                    # the outline's one flat color
    # holes of the outline: flood the outside; a small hole is an eye
    outside = np.zeros_like(body); todo = [(0, 0)]; outside[0, 0] = True
    while todo:
        y, x = todo.pop()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < 160 and 0 <= nx < 240 and not body[ny, nx] and not outside[ny, nx]:
                outside[ny, nx] = True; todo.append((ny, nx))
    holes = ~body & ~outside; eyes = np.zeros_like(body); seen = np.zeros_like(body)
    for y, x in zip(*np.nonzero(holes)):
        if seen[y, x]: continue
        comp, todo = [], [(y, x)]; seen[y, x] = True
        while todo:
            cy, cx = todo.pop(); comp.append((cy, cx))
            for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                if 0 <= ny < 160 and 0 <= nx < 240 and holes[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True; todo.append((ny, nx))
        if len(comp) < 40 and comp[0][0] > 118:      # the eyes are low in the picture, on the head
            for cy, cx in comp: eyes[cy, cx] = True
    return body | eyes, eyes


def logo():
    t = np.array(Image.open(os.path.join(T, 'pokemon_logo.png'))); p = jasc('pokemon_logo.pal')
    m = np.frombuffer(open(os.path.join(T, 'pokemon_logo.bin'), 'rb').read(), 'u1').reshape(32, 32)
    a = np.zeros((256, 256, 4), np.uint8)
    for y in range(32):
        for x in range(32):
            ti = int(m[y, x]); px = t[(ti // 32) * 8:(ti // 32) * 8 + 8, (ti % 32) * 8:(ti % 32) * 8 + 8]
            sel = px > 0
            for ch in range(3): a[y * 8:y * 8 + 8, x * 8:x * 8 + 8, ch][sel] = np.array([p[int(c) % len(p)][ch] for c in px[sel]])
            a[y * 8:y * 8 + 8, x * 8:x * 8 + 8, 3][sel] = 255
    im = Image.fromarray(a); return im.crop(im.getbbox())


def keyed(path):
    a = np.array(Image.open(path).convert('RGBA')); a[(a[..., :3] == a[0, 0][:3]).all(-1)] = 0
    im = Image.fromarray(a); return im.crop(im.getbbox())


BODY, EYES = rayquaza_mask()
HEAD_X = int(np.nonzero(EYES)[1].mean())          # the head is not in the middle of the picture: bring it there
BODY, EYES = (np.roll(m, 120 - HEAD_X, 1) for m in (BODY, EYES))
EDGE = BODY & ~(np.roll(BODY, 1, 0) & np.roll(BODY, -1, 0) & np.roll(BODY, 1, 1) & np.roll(BODY, -1, 1))
LOGO = logo(); VERSION = keyed(os.path.join(T, 'emerald_version.png'))
ps = np.array(Image.open(os.path.join(T, 'press_start.png')).convert('RGBA')); ps[(ps[..., :3] == ps[0, 0][:3]).all(-1)] = 0
ink = ps[..., 3] > 0; ps[ink] = np.where((ps[ink][:, :3].sum(1) > 380)[:, None], [255, 255, 255, 255], [0, 56, 48, 255])
PRESS = Image.fromarray(ps.astype(np.uint8)).crop((0, 0, 160, 8))

# ---- the ground: a small picture that repeats, seen in perspective
tu, tv = np.meshgrid(np.arange(128) * 2 * math.pi / 128, np.arange(128) * 2 * math.pi / 128)
wave = np.sin(tu * 3 + np.sin(tv * 2) * 1.6) + np.sin(tv * 4 + np.sin(tu * 3) * 1.3) + np.sin((tu * 2 - tv * 3))
veins = np.clip(1 - np.abs(wave) * 0.9, 0, 1) ** 2 + 0.30 * np.clip(wave / 3 + 0.3, 0, 1)
TEX = np.round(np.clip(veins, 0, 1) * 15) / 15                  # 128 x 128, 16 shades: dark water .. bright vein
rng = random.Random(4)
MOTES = [dict(x=rng.uniform(0, W), y=rng.uniform(0, H), v=rng.uniform(6, 20), ph=rng.uniform(0, 6), s=rng.choice((1, 1, 2))) for _ in range(34)]
STARS = [(rng.randrange(W), rng.randrange(0, 70), rng.uniform(0, 6)) for _ in range(30)]
yy, xx = np.mgrid[0:H, 0:W].astype(float)


ang = np.arctan2(yy, xx)        # placeholder, set per frame around the sun


def frame(t):
    lit = ease(span(t, 0.8, 2.6))                                   # the world fades up from black
    horizon = lerp(40, 120, ease(span(t, 2.2, 6.0)))                # the view rises from the water to the horizon
    cx = 120
    # ---- sky: one color per line, colder at the top
    k = np.clip(yy / max(horizon, 1), 0, 1)
    sky = np.stack([lerp(4, 24, k ** 3), lerp(6, 96, k ** 2.2), lerp(30, 104, k ** 1.4)], -1)
    haze = np.exp(-((yy - horizon) / 10) ** 2)[..., None] * np.array([120, 240, 190])
    a = (sky + haze * 0.7) * lit
    for sx, sy, ph in STARS:
        if sy < horizon - 14 and math.sin(t * 2.5 + ph) > 0.2: a[sy, sx] += np.array([150, 220, 200]) * lit
    # ---- the sun of light on the horizon: a disc cut by a window that changes on every line
    sun = ease(span(t, 3.4, 6.6))
    burst = ease(span(t, 8.0, 8.35)) * (1 - ease(span(t, 8.45, 9.3)))     # it swells over the whole screen, then draws back
    r_sun = (30 * (1 + 0.04 * math.sin(t * 3)) if sun > 0 else 0) + 260 * burst
    sun_y = horizon - lerp(-34, 36, sun)                             # it comes up whole, clear of the water
    d = np.hypot(xx - cx, yy - sun_y)
    add = np.zeros((H, W, 3), float)
    if r_sun > 0:
        rays_on = sun * (1 - ease(span(t, 7.6, 8.1)))                # beams turning slowly (a layer, colors cycled)
        wedge = ((np.arctan2(yy - sun_y, xx - cx) + math.pi + t * 0.12) / (math.pi / 12)).astype(int) % 2
        beams = (wedge == 0) * np.clip(1 - d / 150, 0, 1) * (yy < horizon)
        add += beams[..., None] * np.array([40, 120, 96]) * rays_on
        for rad, col in ((2.4, (20, 70, 56)), (1.7, (40, 110, 84)), (1.25, (90, 170, 130))):   # glow: three steps
            add += ((d < r_sun * rad) & (yy < horizon))[..., None] * np.array(col) * (0.5 + 0.5 * sun)
    # ---- ground in perspective: for each line below the horizon, how far away that line is
    below = yy > horizon + 0.5
    dist = np.where(below, 34.0 / np.maximum(yy - horizon, 0.5), 0)
    travel = 260 * (1 - math.exp(-t / 2.2)) + t * 14                 # fast at first, then a steady drift
    yaw = 0.35 * math.sin(t * 0.5) * (1 - ease(span(t, 3.0, 6.5)))    # the view swings while it flies
    wx, wz = (xx - cx) * dist * 0.30, dist * 22
    u = (wx * math.cos(yaw) - wz * math.sin(yaw) + 64) % 128
    v = (wx * math.sin(yaw) + wz * math.cos(yaw) + travel * 1.5) % 128
    tex = TEX[v.astype(int) % 128, u.astype(int) % 128]
    near = np.clip((yy - horizon) / max(H - horizon, 1), 0, 1)
    ground = (np.array([0, 18, 30])[None, None] + tex[..., None] * np.array([40, 230, 170])) * (0.22 + 0.78 * near[..., None])
    ground += np.exp(-((yy - horizon) / 7) ** 2)[..., None] * np.array([120, 240, 190]) * 0.8
    glint = (np.abs(xx - cx) < (6 + (yy - horizon) * 0.55 * (0.6 + 0.4 * np.sin(yy * 1.7 + t * 9)))) & below   # the sun's path on the water
    ground += glint[..., None] * np.array([150, 200, 150]) * sun * (0.35 + 0.35 * tex[..., None])
    a = np.where(below[..., None], ground * lit, a)
    a += add
    disc = (d < r_sun) & ((yy < horizon) | (burst > 0.7))
    a[disc] = np.array([255, 255, 226])
    # ---- Rayquaza's outline rises in front of the sun, wavering like heat, then holds still
    rise = ease(span(t, 4.6, 7.6))
    if rise > 0:
        dy = round(lerp(90, -35, rise) + 2 * math.sin(t * 0.9))
        amp = 5 * (1 - ease(span(t, 5.2, 7.8)))
        body = np.zeros_like(BODY); edge = np.zeros_like(BODY); eyes = np.zeros_like(BODY)
        for y in range(H):                                          # every line slides sideways by its own amount
            sy = y - dy
            if 0 <= sy < H:
                sh = int(round(amp * math.sin(y * 0.22 + t * 6)))
                body[y] = np.roll(BODY[sy], sh); edge[y] = np.roll(EDGE[sy], sh); eyes[y] = np.roll(EYES[sy], sh)
        melt = np.clip((horizon + 4 - yy) / 26, 0, 1)               # 1 above, fading to nothing at the water: no hard cut
        melt = np.where((d < r_sun) & (burst > 0.3), 0, melt) * body
        a = a * (1 - melt[..., None]) + (a * 0.10 + np.array([0, 10, 16])) * melt[..., None]
        pulse = 0.6 + 0.4 * math.sin(t * 2.2)
        em = (edge * melt)[..., None]
        a = a * (1 - em) + np.array([40, 210, 150]) * (0.5 + 0.5 * pulse) * rise * em
        vis = melt > 0.5
        eye = ease(span(t, 7.5, 7.8))
        a[eyes & vis] = np.array([255, 255, 220]) * eye
        if 0 < eye and t < 8.2 and eyes.any():                      # the eyes light: a short streak across them
            ey = int(np.nonzero(eyes)[0].mean()); ex = int(np.nonzero(eyes)[1].mean())
            a += (np.exp(-((yy - ey) / 1.3) ** 2) * np.exp(-((xx - ex) / (60 * eye)) ** 2))[..., None] * np.array([200, 255, 230]) * eye
    # ---- motes of light drifting up, and the first streak that opens the scene
    for m in MOTES:
        y = (m['y'] - t * m['v']) % H; x = (m['x'] + 7 * math.sin(t * 0.8 + m['ph'])) % W
        a[int(y):int(y) + m['s'], int(x):int(x) + m['s']] += np.array([120, 255, 200]) * (0.5 + 0.5 * math.sin(t * 2 + m['ph'])) * lit
    f = ease(span(t, 0.2, 1.0)) * (1 - ease(span(t, 2.6, 4.2)))
    if f > 0:
        a += (np.exp(-((yy - horizon) / 1.5) ** 2) * np.exp(-((xx - cx) / lerp(4, 170, f)) ** 2)
              + np.exp(-(((xx - cx) / 5) ** 2 + ((yy - horizon) / 5) ** 2)) * 0.8)[..., None] * np.array([170, 255, 220])
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    # ---- the logo is uncovered from left to right behind a moving edge of light
    if t >= 8.5:
        o = ease(span(t, 8.5, 9.4)); lx, ly = (W - LOGO.size[0]) // 2, 4
        cut = round(LOGO.size[0] * o)
        out.alpha_composite(LOGO.crop((0, 0, cut, LOGO.size[1])), (lx, ly))
        la = np.array(LOGO); bx = np.arange(LOGO.size[0])[None, :] + np.arange(LOGO.size[1])[:, None] * 0.0
        sw = span((t - 10.2) % 4.0, 0, 0.7)
        band = (np.abs(bx - cut) < 5) & (la[..., 3] > 0) if o < 1 else \
            ((np.abs(np.arange(LOGO.size[0])[None, :] + np.arange(LOGO.size[1])[:, None] * 0.6 - sw * (LOGO.size[0] + 50)) < 8) & (la[..., 3] > 0) if t > 10.2 and 0 < sw < 1 else None)
        if band is not None:
            sh = np.zeros_like(la); sh[band] = (255, 255, 255, 200); out.alpha_composite(Image.fromarray(sh), (lx, ly))
    if t >= 9.2:
        sl = ease(span(t, 9.2, 10.0))
        vv = VERSION.copy(); vv.putalpha(vv.getchannel('A').point(lambda p: int(p * sl)))
        out.alpha_composite(vv, (round((W - VERSION.size[0]) // 2 + 60 * (1 - sl)), 58))
    a = np.array(out)[..., :3].astype(int)
    out = Image.fromarray(((a >> 3) * 255 // 31).astype(np.uint8)).convert('RGBA')
    if t >= 10.4 and (0.5 + 0.5 * math.sin((t - 10.4) * 4)) > 0.35: out.alpha_composite(PRESS, (56, 146))
    return out.convert('RGB')


os.makedirs(os.path.join(OUT, 'f'), exist_ok=True)
for f in os.listdir(os.path.join(OUT, 'f')): os.remove(os.path.join(OUT, 'f', f))
for i in range(FPS * SECONDS):
    frame(i / FPS).resize((W * 3, H * 3), Image.NEAREST).save(os.path.join(OUT, 'f', f'{i:04d}.png'))
keys = [0.9, 2.2, 4.4, 6.2, 7.7, 8.25, 9.0, 12.4]
sheet = Image.new('RGB', (4 * (W * 2 + 6) + 6, 2 * (H * 2 + 6) + 6), (16, 16, 24))
for i, t in enumerate(keys):
    sheet.paste(frame(t).resize((W * 2, H * 2), Image.NEAREST), (6 + (i % 4) * (W * 2 + 6), 6 + (i // 4) * (H * 2 + 6)))
sheet.save(os.path.join(OUT, 'titulo_esmeralda_v3_cuadros.png'))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(OUT, 'f', '%04d.png'),
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', os.path.join(OUT, 'titulo_esmeralda_v3.mp4')], check=True)
