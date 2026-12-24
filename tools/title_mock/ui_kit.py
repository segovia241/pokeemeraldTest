#!/usr/bin/env python3
"""The pieces every interface shares, for sketches: the bar at the foot with its keys (as KuroniaBar and KuroniaKey draw them), Black 2's
buttons, the dimming behind a menu, the bag's backdrop, title, panels and rows, the summary's field and cards, pictures of Pokemon and
items in their own colors, and Hoenn as a plan. Import it from the project's root; ui_mocks.py has the screens."""
import glob, importlib.util, json, os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
os.makedirs('/tmp/ref', exist_ok=True)      # summary_chips_mock leaves two pictures there
def load(n):
    argv, sys.argv = sys.argv, sys.argv[:1]     # some of them read it
    sp = importlib.util.spec_from_file_location(n, f'tools/title_mock/{n}.py'); q = importlib.util.module_from_spec(sp); sp.loader.exec_module(q); sys.argv = argv; return q
b = load('bag_mock'); c = load('summary_chips_mock'); s, dg, m, p, mix = c.s, c.dg, c.m, c.p, c.mix; T = b.T
CODE = {}
for l in open('charmap.txt', encoding='utf-8'):
    g = re.match(r"^'(.)'\s*=\s*([0-9A-F]{2})\s*$", l.strip())
    if g: CODE.setdefault(g[1], int(g[2], 16))
MISSING = set()
def _code(ch):
    if ch not in CODE: MISSING.add(ch)
    return CODE.get(ch, 0)
for q in {id(x): x for x in (m, b.m, s.m)}.values(): q.code = _code
W, INK, YEL, SOFT, DIM = (255, 255, 255), (0, 16, 32), (250, 214, 90), (140, 152, 176), (96, 106, 130)
BACK, LINE, GREY, BLUE = (8, 8, 16), (56, 144, 224), (136, 152, 176), (150, 205, 255)
TESSERA = '/home/claude/segovia241/tessera/addons/tessera_pokebw2/'

def t(im, x, y, w, col=W, f='small', at='l', limit=None):
    """Letters. at: l from x, r ending at x, c around x. `limit`: complains if wider."""
    n = m.width(w, f) - 1
    if limit and n > limit: print('TOO WIDE by', n - limit, ':', w)
    x = x if at == 'l' else x - n if at == 'r' else x - n // 2
    if x < 0 or x + n > 240: print('OFF SCREEN:', w, x, x + n)
    m.text(im, x, y, w, f, col, INK); return x + n
def key_width(k, w): return m.width(k) + 5 + 4 + m.width(w, 'normal')
def keys(im, L):
    """[('B', 'Atrás')...] in the order they are read; they end at x 234. Gives where they begin."""
    x = 234
    for k, w, *off in reversed(L):
        x0 = x - key_width(k, w); n = m.width(k) + 5; d = ImageDraw.Draw(im); g = DIM if off else GREY
        for e, i in ((x0, 1), (x0 + n - 1, -1)): d.line((e, 147, e, 158), fill=g); d.line((e, 147, e + 2 * i, 147), fill=g); d.line((e, 158, e + 2 * i, 158), fill=g)
        m.text(im, x0 + 3, 146, k, 'small', g); m.text(im, x0 + n + 4, 145, w, 'normal', DIM if off else W, INK); x = x0 - 12
    return x + 12
def bar(im, L=(('B', 'Atrás'),), left=None, col=W):
    d = ImageDraw.Draw(im); d.rectangle((0, 144, 239, 159), fill=BACK); d.line((0, 144, 239, 144), fill=LINE); x = keys(im, L)
    if left:
        e = 8 + m.width(left, 'normal')
        if e > x - 6: print('BAR CLASH:', left, e, x)
        m.text(im, 8, 145, left, 'normal', col, INK)
def money(im, n, x=None):
    """the bag's coin and the sum, ending before x"""
    q = f'{n}'; x0 = x - m.width(q); d = ImageDraw.Draw(im); d.ellipse((x0 - 11, 148, x0 - 3, 156), outline=YEL); d.line((x0 - 7, 150, x0 - 7, 154), fill=YEL); m.text(im, x0, 146, q, 'small', W, INK); return x0 - 11

def button(im, x, y, w, h, word, on, f='normal', col=None):
    cut = min(6, h // 2 - 1); P = lambda i: [(X + (i if X < w / 2 else -i) + x, Y + (i if Y < h / 2 else -i) + y) for X, Y in ((cut, 0), (w - 1 - cut, 0), (w - 1, cut), (w - 1, h - 1 - cut), (w - 1 - cut, h - 1), (cut, h - 1), (0, h - 1 - cut), (0, cut))]
    out, line, fill = ((82, 132, 172), W, (8, 90, 140)) if on else ((33, 33, 41), (148, 148, 165), (57, 57, 82)); d = ImageDraw.Draw(im); d.polygon(P(0), fill=out); d.polygon(P(1), fill=fill, outline=line)
    if f == 'normal' and (h < 15 or m.width(word, f) > w - 12): f = 'small'
    if m.width(word, f) > w - 8: print('BUTTON TOO NARROW:', word, m.width(word, f), w)
    m.text(im, x + (7 if w > 60 else (w - m.width(word, f)) // 2 + 1), y + (h - 16) // 2, word, f, col or W, INK)
def dim(im, y0=0, y1=144): a = np.array(im); a[y0:y1, :, :3] //= 2; return Image.fromarray(a)
def menu(im, L, on=0, w=80, y0=0):
    im = dim(im, y0); n = len(L); h = 20 if n <= 5 else 112 // n
    for i, a in enumerate(L): button(im, 240 - w, 144 - (n - i) * h, w, h, a, i == on)
    return im
def yesno(im, x, y, on=0):
    for i, a in enumerate(('Sí', 'No')): button(im, x, y + i * 16, 40, 16, a, i == on)

def backdrop(icon, title, right=None):
    im = b.backdrop(); im.alpha_composite(Image.open(f'tools/kuronia/tessera/menu_icons/{icon}_selected.png').convert('RGBA').crop((1, 3, 32, 29)), (0, 1)); m.text(im, 36, 5, title, 'narrow', W, INK)
    if right: t(im, 234, 6, right, SOFT, at='r')
    return im
def panel(im, x0, y0, x1, y1, band=None):
    d = ImageDraw.Draw(im); d.rounded_rectangle((x0, y0, x1, y1), 5, fill=T['panel'], outline=T['edge'])
    if band: d.rectangle((x0 + 1, y0 + 3, x1 - 1, y0 + band), fill=T['band'])
def row(im, x0, x1, y, on, h=11):
    d = ImageDraw.Draw(im)
    if on: b.capsule(d, x0, x1, y, h, b.LIT, b.EDGE_ON); d.line((x0 + 6, y + 1, x1 - 6, y + 1), fill=b.BAND); d.line((x0 + 5, y + 2, x1 - 5, y + 2), fill=b.BAND); k = y + h // 2; d.polygon([(x0 + 6, k - 2), (x0 + 10, k), (x0 + 6, k + 3)], fill=W)
    else: b.capsule(d, x0, x1, y, h, (18, 22, 34), (18, 22, 34))
def scroll(im, x, y0, y1, frac, at=0): d = ImageDraw.Draw(im); d.rectangle((x, y0, x + 2, y1), fill=(10, 12, 20)); n = (y1 - y0) * frac; o = (y1 - y0 - n) * at; d.rectangle((x, y0 + o, x + 2, y0 + o + n), fill=T['slant'])
def message(im, words, y=27):
    d = ImageDraw.Draw(im); d.rounded_rectangle((5, y, 234, y + 18), 4, fill=T['box'], outline=T['slant']); t(im, 12, y + 1, words, f='narrow', limit=216)
def stand(im, x, y): im.alpha_composite(Image.open('tools/kuronia/tessera/save/k_ball_slot.png').convert('RGBA'), (x, y))
def tabs(im, L, on, col, w, x0=2, right=None):
    """the summary's leaning tabs"""
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=(8, 10, 18))
    for i, a in enumerate(L):
        x = x0 + i * w; q = [(x + 6, 1), (x + w, 1), (x + w - 6, 12), (x, 12)]; d = ImageDraw.Draw(im); d.polygon(q, fill=mix((8, 10, 18), col, .75) if i == on else (16, 22, 36)); d.line(q + [q[0]], fill=(232, 255, 255) if i == on else (40, 58, 86)); t(im, x + w // 2, 0, a, W if i == on else s.SOFT, at='c', limit=w - 8)
    ImageDraw.Draw(im).line((0, 15, 239, 15), fill=LINE)
    if right: t(im, 235, 0, right, at='r')

PALS = {}
for f in glob.glob('src/data/pokemon/species_info/*.h'):
    for g in re.finditer(r'gMonIcon_(\w+),[^}]*?iconPalIndex = (?:[^,]*: )?(\d)\b', open(f, encoding='utf-8').read()): PALS.setdefault(g[1].lower(), int(g[2]))
def icon(n): return m.mon_icon(n, PALS.get(n.replace('_', ''), 0))
def shadow(im, col=(28, 36, 56)): a = np.asarray(im).copy(); a[a[..., 3] > 0, :3] = col; return Image.fromarray(a)
def front(n): return dg.front(n)
def item(n, pal=None): return b.item_icon(n, pal or n)
def nate(k=0):
    q = json.load(open(TESSERA + 'battle/trainers/front/pkmn_trainer_nate/anim.json'))['frames'][k]['rect']
    if k == 0: q = [0, 0, 36, 70]
    im = Image.open(TESSERA + 'battle/trainers/front/pkmn_trainer_nate/frames.png').convert('RGBA').crop((q[0], q[1], q[0] + q[2], q[1] + q[3])); return im.crop(im.getbbox())
def person(n, look=0): return Image.open(f'tools/kuronia/tessera/characters/{n}.png').convert('RGBA').crop((0, look * 32, 32, look * 32 + 32))
def trainer(n):
    im = Image.open(f'graphics/trainers/front_pics/{n}.png'); a = np.array(im.convert('RGBA')); a[np.asarray(im) == 0] = 0; return Image.fromarray(a[:64, :64])
def shield(kind): im = Image.open(TESSERA + f'art/bw2/ui/place_name/icon_{kind}.png').convert('RGBA'); return im.crop(im.getbbox())     # 20x20 or so
def badge(i, won):
    a = np.asarray(Image.open('graphics/trainer_card/badges.png').convert('P'))[:16, i * 16:i * 16 + 16]; o = np.zeros((16, 16, 4), np.uint8); g = np.asarray(Image.open('graphics/trainer_card/badges.png').convert('L'))[:16, i * 16:i * 16 + 16].astype(int); on = a != a[0, 0]
    tint = np.array((250, 206, 84) if won else (70, 82, 112)); o[on, :3] = np.clip(g[on][:, None] * tint / 215, 0, 255); o[on, 3] = 255; return Image.fromarray(o)

SEC = {q['id'][7:]: q for q in json.load(open('src/data/region_map/region_map_sections.json'))['map_sections']}
def hoenn():
    """The region as a plan, 224x120, a cell of 8x8 for each of its places: the land's outline is the game's, all else is drawn anew."""
    A = np.asarray(Image.open('graphics/pokenav/region_map/map.png')); B = np.fromfile('graphics/pokenav/region_map/map.bin', np.uint8).reshape(64, 64); o = np.zeros((512, 512), np.uint8)
    for y in range(64):
        for x in range(64):
            k, l = B[y, x] % 16, B[y, x] // 16
            if l < 15: o[y * 8:y * 8 + 8, x * 8:x * 8 + 8] = A[l * 8:l * 8 + 8, k * 8:k * 8 + 8]
    o = o[16:136, 8:232]; land = ~np.isin(o, (113, 114, 115, 116, 117, 118, 119, 120)); near = land.copy()
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): near |= np.roll(np.roll(land, dy, 0), dx, 1)
    im = np.zeros((120, 224, 4), np.uint8); im[...] = (14, 26, 48, 255); im[::4, :, :3] = (17, 32, 58); im[near, :3] = (70, 130, 190); im[land, :3] = (38, 58, 88); im[land & np.isin(o, (123, 124)), :3] = (50, 74, 108); im[land & np.isin(o, (121, 122)), :3] = (150, 84, 70)
    im = Image.fromarray(im); d = ImageDraw.Draw(im)
    for n, q in SEC.items():        # routes: a road on land, dots at sea
        g = re.match(r'ROUTE_(\d+)$', n)
        if not g or not 101 <= int(g[1]) <= 134: continue
        x, y, w, h = q['x'] * 8, q['y'] * 8, q['width'] * 8, q['height'] * 8; sea = int(g[1]) in (105, 106, 107, 108, 109, 122) or int(g[1]) >= 124
        if w > 8 and h > 8 and sea:
            for Y in range(y + 3, y + h, 5):
                for X in range(x + 3, x + w, 5): d.point((X, Y), fill=(70, 130, 190))
        elif sea:
            for k in range(1, max(w, h), 4): X, Y = (x + k, y + 3) if w > h or w == h else (x + 3, y + k); d.rectangle((X, Y, X + 1, Y + 1), fill=(84, 150, 214))
        else:
            wide = w > h; w = 8 if n == 'ROUTE_114' else w; x += 4 if n == 'ROUTE_114' else 0
            d.rectangle((x if wide else x + 2, y + 2 if wide else y, x + w - 1 if wide else x + 5, y + 5 if wide else y + h - 1), fill=(104, 132, 170))
    for n, q in SEC.items():
        if n.endswith(('_TOWN', '_CITY')) and q.get('x') is not None and list(SEC).index(n) < 20:
            x, y, w, h = q['x'] * 8, q['y'] * 8, q['width'] * 8, q['height'] * 8; town = n.endswith('_TOWN'); d.rectangle((x, y, x + w - 1, y + h - 1), fill=(8, 14, 28)); d.rectangle((x + 1, y + 1, x + w - 2, y + h - 2), fill=(250, 196, 84) if town else (92, 214, 236)); d.line((x + 1, y + 1, x + w - 2, y + 1), fill=(255, 236, 180) if town else (210, 248, 255))
    return im
def cursor(im, x, y, w=8, h=8, col=(255, 72, 72)):
    d = ImageDraw.Draw(im)
    for X, i in ((x - 3, 1), (x + w + 2, -1)):
        for Y, j in ((y - 3, 1), (y + h + 2, -1)):
            for k, q in ((1, (8, 8, 16)), (0, col)): d.line((X + k * i, Y + k * j, X + (4 + k) * i, Y + k * j), fill=q); d.line((X + k * i, Y + k * j, X + k * i, Y + (4 + k) * j), fill=q)
def finish(im): return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))
def sheet(name, L, cols=2, z=3):
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24); w, h = 240 * z, 160 * z; o = Image.new('RGB', (cols * (w + 8) - 8, -(-len(L) // cols) * (h + 44)), '#14161c'); d = ImageDraw.Draw(o)
    for k, (a, i) in enumerate(L): x, y = k % cols * (w + 8), k // cols * (h + 44); d.text((x + 8, y + 7), a, font=F, fill='#7fe3b0'); o.paste(finish(i).resize((w, h), 0), (x, y + 40))
    o.save(f'previews/menu/{name}_boceto.png'); print(name, o.size)
