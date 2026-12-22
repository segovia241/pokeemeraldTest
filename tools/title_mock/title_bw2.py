"""The title in the manner of Black 2 / White 2, with the light of the Diamond / Pearl title on the figure: a preview.

A black scene, cold light rising from below, and in the middle a large dark figure: a front sprite the
game already has, three times its size (its stair-steps rounded with Scale3x). Lines of light flow over
the figure and nowhere else, and a band of stronger light passes down it.

How the console would draw it (so this preview only does what it can do):
  BG3  the figure, dark, with the glow round its edge     BG0  the logo and the version
  BG1  the texture of light, shown only inside the figure: its outline is a window made of sprites
  BG2  the same texture scrolling upwards, shown only outside it: the rising light
  Both textures are added to the picture; how strongly is set line by line (faint at the top, a band sweeping down).

Usage: title_bw2.py <pokeemerald dir> <out dir> [front sprite, default graphics/pokemon/kyurem/black/anim_front.png]"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

ROOT, OUT = sys.argv[1], sys.argv[2]
SPRITE = sys.argv[3] if len(sys.argv) > 3 else 'graphics/pokemon/kyurem/black/anim_front.png'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], ROOT, OUT, '--cool', '--eclipse']
import animate_fmv as M  # noqa: E402  (the logo art)
import title_live as L   # noqa: E402  (the texture)

W, H, FPS = 240, 160, 30
TOP = 4                      # where the top of the figure's own outline goes on the screen
ICE = np.array([0.62, 0.86, 1.0])


def scale3x(a):
    """Scale3x on a picture of palette indices: three times the size, diagonal steps turned into slopes."""
    p = np.pad(a, 1, mode='edge')
    A, B, C = p[:-2, :-2], p[:-2, 1:-1], p[:-2, 2:]
    D, E, F = p[1:-1, :-2], p[1:-1, 1:-1], p[1:-1, 2:]
    G, Hh, I = p[2:, :-2], p[2:, 1:-1], p[2:, 2:]
    ok = (B != Hh) & (D != F)
    out = np.zeros((a.shape[0] * 3, a.shape[1] * 3), a.dtype)
    cell = [
        np.where(ok & (D == B), D, E),
        np.where(ok & (((D == B) & (E != C)) | ((B == F) & (E != A))), B, E),
        np.where(ok & (B == F), F, E),
        np.where(ok & (((D == B) & (E != G)) | ((D == Hh) & (E != A))), D, E),
        E,
        np.where(ok & (((B == F) & (E != I)) | ((Hh == F) & (E != C))), F, E),
        np.where(ok & (D == Hh), D, E),
        np.where(ok & (((D == Hh) & (E != I)) | ((Hh == F) & (E != G))), Hh, E),
        np.where(ok & (Hh == F), F, E),
    ]
    for i, c in enumerate(cell):
        out[i // 3::3, i % 3::3] = c
    return out


def figure():
    """The big figure on the screen: its colors (dark, cold) and where it is solid."""
    im = Image.open(os.path.join(ROOT, SPRITE))
    idx = np.asarray(im.crop((0, 0, 64, 64))).astype(int)
    pal = np.array(im.getpalette()[:48]).reshape(16, 3)
    big = scale3x(idx)
    ys, xs = np.nonzero(big != idx[0, 0])
    big = big[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    solid = np.zeros((H, W), bool); rgb = np.zeros((H, W, 3))
    x0 = (W - big.shape[1]) // 2
    h = min(big.shape[0], H - TOP)
    part = big[:h]
    solid[TOP:TOP + h, x0:x0 + big.shape[1]] = part != idx[0, 0]
    rgb[TOP:TOP + h, x0:x0 + big.shape[1]] = pal[part]
    return rgb, solid


def texture_colors():
    k = np.arange(16) / 15.0
    return np.stack([np.round(31 * k ** 1.5 * 0.62), np.round(31 * k ** 1.25 * 0.86), np.round(31 * k)], 1).astype(int)


def still(rgb, solid):
    """BG3: the figure almost black with its own shapes barely showing, more of them lower down, and a cold glow round it."""
    yy = np.mgrid[0:H, 0:W][0].astype(float)
    grey = rgb @ np.array([0.3, 0.5, 0.2])
    low = np.clip((yy - 10) / 150, 0, 1)
    body = (grey * (0.20 + 0.26 * low))[..., None] * ICE * 1.15 + np.array([3, 8, 18.0])
    m = Image.fromarray((solid * 255).astype(np.uint8))
    halo = np.asarray(m.filter(ImageFilter.GaussianBlur(4))).astype(float) / 255
    edge = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2))).astype(float) / 255
    out = np.clip(halo * 1.6, 0, 1)[..., None] * ICE * 125 * (0.7 + 0.3 * low)[..., None] * (~solid)[..., None]
    rim = np.clip(1 - edge, 0, 1) * solid                                   # the lit edge of the body itself
    out = out + (body + rim[..., None] * ICE * 235 * (0.75 + 0.25 * low)[..., None]) * solid[..., None]
    out += (np.clip((yy - 95) / 65, 0, 1) ** 2)[..., None] * ICE * 34 * (~solid)[..., None]     # the black lifts a little at the bottom
    img = Image.fromarray((L.to15(out) * 255 // 31).astype(np.uint8))
    pal = img.quantize(159, method=Image.MEDIANCUT, dither=Image.NONE)
    return L.to15(np.asarray(img.quantize(palette=pal, dither=Image.NONE).convert('RGB')))


def blend_lines(t):
    """How strongly the textures are added, line by line (0..16): faint at the top, and a band going down every 5 seconds."""
    y = np.arange(H)
    band = (t % 5.0) / 5.0 * (H + 80) - 40
    return np.clip(np.round(7 + 7 * np.clip((y - 10) / 150, 0, 1) + 7 * np.exp(-((y - band) / 15.0) ** 2)), 0, 16).astype(int)


def frame(t, back, solid, tex, ramp, logo_layer):
    ys, xs = np.mgrid[0:H, 0:W]
    eva = blend_lines(t)[:, None, None]
    inside = ramp[tex[(ys + int(t * 14)) % L.TEX, (xs - int(t * 22)) % L.TEX]]                 # across the figure
    outside = ramp[tex[(ys + int(t * 40)) % L.TEX, (xs + int(t * 5)) % L.TEX]] * 5 // 16      # rising, fainter (its own darker palette)
    light = np.where(solid[..., None], inside, outside)
    out = np.minimum(31, back + light * eva // 16)
    out = out * round(min(1.0, t / 1.6) * 16) // 16                                       # everything comes up from black
    img = Image.fromarray((out * 255 // 31).astype(np.uint8)).convert('RGBA')
    k = np.clip((t - 1.8) / 0.9, 0, 1); k = 1 - (1 - k) ** 2
    if t > 1.8: img.alpha_composite(logo_layer, (0, int(round(-110 * (1 - k)))))           # BG0 comes down
    if t > 3.2 and (t % 0.9) < 0.6: img.alpha_composite(M.PRESS, (56, 148))
    return img.convert('RGB')


def main():
    os.makedirs(os.path.join(OUT, 'b'), exist_ok=True)
    for f in os.listdir(os.path.join(OUT, 'b')): os.remove(os.path.join(OUT, 'b', f))
    rgb, solid = figure()
    back = still(rgb, solid)
    tex = L.texture(11, 8.0)
    ramp = texture_colors()
    logo_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    logo_layer.alpha_composite(M.LOGO, ((W - M.LOGO.size[0]) // 2, 70))
    logo_layer.alpha_composite(M.VERSION, ((W - M.VERSION.size[0]) // 2, 117))
    a = np.array(logo_layer); a[..., :3] = a[..., :3] >> 3 << 3; a[..., 3] = (a[..., 3] > 127) * 255
    logo_layer = Image.fromarray(a)
    shots = []
    for i in range(12 * FPS):
        im = frame(i / FPS, back, solid, tex, ramp, logo_layer)
        im.resize((W * 3, H * 3), Image.NEAREST).save(os.path.join(OUT, 'b', f'{i:04d}.png'))
        if i in (int(1.2 * FPS), int(2.3 * FPS), int(4.0 * FPS), int(6.0 * FPS), int(8.0 * FPS), int(10.0 * FPS)): shots.append(im)
    sheet = Image.new('RGB', (3 * (W * 2 + 6) + 6, 2 * (H * 2 + 6) + 6), (16, 16, 24))
    for i, im in enumerate(shots):
        sheet.paste(im.resize((W * 2, H * 2), Image.NEAREST), (6 + (i % 3) * (W * 2 + 6), 6 + (i // 3) * (H * 2 + 6)))
    sheet.save(os.path.join(OUT, 'titulo_bw2_cuadros.png'))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(OUT, 'b', '%04d.png'),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '14', os.path.join(OUT, 'titulo_bw2.mp4')], check=True)


if __name__ == '__main__':
    main()
