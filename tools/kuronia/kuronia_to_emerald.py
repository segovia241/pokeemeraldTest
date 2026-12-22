#!/usr/bin/env python3
"""Convert a Tessera (Godot 4) map that uses the Kuronia tile atlases into a
pokeemerald map: a primary + secondary tileset pair, the map's block data and
its border.

GBA limits handled here: 8x8 tiles with 15 colors + transparent each, 13
palettes for the map (6 primary + 7 secondary), 1024 tiles, 1024 metatiles.

Usage:
  kuronia_to_emerald.py <map.tscn> <tileset.tres> <atlases_dir> <pokeemerald_dir> [--preview out.png]
or, from another script, convert(layers, ...) with a map built in Python.
"""
import os, sys, struct, argparse
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from godot_map import read_layers, read_tileset_sources, render

# Layer names of a Tessera map, by what they are for the player: the floor
# (Ground*, then Shadow*), things under the player (Cover*), things over (Over*).
def layer_families(layers):
    order = lambda n: int(''.join(ch for ch in n if ch.isdigit()) or 1)
    pick = lambda prefix: sorted((n for n in layers if n.startswith(prefix)), key=order)
    return pick('Ground') + pick('Shadow'), pick('Cover'), pick('Over')

NUM_PALS, PAL_COLORS = 13, 15
NUM_PALS_PRIMARY = 6
MAX_TILES, TILES_PRIMARY = 1024, 512
MAX_METATILES, METATILES_PRIMARY = 1024, 512
TRANSPARENT = -1
LAYER_NORMAL, LAYER_COVERED = 0, 1   # METATILE_LAYER_TYPE_*: middle + top bg, bottom + middle bg


def to555(img):
    a = np.array(img.convert('RGBA')).astype(np.int32)
    c = a[..., :3] >> 3
    v = c[..., 0] | (c[..., 1] << 5) | (c[..., 2] << 10)
    return np.where(a[..., 3] >= 128, v, TRANSPARENT)


def rgb(v):
    return np.array([v & 31, (v >> 5) & 31, (v >> 10) & 31])


def blocks(v, size):
    H, W = v.shape
    for y in range(0, H, size):
        for x in range(0, W, size):
            yield x // size, y // size, v[y:y + size, x:x + size]


W_RGB = np.array([2.0, 4.0, 3.0])       # the eye sees green differences best
RESTARTS = 40


def choose_colors(w, D):
    """The 15 source colors that show best the pixels counted in w (pixels per
    source color): add the most useful color one at a time, then try swaps.
    Palettes only hold colors of the art itself, never averages, so that as
    many pixels as possible come out exact."""
    cand = np.where(w > 0)[0]
    if len(cand) <= PAL_COLORS:
        return list(cand)
    chosen, best = [], np.full(len(w), 1e9)
    while len(chosen) < PAL_COLORS:
        total = (w[:, None] * np.minimum(best[:, None], D[:, cand])).sum(0)
        chosen.append(int(cand[np.argmin(total)]))
        best = np.minimum(best, D[:, chosen[-1]])
    improved = True
    while improved:
        improved = False
        for k in range(PAL_COLORS):
            base = D[:, [c for i, c in enumerate(chosen) if i != k]].min(1)
            total = (w[:, None] * np.minimum(base[:, None], D[:, cand])).sum(0)
            if total.min() + 1e-9 < (w * np.minimum(base, D[:, chosen[k]])).sum():
                chosen[k] = int(cand[np.argmin(total)]); improved = True
    return chosen


def build_palettes(hist, colors):
    """Tiles share 13 palettes of 15 colors. Like k-means: each tile takes the
    palette that shows it best, then each palette is chosen again from its
    tiles; several random starts, the best one is kept.
    hist: tiles x colors pixel counts; colors: the source colors as RGB rows.
    Returns the palettes (lists of source color indexes) and each tile's palette."""
    D = (((colors[:, None, :] - colors[None, :, :]) ** 2) * W_RGB).sum(-1)
    H = hist.astype(float)
    cost_of = lambda pals: np.stack([H @ D[:, p].min(1) for p in pals], 1)
    best = None
    for seed in range(RESTARTS):
        rng = np.random.default_rng(seed)
        pals, err = [], None
        for i in range(NUM_PALS):            # start from tiles the palettes so far show badly
            t = int(rng.integers(len(H))) if err is None or err.sum() == 0 else int(rng.choice(len(H), p=err / err.sum()))
            pals.append(choose_colors(H[t], D))
            e = H @ D[:, pals[-1]].min(1)
            err = e if err is None else np.minimum(err, e)
        last = None
        for _ in range(30):
            cost = cost_of(pals); owner = cost.argmin(1); total = cost.min(1).sum()
            if last is not None and total >= last - 1e-9: break
            last = total
            for i in range(NUM_PALS):
                w = H[owner == i].sum(0)
                pals[i] = choose_colors(w if w.sum() > 0 else H[int(np.argmax(cost.min(1)))], D)
        cost = cost_of(pals)
        if best is None or cost.min(1).sum() < best[0]:
            best = (cost.min(1).sum(), pals, cost.argmin(1))
    return best[1], best[2], D


def convert(layers, sources, atlases, out, layout, name, solid=None, behaviors=None,
            border_cell=None, preview=None, reserved_ids=()):
    """layers: Tessera layers {name: {(x, y): (source, atlas x, atlas y, alt)}}.
    name: the tilesets are written to primary/<name>_a and secondary/<name>_b.
    solid: cells the player cannot enter (default: the map's Collision layer).
    behaviors: {(x, y): metatile behavior} for doors, warps and the like.
    border_cell: the map cell repeated around the map (default: the most used on the edge).
    reserved_ids: metatile ids a cell with a behavior must not get (the game ties
    door animations to metatile ids)."""
    class a: pass
    a.atlases, a.out, a.layout, a.preview = atlases, out, layout, preview
    behaviors = behaviors or {}
    GROUND_LAYERS, COVER_LAYERS, TOP_LAYERS = layer_families(layers)
    w = max(k[0] for k in layers['Ground']) + 1
    h = max(k[1] for k in layers['Ground']) + 1
    # Three pictures of the map. A GBA metatile has two layers, so each cell uses
    # the pair that loses nothing: ground + things under the player (COVERED) when
    # nothing is over the player there, else ground + things over the player
    # (NORMAL), with the things under the player painted onto the ground if any.
    ground = to555(render(layers, GROUND_LAYERS, sources, a.atlases, w, h))
    cover = to555(render(layers, COVER_LAYERS, sources, a.atlases, w, h))
    over = to555(render(layers, TOP_LAYERS, sources, a.atlases, w, h))
    assert (ground != TRANSPARENT).all(), 'the ground layers must cover the whole map'
    flat = np.where(cover != TRANSPARENT, cover, ground)

    cells = {}                                    # (x, y) -> (bottom 16x16, top 16x16, layer type)
    for (x, y, g), (_, _, c), (_, _, o), (_, _, f) in zip(blocks(ground, 16), blocks(cover, 16), blocks(over, 16), blocks(flat, 16)):
        b = behaviors.get((x, y), 0)
        if (o == TRANSPARENT).all(): cells[(x, y)] = (g, c, LAYER_COVERED, b)
        elif (c == TRANSPARENT).all(): cells[(x, y)] = (g, o, LAYER_NORMAL, b)
        else: cells[(x, y)] = (f, o, LAYER_NORMAL, b)

    # Every different 8x8 tile, as a count of pixels per source color.
    src_vals = np.unique(np.concatenate([ground.ravel(), cover.ravel(), over.ravel()]))
    src_vals = src_vals[src_vals != TRANSPARENT]
    col_index = {int(v): i for i, v in enumerate(src_vals)}
    colors = np.array([rgb(int(v)) for v in src_vals], float)
    uniq, hist = {}, []
    for bottom, upper, _, _ in cells.values():
        for img in (bottom, upper):
            for _, _, t in blocks(img, 8):
                if (t == TRANSPARENT).all() or t.tobytes() in uniq: continue
                row = np.zeros(len(src_vals), np.int64)
                v, c = np.unique(t[t != TRANSPARENT], return_counts=True)
                for vv, cc in zip(v, c): row[col_index[int(vv)]] = cc
                uniq[t.tobytes()] = len(hist); hist.append(row)
    hist = np.array(hist)
    pal_idx, owner, D = build_palettes(hist, colors)
    nearest = [np.array(p)[D[:, p].argmin(1)] for p in pal_idx]     # source color -> shown color, per palette
    slot = [{c: i + 1 for i, c in enumerate(p)} for p in pal_idx]
    pals = [[int(src_vals[c]) for c in p] for p in pal_idx]

    # How faithful the result is.
    exact_tiles = exact_px = 0; worst = 0.0
    for i, row in enumerate(hist):
        used = row > 0
        off = np.abs(colors - colors[nearest[owner[i]]]).max(1) * 255 / 31
        exact_tiles += int((off[used] == 0).all()); exact_px += int(row[used & (off == 0)].sum())
        worst = max(worst, float(off[used].max()))
    print(f'colors: {len(src_vals)} in the source, {len({c for p in pals for c in p})} kept in '
          f'{sum(len(p) for p in pals)}/{NUM_PALS * PAL_COLORS} palette slots')
    print(f'exact tiles: {exact_tiles}/{len(hist)}; exact pixels: {100 * exact_px / hist.sum():.1f}%; '
          f'worst channel difference: {worst:.0f}/255')

    tiles = [np.zeros((8, 8), np.uint8)]          # tile 0 is blank
    tile_ids = {tiles[0].tobytes(): 0}

    def tile_ref(t):
        """8x8 block of colors -> tilemap entry (tile, flips, palette)."""
        if (t == TRANSPARENT).all(): return 0
        p = int(owner[uniq[t.tobytes()]])
        px = np.zeros((8, 8), np.uint8)
        for v in np.unique(t):
            if v != TRANSPARENT: px[t == v] = slot[p][int(nearest[p][col_index[int(v)]])]
        for flip, v in ((0, px), (1, px[:, ::-1]), (2, px[::-1]), (3, px[::-1, ::-1])):
            if v.tobytes() in tile_ids:
                return tile_ids[v.tobytes()] | (flip << 10) | (p << 12)
        tile_ids[px.tobytes()] = len(tiles); tiles.append(px)
        return (len(tiles) - 1) | (p << 12)

    metatiles, metatile_ids = [], {}
    grid = np.zeros((h, w), np.uint16)
    for (x, y), (bottom, upper, kind, behavior) in cells.items():
        refs = tuple(tile_ref(src[r:r + 8, c:c + 8]) for src in (bottom, upper) for r in (0, 8) for c in (0, 8))
        key = (refs, kind | (behavior << 16))
        if key not in metatile_ids:
            metatile_ids[key] = len(metatiles); metatiles.append(key)
        grid[y, x] = metatile_ids[key]
    for i, (_, attr) in enumerate(metatiles):     # keep special cells off the reserved ids
        if attr >> 16 and i in reserved_ids:
            j = next(k for k, (_, at) in enumerate(metatiles) if not at >> 16 and k not in reserved_ids)
            metatiles[i], metatiles[j] = metatiles[j], metatiles[i]
            gi, gj = grid == i, grid == j
            grid[gi], grid[gj] = j, i
    print(f'tiles: {len(tiles)}/{MAX_TILES}, metatiles: {len(metatiles)}/{MAX_METATILES}, map {w}x{h}')
    assert len(tiles) <= MAX_TILES and len(metatiles) <= MAX_METATILES

    # ---- write the two tilesets
    def write_tileset(kind, name, tile_list, pal_list, meta_list):
        d = os.path.join(a.out, 'data/tilesets', kind, name)
        os.makedirs(os.path.join(d, 'palettes'), exist_ok=True)
        meta_list = meta_list or [((0,) * 8, LAYER_NORMAL)]      # an empty file does not build
        rows = max(1, -(-len(tile_list) // 16))
        sheet = np.zeros((rows * 8, 128), np.uint8)
        for i, t in enumerate(tile_list):
            sheet[(i // 16) * 8:(i // 16) * 8 + 8, (i % 16) * 8:(i % 16) * 8 + 8] = t
        im = Image.fromarray(sheet, 'P')
        im.putpalette(sum(([i * 17] * 3 for i in range(16)), []))
        im.save(os.path.join(d, 'tiles.png'), bits=4)
        for i in range(16):
            cs = pal_list.get(i, [])
            lines = ['JASC-PAL', '0100', '16', '0 0 0']
            for k in range(15):
                r, g, b = (rgb(cs[k]) * 255 // 31) if k < len(cs) else (0, 0, 0)
                lines.append(f'{r} {g} {b}')
            open(os.path.join(d, 'palettes', f'{i:02d}.pal'), 'w', newline='').write('\r\n'.join(lines) + '\r\n')
        with open(os.path.join(d, 'metatiles.bin'), 'wb') as f:
            for refs, _ in meta_list: f.write(struct.pack('<8H', *refs))
        with open(os.path.join(d, 'metatile_attributes.bin'), 'wb') as f:
            for _, attr in meta_list: f.write(struct.pack('<H', ((attr & 0xFFFF) << 12) | (attr >> 16)))
        return len(tile_list)

    write_tileset('primary', name + '_a', tiles[:TILES_PRIMARY],
                  {i: p for i, p in enumerate(pals) if i < NUM_PALS_PRIMARY}, metatiles[:METATILES_PRIMARY])
    n_sec = write_tileset('secondary', name + '_b', tiles[TILES_PRIMARY:],
                          {i: p for i, p in enumerate(pals) if i >= NUM_PALS_PRIMARY}, metatiles[METATILES_PRIMARY:])
    print(f'secondary tiles: {n_sec}')

    # ---- write the layout
    if solid is None:
        solid = {k for k, v in layers.get('Collision', {}).items() if v[2] == 1}
    d = os.path.join(a.out, 'data/layouts', a.layout)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'map.bin'), 'wb') as f:
        for y in range(h):
            for x in range(w):
                f.write(struct.pack('<H', int(grid[y, x]) | ((1 if (x, y) in solid else 0) << 10) | (3 << 12)))
    if border_cell is not None:
        fill = int(grid[border_cell[1], border_cell[0]])
    else:
        edge = np.concatenate([grid[0], grid[-1], grid[:, 0], grid[:, -1]])
        ids, counts = np.unique(edge, return_counts=True)
        fill = int(ids[np.argmax(counts)])        # the most used block on the map's edge goes around the map
    with open(os.path.join(d, 'border.bin'), 'wb') as f:
        f.write(struct.pack('<4H', *[fill | (1 << 10) | (3 << 12)] * 4))

    if a.preview:                                 # what the GBA will show, for comparison
        out = np.zeros((h * 16, w * 16, 3), np.uint8)
        for y in range(h):
            for x in range(w):
                for i, ref in enumerate(metatiles[grid[y, x]][0]):
                    px = tiles[ref & 0x3FF]
                    if ref & 0x400: px = px[:, ::-1]
                    if ref & 0x800: px = px[::-1]
                    pal = pals[ref >> 12]
                    oy, ox = y * 16 + ((i % 4) // 2) * 8, x * 16 + (i % 2) * 8
                    for r in range(8):
                        for c in range(8):
                            if px[r, c]:
                                out[oy + r, ox + c] = rgb(pal[px[r, c] - 1]) * 255 // 31
        Image.fromarray(out).save(a.preview)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tscn'); ap.add_argument('tres'); ap.add_argument('atlases'); ap.add_argument('out')
    ap.add_argument('--preview')
    ap.add_argument('--layout', default='KuroniaTown')
    ap.add_argument('--name', default='kuronia')
    a = ap.parse_args()
    convert(read_layers(a.tscn), read_tileset_sources(a.tres), a.atlases, a.out, a.layout, a.name, preview=a.preview)


if __name__ == '__main__':
    main()
