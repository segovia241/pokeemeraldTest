"""Rock stairs, sheet of alternatives over the real map of Oldale (Noom, 28 Dec 2026: today's look ugly). Colours of the standard's rock; drawn for this game."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../..'); from collections import Counter
MAPA = Image.open('previews/mapa/album/pueblo_escaso.png').convert('RGB'); X, Y, W, H = 17 * 16, 27 * 16, 64, 32
roca = np.array(MAPA.crop((25 * 16, 25 * 16, 28 * 16, 27 * 16))).reshape(-1, 3); C = sorted((c for c, n in Counter(map(tuple, roca.tolist())).most_common(14) if c[0] > c[1] + 15 and c[0] > c[2] + 20), key=sum)
print(C); OSC, SOM, MED, CLA = C[0], C[1], C[-2], C[-1]; LUZ = (240, 214, 173); BAJ = tuple((a + b) // 2 for a, b in zip(SOM, MED)); R = np.random.default_rng(4)
def lados(im, a):
    """the cliff itself comes down at both sides, a px wide: cells of the wall beside the stairs"""
    m = MAPA.crop((26 * 16, 25 * 16, 27 * 16, 27 * 16)); n = Image.new('RGB', (W, H)); [n.paste(m, (x, 0)) for x in range(0, W, 16)]; im.paste(n, (0, 0))
def bloque(d, x0, y0, x1, y1, tono=0):
    """one cut stone of a step: tread with its lit edge, front in shade"""
    h = y1 - y0 + 1; t = (h + 1) // 2; d.rectangle((x0, y0, x1, y0 + t - 1), fill=CLA if tono else MED); d.line((x0, y0 + t - 1, x1, y0 + t - 1), fill=LUZ); d.rectangle((x0, y0 + t, x1, y1), fill=BAJ); d.line((x0, y1, x1, y1), fill=OSC); d.line((x1, y0, x1, y1 - 1), fill=SOM)
def roca_lado(im, a):
    d = ImageDraw.Draw(im)
    for x0 in (0, W - a):
        for i, y in enumerate(range(-4, H, 12)): d.rounded_rectangle((x0, y, x0 + a - 1, y + 11), 4, fill=BAJ, outline=OSC); d.rounded_rectangle((x0 + 2, y + 1, x0 + a - 4, y + 6), 2, fill=MED); d.line((x0 + 3, y + 2, x0 + a - 6, y + 2), fill=CLA)
def v1(im):
    """cut stone: steps of 8 px, joints that do not line up, boulders at the sides"""
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, H), fill=SOM); roca_lado(im, 10)
    for i in range(4):
        c = [10] + sorted((np.array([14, 30] if i % 2 else [22, 36]) + 10).tolist()) + [54]
        for j in range(3): bloque(d, c[j], i * 8, c[j + 1] - 1, i * 8 + 7, (i + j) % 3 == 0)
def v2(im):
    """whole steps, worn: 12 px, wide enough to be read as steps from afar"""
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, H), fill=SOM); roca_lado(im, 10)
    for i in range(3):
        y = i * 12 - 4; d.rectangle((10, y, 53, y + 6), fill=CLA); d.line((10, y, 53, y), fill=BAJ); d.line((10, y + 6, 53, y + 6), fill=LUZ); d.rectangle((10, y + 7, 53, y + 10), fill=BAJ); d.line((10, y + 11, 53, y + 11), fill=OSC)
        for x in R.integers(13, 50, 3): d.line((int(x), y + 3, int(x) + 2, y + 3), fill=MED)
        x = int(R.integers(16, 46)); d.line((x, y + 7, x, y + 9), fill=OSC)
def v3(im):
    """slabs on the slope: loose flat stones over the rock, the country's stairs"""
    d = ImageDraw.Draw(im)
    for i in range(4):
        y = i * 8; e = [0, 3, 1, 4, 0, 2][i]; x0, x1 = 6 + e, 57 - [2, 0, 4, 1, 3, 0][i]; m = [30, 38, 26, 34, 40, 28][i]
        for a, b, t in ((x0, m, i % 2), (m + 1, x1, 1 - i % 2)): d.rounded_rectangle((a, y, b, y + 7), 2, fill=OSC); d.rounded_rectangle((a, y, b, y + 5), 2, fill=BAJ); d.rounded_rectangle((a, y, b, y + 4), 2, fill=CLA if t else MED); d.line((a + 2, y + 4, b - 2, y + 4), fill=LUZ)
def v4(im):
    """with a low wall at each side, a post at the top and at the foot: a town's stairs"""
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, H), fill=SOM)
    for i in range(4): y = i * 8; d.rectangle((9, y, 54, y + 3), fill=MED); d.line((9, y + 3, 54, y + 3), fill=LUZ); d.rectangle((9, y + 4, 54, y + 6), fill=BAJ); d.line((9, y + 7, 54, y + 7), fill=OSC)
    for x in (0, W - 10):
        d.rectangle((x, 0, x + 9, H - 1), fill=OSC); d.rectangle((x + 1, 0, x + 8, H - 2), fill=CLA); d.line((x + 8, 0, x + 8, H - 2), fill=BAJ); [d.line((x + 1, y, x + 8, y), fill=BAJ) for y in range(15, H - 12, 12)]
        for y in (0, H - 12): d.rectangle((x, y, x + 9, y + 11), fill=OSC); d.rectangle((x + 1, y + 1, x + 8, y + 6), fill=LUZ); d.rectangle((x + 1, y + 7, x + 8, y + 10), fill=BAJ)
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22); L = [('Ahora', None), ('1 · Piedra cortada', v1), ('2 · Peldaños anchos', v2), ('3 · Lajas sueltas', v3), ('4 · Con muretes', v4)]
B = (14 * 16, 24 * 16, 24 * 16, 30 * 16); w, h = 480, 288; S = Image.new('RGB', (2 * (w + 16) + 16, 3 * (h + 52) + 12), (24, 26, 34)); D = ImageDraw.Draw(S)
for i, (t, f) in enumerate(L):
    m = MAPA.copy()
    if f:
        e = m.crop((X, Y, X + W, Y + H)); lados(e, 0); f(e); m.paste(e, (X, Y)); y = Y + H - 1
        cesped = MAPA.crop((X, Y + H + 1, X + W, Y + H + 2)); m.paste(cesped, (X, Y + H))
    x, y = 16 + i % 2 * (w + 16), 44 + i // 2 * (h + 52); D.text((x, y - 32), t, (255, 255, 255), F); S.paste(m.crop(B).resize((w, h), 0), (x, y))
S.save('previews/mapa/escalera_roca_alternativas.png')
