"""Sheet of the battle's small pieces: Tessera's row of Poke Balls, its ability plate, and four windows for the ball of the R button."""
import os, sys
from boceto_fondos import *
sys.path.insert(0, 'tools/title_mock'); sys.argv = [sys.argv[0], '.', '/tmp/_f0.png', '/tmp/_menu_old']; Image.new('RGB', (240, 160)).save('/tmp/_f0.png')
import menu_mock as U
SM = U.Font('latin_small', 'gFontSmallLatinGlyphWidths'); NO = U.Font('latin_normal', 'gFontNormalLatinGlyphWidths')
A = lambda n: Image.open(f'{AQUI}/{n}.png').convert('RGBA'); INK, WH, SH = (24, 24, 24, 255), (230, 230, 230, 255), (8, 8, 8, 255)
def letra(f, im, x, y, t, c, z): f.draw(im, x, y, t, c[:3], z[:3])
def bolas(im, estado, rival):
    """Tessera's gauge, its numbers brought from 256x192 to 240x160"""
    b = A('ball_gauge_balls'); q = A('ball_gauge_frame_foe' if rival else 'ball_gauge_frame_player')
    if rival: im.alpha_composite(q.crop((56 + 24, 0, 192, 8)), (0, 41)); xs = [90 - 15 * i for i in range(6)]; y = 33
    else: im.alpha_composite(q.crop((0, 0, 128, 16)), (112, 93)); xs = [150 + 15 * i for i in range(6)]; y = 85
    for x, e in zip(xs, estado): c = dict(v=0, s=8, d=16, n=24)[e]; im.alpha_composite(b.crop((c * 16, 0, c * 16 + 16, 16)), (x - 8, y - 2))
def placa(im, nombre, hab, rival):
    p = A('ability_foe' if rival else 'ability_player'); x, y = (240 - 136, 63) if rival else (0, 45); im.alpha_composite(p, (x, y)); d = im
    w = NO.width(hab); letra(NO, d, x + 10, y - 1, nombre, WH, SH); letra(NO, d, x + 132 - w, y + 13, hab, WH, SH)
def icono(n): i = Image.open(f'graphics/items/icons/{n}.png').convert('RGBA'); a = np.array(i); a[(a[..., :3] == a[0, 0, :3]).all(2)] = 0; b = Image.fromarray(a); return b.crop(b.getbbox())
def tinta(im, caja, *c):
    d = ImageDraw.Draw(im); d.polygon(caja, fill=c[0], outline=c[1])
def malla(im, x0, y0, x1, y1):
    for y in range(y0, y1):
        for x in range(x0, x1):
            if im.getpixel((x, y))[:3] == (24, 24, 24) and (x + y) % 2: im.putpixel((x, y), (40, 40, 40, 255))
def tecla(im, x, y, t='R'): d = ImageDraw.Draw(im); d.rounded_rectangle((x, y, x + 10, y + 9), 2, fill=(230, 230, 230, 255), outline=SH); w = SM.width(t); letra(SM, im, x + 6 - w // 2, y - 2, t, INK, (170, 170, 170, 255))
def limpia(im, f): q = Image.new('RGBA', (32, 50)); q.paste(f.crop((0, 40, 32, 90)), (0, 0)); im.paste(q, (0, 40))
def ventana(im, n, bola='ultra_ball', cant='12'):
    b = icono(bola); d = ImageDraw.Draw(im); y = 56
    if n == 1:                                               # the ability plate, short: key, ball and how many
        tinta(im, [(-2, y), (56, y), (61, y + 8), (56, y + 16), (-2, y + 16)], INK, SH); d.line([(54, y + 2), (58, y + 8), (54, y + 14)], fill=(120, 120, 120, 255)); tecla(im, 3, y + 3); im.alpha_composite(b, (15, y + 8 - b.height // 2)); letra(SM, im, 36, y + 2, '×' + cant, WH, SH)
    if n == 2:                                               # the hexagon of FIGHT with the ball on it
        tinta(im, [(2, y + 9), (7, y), (39, y), (44, y + 9), (39, y + 18), (7, y + 18)], INK, SH); malla(im, 3, y, 43, y + 18); d.line([(3, y + 9), (8, y + 1), (38, y + 1), (43, y + 9), (38, y + 17), (8, y + 17), (3, y + 9)], fill=(224, 40, 40, 255)); im.alpha_composite(b, (9, y + 9 - b.height // 2)); tecla(im, 28, y + 4)
    if n == 3:                                               # upright, stuck to the side, as today
        tinta(im, [(-2, y - 12), (22, y - 12), (28, y - 5), (28, y + 24), (22, y + 31), (-2, y + 31)], INK, SH); malla(im, 0, y - 12, 28, y + 31); tecla(im, 8, y - 9); im.alpha_composite(b, (14 - b.width // 2, y + 10 - b.height // 2)); letra(SM, im, 14 - SM.width('×' + cant) // 2, y + 18, '×' + cant, WH, SH)
    if n == 4:                                               # a line of text with no box: BW2's
        im.alpha_composite(b, (3, y - 2)); tecla(im, 23, y + 3); d.line((0, y + 17, 44, y + 17), fill=SH); d.line((0, y + 18, 40, y + 18), fill=(120, 120, 120, 255)); d.line((0, y + 19, 36, y + 19), fill=SH)
if __name__ == '__main__':
    dia, _ = fondo('campo', 'hierba', 0); cam, _ = fondo('campo', 'camino', 0); bos, _ = fondo('bosque', 'hierba', 0); e = lambda f, c: escena(f, c).convert('RGBA'); L = []
    im = e(cam, 'entrenador'); bolas(im, 'vnnnnn', True); bolas(im, 'dvvsvv', False); L.append(('Poké Balls de Tessera', im))
    im = e(dia, 'combate'); placa(im, 'Gardevoir', 'Rastro', False); L.append(('Habilidad (la tuya)', im)); im = e(dia, 'combate'); placa(im, 'Poochyena', 'Fuga', True); L.append(('Habilidad (rival)', im))
    for n in (1, 2, 3, 4): im = e(bos, 'salvaje'); limpia(im, bos); ventana(im, n); L.append((f'Botón R · {n}', im))
    hoja([(t, i.convert('RGB')) for t, i in L], 2, 'previews/batalla/hud_nuevo_boceto.png')
