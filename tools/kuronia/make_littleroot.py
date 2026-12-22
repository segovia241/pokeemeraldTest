#!/usr/bin/env python3
"""Littleroot Town redrawn with the Kuronia tiles of Tessera.

The town keeps its 20 columns and every coordinate the game's scripts use
(doors, triggers, where people stand). Buildings, trees and props are copied
as whole pieces from Kuronia's Pueblo Farol map (trailer_town.tscn), so they
come with their layers, shadows and collisions; buildings no Kuronia map uses
yet are taken from the houses atlas. Kuronia's buildings are taller than
Emerald's, so the lab moves down and the map grows at the bottom, which
changes no existing coordinate.

Usage:
  make_littleroot.py <kuronia template dir> <pokeemerald dir> --variant NAME --preview out.png
      only draws the picture (with the GBA's color limits), writes nothing to the game
  make_littleroot.py <kuronia template dir> <pokeemerald dir> --variant NAME --write
      writes the tilesets and the layout into the game
  make_littleroot.py <kuronia template dir> <pokeemerald dir> --catalog out.png
"""
import os, sys, random, argparse, re, tempfile
from collections import Counter, deque
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from godot_map import read_layers, read_tileset_sources, render
from emerald_map import read_blocks
from kuronia_to_emerald import convert

OLD_H = 20
FAMILIES = {'Shadow': ['Shadow', 'Shadow2'], 'Cover': ['Cover', 'Cover2', 'Cover3', 'Cover4', 'Cover5', 'Cover6'],
            'Over': ['Over%s' % (i or '') for i in [0] + list(range(2, 13))]}
SOURCE_LAYER = {'Shadow': 'Shadow', 'Cover': 'Cover', 'Over': 'Over', 'Over2': 'Over'}

# Pieces of Pueblo Farol: (x0, y0, x1, y1) inclusive.
HOUSE = (6, 18, 11, 27)          # 5 wide, door at (8, 26)
BIG_HOUSE = (1, 2, 10, 11)       # 9 wide, door at (5, 10)
ROUND_TREE = (22, 1, 24, 3)
PINK_TREE = (12, 1, 14, 4)
BIG_TREE = (12, 19, 15, 22)
LAMP = (14, 23, 14, 26)
SUNFLOWERS = (20, 19, 23, 21)
FLOWER_BED = (20, 22, 23, 24)

# Buildings of houses.png that no map uses yet: atlas rect and the door's column in it.
ATLAS_BUILDINGS = {
    'greenhouse': ((0, 103, 4, 110), 2),
    'greenhouse_dark': ((0, 111, 4, 118), 2),
    'dome_green': ((0, 0, 7, 10), 4),      # 9 wide: the atlas has 8 columns, the last is the first mirrored
    'dome_blue': ((0, 37, 7, 48), 4),
}

# Whole trees in trees.png: atlas rect; the bottom row is the trunk.
TREES = {'fir': (0, 81, 2, 84), 'fir2': (0, 85, 2, 88), 'fir_small': (4, 86, 6, 88), 'pink': (0, 211, 2, 214)}
TREE_HOLES = {('fir2', 0, 0), ('fir2', 2, 0)}
MARGIN_X, MARGIN_TOP, MARGIN_BOTTOM = 8, 5, 6    # wood around the town: as far as the screen reaches

# Path pieces in ground_autotiles.png, by which sides of the cell are grass.
PATH_ROW = 16
PATH = {(): (1, 1), ('N',): (1, 0), ('S',): (1, 2), ('W',): (0, 1), ('E',): (2, 1),
        ('N', 'W'): (0, 0), ('E', 'N'): (2, 0), ('S', 'W'): (0, 2), ('E', 'S'): (2, 2)}

VARIANTS = {
    'casa': dict(lab='big_house'),
    'invernadero': dict(lab='greenhouse'),
    'domo': dict(lab='dome_green'),
}


class Town:
    def __init__(self, src, sources, atlases, w, h, origin=(0, 0)):
        self.src, self.sources, self.atlases, self.w, self.h = src, sources, atlases, w, h
        self.ox, self.oy = origin          # where the original town's (0, 0) is in this map
        self.layers = {n: {} for fam in FAMILIES.values() for n in fam}
        self.layers.update({'Ground': {}, 'Ground2': {}})
        self.solid = set()
        self.src_solid = {k for k, v in src['Collision'].items() if v[2] == 1}
        self.source_id = {v: k for k, v in sources.items()}
        self._atlas = {}

    def block(self, cell):
        self.solid.add((cell[0] + self.ox, cell[1] + self.oy))

    def put(self, family, cell, tile):
        cell = (cell[0] + self.ox, cell[1] + self.oy)
        if not (0 <= cell[0] < self.w and 0 <= cell[1] < self.h): return
        for name in FAMILIES[family]:
            if cell not in self.layers[name]:
                self.layers[name][cell] = tile; return
        raise RuntimeError(f'no free {family} layer at {cell}')

    def stamp(self, rect, x, y, anchor=None):
        """Copy a piece of Pueblo Farol. (x, y) is where its top-left cell goes,
        or where its `anchor` cell goes."""
        x0, y0, x1, y1 = rect
        ax, ay = anchor or (x0, y0)
        dx, dy = x - ax, y - ay
        for sy in range(y0, y1 + 1):
            for sx in range(x0, x1 + 1):
                for name, family in SOURCE_LAYER.items():
                    if (sx, sy) in self.src.get(name, {}):
                        self.put(family, (sx + dx, sy + dy), self.src[name][(sx, sy)])
                if (sx, sy) in self.src_solid:
                    self.block((sx + dx, sy + dy))

    def atlas_building(self, name, door_x, door_y):
        """A building straight from houses.png, its door's cell at (door_x, door_y).
        The atlas keeps each different tile once, so a tile that repeats inside the
        building is missing there: it is the tile whose edges continue its neighbours'."""
        (c0, r0, c1, r1), door_col = ATLAS_BUILDINGS[name]
        if 'houses' not in self._atlas:
            self._atlas['houses'] = np.array(Image.open(os.path.join(self.atlases, 'houses.png')).convert('RGBA')).astype(int)
        im = self._atlas['houses']
        tile = lambda c, r: im[r * 16:r * 16 + 16, c * 16:c * 16 + 16]
        empty = lambda c, r: (tile(c, r)[..., 3] == 0).all()
        cands = [(c, r) for r in range(im.shape[0] // 16) for c in range(8) if not empty(c, r)]
        s = self.source_id['houses.png']
        for r in range(r0, r1 + 1):
            for c in range(c0, c1 + 1):
                ref = (c, r)
                if empty(c, r):
                    nb = []
                    if r > r0 and not empty(c, r - 1): nb.append((0, tile(c, r - 1)[15]))
                    if r < r1 and not empty(c, r + 1): nb.append((1, tile(c, r + 1)[0]))
                    if c > c0 and not empty(c - 1, r): nb.append((2, tile(c - 1, r)[:, 15]))
                    if c < c1 and not empty(c + 1, r): nb.append((3, tile(c + 1, r)[:, 0]))
                    if len(nb) < 3: continue                      # a real empty corner
                    side = lambda t, d: (t[0], t[15], t[:, 0], t[:, 15])[d]
                    ref = min(cands, key=lambda k: sum(np.abs(side(tile(*k), d) - e).mean() for d, e in nb))
                cells = [(c, 0)]
                if name.startswith('dome') and c == c0: cells.append((c1 + 1, 0x1000))
                for col, flip in cells:
                    cell = (door_x - door_col + col - c0, door_y - (r1 - r))
                    self.put('Cover' if r == r1 else 'Over', cell, (s, ref[0], ref[1], flip))
                    if r > r0 + 1: self.block(cell)

    def sign(self, x, y):
        s = self.source_id['garden_props.png']
        self.put('Cover', (x, y), (s, 0, 15, 0)); self.put('Over', (x, y - 1), (s, 0, 14, 0))
        self.block((x, y))

    def blob(self, cells, row, inner, layer='Ground2', center=None):
        """Draw an area with one of the 3x3 edge sets of ground_autotiles.png
        (`row` is the set's first row; dirt path 16, rock-rimmed pond 52).
        `center`: the tile for cells with no edge, when the set leaves it empty."""
        s = self.source_id['ground_autotiles.png']
        on = lambda x, y: (x, y) in cells or not (0 <= x < self.w and 0 <= y < self.h)
        cells = {(x + self.ox, y + self.oy) for (x, y) in cells}
        while True:                              # a cell with the outside on two opposite sides has no tile: drop it
            thin = {(x, y) for (x, y) in cells if (not on(x, y - 1) and not on(x, y + 1)) or (not on(x - 1, y) and not on(x + 1, y))}
            if not thin: break
            cells -= thin
        for (x, y) in cells:
            out = tuple(sorted(d for d, (dx, dy) in (('N', (0, -1)), ('S', (0, 1)), ('W', (-1, 0)), ('E', (1, 0)))
                               if not on(x + dx, y + dy)))
            ax, ay = PATH[out]
            tile = (s, ax, row + ay, 0)
            if not out:                          # inside corner: only a diagonal is outside
                tile = center or tile
                for d, (dx, dy) in (('NW', (-1, -1)), ('NE', (1, -1)), ('SW', (-1, 1)), ('SE', (1, 1))):
                    if not on(x + dx, y + dy) and d in inner:
                        tile = (s, inner[d][0], row + inner[d][1] - PATH_ROW, 0)
            self.layers.setdefault(layer, {})[(x, y)] = tile
        return {(x - self.ox, y - self.oy) for (x, y) in cells}

    def tree(self, kind, x, y):
        """A whole tree from trees.png: (x, y) is the left cell of its base row."""
        c0, r0, c1, r1 = TREES[kind]
        s = self.source_id['trees.png']
        for r in range(r0, r1 + 1):
            for c in range(c0, c1 + 1):
                if (kind, c - c0, r - r0) in TREE_HOLES: continue
                self.put('Cover' if r == r1 else 'Over', (x + c - c0, y - (r1 - r)), (s, c, r, 0))

    def forest(self, region, rng):
        """Fill `region` with a dense wood, the way Kuronia's own maps do it (the
        crags map): trees 3 cells wide stand every 2 columns, in rows 2 cells
        apart, each row shifted one column against the row behind. So every tree
        covers a column of its left neighbour and the lower half of the trees
        behind, and the whole repeats every 2 x 2 cells with no gap. The kind of
        tree changes in patches, with a pink one now and then."""
        xs = [x for x, _ in region]; ys = [y for _, y in region]
        patch = {}
        inside = lambda x, y: min(xs) <= x <= max(xs) and min(ys) <= y <= max(ys)
        for i, y in enumerate(range(min(ys), max(ys) + 3, 2)):       # past the map's edge too, so no strip stays bare
            for x in range(min(xs) - 2 + (i % 2), max(xs) + 1, 2):
                if not all((x + k, y) in region or not inside(x + k, y) for k in range(3)): continue
                key = (x // 7, y // 6)
                if key not in patch: patch[key] = rng.choice(('fir', 'fir', 'fir_small'))
                self.tree('pink' if rng.random() < 0.05 else patch[key], x, y)
        for (x, y) in region:                  # the crowns hide two more rows: closed too
            for k in range(3): self.block((x, y - k))

    def grass(self, rng):
        mix = list(self.src['Ground'].values())  # Pueblo Farol's own mix of grass tiles
        for y in range(self.h):
            for x in range(self.w):
                self.layers['Ground'][(x, y)] = rng.choice(mix)

    def bush(self, x, y):
        self.put('Cover', (x, y), self.src['Cover'][(1, 13)]); self.put('Over', (x, y - 1), self.src['Over'][(1, 12)])
        self.block((x, y))

    def picture(self):
        fam = lambda p: sorted(n for n in self.layers if n.startswith(p))
        return render(self.layers, fam('Ground') + fam('Shadow') + fam('Cover') + fam('Over'),
                      self.sources, self.atlases, self.w, self.h)


def learn_inner_corners(src):
    """Which path tile Pueblo Farol uses when only one diagonal neighbour is grass."""
    g2 = src['Ground2']; found = {}
    for (x, y), t in g2.items():
        if all((x + dx, y + dy) in g2 for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))):
            miss = [d for d, (dx, dy) in (('NW', (-1, -1)), ('NE', (1, -1)), ('SW', (-1, 1)), ('SE', (1, 1)))
                    if (x + dx, y + dy) not in g2]
            if len(miss) == 1 and (t[1], t[2]) != (1, 17):
                found.setdefault(miss[0], Counter())[(t[1], t[2])] += 1
    return {d: c.most_common(1)[0][0] for d, c in found.items()}


def behavior_ids(root):
    text = open(os.path.join(root, 'include/constants/metatile_behaviors.h')).read()
    return {n: i for i, n in enumerate(re.findall(r'^\s+(MB_\w+),', text, re.M))}


def door_metatile_ids(root):
    text = open(os.path.join(root, 'include/constants/metatile_labels.h')).read()
    return {int(v, 16) for v in re.findall(r'#define METATILE_\w*Door\w*\s+(0x[0-9A-Fa-f]+)', text)}


def load(template):
    src = read_layers(os.path.join(template, 'maps/trailer_town.tscn'))
    sources = read_tileset_sources(os.path.join(template, 'tilesets/kuronia_last.tres'))
    return src, sources, os.path.join(template, 'assets/tiles/atlases')


# The dirt paths, drawn by hand so that they wander: (row, first x, last x).
PATHS = [(y, 10, 11) for y in range(-MARGIN_TOP, 4)] + [
    (4, 9, 11), (5, 9, 10), (6, 9, 10), (7, 9, 11), (8, 9, 11),
    (9, 3, 10), (9, 13, 16), (10, 2, 18), (11, 6, 17),                        # the street, bending
    (12, 7, 8), (13, 7, 8), (14, 7, 8), (15, 7, 8), (16, 7, 8), (17, 7, 8), (18, 6, 8), (19, 6, 8),
    (20, 6, 8), (21, 6, 8), (22, 6, 8), (23, 7, 8), (24, 7, 8), (25, 7, 14), (26, 8, 14)]
POND = [(15, 2, 5), (16, 2, 5), (17, 2, 5)]      # no inside corners: the pond set has none
# The clearing: three ovals (centre x, centre y, radius x, radius y) joined.
CLEARING = [(9.5, 7.0, 11.0, 6.5), (9.5, 12.0, 11.5, 4.0), (9.5, 19.5, 10.5, 10.0)]
LAB_DOOR = (13, 24)


def clearing(x, y):
    import math
    for cx, cy, rx, ry in CLEARING:
        ang = math.atan2(y - cy, x - cx)
        k = 1 + 0.07 * math.sin(3 * ang + cx) + 0.05 * math.sin(5 * ang + cy)   # an uneven outline
        if ((x - cx) / (rx * k)) ** 2 + ((y - cy) / (ry * k)) ** 2 <= 1: return True
    return False


def compose(template, root, variant):
    """The town in the original's coordinates, in a clearing of a wood wide enough
    that the block the game repeats outside the map never comes on screen."""
    v = VARIANTS[variant]
    src, sources, atlases = load(template)
    meadow = read_layers(os.path.join(template, 'maps/trailer_meadow.tscn'))
    IW, IH = 20, 30
    W, H = IW + 2 * MARGIN_X, IH + MARGIN_TOP + MARGIN_BOTTOM
    t = Town(src, sources, atlases, W, H, origin=(MARGIN_X, MARGIN_TOP))
    rng = random.Random(5)
    t.grass(rng)
    cells = lambda rows: {(x, y) for y, a, b in rows for x in range(a, b + 1)}

    inner = learn_inner_corners(src)
    t.blob(cells(PATHS), PATH_ROW, inner)
    water = (t.source_id['ground_autotiles.png'], 0, 24, 0)
    pond = t.blob(cells(POND), 52, inner, layer='Ground3', center=water)
    for c in pond: t.block(c)

    # The wood, before anything else so that roofs and props are drawn over it.
    wood = {(x, y) for x in range(-MARGIN_X, IW + MARGIN_X) for y in range(-MARGIN_TOP, IH + MARGIN_BOTTOM)
            if not clearing(x, y) or (y < 2 and x not in (10, 11))}
    wood -= {(x, y) for x in (10, 11) for y in range(-MARGIN_TOP, 2)}
    t.forest(wood, rng)

    # buildings; the houses' doors stay where the game expects them, the lab's is new
    t.stamp(HOUSE, 5, 8, anchor=(8, 26))
    t.stamp(HOUSE, 14, 8, anchor=(8, 26))
    t.atlas_building(v['lab'], *LAB_DOOR)
    doors = [(5, 8), (14, 8), LAB_DOOR]

    # trees of the town itself, each standing alone
    t.stamp(ROUND_TREE, 0, 2)
    t.stamp(PINK_TREE, 18, 19)
    t.stamp(BIG_TREE, 0, 22)

    # signs (house signs move outside the houses' new walls), a lamp, a garden, stumps and logs
    for x, y in ((2, 8), (17, 8), (5, 12), (15, 25)): t.sign(x, y)
    t.stamp(LAMP, 18, 12, anchor=(14, 26))
    t.stamp(SUNFLOWERS, 1, 19)
    town_src, t.src = t.src, meadow
    solid_keep, t.src_solid = t.src_solid, {k for k, val in meadow['Collision'].items() if val[2] == 1}
    t.stamp((31, 10, 32, 11), 1, 5); t.stamp((35, 10, 36, 11), 17, 6); t.stamp((30, 17, 31, 18), 17, 14)
    t.src, t.src_solid = town_src, solid_keep
    for d in doors: t.block(d)

    # Small plants grow in patches of one kind, not sprinkled evenly.
    used = set().union(*[set(t.layers[n]) for n in t.layers if n != 'Ground'])
    decor = sorted({val for k, val in src['Cover'].items() if sources[val[0]] == 'garden_props.png'
                    and k not in t.src_solid and k not in src['Over'] and (k[0], k[1] - 1) not in src['Over']})
    for _ in range(14):
        cx, cy, kind = rng.randrange(0, IW), rng.randrange(2, IH - 2), rng.choice(decor)
        for _ in range(rng.randint(2, 5)):
            x, y = cx + rng.randint(-2, 2), cy + rng.randint(-1, 1)
            m = (x + t.ox, y + t.oy)
            if 0 <= x < IW and 0 < y < IH and m not in used and m not in t.solid:
                t.put('Cover', (x, y), kind); used.add(m)

    # cells the story needs free: triggers, where people stand or are moved to
    need = {(x, y) for x in (10, 11) for y in range(0, 10)} | {(x, y) for x in range(8, 12) for y in (2, 3)}
    need |= {(x, y) for x in range(1, 19) for y in (9, 10)}
    need |= {(12, 13), (4, 13), (16, 10), (LAB_DOOR[0], LAB_DOOR[1] + 1), (3, 10), (12, 10)}
    M = lambda c: (c[0] + t.ox, c[1] + t.oy)
    blocked = {c for c in need if M(c) in t.solid}
    assert not blocked, f'cells the story needs are blocked: {sorted(blocked)}'
    seen, todo = {M((10, 10))}, deque([M((10, 10))])     # every door must be reachable on foot
    while todo:
        x, y = todo.popleft()
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and n not in t.solid:
                seen.add(n); todo.append(n)
    for (x, y) in doors: assert M((x, y + 1)) in seen, f'door {(x, y)} cannot be reached'
    assert M((10, 0)) in seen
    return t, doors


def gba_picture(t, behaviors=None, out=None, **kw):
    """The map as the GBA will show it (13 palettes of 15 colors). Writes the
    game's files only when `out` is the pokeemerald folder."""
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, 'p.png')
        convert(t.layers, t.sources, t.atlases, out or tmp, 'LittlerootTown', 'kuronia_littleroot',
                solid=t.solid, behaviors=behaviors, preview=png, **kw)
        return Image.open(png).convert('RGB')


def catalog(template, path):
    """Every whole building and tree there is to choose from, side by side."""
    src, sources, atlases = load(template)
    t = Town(src, sources, atlases, 62, 14)
    t.grass(random.Random(3))
    t.stamp(HOUSE, 3, 12, anchor=(8, 26))
    t.stamp(BIG_HOUSE, 12, 12, anchor=(5, 10))
    for name in ('Cover', 'Over', 'Over2'):
        for cell in [(17, 11), (17, 12)] + [(x, 13) for x in range(8, 18)]: t.layers[name].pop(cell, None)
    t.atlas_building('greenhouse', 21, 12)
    t.atlas_building('greenhouse_dark', 27, 12)
    t.atlas_building('dome_green', 35, 12)
    t.atlas_building('dome_blue', 44, 12)
    t.bush(50, 12); t.stamp(ROUND_TREE, 51, 10); t.stamp(PINK_TREE, 54, 9); t.stamp(BIG_TREE, 57, 9)
    im = t.picture().convert('RGB').resize((62 * 32, 14 * 32), Image.NEAREST)
    d = ImageDraw.Draw(im)
    for x, label in ((1, '1 casa roja'), (8, '2 casa roja grande'), (19, '3 invernadero'), (25, '4 invernadero gris'),
                     (31, '5 domo verde'), (40, '6 domo azul'), (50, 'arboles')):
        d.rectangle([x * 32, 2, x * 32 + len(label) * 7 + 8, 18], fill=(0, 0, 0)); d.text((x * 32 + 4, 4), label, fill=(255, 255, 255))
    im.save(path)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('template'); ap.add_argument('root')
    ap.add_argument('--variant', default='domo', choices=sorted(VARIANTS))
    ap.add_argument('--preview'); ap.add_argument('--write', action='store_true'); ap.add_argument('--catalog')
    a = ap.parse_args()
    if a.catalog:
        catalog(a.template, a.catalog)
    else:
        t, doors = compose(a.template, a.root, a.variant)
        if a.write:
            mb = behavior_ids(a.root)
            at = lambda c: (c[0] + t.ox, c[1] + t.oy)
            behaviors = {at(d): mb['MB_ANIMATED_DOOR'] for d in doors}
            behaviors.update({at((10, 0)): mb['MB_NORTH_ARROW_WARP'], at((11, 0)): mb['MB_NORTH_ARROW_WARP']})
            im = gba_picture(t, behaviors, out=a.root, border_cell=(0, 20), reserved_ids=door_metatile_ids(a.root))
            print(f'map {t.w}x{t.h}; the original town\'s (0, 0) is at {(t.ox, t.oy)}; lab door at {at(doors[2])}')
        else:
            im = gba_picture(t)
        if a.preview: im.save(a.preview)
