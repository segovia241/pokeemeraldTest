#!/usr/bin/env python3
"""The Mega Evolution toggle of the move menu, as Tessera's (addons/tessera_pokebw2/battle/scene/move_menu.tscn, node Top/Mega): its bar
(art/pbs/ui/mech_bar.png, stretched from its ends) centered above the plates with the stone's icon on its right end; grey while off, tinted cyan
once on. Here START turns it on and off, so the bar says so. Over captures of the game. Run from the project's root: previews/batalla/mega_boton_boceto.png"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'tools/title_mock'); import ui_kit as k
D = 'tools/title_mock/battle_info/'; A = lambda n: Image.open(D + n + '.png').convert('RGBA'); H = 16
def barra(im, texto, on):
    """16 tall at the top (the plates begin at y 17): the key, the words and the icon"""
    n = k.m.width('START') + 5; w = 12 + n + 4 + k.m.width(texto, 'normal') + 20; x0 = (240 - w) // 2; b = A('mech_bar'); bw, bh = b.size; o = Image.new('RGBA', (w, H))
    for (sx0, sx1, dx0, dx1) in ((0, 11, 0, 11), (11, bw - 11, 11, w - 11), (bw - 11, bw, w - 11, w)):
        for (sy0, sy1, dy0, dy1) in ((0, 3, 0, 3), (3, bh - 3, 3, H - 3), (bh - 3, bh, H - 3, H)): o.paste(b.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), 0), (dx0, dy0))
    a = np.array(o).astype(float); a[..., :3] *= (.5, 1, 1) if on else (.72, .72, .72); im.alpha_composite(Image.fromarray(a.astype(np.uint8)), (x0, 0)); d = ImageDraw.Draw(im); x = x0 + 12; g = (200, 240, 240) if on else k.GREY
    for e, i in ((x, 1), (x + n - 1, -1)): d.line((e, 2, e, 13), fill=g); d.line((e, 2, e + 2 * i, 2), fill=g); d.line((e, 13, e + 2 * i, 13), fill=g)
    k.m.text(im, x + 3, 1, 'START', 'small', g); k.m.text(im, x + n + 4, 0, texto, 'normal', k.W, (10, 10, 10)); im.alpha_composite(A('mech_mega').crop((8, 8, 24, 24)), (x0 + w - 15, 0))
def pantalla(base, texto=None, on=False):
    im = A(base)
    if texto: barra(im, texto, on)
    return im.convert('RGB')
L = [('1 · Puede megaevolucionar: botón apagado', pantalla('moves_mega', 'Megaevolucionar X')), ('2 · START lo enciende (y lo apaga)', pantalla('moves_mega', 'Megaevolucionar X', True)),
     ('3 · Megapiedra sin X ni Y', pantalla('moves_mega', 'Megaevolucionar', True)), ('4 · Quien no puede: sin botón, como hoy', pantalla('moves_plain'))]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20); S = Image.new('RGB', (1008, 2 * 372 + 12), (24, 26, 34)); d = ImageDraw.Draw(S)
for i, (t, p) in enumerate(L): x, y = 16 + i % 2 * 496, 44 + i // 2 * 372; d.text((x, y - 30), t, (255, 255, 255), F); S.paste(p.resize((480, 320), 0), (x, y))
os.makedirs('previews/batalla', exist_ok=True); S.save('previews/batalla/mega_boton_boceto.png')
