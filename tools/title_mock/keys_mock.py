#!/usr/bin/env python3
"""Sketch: one way of announcing buttons for every screen. Left, each foot as it is (captures in /tmp/ref/ui); right, unified.
A key is a filled pill of 10 rows with its corners off, white letters; its word beside it in the soft color, 4 pixels away."""
import importlib.util
from PIL import Image, ImageDraw, ImageFont
spec = importlib.util.spec_from_file_location('s', 'tools/title_mock/summary_mock.py'); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s); m = s.m
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n); U = '/tmp/ref/ui/'
op = lambda n: Image.open(n if '/' in n else U + n + '.png').convert('RGBA').resize((240, 160), 0)
KEY, SOFT, WHITE, INK = (72, 80, 112, 255), (150, 160, 184), (255, 255, 255), (0, 16, 32)
def key(im, x, y, k, w, soft=SOFT):
    n = m.width(k, 'small') + 6; d = ImageDraw.Draw(im); d.rectangle((x + 1, y, x + n - 2, y + 9), fill=KEY); d.rectangle((x, y + 1, x + n - 1, y + 8), fill=KEY); m.text(im, x + 3, y - 2, k, 'small', WHITE); m.text(im, x + n + 4, y - 2, w, 'small', soft); return x + n + 4 + m.width(w, 'small') + 9
def rec(im, x0, y0, x1, y1, src): im.paste(im.getpixel(src), (x0, y0, x1, y1))
def right(im, y, keys):
    """the keys end at the right margin"""
    t = sum(m.width(k, 'small') + 10 + m.width(w, 'small') + 9 for k, w in keys) - 9; x = 234 - t
    for k, w in keys: x = key(im, x, y, k, w)
def resumen(): i = op('/tmp/ref/sum0.png'); rec(i, 20, 145, 240, 160, (120, 150)); right(i, 148, [('B', 'Atrás')]); return i
def pausa(): i = op('pausa'); rec(i, 184, 146, 240, 160, (60, 152)); right(i, 148, [('SELECT', 'PC')]); return i
def mochila():
    i = op('menu2'); rec(i, 108, 145, 200, 160, (104, 158)); right_ = m.width('SELECT', 'small'); key(i, 100, 149, 'SELECT', 'Mover'); return i
def opciones(): i = op('menu5'); rec(i, 0, 145, 240, 160, (130, 158)); right(i, 148, [('B', 'Atrás')]); return i
def cajas(): i = op('cajas'); rec(i, 34, 147, 240, 160, (33, 158)); right(i, 148, [('SELECT', 'Modo'), ('START', 'Equipo'), ('B', 'Atrás')]); return i
def estado(): i = op('estado'); rec(i, 8, 135, 200, 151, (4, 150)); right(i, 139, [('A', 'Efectos'), ('B', 'Atrás')]); return i
S = [('Resumen', '/tmp/ref/sum0.png', resumen, 143), ('Pausa', 'pausa', pausa, 143), ('Mochila', 'menu2', mochila, 143), ('Opciones', 'menu5', opciones, 143), ('Cajas del PC', 'cajas', cajas, 143), ('Panel de estado', 'estado', estado, 134)]
W = Image.new('RGB', (1448, 44 + len(S) * 88), '#14161c'); d = ImageDraw.Draw(W); d.text((8, 8), 'Ahora', font=F(26), fill='#ff9a9a'); d.text((736, 8), 'Propuesta', font=F(26), fill='#7fe3b0')
for n, (t, a, f, y0) in enumerate(S):
    y = 44 + n * 88; d.text((8, y + 2), t, font=F(18), fill='#ffd24a'); d.text((736, y + 2), t, font=F(18), fill='#ffd24a')
    for x, i in ((0, op(a)), (728, f())): W.paste(i.convert('RGB').crop((0, y0, 240, y0 + 17)).resize((720, 51), 0), (x, y + 28))
W.save('previews/menu/botones_estilo_boceto.png')
