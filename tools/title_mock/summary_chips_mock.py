#!/usr/bin/env python3
"""Sketch of the summary with the type chips Joaquin sent (icon and three letters, 32x12), the type's icon repeated in the
ground, and the first page with what matters: nature, ability, held item. Run from the project's root. A sketch only."""
import importlib.util, math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
spec = importlib.util.spec_from_file_location('s', 'tools/title_mock/summary_mock.py'); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
dg, p, m, mix = s.dg, s.p, s.m, s.mix; WHITE, DARK, INK = s.WHITE, (8, 10, 18), (0, 16, 32)
CHIPS = sys.argv[1] if len(sys.argv) > 1 else 'tools/kuronia/type_chips'
COL = dict(normal=(160,160,120), fighting=(192,48,40), flying=(150,136,232), poison=(160,64,160), ground=(224,192,104), rock=(184,160,56), bug=(168,184,32), ghost=(112,88,152), steel=(184,184,208), fire=(232,120,48),
           water=(96,136,232), grass=(120,200,80), electric=(232,190,40), psychic=(240,88,136), ice=(120,200,200), dragon=(112,88,216), dark=(112,88,72), fairy=(232,140,170))
def chip(t): return Image.open(f'{CHIPS}/{t}.png').convert('RGBA').crop((0, 2, 32, 14))
def theme(t):
    c = COL[t]; s.ACC = mix(c, WHITE, .55); s.HEAD = mix(s.GROUND, c, .45); s.LABEL = mix(c, WHITE, .7); return c
def field(c, typ):
    left, base = mix(DARK, c, .2), mix(DARK, c, .72); L2 = mix(left, DARK, .3); im = Image.new('RGBA', (240, 160), DARK + (255,)); rect = [(0, 16), (240, 16), (240, 144), (0, 144)]; band = lambda a, b: dg.clip(dg.clip(rect, 1, 2, a + 32, False), 1, 2, b + 32, True); d = ImageDraw.Draw(im)
    for a, b, k in ((-10, 50, left), (50, 268, L2), (268, 296, mix(base, WHITE, .1)), (296, 400, base), (400, 446, mix(base, DARK, .16)), (446, 600, mix(base, DARK, .3))): d.polygon(band(a, b), fill=k)
    # the type's icon, once and again, a step from the ground's color: a wallpaper behind the Pokemon
    ic = np.asarray(Image.open(dg.K + f'type_icons/{typ}.png').convert('RGBA')); l = ic[..., :3].astype(int).sum(-1); k = (ic[..., 3] > 127) & (l > 250); a = np.asarray(im).copy()
    for r, y in enumerate(range(17, 144, 18)):
        for x in range(120 + (r % 2) * 12, 240, 24):
            for yy in range(16):
                for xx in range(16):
                    X, Y = x + xx, y + yy
                    if k[yy, xx] and X < 240 and Y < 144 and 2 * Y + X - 32 >= 276 + 16: a[Y, X, :3] = mix(tuple(int(v) for v in a[Y, X, :3]), WHITE, .22)
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for a, b, k in ((262, 273, (2, 3, 8)), (266, 268, (232, 255, 255)), (274, 276, mix(c, WHITE, .45))): d.polygon(band(a, b), fill=k)
    return im
def head(im, c, page, n):
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=DARK)
    for i, t in enumerate(('INFO', 'STATS', 'MOVS.')):
        x = 6 + i * 58; q = [(x + 6, 1), (x + 58, 1), (x + 52, 12), (x, 12)]; d = ImageDraw.Draw(im); d.polygon(q, fill=mix(DARK, c, .75) if i == page else (16, 22, 36)); d.line(q + [q[0]], fill=(232, 255, 255) if i == page else (40, 58, 86)); m.text(im, x + 29 - m.width(t, 'small') // 2, 0, t, 'small', WHITE if i == page else s.SOFT, INK)
    ImageDraw.Draw(im).line((0, 15, 239, 15), fill=(60, 150, 230)); m.text(im, 216, 0, n, 'small', WHITE, INK)
def foot(im, H):
    d = ImageDraw.Draw(im); d.rectangle((0, 144, 239, 159), fill=DARK); d.line((0, 144, 239, 144), fill=(60, 150, 230)); d.polygon([(0, 145), (16, 145), (9, 159), (0, 159)], fill=(60, 150, 230)); x = 20
    for k, t in H:
        w = m.width(k, 'small') + 6; d = ImageDraw.Draw(im); d.rectangle((x, 147, x + w - 1, 157), fill=(8, 48, 72), outline=(80, 200, 232)); m.text(im, x + 3, 145, k, 'small', WHITE, INK); m.text(im, x + w + 2, 145, t, 'narrow', WHITE, INK); x += w + m.width(t, 'narrow') + 6
def side(im, c, M):
    x0 = 152; s.card(im, x0, 18, 87, 48, '', head_h=13); m.text(im, x0 + 6, 17, M['name'], 'small', WHITE, INK); w = m.width(M['name'], 'small')
    if M.get('shiny'):
        x, y = x0 + 9 + w, 21; d = ImageDraw.Draw(im); d.polygon([(x + 3, y), (x + 4, y + 2), (x + 7, y + 3), (x + 5, y + 4), (x + 6, y + 7), (x + 3, y + 5), (x, y + 7), (x + 1, y + 4), (x - 1, y + 3), (x + 2, y + 2)], fill=(250, 214, 90))
    t = 'Nv%d' % M['lv']; m.text(im, x0 + 82 - m.width(t, 'small'), 17, t, 'small', (250, 214, 90), INK)
    for i, t in enumerate(M['types']): im.alpha_composite(chip(t), (x0 + 6 + i * 35, 34))
    if M.get('sex'): im.alpha_composite(Image.open(dg.K + f"gender_{M['sex']}.png").convert('RGBA'), (x0 + 76, 35))
    b = Image.open('graphics/kuronia/party/bits.png'); q = np.array(b.convert('RGBA')); q[np.asarray(b) == 0] = 0; im.alpha_composite(Image.fromarray(q[0:7, 16:32]), (x0 + 5, 49))
    d = ImageDraw.Draw(im); d.rectangle((x0 + 22, 50, x0 + 81, 54), fill=DARK); hp, mx = M['hp']; f = max(1, hp * 58 // mx); d.rectangle((x0 + 23, 51, x0 + 80, 53), fill=(156, 148, 156)); d.rectangle((x0 + 23, 51, x0 + 22 + f, 53), fill=(0, 140, 40)); d.line((x0 + 23, 52, x0 + 22 + f, 52), fill=(24, 232, 72))
    n = p.digits('%d/%d' % (hp, mx)); im.alpha_composite(n, (x0 + 83 - n.width, 56))
    f = Image.open(M['pic']).convert('RGBA'); im.alpha_composite(dg.outlined(f, mix(c, WHITE, .8)), (x0 + 11, 65))
    s.card(im, x0, 129, 87, 13, None, cut=3); mk = Image.open('graphics/kuronia/summary/marks.png'); q = np.array(mk.convert('RGBA')); q[np.asarray(mk) == 0] = 0; im.alpha_composite(Image.fromarray(q[1:10, 49:58]), (x0 + 6, 131))
    for i, k in enumerate((0, 2, 1, 3)): im.alpha_composite(Image.fromarray(q[0:8, k * 8:k * 8 + 8]), (x0 + 24 + i * 14, 132))
def T(im, x, y, t, c=(246, 246, 246), f='small', r=False): m.text(im, x - (m.width(t, f) if r else 0), y, t, f, c, INK)
def info(im, c, M):
    s.card(im, 4, 18, 142, 50, ''); T(im, 10, 17, 'Nº %04d' % M['num'], WHITE); T(im, 140, 17, M['species'], WHITE, r=True)
    for i, (a, b, k) in enumerate((('EO', M['ot'], (80, 170, 255)), ('Naturaleza', M['nature'], None), ('Hallado', M['met'], None))): T(im, 10, 30 + i * 12, a, s.LABEL); T(im, 140, 30 + i * 12, b, k or (246, 246, 246), r=True)
    s.card(im, 4, 71, 142, 40, ''); T(im, 10, 70, 'HABILIDAD', s.LABEL); T(im, 140, 70, M['ability'], WHITE, r=True)
    for i, l in enumerate(M['about']): T(im, 9, 84 + i * 12, l)
    s.card(im, 4, 114, 142, 28, None); d = ImageDraw.Draw(im); d.rectangle((9, 116, 34, 139), fill=mix(s.GROUND, c, .3), outline=s.ACC)
    if M['item']:
        i = Image.open(f"graphics/items/icons/{M['item'][1]}.png"); q = np.array(i.convert('RGBA')); q[np.asarray(i) == 0] = 0; im.alpha_composite(Image.fromarray(q), (10, 116))
    T(im, 40, 114, 'OBJETO', s.LABEL); T(im, 40, 127, M['item'][0] if M['item'] else 'Ninguno', WHITE if M['item'] else s.SOFT)
def stats(im, c, M):
    s.card(im, 4, 18, 142, 88, ''); d = ImageDraw.Draw(im); T(im, 10, 17, 'Stats', WHITE); d.line((10, 29, 10 + m.width('Stats', 'small'), 29), fill=WHITE); T(im, 42, 17, 'IVs', s.LABEL); T(im, 64, 17, 'EVs', s.LABEL); T(im, 87, 17, 'Tera', s.LABEL); im.alpha_composite(chip(M['tera']), (110, 19))
    V = M['stats']; cx, cy, R = 43, 69, 33; o = (0, 1, 2, 5, 4, 3); pt = lambda i, f: (round(cx + R * .88 * f * math.sin(i * math.pi / 3) * 1.02), round(cy - R * f * math.cos(i * math.pi / 3))); d = ImageDraw.Draw(im); grey = (156, 148, 156)
    d.polygon([pt(i, 1) for i in range(6)], outline=grey); d.polygon([pt(i, .5) for i in range(6)], outline=s.HEAD); [d.line([(cx, cy), pt(i, 1)], fill=s.HEAD) for i in range(6)]; A = [pt(i, V[k][1] / max(v[1] for v in V)) for i, k in enumerate(o)]; d.polygon(A, fill=s.HEAD, outline=s.ACC)
    for x, y in A: d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=WHITE)
    for i, (n, v, k) in enumerate(V): T(im, 80, 31 + i * 12, n, k or s.LABEL); T(im, 142, 31 + i * 12, str(v), r=True)
    s.card(im, 4, 109, 142, 33, None); T(im, 10, 109, 'Puntos Exp.', s.LABEL); T(im, 140, 109, str(M['exp'][0]), r=True); T(im, 10, 121, 'Sig. nivel', s.LABEL); T(im, 140, 121, str(M['exp'][1]), r=True); d = ImageDraw.Draw(im); d.rectangle((9, 135, 140, 138), fill=(90, 96, 110)); d.rectangle((10, 136, 139, 137), fill=DARK); d.rectangle((10, 136, 10 + M['exp'][2], 137), fill=(64, 170, 248))
def moves(im, c, M):
    for i, (t, n, a) in enumerate(M['moves']):
        y = 18 + i * 16; d = ImageDraw.Draw(im); q = p.octagon(4, y, 142, 14, 4); k = COL[t]; d.polygon(q, fill=mix(s.GROUND, k, .55 if i == 0 else .22)); d.line(q + [q[0]], fill=WHITE if i == 0 else mix(s.GROUND, k, .6)); im.alpha_composite(chip(t), (7, y + 1)); T(im, 43, y, n, WHITE); T(im, 141, y, a, r=True)
    s.card(im, 4, 83, 142, 59, None); im.alpha_composite(Image.open(dg.K + 'categories/physical.png').convert('RGBA'), (9, 86)); T(im, 44, 85, 'Pot.', s.LABEL); T(im, 68, 85, '130'); T(im, 92, 85, 'Prec.', s.LABEL); T(im, 140, 85, '85', r=True); ImageDraw.Draw(im).line((8, 100, 141, 100), fill=s.ACC)
    for i, l in enumerate(('Ataca con una enorme', 'descarga eléctrica. Puede', 'paralizar.')): T(im, 9, 101 + i * 12, l)
ZEK = dict(name='Zekrom', species='Zekrom', num=644, lv=70, types=('dragon', 'electric'), hp=(181, 231), ot='JOAQUIN 00000', nature='Amable', met='Nv.70, VILLA RAÍZ', ability='Terravoltaje', about=('Sus movimientos ignoran las', 'habilidades del rival.'), item=None, tera='electric', exp=(428750, 18638, 24),
           stats=[('PS', 231, None), ('Ataque', 236, None), ('Defensa', 164, (90, 170, 255)), ('At. Esp.', 192, None), ('Def. Esp.', 182, (255, 100, 100)), ('Velocidad', 152, None)], moves=[('electric', 'Ataque Fulgor', '5/5'), ('dragon', 'Garra Dragón', '15/15'), ('flying', 'Vuelo', '15/15'), ('dark', 'Triturar', '15/15')])
CHA = dict(name='Charizard', species='Charizard', num=6, lv=100, types=('fire', 'flying'), hp=(273, 273), sex='male', ot='JOAQUIN 00000', nature='Alegre', met='Nv.5, RUTA 101', ability='Mar Llamas', about=('Con pocos PS sube la potencia', 'de los movs. de Fuego.'), item=('Carbón', 'charcoal'))
def pic(n, out):
    i = Image.open(f'graphics/pokemon/{n}/anim_front.png').crop((0, 0, 64, 64)); L = open(f'graphics/pokemon/{n}/normal.pal').read().split('\n')[3:19]; pal = np.array([list(map(int, l.split())) for l in L]); a = np.asarray(i) % 16; o = np.zeros((64, 64, 4), np.uint8); o[..., :3] = pal[a]; o[..., 3] = (a > 0) * 255; Image.fromarray(o).save(out); return out
ZEK['pic'] = pic('zekrom', '/tmp/ref/zek.png'); CHA['pic'] = pic('charizard', '/tmp/ref/cha.png')
def screen(M, page, n):
    c = theme(M['types'][0]); im = field(c, M['types'][0]); head(im, c, page, n); side(im, c, M); (info, stats, moves)[page](im, c, M)
    foot(im, [('L/R', 'Página'), ('U/D', 'Pokémon')] + [[('SELECT', 'Dex')], [('START', 'Vista')], [('A', 'Movs.')]][page] + [('B', 'Atrás')]); return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))
if __name__ == '__main__':
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26); W = Image.new('RGB', (1448, 2 * 524), '#14161c'); d = ImageDraw.Draw(W)
    for k, (t, M, g, n) in enumerate((('INFO', ZEK, 0, '1/6'), ('INFO, con objeto', CHA, 0, '5/6'), ('STATS', ZEK, 1, '1/6'), ('MOVS.', ZEK, 2, '1/6'))): x, y = k % 2 * 728, k // 2 * 524; d.text((x + 8, y + 6), t, font=F, fill='#ffd24a'); W.paste(screen(M, g, n).resize((720, 480), 0), (x, y + 40))
    W.save('previews/menu/resumen_tipos_boceto.png')
