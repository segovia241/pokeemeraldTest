"""Sketch: the Pokedex's AREA page over the new region map (tools/kuronia/region_map), with three ways to mark where a species lives.
The routes come from src/data/wild_encounters.json, the squares from the region map layout, the caves from the map sections' places.
python3 tools/title_mock/dex_area_mock.py <real capture of the page, for its top bar> <out.png>"""
import sys, os, re, json, glob
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'tools/kuronia/region_map'); import hgss_map as H
X0, Y0 = 8, 16
LAY = [re.findall(r'MAPSEC_(\w+)', l) for l in open('src/data/region_map/region_map_layout.h').read().split('\n') if l.strip().startswith('{MAPSEC')][:15]
SEC = {s['id'][7:]: s for s in json.load(open('src/data/region_map/region_map_sections.json'))['map_sections'] if 'x' in s}
MAPS = {}
for p in glob.glob('data/maps/*/map.json'):
    m = json.load(open(p)); MAPS[m['id']] = m.get('region_map_section', '')[7:]
ENC = json.load(open('src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters']

def where(species):
    cells, spots = set(), set()
    for e in ENC:
        if not any(isinstance(v, dict) and any(m['species'] == species for m in v.get('mons', [])) for v in e.values()): continue
        s = MAPS.get(e['map'])
        c = {(x, y) for y in range(15) for x in range(28) if LAY[y][x] == s}
        if c and (e['map'].startswith('MAP_ROUTE') or e['map'].endswith(('_TOWN', '_CITY'))): cells |= c
        elif s in SEC: q = SEC[s]; spots.add((X0 + q['x'] * 8 + q['width'] * 4, Y0 + q['y'] * 8 + q['height'] * 4))
    return cells, spots

def glow(base, cells, spots):
    """1: today's mark, a pale block that breathes over the squares, and a pale tile over a cave"""
    o = Image.new('RGBA', base.size, 0); d = ImageDraw.Draw(o)
    for x, y in cells: d.rectangle((X0 + x * 8 - 2, Y0 + y * 8 - 2, X0 + x * 8 + 9, Y0 + y * 8 + 9), fill=(255, 250, 200, 90))
    for x, y in cells: d.rectangle((X0 + x * 8, Y0 + y * 8, X0 + x * 8 + 7, Y0 + y * 8 + 7), fill=(255, 250, 200, 150))
    for x, y in spots: d.rounded_rectangle((x - 5, y - 5, x + 4, y + 4), 2, fill=(255, 235, 235, 255), outline=(232, 64, 56, 255))
    return Image.alpha_composite(base, o)

def lit(base, cells, spots):
    """2: the road itself lights up: its squares in orange with a bright edge, and a red ring on a cave"""
    o = Image.new('RGBA', base.size, 0); d = ImageDraw.Draw(o)
    for x, y in cells: d.rectangle((X0 + x * 8 - 1, Y0 + y * 8 - 1, X0 + x * 8 + 8, Y0 + y * 8 + 8), fill=(255, 255, 255, 255))
    for x, y in cells: d.rectangle((X0 + x * 8, Y0 + y * 8, X0 + x * 8 + 7, Y0 + y * 8 + 7), fill=(255, 136, 24, 255))
    for x, y in cells: d.rectangle((X0 + x * 8 + 2, Y0 + y * 8 + 2, X0 + x * 8 + 5, Y0 + y * 8 + 5), fill=(255, 208, 64, 255))
    for x, y in spots: d.ellipse((x - 6, y - 6, x + 5, y + 5), outline=(255, 255, 255, 255), width=3); d.ellipse((x - 5, y - 5, x + 4, y + 4), outline=(232, 48, 40, 255), width=2)
    return Image.alpha_composite(base, o)

def focus(base, cells, spots):
    """3: the whole map goes dark and only the squares with the species stay lit; a cave is a lit circle"""
    m = Image.new('L', base.size, 120); d = ImageDraw.Draw(m)
    for x, y in cells: d.rectangle((X0 + x * 8 - 1, Y0 + y * 8 - 1, X0 + x * 8 + 8, Y0 + y * 8 + 8), fill=0)
    for x, y in spots: d.ellipse((x - 7, y - 7, x + 6, y + 6), fill=0)
    o = Image.new('RGBA', base.size, (8, 16, 48, 255)); o.putalpha(m); im = Image.alpha_composite(base, o); d = ImageDraw.Draw(im)
    for x, y in spots: d.ellipse((x - 7, y - 7, x + 6, y + 6), outline=(255, 232, 96, 255))
    return im

if __name__ == '__main__':
    bar = Image.open(sys.argv[1]).convert('RGBA').crop((0, 0, 240, 16))
    base = H.render('tools/kuronia/region_map/regions/hoenn').convert('RGBA'); base.alpha_composite(bar)
    rows = (('Zigzagoon', 'SPECIES_ZIGZAGOON'), ('Wingull', 'SPECIES_WINGULL'), ('Zubat', 'SPECIES_ZUBAT'))
    ways = (('1  Brillo, como hoy', glow), ('2  El camino se enciende', lit), ('3  Foco: lo demas se apaga', focus))
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
    S = Image.new('RGB', (3 * 490 + 10, 3 * 330 + 40), (28, 30, 40)); d = ImageDraw.Draw(S)
    for i, (t, fn) in enumerate(ways):
        d.text((10 + i * 490, 10), t, font=f, fill=(255, 255, 255))
        for j, (n, sp) in enumerate(rows):
            c, s = where(sp); S.paste(fn(base.copy(), c, s).convert('RGB').resize((480, 320), Image.NEAREST), (10 + i * 490, 40 + j * 330)); d.text((16 + i * 490, 40 + j * 330 + 298), n, font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    S.save(sys.argv[2]); print({n: [len(x) for x in where(sp)] for n, sp in rows})
