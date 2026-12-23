#!/usr/bin/env python3
"""Sketch of the options menu in the party menu's and the summary's look: a head, one plate per option with its
choices at the right (the chosen one lit), the chosen option's plate bright with arrows at its value, a line
saying what it does, and the foot. Options: the game's own six, and the language. Run from the project's root."""
import importlib.util
import numpy as np
from PIL import Image, ImageDraw
spec = importlib.util.spec_from_file_location('s', 'tools/title_mock/summary_mock.py'); sm = importlib.util.module_from_spec(spec); spec.loader.exec_module(sm)
m = sm.m; p = sm.p; dg = sm.dg; mix = sm.mix
DARK = (8, 10, 18); GROUND = (10, 14, 24); WHITE = (255, 255, 255); INK = (0, 16, 32); BLUE = (60, 150, 230); SOFT = (150, 160, 184)
ROWS = [('Text Speed', ['Slow', 'Mid', 'Fast'], 1, 'How fast the letters of a message appear.'),
        ('Battle Scene', ['On', 'Off'], 0, 'Whether the moves show their animations.'),
        ('Battle Style', ['Shift', 'Set'], 0, 'Shift lets you change Pokémon after a foe faints.'),
        ('Sound', ['Mono', 'Stereo'], 1, 'How the music and sounds are played.'),
        ('Button Mode', ['Normal', 'LR', 'L=A'], 0, 'What the L and R buttons do.'),
        ('Frame', ['Type 1'], 0, 'The frame around the message boxes.'),
        ('Language', ['English', 'Español'], 1, 'The language of the menus.')]

def screen(chosen):
    im = Image.new('RGBA', (240, 160), DARK + (255,)); d = ImageDraw.Draw(im); top, foot = 16, 144
    rect = [(0, top), (240, top), (240, foot), (0, foot)]; band = lambda t0, t1: dg.clip(dg.clip(rect, 1, 2, t0 + 2 * top, False), 1, 2, t1 + 2 * top, True)
    c = mix(DARK, BLUE, 0.2)
    d.polygon(band(-10, 600), fill=c); d.polygon(band(150, 600), fill=mix(c, DARK, 0.3)); dg.dither(im, band(130, 150), mix(c, DARK, 0.3)); d = ImageDraw.Draw(im)
    d.polygon(band(330, 600), fill=mix(DARK, BLUE, 0.34)); d.polygon(band(322, 331), fill=(4, 6, 10)); d.polygon(band(326, 328), fill=(40, 58, 86))
    # the head
    d.rectangle((0, 0, 239, top - 1), fill=DARK); d.line((0, top - 1, 239, top - 1), fill=BLUE)
    poly = [(12, 1), (76, 1), (70, 12), (6, 12)]; d.polygon(poly, fill=mix(DARK, BLUE, 0.75)); d.line(poly + [poly[0]], fill=(232, 255, 255))
    m.text(im, 41 - m.width('OPTIONS', 'small') // 2, 0, 'OPTIONS', 'small', WHITE, INK)
    # one plate per option
    for i, (name, choices, value, hint) in enumerate(ROWS):
        y = top + 2 + i * 15; on = i == chosen; d = ImageDraw.Draw(im); x = 4; w = 232; shape = p.octagon(x, y, w, 14, 4)
        d.polygon(p.octagon(x + 1, y + 2, w, 14, 4), fill=(2, 4, 8)); d.polygon(shape, fill=mix(GROUND, BLUE, 0.4) if on else GROUND)
        d.polygon([(x + 96, y + 1), (x + w - 2, y + 1), (x + w - 2, y + 12), (x + 90, y + 12)], fill=mix(GROUND, BLUE, 0.2) if on else (14, 19, 32))
        d.line(shape + [shape[0]], fill=(232, 255, 255) if on else (40, 58, 86))
        m.text(im, x + 8, y, name, 'small', WHITE if on else (200, 208, 224), INK)
        cx = x + 104
        for j, ch in enumerate(choices):
            lit = j == value; cw = m.width(ch, 'small'); d = ImageDraw.Draw(im)
            if lit:
                pill = p.octagon(cx - 4, y + 2, cw + 8, 10, 2); d.polygon(pill, fill=BLUE if on else (30, 80, 130)); d.line(pill + [pill[0]], fill=(200, 240, 255) if on else (60, 120, 170))
            m.text(im, cx, y, ch, 'small', WHITE if lit else SOFT, INK if lit else None); cx += cw + 14
        if on:
            d = ImageDraw.Draw(im); d.polygon([(x + 98, y + 6), (x + 101, y + 3), (x + 101, y + 9)], fill=WHITE); d.polygon([(x + w - 5, y + 6), (x + w - 8, y + 3), (x + w - 8, y + 9)], fill=WHITE)
    # what the chosen one does
    d = ImageDraw.Draw(im); y = top + 2 + len(ROWS) * 15 + 1; shape = p.octagon(4, y, 232, 14, 3); d.polygon(shape, fill=GROUND); d.line(shape + [shape[0]], fill=BLUE)
    m.text(im, 10, y, ROWS[chosen][3], 'small', (220, 228, 240), INK)
    # the foot
    d = ImageDraw.Draw(im); d.rectangle((0, foot, 239, 159), fill=DARK); d.line((0, foot, 239, foot), fill=BLUE)
    d.polygon([(0, foot + 1), (12, foot + 1), (5, 159), (0, 159)], fill=BLUE); d.polygon([(15, foot + 1), (18, foot + 1), (11, 159), (8, 159)], fill=(30, 80, 130)); x = 24
    for key, what in (('U/D', 'Option'), ('L/R', 'Change'), ('B', 'Save and leave')):
        w = m.width(key, 'small') + 6; d = ImageDraw.Draw(im); shape = p.octagon(x, foot + 3, w, 11, 2); d.polygon(shape, fill=(0, 40, 64)); d.line(shape + [shape[0]], fill=(72, 216, 240))
        m.text(im, x + 3, foot + 1, key, 'small', WHITE, INK); m.text(im, x + w + 3, foot + 1, what, 'small', (220, 228, 240), INK); x += w + m.width(what, 'small') + 10
    return Image.fromarray((np.asarray(im.convert('RGB')) >> 3 << 3).astype(np.uint8))

if __name__ == '__main__':
    sheet = Image.new('RGB', (2 * 484 + 4, 324 + 4), (30, 30, 30))
    for i, ch in enumerate((0, 6)): sheet.paste(screen(ch).resize((480, 320), Image.NEAREST), (4 + i * 484, 4))
    sheet.save('previews/menu/opciones_boceto.png')
