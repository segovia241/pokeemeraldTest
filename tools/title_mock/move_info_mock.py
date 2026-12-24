#!/usr/bin/env python3
"""Sketch: L on a move tells what it does. Over a capture of the move menu (/tmp/ref/ui/mov.png). Run from the project's root."""
import importlib.util
from PIL import Image, ImageDraw, ImageFont
spec = importlib.util.spec_from_file_location('s', 'tools/title_mock/summary_mock.py'); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s); m, dg = s.m, s.dg
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
cap = lambda: Image.open('/tmp/ref/ui/mov.png').convert('RGBA').resize((240, 160), 0)
W_, G_, SH, BACK = (255, 255, 255), (140, 152, 176), (8, 8, 8), (24, 24, 24, 255)
TXT = ('Embiste envuelto en una enorme', 'carga eléctrica. Puede paralizar.')
def key(im, right, y, k, w):
    n = m.width(k, 'small') + 6; x = right - n - 4 - m.width(w, 'normal'); d = ImageDraw.Draw(im)
    for a, b in ((x, 1), (x + n - 1, -1)): d.line((a, y, a, y + 11), fill=G_); d.line((a, y, a + 2 * b, y), fill=G_); d.line((a, y + 11, a + 2 * b, y + 11), fill=G_)
    m.text(im, x + 3, y - 1, k, 'small', G_); m.text(im, x + n + 4, y - 2, w, 'normal', W_, SH); return x - 12
chip = lambda t: Image.open(f'tools/kuronia/type_chips/{t}.png').convert('RGBA')
cat = lambda: Image.open(dg.K + 'categories/physical.png').convert('RGBA')
def clear(im): ImageDraw.Draw(im).rectangle((0, 134, 239, 159), fill=BACK)
def data(im, x, y):
    im.alpha_composite(chip('electric'), (x, y - 1)); im.alpha_composite(cat(), (x + 37, y)); x += 73
    for a, b in (('POT', '130'), ('PREC', '85')): m.text(im, x, y, a, 'small', G_); x += m.width(a, 'small') + 3; m.text(im, x, y - 1, b, 'normal', W_, SH); x += m.width(b, 'normal') + 8
def normal(): i = cap(); clear(i); data(i, 8, 138); key(i, 234, 139, 'L', 'Info'); return i
def uno(): i = cap(); clear(i); [m.text(i, 8, 131 + k * 13, t, 'normal', W_, SH) for k, t in enumerate(TXT)]; key(i, 234, 143, 'B', 'Atrás'); return i
def dos():
    i = cap(); v = Image.new('RGBA', i.size, (0, 0, 0, 90)); i.alpha_composite(v.crop((0, 0, 240, 128))); d = ImageDraw.Draw(i); s.GROUND = (24, 24, 24); s.ACC = (232, 200, 40); s.HEAD = (92, 78, 20)
    s.card(i, 14, 40, 212, 60, ''); m.text(i, 22, 38, 'Ataque Fulgor', 'normal', W_, SH); i.alpha_composite(chip('electric'), (188, 38))
    for k, t in enumerate(TXT): m.text(i, 22, 59 + k * 16, t, 'normal', W_, SH)
    clear(i); data(i, 8, 138); key(i, 234, 139, 'B', 'Atrás'); return i
if __name__ == '__main__':
    L = [('Ahora', cap()), ('Propuesta: la barra anuncia L', normal()), ('1  Con L, la descripción en la barra', uno()), ('2  Con L, un cuadro encima', dos())]
    o = Image.new('RGB', (1448, 2 * 524), '#14161c'); d = ImageDraw.Draw(o)
    for k, (t, i) in enumerate(L): x, y = k % 2 * 728, k // 2 * 524; d.text((x + 8, y + 6), t, font=F(26), fill='#ffd24a'); o.paste(i.convert('RGB').resize((720, 480), 0), (x, y + 40))
    o.save('previews/batalla/movimiento_info_boceto.png'); print([m.width(t, 'normal') for t in TXT])
