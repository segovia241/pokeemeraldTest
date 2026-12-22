"""The eclipse title as the console itself would draw it, instead of a film: a preview.

Everything here is something the GBA does with its own layers, so the picture costs
about 100 KB in the cartridge instead of megabytes:

  BG3  the still picture (sky, dark world with its ring, horizon, water): 8bpp tiles
  BG2  a texture of light lines, scrolling one way      } added to the picture (alpha blend),
  BG1  a second one, scrolling the other way            } shown only inside the disc (window 0,
                                                          its left and right edge set on every line)
  BG0  the logo, the version and PRESS START
  A band of stronger light sweeps down the disc (the blend strength is changed line by line),
  and the water moves (BG3 is shifted sideways line by line below the horizon).

Usage: title_live.py <pokeemerald dir> <out dir> [--rom]   (--rom also writes graphics/title_live and src/data/title_live.h)
Writes titulo_vivo.mp4, titulo_vivo_cuadros.png and prints what the picture would weigh."""
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image

ROOT, OUT = sys.argv[1], sys.argv[2]
TO_ROM = '--rom' in sys.argv
sys.argv = [sys.argv[0], ROOT, OUT, '--cool', '--eclipse']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import animate_fmv as M  # noqa: E402  (the film: its still parts are the picture here)

W, H, FPS = 240, 160, 30
CX, CY, R, HORIZON = 120, 81, 61, 124          # the disc and the horizon, in screen pixels
TEX = 128


def to15(a):
    return (np.clip(a, 0, 255).astype(int) >> 3)


def still_picture():
    """The film's picture with nothing moving on the disc, in at most 224 colors."""
    M.FLOW = np.zeros_like(M.FLOW)
    img = M.dithered(M.small(M.film(13.0)))
    img = Image.fromarray((to15(img) * 255 // 31).astype(np.uint8))          # the console's colors first, then at most 223 of them
    pal = img.quantize(223, method=Image.MEDIANCUT, dither=Image.NONE)
    return to15(np.asarray(img.quantize(palette=pal, dither=Image.NONE).convert('RGB')))


def texture(seed, thin):
    """128x128 lines of light that repeat at the edges (the disc is narrower than that, so the repeat is never seen):
    16 levels (0 is nothing), one 16-color palette."""
    rng = np.random.default_rng(seed)
    f = np.zeros((TEX, TEX))
    for octave, amp in ((2, 1.0), (4, 0.5), (8, 0.25)):
        g = rng.random((octave, octave))
        g = np.asarray(Image.fromarray((np.tile(g, (3, 3)) * 255).astype(np.uint8)).resize((TEX * 3, TEX * 3), Image.BICUBIC)).astype(float)[TEX:TEX * 2, TEX:TEX * 2]
        f += g / 255 * amp
    f = (f - f.min()) / (f.max() - f.min())
    lines = np.clip(1 - np.abs(f - 0.5) * thin, 0, 1) ** 2
    level = np.round(lines * 15).astype(int)
    # Where the two textures cross, the console adds them to each other and not to the picture under them:
    # their faint edges would show as black there, so the faint levels are left out.
    return np.where(level < 6, 0, level)


def frame(t, back, tex1, tex2, ramp, logo_layer, intro=True):
    ys, xs = np.mgrid[0:H, 0:W]
    # BG3 with the water moving: one sideways shift per line below the horizon
    shift = np.where(np.arange(H) > HORIZON,
                     np.round(1.2 * np.sin(np.arange(H) * 0.9 + t * 2.6) * np.clip((np.arange(H) - HORIZON) / 14, 0, 1)), 0).astype(int)
    pic = back[ys, (xs + shift[:, None]) % W]
    # BG2 and BG1: the two textures, scrolled a whole number of pixels
    a = tex1[(ys - int(t * 17)) % TEX, (xs + int(t * 26)) % TEX]
    b = tex2[(ys + int(t * 10)) % TEX, (xs - int(t * 9)) % TEX]
    # window 0: the disc above the horizon
    half = np.sqrt(np.clip(R * R - (np.arange(H) - CY) ** 2, 0, None))
    inside = (np.abs(xs - CX) < half[:, None]) & (ys < HORIZON + 4) & (np.abs(ys - CY) < R)
    # blend strength per line: a band of light going down the disc every 4.5 seconds
    band = (t % 4.5) / 4.5 * (2 * R + 60) + CY - R - 30
    eva = np.clip(np.round(10 + 6 * np.exp(-((np.arange(H) - band) / 13.0) ** 2)), 0, 16).astype(int)[:, None, None]
    top = ramp[np.maximum(a, 0)] * (a > 0)[..., None]
    low = ramp[b] * 10 // 16 * (b > 0)[..., None]                      # the second texture is fainter: its own darker palette
    light = np.minimum(31, top * eva // 16 + low)                      # BG1 over BG2
    out = np.where(inside[..., None], np.minimum(31, pic + light * (eva + 4).clip(0, 16) // 16), pic)
    # the picture comes up from black (palette fade), then BG0 is uncovered from the left (window 1)
    fade = min(1.0, t / 1.6) if intro else 1.0
    out = out * round(fade * 16) // 16
    img = Image.fromarray((out * 255 // 31).astype(np.uint8)).convert('RGBA')
    cut = W if not intro else int(np.clip((t - 1.4) / 1.0, 0, 1) * W)
    if cut > 0:
        img.alpha_composite(logo_layer.crop((0, 0, cut, 100)), (0, 0))
    if (not intro or t > 2.8) and (t % 0.9) < 0.6:
        img.alpha_composite(M.PRESS, (56, 146))
    return img.convert('RGB')


def c15(rgb):
    return int(rgb[0]) | int(rgb[1]) << 5 | int(rgb[2]) << 10


def tiles4(idx):
    """4bpp tiles of a picture of palette indices, tile after tile (the left pixel is the low half of each byte)."""
    h, w = idx.shape
    out = bytearray()
    for ty in range(0, h, 8):
        for tx in range(0, w, 8):
            t = idx[ty:ty + 8, tx:tx + 8]
            out += (t[:, 0::2] | t[:, 1::2] << 4).astype(np.uint8).tobytes()
    return bytes(out)


def tiles8(idx):
    h, w = idx.shape
    return b''.join(idx[ty:ty + 8, tx:tx + 8].astype(np.uint8).tobytes() for ty in range(0, h, 8) for tx in range(0, w, 8))


def sprite_cut(idx, w, h, to_tiles):
    """A wide picture as sprites of w x h side by side, each one's tiles in the order a sprite wants them."""
    return b''.join(to_tiles(idx[:h, x:x + w]) for x in range(0, idx.shape[1], w))


def indexed(im, size, at, first, limit):
    """An RGBA picture placed on a canvas: its palette indices from `first` (0 where it is clear) and its colors."""
    canvas = Image.new('RGBA', size, (0, 0, 0, 0)); canvas.alpha_composite(im, at)
    a = np.array(canvas); solid = a[..., 3] > 127
    rgb = a[..., :3] >> 3
    keys = rgb[..., 0].astype(int) | rgb[..., 1].astype(int) << 5 | rgb[..., 2].astype(int) << 10
    colors = sorted(set(keys[solid].tolist()))
    if len(colors) > limit:                               # too many: let Pillow choose `limit`
        q = Image.fromarray((rgb * 255 // 31).astype(np.uint8)).quantize(limit, method=Image.MEDIANCUT, dither=Image.NONE)
        rgb = np.asarray(q.convert('RGB')) >> 3
        keys = rgb[..., 0].astype(int) | rgb[..., 1].astype(int) << 5 | rgb[..., 2].astype(int) << 10
        colors = sorted(set(keys[solid].tolist()))
    where = {c: i + first for i, c in enumerate(colors)}
    idx = np.zeros(size[::-1], int)
    idx[solid] = [where[c] for c in keys[solid]]
    return idx, colors


def write_rom(back, tex1, tex2, ramp):
    d = os.path.join(ROOT, 'graphics/title_live'); os.makedirs(d, exist_ok=True)
    put = lambda name, data: open(os.path.join(d, name), 'wb').write(data)

    # ---- the layers. BG colors: 0 black, 1..223 the picture, 224..239 and 240..255 the two textures
    keys = back[..., 0] | back[..., 1] << 5 | back[..., 2] << 10
    colors = sorted(set(keys.flatten().tolist())); assert len(colors) <= 223
    where = {c: i + 1 for i, c in enumerate(colors)}
    idx = np.vectorize(where.get)(keys)
    seen, tiles, tilemap = {}, bytearray(), np.zeros((32, 32), '<u2')
    for ty in range(20):
        for tx in range(30):
            t = idx[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].astype(np.uint8).tobytes()
            if t not in seen: seen[t] = len(seen); tiles += t
            tilemap[ty, tx] = seen[t]
    tilemap[:, 30] = tilemap[:, 29]; tilemap[:, 31] = tilemap[:, 0]         # what the moving water brings in from the sides
    put('back_tiles.bin', bytes(tiles)); put('back_map.bin', tilemap.tobytes())
    put('tex_tiles.bin', tiles4(tex1) + tiles4(tex2))
    pal = np.zeros(256, '<u2')
    for c, i in where.items(): pal[i] = c
    for i in range(16):
        pal[224 + i] = c15(ramp[i]); pal[240 + i] = c15(ramp[i] * 10 // 16)
    put('bg.pal.bin', pal.tobytes())

    # ---- the sprites. OBJ colors: 1..223 the logo (8bpp), 224..239 the version, 240..255 white light
    logo, logo_colors = indexed(M.LOGO, (192, 64), ((192 - M.LOGO.size[0]) // 2, 4), 1, 223)
    version, version_colors = indexed(M.VERSION, (128, 32), ((128 - M.VERSION.size[0]) // 2, 1), 1, 15)
    pa = np.array(M.PRESS.crop((32, 0, 128, 8))).astype(int)
    press = np.where(pa[..., 3] < 128, 0, np.where(pa[..., :3].sum(2) > 384, 15, 3))      # the letters white, their shadow dark
    yy, xx = np.mgrid[0:8, 0:8] - 3.5
    mote = np.round(np.clip(1.25 - np.hypot(xx, yy) / 2.6, 0, 1) * 13).astype(int)
    yy, xx = np.mgrid[0:32, 0:32] - 15.5
    glint = np.exp(-(np.abs(xx) / 9) - (yy / 0.9) ** 2) + np.exp(-(np.abs(yy) / 9) - (xx / 0.9) ** 2) + np.exp(-(np.hypot(xx, yy) / 2.5) ** 2)
    glint = np.round(np.clip(glint, 0, 1) * 15).astype(int)
    put('logo.bin', sprite_cut(logo, 64, 64, tiles8))
    put('version.bin', sprite_cut(version, 64, 32, tiles4))
    put('press.bin', sprite_cut(press, 32, 8, tiles4))
    put('mote.bin', tiles4(mote)); put('glint.bin', tiles4(glint))
    pal = np.zeros(256, '<u2')
    for i, c in enumerate(logo_colors): pal[1 + i] = c
    for i, c in enumerate(version_colors): pal[225 + i] = c
    for i in range(16): pal[240 + i] = c15(np.round(np.array([0.80, 0.90, 1.0]) * 31 * i / 15))
    put('obj.pal.bin', pal.tobytes())

    # ---- the numbers the game needs
    half = np.sqrt(np.clip(R * R - (np.arange(H) - CY) ** 2, 0, None))
    lines = []
    for y in range(H):
        on = abs(y - CY) < R and y < HORIZON + 4 and half[y] >= 1
        lines.append(f'0x{((CX - int(half[y])) << 8 | (CX + int(half[y]))) if on else 0:04X}')
    rows = ',\n    '.join(', '.join(lines[i:i + 10]) for i in range(0, H, 10))
    open(os.path.join(ROOT, 'src/data/title_live.h'), 'w').write(
        '// Written by tools/title_mock/title_live.py together with graphics/title_live\n'
        f'#define TITLE_LIVE_BACK_TILES {len(seen)}\n'
        f'#define TITLE_LIVE_DISC_Y {CY}\n#define TITLE_LIVE_DISC_R {R}\n#define TITLE_LIVE_HORIZON {HORIZON}\n'
        f'#define TITLE_LIVE_BEAD_X {round(CX + R * 0.64)}\n#define TITLE_LIVE_BEAD_Y {round(CY - R * 0.77)}\n\n'
        '// The disc, line by line: its left and right edge as window 0 wants them (0: the line has none of it)\n'
        f'static const u16 sDiscEdges[DISPLAY_HEIGHT] =\n{{\n    {rows}\n}};\n')
    size = sum(os.path.getsize(os.path.join(d, f)) for f in os.listdir(d))
    print(f'graphics/title_live: {size} bytes; picture tiles {len(seen)}, logo colors {len(logo_colors)}, version colors {len(version_colors)}')


def main():
    os.makedirs(os.path.join(OUT, 'v'), exist_ok=True)
    for f in os.listdir(os.path.join(OUT, 'v')): os.remove(os.path.join(OUT, 'v', f))
    back = still_picture()
    tex1, tex2 = texture(11, 6.5), texture(23, 5.0)
    k = np.arange(16) / 15.0
    ramp = np.stack([np.round(31 * k ** 1.5 * 0.62), np.round(31 * k ** 1.25 * 0.86), np.round(31 * k)], 1).astype(int)   # dark blue to near white
    logo_layer = Image.new('RGBA', (W, 100), (0, 0, 0, 0))
    logo_layer.alpha_composite(M.LOGO, ((W - M.LOGO.size[0]) // 2, 4))
    logo_layer.alpha_composite(M.VERSION, ((W - M.VERSION.size[0]) // 2, 58))
    a = np.array(logo_layer); a[..., :3] = a[..., :3] >> 3 << 3; a[..., 3] = (a[..., 3] > 127) * 255       # 15-bit color, no soft edges
    logo_layer = Image.fromarray(a)

    seconds = 12
    shots = []
    for i in range(seconds * FPS):
        im = frame(i / FPS, back, tex1, tex2, ramp, logo_layer)
        im.resize((W * 3, H * 3), Image.NEAREST).save(os.path.join(OUT, 'v', f'{i:04d}.png'))
        if i in (int(0.9 * FPS), int(2.0 * FPS), int(4.0 * FPS), int(6.2 * FPS), int(8.0 * FPS), int(10.5 * FPS)): shots.append(im)
    sheet = Image.new('RGB', (3 * (W * 2 + 6) + 6, 2 * (H * 2 + 6) + 6), (16, 16, 24))
    for i, im in enumerate(shots):
        sheet.paste(im.resize((W * 2, H * 2), Image.NEAREST), (6 + (i % 3) * (W * 2 + 6), 6 + (i // 3) * (H * 2 + 6)))
    sheet.save(os.path.join(OUT, 'titulo_vivo_cuadros.png'))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(OUT, 'v', '%04d.png'),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '14', os.path.join(OUT, 'titulo_vivo.mp4')], check=True)

    # what it weighs: different 8x8 tiles of the picture (64 bytes each) and of the textures (32 bytes each)
    def tiles(a, key):
        return len({key(a[y:y + 8, x:x + 8]) for y in range(0, a.shape[0], 8) for x in range(0, a.shape[1], 8)})
    packed = back[..., 0] | back[..., 1] << 5 | back[..., 2] << 10
    n_back = tiles(packed, lambda b: b.tobytes()); n1 = tiles(tex1, lambda b: b.tobytes()); n2 = tiles(tex2, lambda b: b.tobytes())
    total = n_back * 64 + (n1 + n2) * 32 + 3 * 2048 + 512
    print(f'picture {n_back} tiles, textures {n1} + {n2} tiles: about {total / 1024:.0f} KB before compression')
    print('colors in the picture', len(np.unique(packed)))
    if TO_ROM: write_rom(back, tex1, tex2, ramp)


if __name__ == '__main__':
    main()
