"""The battle's small windows: Tessera's row of Poke Balls, its ability plate brought to the size of the game's window, and the ball of the L button and the R button's tab of the battle data.
Writes graphics/kuronia/battle/. The plates and the R window share graphics/battle_interface/ability_pop_up.pal with the hint of the L button, which keeps 5, 7, 10, 11, 13 and 14."""
import os, re, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(AQUI + '/../../..'); os.chdir(RAIZ); O = 'graphics/kuronia/battle/'; os.makedirs(O, exist_ok=True)
SH, INK, WH, G, EDGE = 1, 2, 3, 4, 6; COL = {SH: (8, 8, 8), INK: (24, 24, 24), WH: (230, 230, 230), G: (120, 120, 120), EDGE: (90, 90, 90)}
A = lambda n: np.array(Image.open(f'{AQUI}/{n}.png').convert('RGBA')).astype(int)
def guarda(a, pal, f): i = Image.fromarray(a.astype(np.uint8), 'P'); i.putpalette([v for c in (pal + [(0, 0, 0)] * 16)[:16] for v in c]); i.save(O + f, bits=4)
def indexa(a):
    c = sorted({tuple(p[:3]) for p in a.reshape(-1, 4).tolist() if p[3] > 127}); assert len(c) < 16; o = np.zeros(a.shape[:2], int)
    for i, q in enumerate(c): o[(a[..., :3] == q).all(2) & (a[..., 3] > 127)] = i + 1
    return o, [(255, 0, 255)] + c
b, p = indexa(A('ball_gauge_frame_player')[2:6, :128]); q = np.zeros((8, 128), int); q[3:7] = b; guarda(q, p, 'ball_gauge_bar.png')
b, p = indexa(A('ball_gauge_balls')); guarda(np.concatenate([b[:, i * 16:i * 16 + 16] for i in range(25)]), p, 'ball_gauge_balls.png')                  # able, with a status and fainted, eight frames each; empty
def placa(rival):
    a = A('ability_foe' if rival else 'ability_player'); y, x = np.where(a[..., 3] > 127); a = a[y.min():y.max() + 1, x.min():x.max() + 1]; a = a[:, :92] if rival else a[:, -92:]
    d = np.abs(a[:, :, None, :3] - np.array([COL[k] for k in COL])[None, None]).sum(3).argmin(2); o = np.zeros((32, 128), int); v = np.where(a[..., 3] > 127, np.array(list(COL))[d], 0); x = 2 if rival else 8; o[13:13 + a.shape[0], x:x + 92] = v; return o
t = open('graphics/battle_interface/ability_pop_up.pal').read().split('\n'); L = [l.strip() for l in t if l.strip()]
for k, c in COL.items(): L[3 + k] = '%d %d %d' % c
open('graphics/battle_interface/ability_pop_up.pal', 'w', newline='').write('\r\n'.join(L) + '\r\n'); PAL = [tuple(map(int, l.split())) for l in L[3:19]]
guarda(placa(0), PAL, 'ability_plate_player.png'); guarda(placa(1), PAL, 'ability_plate_foe.png')
# the L window (the ball to throw): a plate of 36x17 at the left of a sprite of 64x32; the second frame has the arrows that show while L is held
from PIL import ImageDraw
sys.path.insert(0, 'tools/title_mock'); sys.argv = [sys.argv[0], '.', '/tmp/_f0.png', '/tmp/_menu_old']; Image.new('RGB', (240, 160)).save('/tmp/_f0.png'); import menu_mock as U
F = U.Font('latin_small', 'gFontSmallLatinGlyphWidths'); o = []
for flechas in (0, 1):
    i = Image.new('L', (64, 32)); d = ImageDraw.Draw(i); d.polygon([(-2, 8), (30, 8), (35, 16), (30, 24), (-2, 24)], fill=INK, outline=SH); d.line([(29, 10), (33, 16), (29, 22)], fill=G); a = np.array(i).astype(int); c = Image.new('RGBA', (240, 160)); F.draw(c, 20, 9, 'L', (230, 230, 230), (8, 8, 8)); c = np.array(c).astype(int)[:32, :64]
    a[(c[..., 3] > 0) & (c[..., 0] > 100)] = WH; a[(c[..., 3] > 0) & (c[..., 0] < 100)] = SH
    if flechas:
        for y0, s in ((1, 1), (31, -1)):
            for k in range(6): w = min(k, 4); a[y0 + s * k, 10 - w:11 + w] = SH
            for k in range(1, 4): a[y0 + s * k, 10 - k + 1:10 + k] = WH
    o.append(a)
guarda(np.concatenate(o), PAL, 'last_ball_l.png')
# the R Button's tab (the battle data): the same plate from the right edge, with the letter and the two marks of a stat gained and lost.
# Its colors are the band edge's palette's 8 to 13 (src/battle_interface.c): shadow, plate, white, grey, red, blue.
i = Image.new('L', (64, 32)); d = ImageDraw.Draw(i); d.polygon([(65, 8), (33, 8), (28, 16), (33, 24), (65, 24)], fill=9, outline=8); d.line([(34, 10), (30, 16), (34, 22)], fill=11); a = np.array(i).astype(int)
c = Image.new('RGBA', (240, 160)); F.draw(c, 37, 9, 'R', (230, 230, 230), (8, 8, 8)); c = np.array(c).astype(int)[:32, :64]; a[(c[..., 3] > 0) & (c[..., 0] > 100)] = 10; a[(c[..., 3] > 0) & (c[..., 0] < 100)] = 8
for r in range(4): a[12 + r, 49 - r:51 + r] = 12; a[17 + r, 52 + r:60 - r] = 13
guarda(a, [(255, 0, 255)] + [(0, 0, 0)] * 7 + [(8, 8, 8), (24, 24, 24), (230, 230, 230), (120, 120, 120), (232, 48, 112), (56, 144, 224)], 'data_tab_r.png')
