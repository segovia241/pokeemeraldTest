"""Read a Tessera/Godot 4 map scene (.tscn) and its TileSet, and render layers."""
import re, base64, struct, sys, os
from PIL import Image

def read_layers(tscn_path):
    text = open(tscn_path, encoding='utf-8').read()
    layers = {}
    for m in re.finditer(r'\[node name="([^"]+)" type="TileMapLayer"[^\]]*\]\n(.*?)(?=\n\[|\Z)', text, re.S):
        name, body = m.group(1), m.group(2)
        d = re.search(r'tile_map_data = PackedByteArray\("([^"]*)"\)', body)
        cells = {}
        if d:
            raw = base64.b64decode(d.group(1))
            for i in range(2, len(raw) - 11, 12):
                x, y, src, ax, ay, alt = struct.unpack_from('<hhHHHH', raw, i)
                cells[(x, y)] = (src, ax, ay, alt)
        layers[name] = cells
    return layers

def read_tileset_sources(tres_path):
    """source id -> atlas file name (basename)"""
    text = open(tres_path, encoding='utf-8').read()
    ext = dict((i, os.path.basename(p)) for p, i in re.findall(r'\[ext_resource type="Texture2D" path="([^"]+)" id="([^"]+)"\]', text))
    sub = {}
    for m in re.finditer(r'\[sub_resource type="TileSetAtlasSource" id="([^"]+)"\]\ntexture = ExtResource\("([^"]+)"\)', text):
        sub[m.group(1)] = ext[m.group(2)]
    return dict((int(n), sub[s]) for n, s in re.findall(r'sources/(\d+) = SubResource\("([^"]+)"\)', text))

def render(layers, names, sources, atlas_dir, w, h, T=16):
    img = Image.new('RGBA', (w * T, h * T), (0, 0, 0, 0))
    cache = {}
    for n in names:
        for (x, y), (src, ax, ay, alt) in layers.get(n, {}).items():
            if not (0 <= x < w and 0 <= y < h): continue
            f = sources[src]
            if f not in cache: cache[f] = Image.open(os.path.join(atlas_dir, f)).convert('RGBA')
            tile = cache[f].crop((ax * T, ay * T, ax * T + T, ay * T + T))
            if alt & 0x1000: tile = tile.transpose(Image.FLIP_LEFT_RIGHT)   # Godot's TRANSFORM_FLIP_H
            img.alpha_composite(tile, (x * T, y * T))
    return img
