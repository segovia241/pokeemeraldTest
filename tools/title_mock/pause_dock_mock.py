#!/usr/bin/env python3
"""Sketch of a second pause menu, from scratch: the team as a strip along the top, the options as a dock along the
foot, the map and the player free in between. Run from the project's root. A sketch only."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('m', 'tools/title_mock/pause_menu_mock.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D = 'tools/kuronia/tessera/menu_icons/'
OPTIONS = [('Pokédex', 'pokedex', 'Seen 212'), ('Pokémon', 'pokemon', '6 in team'), ('Bag', 'bag', '24 items'), ('PokéNav', 'town_map', ''), ('JOAQUIN', 'trainer_card', '8 badges')]
ACCENT = (60, 150, 230); PANEL = (16, 19, 30); CARD = (24, 28, 42); INK = (236, 240, 248); SOFT = (150, 160, 182); KEY = (60, 72, 100); GOLD = (250, 214, 90)
HP = {'g': ((0, 255, 74), (0, 139, 41)), 'y': ((246, 180, 0), (156, 98, 16)), 'r': ((255, 49, 65), (148, 32, 49))}
T = {'dragon': (112, 88, 216), 'electric': (248, 208, 48), 'ice': (150, 216, 216), 'psychic': (248, 88, 136), 'fairy': (232, 152, 176), 'water': (104, 144, 240),
     'fire': (240, 128, 48), 'flying': (168, 144, 240), 'normal': (168, 168, 120)}
TEAM = [('zekrom', 2, 70, 181, 231, None, 'dragon', 'electric'), ('kyurem', 0, 68, 258, 258, None, 'dragon', 'ice'), ('gardevoir', 1, 45, 20, 124, 'PAR', 'psychic', 'fairy'),
        ('mudkip', 0, 5, 6, 21, None, 'water', 'water'), ('charizard', 0, 100, 273, 273, None, 'fire', 'flying'), ('snorlax', 3, 33, 0, 149, 'FNT', 'normal', 'normal')]
STATE = {'PAR': (246, 180, 0), 'FNT': (148, 32, 49)}
BG = Image.fromarray((np.asarray(m.world()).astype(float) * 0.6).astype(np.uint8))      # the map stays lighter: less of it is covered

def keycap(im, d, x, y, label):
    w = m.width(label, 'small') + 5; d.rounded_rectangle((x, y, x + w, y + 9), 3, fill=KEY); m.text(im, x + 3, y - 3, label, 'small', (255, 255, 255)); return x + w + 2

def team_strip(im, d):
    d.rectangle((0, 0, 240, 33), fill=PANEL); d.line((0, 33, 240, 33), fill=ACCENT)
    for i, (name, pal, lv, hp, mx, state, t1, t2) in enumerate(TEAM):
        x = 1 + i * 40; w = 37
        d.rounded_rectangle((x, 2, x + w, 30), 4, fill=(40, 22, 28) if hp == 0 else CARD, outline=(130, 200, 255) if i == 0 else (60, 70, 96))
        d.line((x + 4, 2, x + w // 2, 2), fill=T[t1]); d.line((x + w // 2 + 1, 2, x + w - 4, 2), fill=T[t2])     # the types, as the card's top edge
        ic = m.mon_icon(name, pal)
        if hp == 0: a = np.asarray(ic).copy(); a[..., :3] = (a[..., :3] * 0.45).astype(np.uint8); ic = Image.fromarray(a)
        im.paste(ic, (x - 1, -4), ic)
        t = '%d' % lv; m.text(im, x + w - 2 - m.width(t), 0, t, 'small', GOLD)
        if state: sw = m.width(state); d.rounded_rectangle((x + w - sw - 4, 12, x + w - 1, 20), 2, fill=STATE[state]); m.text(im, x + w - sw - 2, 8, state, 'small', (255, 255, 255) if state == 'FNT' else (20, 16, 4))
        if hp:
            col, edge = HP['g' if hp * 2 > mx else 'y' if hp * 5 > mx else 'r']; bw = w - 6; f = max(1, bw * hp // mx)
            d.rectangle((x + 3, 25, x + 3 + bw, 27), fill=(6, 8, 12)); d.rectangle((x + 3, 25, x + 3 + f, 27), fill=edge); d.line((x + 3, 26, x + 3 + f, 26), fill=col)

def dock(im, d, sel):
    n = len(OPTIONS)
    d.rounded_rectangle((20, 104, 219, 143), 8, fill=PANEL, outline=(60, 70, 96))
    for i, (name, icon, info) in enumerate(OPTIONS):
        cx = 120 + (i - sel) * 34 + (10 if i > sel else -10 if i < sel else 0) + int((sel - (n - 1) / 2) * 34)     # the chosen one takes more room
        if i == sel:
            lw = m.width(name, 'small') + (m.width(info, 'small') + 5 if info else 0); half = max(24, lw // 2 + 5)
            left = min(max(cx - half, 22), 217 - 2 * half)
            d.rounded_rectangle((left, 98, left + 2 * half, 143), 6, fill=(26, 56, 92), outline=ACCENT)
            ic = Image.open(D + icon + '_selected.png').convert('RGBA').resize((48, 48), Image.NEAREST); im.paste(ic, (cx - 24, 82), ic)
            x2 = m.text(im, left + half - lw // 2, 129, name, 'small', (255, 255, 255))
            if info: m.text(im, x2 + 5, 129, info, 'small', (150, 200, 250))
        else:
            ic = Image.open(D + icon + '.png').convert('RGBA'); a = np.asarray(ic).copy(); a[..., 3] = (a[..., 3] * 0.8).astype(np.uint8); ic = Image.fromarray(a)
            im.paste(ic, (cx - 16, 108), ic)
    d.polygon([(12, 124), (17, 119), (17, 129)], fill=(120, 200, 255)); d.polygon([(227, 124), (222, 119), (222, 129)], fill=(120, 200, 255))

def foot(im, d):
    d.rectangle((0, 146, 240, 160), fill=PANEL); d.line((0, 146, 240, 146), fill=ACCENT)
    m.text(im, 5, 144, 'LITTLEROOT TOWN', 'small', INK)
    x = 122; x = keycap(im, d, x, 149, 'SEL'); x = m.text(im, x, 146, 'Save', 'small', SOFT) + 4
    x = keycap(im, d, x, 149, 'L'); x = m.text(im, x, 146, 'Opt.', 'small', SOFT) + 4
    x = keycap(im, d, x, 149, 'B'); m.text(im, x, 146, 'Close', 'small', SOFT)

def frame(sel):
    im = BG.copy(); d = ImageDraw.Draw(im); team_strip(im, d); dock(im, d, sel); foot(im, d)
    return Image.fromarray((np.asarray(im) >> 3 << 3).astype(np.uint8))

def main():
    a = frame(2).resize((720, 480), Image.NEAREST)
    out = Image.new('RGB', (720 + 8 + 240 + 16, 480 + 16), (18, 18, 22)); out.paste(a, (8, 8))
    for i, sel in enumerate((0, 4)): out.paste(frame(sel), (736, 8 + i * 168))
    out.save('previews/menu/menu_pausa_v2_dock.png')
    # beside the first design as it is in the game
    try:
        one = Image.open('/tmp/et/m3/u00.png').convert('RGB')
        both = Image.new('RGB', (720 * 2 + 24, 480 + 40), (18, 18, 22)); dd = ImageDraw.Draw(both)
        dd.text((8, 6), '1: ruleta + tarjetas (en el juego)', fill=(240, 240, 240)); dd.text((736, 6), '2: equipo arriba + barra de opciones abajo (boceto)', fill=(240, 240, 240))
        both.paste(one, (8, 28)); both.paste(a, (736, 28)); both.save('previews/menu/menu_pausa_comparacion.png')
    except FileNotFoundError:
        pass

if __name__ == '__main__':
    main()
