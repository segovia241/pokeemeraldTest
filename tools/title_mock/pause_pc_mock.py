#!/usr/bin/env python3
"""Sketch: the PC as an option of the pause menu, its shortcut in the bar at the foot, and the Center without its computer.
Over captures of the game (/tmp/ref/pau0.png Pokemon chosen, pau1.png Bag chosen). Run from the project's root."""
import sys, types
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path[:0] = ['tools/title_mock', 'tools/kuronia/tilesets']
import pause_menu_mock as m
INK, W, B, W2, B2 = (24, 24, 24), (216, 216, 248), (16, 96, 136), (248, 248, 248), (80, 152, 168); INK2 = (16, 56, 80)

def outline(im):
    a = np.array(im); k = a[..., 3] > 0; g = np.pad(k, 1); n = (g[:-2, 1:-1] | g[2:, 1:-1] | g[1:-1, :-2] | g[1:-1, 2:]) & ~k; a[n] = INK + (255,); return Image.fromarray(a)
def monitor():
    """a screen seen from its side, with a ball on it, and its foot"""
    im = Image.new('RGBA', (32, 32)); d = ImageDraw.Draw(im); q = lambda c: c + (255,)
    d.polygon([(9, 23), (18, 21), (24, 24), (23, 26), (12, 28), (7, 26)], fill=q(INK), outline=q(W)); d.line([(12, 27), (23, 25)], fill=q(B))
    d.polygon([(12, 20), (17, 19), (18, 23), (13, 24)], fill=q(INK), outline=q(B))
    d.polygon([(2, 8), (22, 3), (26, 5), (28, 18), (25, 19), (5, 22)], fill=q(INK), outline=q(W)); d.line([(22, 3), (25, 19)], fill=q(W)); d.line([(23, 4), (26, 18)], fill=q(B)); d.line([(24, 5), (27, 17)], fill=q(B))
    d.polygon([(4, 10), (20, 6), (22, 16), (7, 19)], outline=q(B))
    d.ellipse([9, 8, 17, 16], outline=q(W)); d.line([(9, 13), (17, 11)], fill=q(W)); d.rectangle([12, 11, 14, 13], fill=q(INK), outline=q(W)); return outline(im)
def caja():
    """a box with a ball on its front"""
    im = Image.new('RGBA', (32, 32)); d = ImageDraw.Draw(im); q = lambda c: c + (255,)
    d.polygon([(3, 10), (17, 4), (28, 9), (27, 22), (14, 28), (3, 22)], fill=q(INK), outline=q(W)); d.line([(3, 10), (15, 15), (28, 9)], fill=q(W)); d.line([(15, 15), (14, 28)], fill=q(W)); d.line([(16, 15), (15, 27)], fill=q(B))
    d.line([(9, 7), (21, 12)], fill=q(B)); d.line([(11, 6), (23, 11)], fill=q(B)); d.ellipse([5, 14, 12, 23], outline=q(W)); d.line([(5, 17), (12, 20)], fill=q(W)); d.point([(8, 18), (9, 19)], fill=q(B)); return outline(im)
def torre():
    """screen and tower, from the front"""
    im = Image.new('RGBA', (32, 32)); d = ImageDraw.Draw(im); q = lambda c: c + (255,)
    d.polygon([(20, 6), (27, 4), (28, 23), (21, 26)], fill=q(INK), outline=q(W)); d.line([(23, 9), (26, 8)], fill=q(B)); d.line([(23, 12), (26, 11)], fill=q(B)); d.rectangle([24, 18, 25, 19], fill=q(W))
    d.polygon([(2, 9), (18, 7), (19, 20), (3, 22)], fill=q(INK), outline=q(W)); d.polygon([(4, 11), (16, 9), (17, 18), (5, 20)], outline=q(B)); d.line([(8, 24), (8, 26)], fill=q(B)); d.line([(3, 27), (17, 26)], fill=q(W)); d.line([(4, 28), (17, 27)], fill=q(B)); d.line([(12, 22), (12, 25)], fill=q(B)); return outline(im)
def elegido(im):
    a = np.array(im)
    for x, y in ((INK, INK2), (W, W2), (B, B2)): a[(a[..., :3] == x).all(-1) & (a[..., 3] > 0)] = y + (255,)
    return Image.fromarray(a)
def tecla(im, x, y, s):
    d = ImageDraw.Draw(im); w = m.width(s) + 5; d.rounded_rectangle([x, y, x + w, y + 11], 2, fill=(56, 64, 96), outline=(152, 160, 184)); m.text(im, x + 3, y - 2, s, 'small', (248, 248, 248)); return x + w + 4
def pista(im): m.text(im, tecla(im, 178, 147, 'SELECT'), 145, 'PC', 'small', (152, 200, 248))
def abre(n): return Image.open(f'/tmp/ref/pau{n}.png').convert('RGB')
def elegida(ic):
    im = abre(1); y0 = 105; d = ImageDraw.Draw(im)
    lit = [im.getpixel((156, y)) if y < 116 else (24, 74, 123) for y in range(105, 143)]; base = im.getpixel((75, 140)); lit = [c if i < 9 else base for i, c in enumerate(lit)]
    for i in range(1, 37): d.line([(71, y0 + i), (160 if i < 9 else 168, y0 + i)], fill=lit[i])
    for i in range(1, 9): d.line([(100, y0 + i), (159 + i, y0 + i)], fill=lit[1 if i < 9 else i])
    k = elegido(ic).resize((40, 40), 0); im.paste(k, (70, 101 + 3), k); m.text(im, 116, 108, 'PC', 'narrow', (248, 248, 248), sh=(8, 8, 16)); m.text(im, 116, 123, '24 en cajas', 'small', (152, 200, 248), sh=(8, 8, 16))
    r = abre(0).crop((171, 104, 240, 143)); im.paste(r, (171, 104)); pista(im); return im
def vecina(ic):
    im = abre(0); d = ImageDraw.Draw(im); d.rectangle([177, 109, 212, 138], fill=im.getpixel((225, 125))); k = ic.copy(); a = np.array(k); a[..., 3] = a[..., 3] * .8; k = Image.fromarray(a); im.paste(k, (176, 107), k); d.line([(176, 108), (176, 139)], fill=im.getpixel((176, 110))); pista(im); return im
def centro():
    sys.modules['boceto7'] = __import__('littleroot_interiors_v7'); import oldale_interiors as o
    v = o.Y['pc']; o.Y['pc'] = np.zeros((1, 1, 4)); z = o.centro(); o.Y['pc'] = v
    z.pon(o.L_['lib1'], 12, 2); z.pon(o.L_['lib2'], 13, 2); return Image.fromarray(z.imagen([(g if g[0] != 'x' else g) for g in o.S_['centro'][1]]).astype('uint8'))
def main():
    ics = [monitor(), caja(), torre()]; F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24); G = '#7fe3b0'
    o = Image.new('RGB', (1510, 1050), '#15171c'); d = ImageDraw.Draw(o); up = lambda i, s: i.resize((i.width * s, i.height * s), 0)
    d.text((20, 14), 'PC elegida en el carrusel', font=F, fill=G); o.paste(up(elegida(ics[0]), 3), (20, 50)); d.text((770, 14), 'SELECT la abre desde cualquier opción', font=F, fill=G); o.paste(up(vecina(ics[0]), 3), (770, 50))
    d.text((20, 550), 'Icono: 1, 2 o 3', font=F, fill=G)
    for i, k in enumerate(ics):
        x = 20 + i * 235; d.rectangle([x, 590, x + 215, 1000], fill=(16, 24, 32)); d.rectangle([x, 800, x + 215, 1000], fill=(24, 74, 123)); a = up(k, 6); o.paste(a, (x + 12, 600), a); a = up(elegido(k), 6); o.paste(a, (x + 12, 804), a); d.text((x + 4, 1010), str(i + 1), font=F, fill='white')
    d.text((770, 550), 'Centro sin la PC: dos libreros en su lugar', font=F, fill=G); o.paste(up(centro(), 3), (770, 590)); o.save('previews/menu/menu_pausa_pc_boceto.png')
if __name__ == '__main__': main()
