#!/usr/bin/env python3
"""Sketches of the pause menu at the console's size (240x160), three directions side by side.
Run from the project's root: writes previews/menu/menu_pausa_opciones.png. A sketch only: nothing of the game."""
import numpy as np
from PIL import Image, ImageDraw

def font(name): return np.asarray(Image.open('graphics/fonts/%s.png' % name).convert('P'))
F = {n: font('latin_' + n) for n in ('small', 'narrow', 'normal', 'short')}
def code(ch):
    if 'A' <= ch <= 'Z': return 0xBB + ord(ch) - 65
    if 'a' <= ch <= 'z': return 0xD5 + ord(ch) - 97
    if '0' <= ch <= '9': return 0xA1 + ord(ch) - 48
    return {'.': 0xAD, '/': 0xBA, ':': 0xF0, 'é': 0x1B, '¿': 0x51, 'á': 0x17, 'í': 0x6F, 'ó': 0x23, 'ú': 0x27, 'ñ': 0x29, 'º': 0x2A, 'Á': 0x02, 'É': 0x06, 'Í': 0x5A, 'Ó': 0x0E, ',': 0xB8, '!': 0xAB, '-': 0xAE}.get(ch, 0)
def text(im, x, y, s, fn='small', fg=(248, 248, 248), sh=None):
    a = F[fn]; px = im.load()
    for ch in s:
        if ch == ' ': x += 3; continue
        c = code(ch); g = a[(c // 16) * 16:(c // 16) * 16 + 16, (c % 16) * 16:(c % 16) * 16 + 8]
        xs = np.nonzero((g == 1).any(0))[0]; w = (xs.max() + 1) if len(xs) else 3
        for yy in range(16):
            for xx in range(8):
                if 0 <= x + xx < im.width and 0 <= y + yy < im.height:
                    if g[yy, xx] == 1: px[x + xx, y + yy] = fg
                    elif g[yy, xx] == 2 and sh is not None: px[x + xx, y + yy] = sh
        x += w + 1
    return x
def width(s, fn='small'): return text(Image.new('RGB', (400, 20)), 0, 0, s, fn)
def ctext(im, cx, y, s, fn='small', **k): text(im, cx - width(s, fn) // 2, y, s, fn, **k)

def jasc(n):
    rows = open('graphics/pokemon/icon_palettes/pal%d.pal' % n).read().split('\n')[3:19]
    return [tuple(int(v) for v in r.split()) for r in rows]
def mon_icon(name, pal):
    a = np.asarray(Image.open('graphics/pokemon/%s/icon.png' % name).convert('P'))[:32, :32]; p = jasc(pal)
    out = np.zeros((32, 32, 4), np.uint8)
    for y in range(32):
        for x in range(32):
            if a[y, x] != 0: out[y, x] = p[a[y, x]] + (255,)
    return Image.fromarray(out)
MONS = [('Zekrom', 70, 241, 241, mon_icon('zekrom', 2)), ('Kyurem', 68, 90, 239, mon_icon('kyurem', 0))]
OPTIONS = ['Pokédex', 'Pokémon', 'Bag', 'PokéNav', 'JOAQUIN', 'Save', 'Option']

# small pictures for the options, 16x16, one color
def icon(kind, color):
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = color + (255,)
    if kind == 0:   # Pokédex: a book
        d.rectangle((3, 2, 12, 13), outline=c); d.line((5, 2, 5, 13), fill=c); d.line((7, 5, 10, 5), fill=c); d.line((7, 8, 10, 8), fill=c)
    elif kind == 1: # Pokémon: a ball
        d.ellipse((2, 2, 13, 13), outline=c); d.line((2, 8, 13, 8), fill=c); d.ellipse((6, 6, 9, 9), fill=c)
    elif kind == 2: # Bag
        d.rounded_rectangle((3, 5, 12, 13), 2, outline=c); d.arc((5, 1, 10, 8), 180, 360, fill=c); d.line((3, 8, 12, 8), fill=c)
    elif kind == 3: # PokéNav: a pin on a map
        d.polygon([(2, 4), (6, 2), (10, 4), (14, 2), (14, 12), (10, 14), (6, 12), (2, 14)], outline=c); d.ellipse((7, 6, 9, 8), fill=c)
    elif kind == 4: # the card
        d.rectangle((2, 4, 13, 12), outline=c); d.rectangle((4, 6, 6, 9), fill=c); d.line((8, 7, 11, 7), fill=c); d.line((8, 9, 11, 9), fill=c)
    elif kind == 5: # Save: a disk
        d.rectangle((3, 2, 12, 13), outline=c); d.rectangle((5, 2, 10, 5), fill=c); d.rectangle((5, 9, 10, 13), outline=c)
    else:           # Option: a gear
        d.ellipse((4, 4, 11, 11), outline=c); d.ellipse((6, 6, 9, 9), fill=c)
        for x, y in ((7, 1), (7, 13), (1, 7), (13, 7), (3, 3), (11, 3), (3, 11), (11, 11)): d.rectangle((x, y, x + 1, y + 1), fill=c)
    return im

def hp(d, x, y, w, cur, mx, track=(60, 64, 74)):
    d.rectangle((x, y, x + w, y + 2), fill=track)
    col = (56, 214, 120) if cur * 2 > mx else (250, 190, 40) if cur * 5 > mx else (240, 70, 80)
    f = int(w * cur / mx)
    if f > 0: d.rectangle((x, y, x + f, y + 2), fill=col)

def world():
    """The overworld as it is on screen when the menu opens (a real capture, if there is one)."""
    try: return Image.open('previews/mapa/luz_nubes_real.png').convert('RGB').resize((240, 160), Image.NEAREST)
    except Exception: return Image.new('RGB', (240, 160), (96, 168, 112))

# ---- A: a panel over the world. The map stays in view, darker; the panel slides in at the right. ----
def variant_a():
    w = world(); a = (np.asarray(w).astype(float) * 0.5).astype(np.uint8); im = Image.fromarray(a); d = ImageDraw.Draw(im)
    ink = (26, 28, 36); card = (245, 242, 234); accent = (240, 96, 64); soft = (150, 150, 158)
    # the panel
    d.rectangle((142, 0, 240, 160), fill=card); d.rectangle((140, 0, 141, 160), fill=accent)
    text(im, 150, 1, 'LITTLEROOT TOWN', 'small', soft)
    for i, o in enumerate(OPTIONS):
        y = 15 + i * 18; sel = (i == 2)
        if sel:
            d.rounded_rectangle((146, y, 236, y + 16), 4, fill=accent)
        im.paste(icon(i, (255, 255, 255) if sel else ink), (151, y), icon(i, (255, 255, 255) if sel else ink))
        text(im, 171, y + 1, o, 'narrow', (255, 255, 255) if sel else ink)
    text(im, 150, 144, '10:24', 'small', soft); t = '8 Badges'; text(im, 236 - width(t), 144, t, 'small', soft)
    # the team, at the left over the world: small cards
    for i in range(6):
        y = 8 + i * 24
        if i < len(MONS):
            name, lv, cur, mx, ic = MONS[i]
            d.rounded_rectangle((6, y, 84, y + 20), 5, fill=card)
            im.paste(ic, (2, y - 10), ic); text(im, 32, y - 2, name, 'narrow', ink)
            hp(d, 33, y + 13, 30, cur, mx, (200, 198, 190)); t = 'Lv%d' % lv; text(im, 82 - width(t), y + 7, t, 'small', soft)
        else:
            d.rounded_rectangle((6, y, 84, y + 20), 5, outline=(245, 242, 234))
    return im

# ---- B: tiles of color, one for each option, on a dark ground. The team in a row below. ----
def variant_b():
    im = Image.new('RGB', (240, 160), (24, 26, 34)); d = ImageDraw.Draw(im)
    for y in range(160):        # a quiet slope of dark blue
        k = y / 160; d.line((0, y, 240, y), fill=(int(24 + 10 * k), int(26 + 16 * k), int(40 + 30 * k)))
    colors = [(232, 84, 78), (88, 190, 110), (240, 150, 54), (66, 150, 232), (160, 110, 224), (50, 190, 190), (128, 136, 150)]
    text(im, 8, 0, 'LITTLEROOT TOWN', 'small', (236, 238, 244)); t = '10:24'; text(im, 232 - width(t), 0, t, 'small', (150, 160, 180))
    for i, o in enumerate(OPTIONS):
        col = colors[i]; cx = 8 + (i % 4) * 57; cy = 16 + (i // 4) * 50; sel = (i == 2)
        if i >= 4: cx += 28
        w, h = 52, 44
        if sel: d.rounded_rectangle((cx - 3, cy - 3, cx + w + 3, cy + h + 3), 8, fill=(250, 250, 252))
        d.rounded_rectangle((cx, cy, cx + w, cy + h), 6, fill=col)
        d.rounded_rectangle((cx, cy + h - 14, cx + w, cy + h), 6, fill=tuple(int(v * 0.8) for v in col)); d.rectangle((cx, cy + h - 14, cx + w, cy + h - 8), fill=tuple(int(v * 0.8) for v in col))
        big = icon(i, (255, 255, 255)).resize((32, 32), Image.NEAREST); im.paste(big, (cx + 10, cy - 1), big)
        ctext(im, cx + w // 2 + 1, cy + h - 15, o, 'small', fg=(255, 255, 255))
    # the team
    d.rounded_rectangle((6, 118, 234, 156), 6, fill=(36, 40, 54))
    for i in range(6):
        x = 10 + i * 37
        if i < len(MONS):
            name, lv, cur, mx, ic = MONS[i]
            im.paste(ic, (x + 1, 112), ic); hp(d, x + 3, 148, 28, cur, mx); t = '%d' % lv; text(im, x + 22, 116, t, 'small', (250, 214, 90))
        else:
            d.ellipse((x + 11, 130, x + 23, 142), outline=(70, 76, 96))
    return im

# ---- C: light and clean. A list with its pictures at the left, the team as cards at the right. ----
def variant_c():
    im = Image.new('RGB', (240, 160), (232, 238, 244)); d = ImageDraw.Draw(im)
    ink = (34, 40, 56); soft = (120, 130, 150); accent = (36, 132, 220); white = (255, 255, 255)
    for k in range(-160, 240, 24):      # a faint pattern of slanted bands
        d.polygon([(k, 160), (k + 10, 160), (k + 170, 0), (k + 160, 0)], fill=(224, 232, 240))
    d.rectangle((0, 0, 240, 12), fill=accent); text(im, 6, -1, 'LITTLEROOT TOWN', 'small', white); t = '10:24'; text(im, 234 - width(t), -1, t, 'small', (210, 232, 255))
    for i, o in enumerate(OPTIONS):
        y = 17 + i * 19; sel = (i == 2)
        d.rounded_rectangle((7, y + 1, 97, y + 17), 5, fill=(206, 214, 226))        # a soft shadow
        d.rounded_rectangle((6, y, 96, y + 16), 5, fill=accent if sel else white)
        if sel: d.polygon([(100, y + 4), (105, y + 8), (100, y + 12)], fill=accent)
        im.paste(icon(i, white if sel else accent), (10, y), icon(i, white if sel else accent))
        text(im, 30, y + 1, o, 'narrow', white if sel else ink)
    for i in range(6):
        x = 112 + (i % 2) * 62; y = 18 + (i // 2) * 36
        if i < len(MONS):
            name, lv, cur, mx, ic = MONS[i]
            d.rounded_rectangle((x + 1, y + 1, x + 59, y + 31), 6, fill=(206, 214, 226)); d.rounded_rectangle((x, y, x + 58, y + 30), 6, fill=white)
            im.paste(ic, (x - 3, y - 8), ic); text(im, x + 26, y - 1, name, 'small', ink)
            t = 'Lv%d' % lv; text(im, x + 26, y + 8, t, 'small', soft); hp(d, x + 6, y + 25, 46, cur, mx, (214, 220, 230))
        else:
            d.rounded_rectangle((x, y, x + 58, y + 30), 6, outline=(196, 206, 220))
    d.rectangle((0, 148, 240, 160), fill=white); x = 6
    for key, what in (('A', 'Choose'), ('B', 'Close'), ('R', 'Team')):
        d.rounded_rectangle((x, 150, x + 9, 158), 3, fill=accent); text(im, x + 2, 146, key, 'small', white); x = text(im, x + 13, 146, what, 'small', soft) + 8
    return im

def main():
    import os
    os.makedirs('previews/menu', exist_ok=True)
    pics = [('A  Panel sobre el mapa', variant_a()), ('B  Mosaico de colores', variant_b()), ('C  Claro y limpio', variant_c())]
    out = Image.new('RGB', (3 * 488 + 8, 356), (18, 18, 22)); d = ImageDraw.Draw(out)
    for i, (name, im) in enumerate(pics):
        im = Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8))       # the console's colors
        d.text((8 + i * 488, 6), name, fill=(240, 240, 240)); out.paste(im.resize((480, 320), Image.NEAREST), (8 + i * 488, 28))
    out.save('previews/menu/menu_pausa_opciones.png')

if __name__ == '__main__':
    main()
