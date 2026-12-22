# Sketches (not the game): Tessera's battle status menu fitted to the GBA screen over a real battle capture, and
# the move menu's band with the move's category, power and accuracy.
#   python3 tools/title_mock/status_mock.py <project> <tessera art dir> <capture action> <capture moves> <out dir>
import os, sys
import numpy as np
from PIL import Image, ImageDraw
ROOT, ART, CAP_ACTION, CAP_MOVES, OUT = sys.argv[1:6]
sys.argv = [sys.argv[0], ROOT, os.path.join(OUT, 'f0.png'), os.path.join(OUT, 'unused')]
os.makedirs(OUT, exist_ok=True); Image.new('RGB', (240, 160)).save(sys.argv[2])
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menu_mock as U  # noqa: E402  (the game's fonts)

N = U.Font('latin_normal', 'gFontNormalLatinGlyphWidths'); S = U.Font('latin_small', 'gFontSmallLatinGlyphWidths')
NA = U.Font('latin_narrow', 'gFontNarrowLatinGlyphWidths')
WHITE, YELLOW, GREY, INK, BAND = (248, 248, 248), (248, 232, 48), (150, 154, 166), (16, 16, 20), (24, 24, 24)
art = lambda n: Image.open(os.path.join(ART, n + '.png')).convert('RGBA')
real = lambda p: Image.open(p).convert('RGB').resize((240, 160), Image.NEAREST).convert('RGBA')


def outlined(im, font, x, y, text, color=WHITE):
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)): font.draw(im, x + dx, y + dy, text, INK, None)
    font.draw(im, x, y, text, color, None)


def shadowed(im, font, x, y, text, color=WHITE):
    font.draw(im, x + 1, y + 1, text, (8, 8, 10), None); font.draw(im, x, y, text, color, None)


def marks(d, x, y, value):
    for i in range(6):
        c = x + 9 * i + 4
        if i >= abs(value): d.rectangle([c - 1, y + 3, c, y + 4], fill=(230, 230, 235)); continue
        col = (237, 51, 112) if value > 0 else (61, 158, 240)
        for row in range(4):
            half = row if value > 0 else 3 - row
            d.rectangle([c - half - 1, y + 2 + row, c + half, y + 2 + row], fill=col)


def band_keys(im, items):
    """The band's hints: a key in a small box and what it does."""
    d = ImageDraw.Draw(im); x = 12
    for key, text in items:
        w = S.width(key) + 5
        d.rectangle([x, 138, x + w, 149], outline=GREY); S.draw(im, x + 3, 137, key, GREY, None)
        shadowed(im, N, x + w + 5, 136, text); x += w + 5 + N.width(text) + 14


def status(mon, effects=False):
    im = real(CAP_ACTION)
    im.alpha_composite(Image.new('RGBA', (240, 128), (15, 15, 23, 140)))                        # the scene, shaded
    panel = Image.new('RGBA', (240, 116), (10, 13, 13, 209)); pd = ImageDraw.Draw(panel)
    pd.line([(0, 0), (239, 0)], fill=(237, 237, 237, 255)); pd.line([(0, 115), (239, 115)], fill=(237, 237, 237, 255))
    im.alpha_composite(panel, (0, 6)); d = ImageDraw.Draw(im)
    icon = Image.open(os.path.join(ROOT, 'graphics/pokemon', mon['dir'], 'icon.png')).convert('RGBA').crop((0, 0, 32, 32))
    px = np.array(icon); px[(px[..., :3] == px[0, 0, :3]).all(-1)] = 0; im.alpha_composite(Image.fromarray(px), (6, 8))
    x = 42
    outlined(im, N, x, 8, mon['name']); x += N.width(mon['name']) + 3
    if mon.get('gender'): im.alpha_composite(art('gender_' + mon['gender']), (x, 11)); x += 10
    x += 4; outlined(im, S, x, 11, 'Lv.', YELLOW); x += S.width('Lv.') + 2
    outlined(im, N, x, 8, str(mon['level'])); x = 240 - 4 - 33 * len(mon['types'])
    for t in mon['types']: im.alpha_composite(art('type_' + t), (x, 10)); x += 33
    outlined(im, S, 42, 26, 'HP', YELLOW); im.alpha_composite(art('hp_gauge'), (58, 30))
    fill = int(48 * mon['hp'] / mon['max']); d.rectangle([59, 31, 59 + 47, 33], fill=(40, 40, 44)); d.rectangle([59, 31, 58 + fill, 33], fill=(0, 255, 74) if mon['hp'] * 2 > mon['max'] else (246, 180, 0))
    if mon.get('own'): outlined(im, N, 112, 23, '%d/%d' % (mon['hp'], mon['max']))
    if mon.get('status'): im.alpha_composite(art('status_' + mon['status']), (176, 27))
    top = 44
    if not effects:
        rows = [('Attack', 0), ('Defense', 1), ('Sp. Atk', 2), ('Sp. Def', 3), ('Speed', 4)]
        for i, (label, k) in enumerate(rows):
            if i % 2 == 0: im.alpha_composite(Image.new('RGBA', (240, 14), (255, 255, 255, 18)), (0, top + i * 14))
            outlined(im, N, 6, top + i * 14 - 1, label); marks(d, 62, top + i * 14 + 2, mon['stages'][k])
        for i, (label, k) in enumerate((('Accuracy', 5), ('Evasion', 6))):
            outlined(im, N, 124, top + i * 14 - 1, label); marks(d, 182, top + i * 14 + 2, mon['stages'][k])
        outlined(im, N, 124, top + 2 * 14 - 1, mon['ability']); outlined(im, N, 124, top + 3 * 14 - 1, mon['item'])
    else:
        im.alpha_composite(Image.new('RGBA', (240, 14), (255, 255, 255, 18)), (0, top))
        outlined(im, N, 6, top - 1, 'Active effects', YELLOW)
        for i, line in enumerate(mon['effects']): outlined(im, N, 6, top + 15 + i * 14, line)
    ImageDraw.Draw(im).rectangle([0, 133, 239, 159], fill=BAND + (255,))
    band_keys(im, (('<>', 'Next'), ('A', 'Stats' if effects else 'Effects'), ('B', 'Back')))
    return im


def move_band(variant):
    im = real(CAP_MOVES); d = ImageDraw.Draw(im)
    d.rectangle([32, 133, 239, 159], fill=BAND + (255,))                       # keeps the real type symbol at the left
    shadowed(im, N, 34, 137, 'Electric')
    cat = art('physical')
    if variant == 1:        # one row: category, power, accuracy, PP
        im.alpha_composite(cat, (80, 137))
        for x, label, value in ((114, 'POW', '130'), (156, 'ACC', '85'), (194, 'PP', '5/5')):
            S.draw(im, x, 139, label, GREY, None); shadowed(im, N, x + S.width(label) + 3, 137, value)
    else:                   # two rows at the right
        im.alpha_composite(cat, (82, 137))
        S.draw(im, 120, 133, 'POW', GREY, None); shadowed(im, NA, 141, 131, '130')
        S.draw(im, 168, 133, 'ACC', GREY, None); shadowed(im, NA, 188, 131, '85')
        S.draw(im, 120, 146, 'PP', GREY, None); shadowed(im, NA, 141, 144, '5/5')
        S.draw(im, 228 - S.width('B  Back'), 146, 'B  Back', GREY, None)
    return im


zek = dict(dir='zekrom', name='Zekrom', level=70, types=['dragon', 'electric'], hp=170, max=235, own=True, stages=[2, 0, 0, -1, 1, 0, 0],
           ability='Teravolt', item='No item', effects=['Status: SLP', 'Rain: 3 turns left'], status='slp')
lug = dict(dir='lugia', name='Lugia', level=66, types=['psychic', 'flying'], hp=60, max=100, stages=[0, 0, 0, 0, 0, 0, 0], ability='Pressure', item='???', effects=['Rain: 3 turns left'])
shots = [('1  Battle status: your Pokemon', status(zek)), ('2  Battle status: the foe', status(lug)), ('3  Battle status: active effects (A)', status(zek, True)),
         ('4  Move band, variant A: one row', move_band(1)), ('5  Move band, variant B: two rows', move_band(2))]
sheet = Image.new('RGB', (3 * 488 + 8, 2 * 350 + 8), (16, 16, 24)); d = ImageDraw.Draw(sheet)
for i, (name, im) in enumerate(shots):
    x, y = 8 + (i % 3) * 488, 8 + (i // 3) * 350
    sheet.paste(im.convert('RGB').resize((480, 320), Image.NEAREST), (x, y + 18)); d.text((x, y + 2), name, fill=(220, 220, 230))
    im.convert('RGB').save(os.path.join(OUT, 'status_%d.png' % (i + 1)))
sheet.save(os.path.join(OUT, 'estado_y_movimiento_boceto.png'))
