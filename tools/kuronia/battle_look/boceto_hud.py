"""Sheet of the battle's small pieces: Tessera's row of Poke Balls, its ability plate, and four windows for the ball of the R button."""
import os, sys
from boceto_fondos import *
sys.path.insert(0, 'tools/title_mock'); sys.argv = [sys.argv[0], '.', '/tmp/_f0.png', '/tmp/_menu_old']; Image.new('RGB', (240, 160)).save('/tmp/_f0.png')
import menu_mock as U
SM = U.Font('latin_small', 'gFontSmallLatinGlyphWidths'); NO = U.Font('latin_normal', 'gFontNormalLatinGlyphWidths')
A = lambda n: Image.open(f'{AQUI}/{n}.png').convert('RGBA'); INK, WH, SH = (24, 24, 24, 255), (230, 230, 230, 255), (8, 8, 8, 255)
def letra(f, im, x, y, t, c, z): f.draw(im, x, y, t, c[:3], z[:3])
def bolas(im, estado, rival):
    """Tessera's gauge: the balls stand on the bar without touching it (8 px from their centre), at the height of the game's own row"""
    b = A('ball_gauge_balls'); q = A('ball_gauge_frame_foe' if rival else 'ball_gauge_frame_player'); cy = 35 if rival else 91; q = q.crop((0, 2, 192, 6))
    if rival: im.alpha_composite(q.crop((192 - 118, 0, 192, 4)), (0, cy + 8)); xs = [90 - 15 * i for i in range(6)]
    else: im.alpha_composite(q.crop((0, 0, 118, 4)), (122, cy + 8)); xs = [150 + 15 * i for i in range(6)]
    for x, e in zip(xs, estado): c = dict(v=0, s=8, d=16, n=24)[e]; im.alpha_composite(b.crop((c * 16, 0, c * 16 + 16, 16)), (x - 8, cy - 8))
def placa(im, nombre, hab, rival):
    """the ability, in the place of the game's window (96x26) and no bigger: Tessera's plate, 14 px tall, with the name over it"""
    p = A('ability_foe' if rival else 'ability_player'); p = p.crop(p.getbbox()); w = 92; q = Image.new('RGBA', (w, p.height))
    if rival: q.paste(p.crop((0, 0, w, p.height)), (0, 0)); x, y = 240 - w, 41
    else: q.paste(p.crop((p.width - w, 0, p.width, p.height)), (0, 0)); x, y = 0, 81
    im.alpha_composite(q, (x, y + 12)); n = SM.width(hab)
    for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)): letra(SM, im, x + (12 if rival else 6) + a, y - 1 + b, nombre, SH, SH)
    letra(SM, im, x + (12 if rival else 6), y - 1, nombre, WH, SH); letra(SM, im, x + (w - 6 if rival else w - 12) - n, y + 12, hab, WH, SH)
def bola(n):
    i = Image.open(f'graphics/balls/{n}.png'); a = np.array(i)[:16]; p = np.array(i.getpalette()[:48]).reshape(-1, 3); return Image.fromarray(np.dstack([p[a], (a > 0) * 255]).astype(np.uint8), 'RGBA')
def limpia(im, f): q = Image.new('RGBA', (32, 50)); q.paste(f.crop((0, 40, 32, 90)), (0, 0)); im.paste(q, (0, 40))
def ventana(im, n, b='ultra'):
    """the ball of the R button where the game's window is (22x35), and no bigger"""
    d = ImageDraw.Draw(im); y = 46; b = bola(b); g = (120, 120, 120, 255)
    if n == 1: d.polygon([(-2, y), (17, y), (21, y + 4), (21, y + 25), (17, y + 29), (-2, y + 29)], fill=INK, outline=SH); d.line([(17, y + 2), (19, y + 4), (19, y + 25), (17, y + 27)], fill=g); letra(SM, im, 7, y - 1, 'R', WH, SH); im.alpha_composite(b, (2, y + 12))
    if n == 2: d.polygon([(-2, y), (30, y), (35, y + 8), (30, y + 16), (-2, y + 16)], fill=INK, outline=SH); d.line([(29, y + 2), (33, y + 8), (29, y + 14)], fill=g); im.alpha_composite(b, (2, y)); letra(SM, im, 20, y + 1, 'R', WH, SH)
if __name__ == '__main__':
    dia, _ = fondo('campo', 'hierba', 0); cam, _ = fondo('campo', 'camino', 0); bos, _ = fondo('bosque', 'hierba', 0); e = lambda f, c: escena(f, c).convert('RGBA'); L = []
    cap = lambda n: Image.open(f'{AQUI}/original_{n}.png').convert('RGBA')
    L.append(('Equipo · original', cap('bolas'))); im = e(cam, 'entrenador'); bolas(im, 'vnnnnn', True); bolas(im, 'dvvsvv', False); L.append(('Equipo · nuevo', im))
    L.append(('Habilidad · original', cap('habilidad'))); im = e(dia, 'combate'); placa(im, 'Gardevoir', 'Rastro', False); L.append(('Habilidad · la tuya', im))
    im = e(dia, 'combate'); placa(im, 'Poochyena', 'Punto Tóxico', True); L.append(('Habilidad · rival', im)); L.append(('Botón R · original', cap('boton_r')))
    for n in (1, 2): im = e(bos, 'salvaje'); limpia(im, bos); ventana(im, n); L.append((f'Botón R · {n}', im))
    hoja([(t, i.convert('RGB')) for t, i in L], 2, 'previews/batalla/hud_nuevo_boceto.png')
