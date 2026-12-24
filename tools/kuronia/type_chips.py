#!/usr/bin/env python3
"""The types' chips, 32x16 each (12 rows drawn), one under another in the order of enum Type: first Spanish (the pictures
Joaquin sent, tools/kuronia/type_chips/*.png), then English, with the same letters over the same grounds. Run from the root.
  graphics/kuronia/summary/type_chips.png, .pal"""
import importlib.util, numpy as np
from PIL import Image
spec = importlib.util.spec_from_file_location('ps', 'tools/kuronia/party_screen.py'); ps = importlib.util.module_from_spec(spec); spec.loader.exec_module(ps)
T = ['mystery', 'normal', 'fighting', 'flying', 'poison', 'ground', 'rock', 'bug', 'ghost', 'steel', 'mystery', 'fire', 'water', 'grass', 'electric', 'psychic', 'ice', 'dragon', 'dark', 'fairy', 'stellar']
EN = dict(normal='NRM', fighting='FGT', flying='FLY', poison='PSN', ground='GRD', rock='RCK', bug='BUG', ghost='GHO', steel='STL', fire='FIR', water='WTR', grass='GRS', electric='ELE', psychic='PSY', ice='ICE', dragon='DRG', dark='DRK', fairy='FAI', stellar='STE')
G = dict(A='.##.#..##..######..##..##..#', B='###.#..##..####.#..##..####.', C='.##.#..##...#...#...#..#.##.', D='###.#..##..##..##..##..####.', E='#####...#...###.#...#...####', F='#####...#...###.#...#...#...', G='.##.#..##...#.###..##..#.###',
         H='#..##..##..######..##..##..#', I='###..#...#...#...#...#..###.', K='#..##.#.##..##..#.#.#..##..#', L='#...#...#...#...#...#...####', M='#..######..##..##..##..##..#', N='#..###.####.#.###..##..##..#', O='.##.#..##..##..##..##..#.##.',
         P='###.#..##..####.#...#...#...', R='###.#..##..####.#.#.#..##..#', S='.####...#....##....#...####.', T='###..#...#...#...#...#...#..', U='#..##..##..##..##..##..#.##.', W='#..##..##..##..#####.##.#..#', Y='#..##..#.##..#...#...#...#..')
WHITE, INK = (248, 248, 248), (49, 49, 49)
src = {t: np.array(Image.open(f'tools/kuronia/type_chips/{t}.png').convert('RGBA')) for t in set(T) - {'stellar'}}
def write(a, word):
    on = np.zeros((16, 34), bool)
    for i, ch in enumerate(word):
        for k, v in enumerate(G[ch]):
            if v == '#': on[4 + k // 4, 15 + i * 5 + k % 4] = True
    for dy, dx in ((0, 1), (1, 0), (1, 1)):
        m = np.zeros_like(on); m[dy:, dx:] = on[:16 - dy, :34 - dx]; a[m[:, :32] & (a[..., 3] > 0), :3] = INK
    a[on[:, :32], :3] = WHITE; return a
def clean(a, x0):
    """the ground under the letters: every pixel of theirs takes the nearest one that is not"""
    a = a.copy(); c = a[..., :3].astype(int); t = ((c == WHITE).all(-1) | (c == INK).all(-1)) & (a[..., 3] > 0); t[:, :x0] = False; t[:3] = t[12:] = False; free = [(y, x) for y in range(16) for x in range(x0, 32) if a[y, x, 3] and not t[y, x]]
    for y, x in zip(*np.nonzero(t)): q = min(free, key=lambda p: (2 * abs(p[0] - y) + abs(p[1] - x), p)); a[y, x, :3] = src_[q]
    return a
def stellar():
    a = src['dragon'].copy(); bands = [(188, 67, 91), (241, 109, 102), (247, 132, 49), (220, 225, 48), (120, 200, 80), (57, 156, 255), (91, 92, 153)]
    for y in range(16):
        for x in range(32):
            if a[y, x, 3]: a[y, x, :3] = bands[max(0, min(6, (x + (13 - y) // 2) * 7 // 36))]
    i = Image.open('graphics/kuronia/party/type_icons.png'); p = np.array(i.getpalette()[:48]).reshape(-1, 3); z = np.asarray(i)[20 * 16:21 * 16]
    for y in range(16):
        for x in range(14):
            if z[y, x + 1] and 2 <= y < 14 and a[y, x, 3]: a[y, x, :3] = INK if z[y, x + 1] == 1 else WHITE
    return a
src['stellar'] = stellar(); src_ = None; es, en = [], []
for t in T:
    es.append(write(src[t].copy(), 'AST') if t == 'stellar' else src[t])
    if t not in EN: en.append(src[t]); continue
    src_ = src[t][..., :3]; en.append(write(src[t].copy() if t == 'stellar' else clean(src[t], 14 if t not in ('steel', 'rock', 'ground', 'ice', 'fighting', 'flying') else 14), EN[t]))
sheet = np.concatenate(es + en); cols = sorted({tuple(int(v) for v in p[:3]) for p in sheet.reshape(-1, 4) if p[3]}); assert len(cols) <= 15, len(cols)
pal = [(0, 255, 0)] + cols; im = ps.indexed(32, sheet.shape[0], pal); px = im.load()
for y in range(sheet.shape[0]):
    for x in range(32):
        if sheet[y, x, 3]: px[x, y] = 1 + cols.index(tuple(int(v) for v in sheet[y, x, :3]))
im.save('graphics/kuronia/summary/type_chips.png'); ps.write_pal('graphics/kuronia/summary/type_chips.pal', pal)
if __name__ == '__main__':
    W = Image.new('RGB', (7 * 136, 6 * 60 + 10), '#14161c')
    for k, a in enumerate(es + en): i = Image.fromarray(a).resize((128, 64), 0); W.paste(i, (k % 7 * 136, k // 7 * 60), i)
    W.save('/tmp/ref/z.png'); print(len(cols), 'colors')
