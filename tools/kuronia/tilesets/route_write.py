
# ---- into the game ----------------------------------------------------------
if '--write' in sys.argv:
    root = sys.argv[sys.argv.index('--write') + 1]; J = lambda *p: os.path.join(root, *p)
    def png(path, tiles, wide):
        n = len(tiles); a = np.zeros((-(-n // wide) * 8, wide * 8), np.uint8)
        for i, t in enumerate(tiles): a[i // wide * 8:i // wide * 8 + 8, i % wide * 8:i % wide * 8 + 8] = t
        im = Image.fromarray(a, 'P'); im.putpalette(sum(([i * 17] * 3 for i in range(16)), [])); os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path, bits=4)
    old = open(J('data/tilesets/primary/remaster_general/metatiles.bin'), 'rb').read()
    assert old == b''.join(struct.pack('<8H', *m[0]) for m in ts.meta[0]), 'the shared primary tileset would change'
    d = J('data/tilesets/secondary/remaster_woods'); os.makedirs(d + '/palettes', exist_ok=True); png(d + '/tiles.png', ts.tiles[1], 16)
    for i in range(16):
        c = PALS[i] if 6 <= i < 13 else [0] * 16
        open(f'{d}/palettes/{i:02d}.pal', 'w', newline='').write('\r\n'.join(['JASC-PAL', '0100', '16'] + [' '.join(map(str, rgb(np.array(q)))) for q in c]) + '\r\n')
    open(d + '/metatiles.bin', 'wb').write(b''.join(struct.pack('<8H', *m[0]) for m in ts.meta[1]))
    open(d + '/metatile_attributes.bin', 'wb').write(b''.join(struct.pack('<H', m[1] << 12 | m[2]) for m in ts.meta[1]))
    flags = np.zeros((H, W), int)
    for y in range(-OY, H - OY):
        for x in range(-OX, W - OX): flags[y + OY, x + OX] = 1 << 12 if (x, y) in water and (x, y) not in LILIES else 3 << 12 | ((x, y) in solid) << 10
    open(J('data/layouts/Route101/map.bin'), 'wb').write((grid | flags).astype('<u2').tobytes())
    open(J('data/layouts/Route101/border.bin'), 'wb').write(struct.pack('<4H', *[int(grid[y, x]) | 1 << 10 | 3 << 12 for y in (38, 39) for x in (0, 1)]))
    # The effect of stepping on it: Black 2's own four frames, at rest first. It hides the feet.
    f = [Image.open(BW + f'effects/hierba/001/kusaeff.{k}.png').convert('RGBA') for k in (4, 1, 2, 3, 4)]
    a = [np.array(i) for i in f]; ys, xs = np.where(a[0][..., 3] > 127); x0 = (xs.min() + xs.max() + 1) // 2 - 8; y0 = ys.max() + 1 - 16
    a = np.concatenate([q[y0:y0 + 16, x0:x0 + 16] for q in a], 1); v = np.where(a[..., 3] > 127, v555(a[..., :3]), T); c = [int(q) for q in np.unique(v) if q != T]; assert len(c) < 16
    px = np.zeros(v.shape, np.uint8)
    for k, q in enumerate(c): px[v == q] = k + 1
    im = Image.fromarray(px, 'P'); im.putpalette([int(q) for col in [hexv('#52b4ff')] + c + [0] * (15 - len(c)) for q in rgb(np.array(col))]); im.save(J('graphics/field_effects/pics/tall_grass_bw2.png'), bits=4)
    open(J('graphics/field_effects/palettes/tall_grass_bw2.pal'), 'w', newline='').write('\r\n'.join(['JASC-PAL', '0100', '16'] + [' '.join(map(str, rgb(np.array(q)))) for q in [0] + c + [0] * (15 - len(c))]) + '\r\n')
    print('written', W, H, 'secondary tiles', len(ts.tiles[1]))
