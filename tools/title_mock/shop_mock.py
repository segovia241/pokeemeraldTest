#!/usr/bin/env python3
"""Six shops to choose from, previews/menu/tienda_opciones_boceto.png: a row each, its list and its "how many". The first is Tessera's
(addons/tessera_pokebw2/shop, Black 2's own), whose idea of staying in the shop the second keeps with our pieces. Run from the root.
/tmp/mart.png is a photo of Oldale's shop from the ROM (juego.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_kit import *
G = [('Poké Ball', 200, 'poke_ball', None, 0, ('Sirve para atrapar', 'Pokémon salvajes.')), ('Poción', 200, 'potion', None, 3, ('Restaura 20 PS', 'a un Pokémon.')), ('Antídoto', 200, 'antidote', None, 1, ('Cura el veneno.',)), ('Antiparalizador', 200, 'paralyze_heal', None, 0, ('Cura la parálisis.',)), ('Despertar', 200, 'awakening', None, 2, ('Despierta a un', 'Pokémon dormido.')), ('Repelente', 400, 'repel', None, 0, ('Ahuyenta Pokémon', 'débiles 100 pasos.')), ('Cuerda Huida', 1000, 'escape_rope', None, 0, ('Para salir de', 'una cueva.'))]
def pic(i, big=1):
    n, _, a, p_, _, _ = G[i]
    for q in ((a, p_ or a), ('status_heal', a), ('medicine', a), ('antidote', a)):
        try: im = item(*q); break
        except FileNotFoundError: continue
    im = im.crop(im.getbbox()); return im.resize((im.width * big, im.height * big), 0)
def put(im, g, cx, base): im.alpha_composite(g, (cx - g.width // 2, base - g.height))
def mart(): return Image.open('/tmp/mart.png').convert('RGBA')
def updown(im, x, y0, y1, col): d = ImageDraw.Draw(im); d.polygon([(x, y0), (x - 5, y0 + 5), (x + 5, y0 + 5)], fill=col); d.polygon([(x, y1), (x - 5, y1 - 5), (x + 5, y1 - 5)], fill=col)
def leftright(im, x0, x1, y, col): d = ImageDraw.Draw(im); d.polygon([(x0, y), (x0 + 5, y - 5), (x0 + 5, y + 5)], fill=col); d.polygon([(x1, y), (x1 - 5, y - 5), (x1 - 5, y + 5)], fill=col)
def slant(im, x0, y0, x1, y1, k=8, fill=BACK, edge=LINE): d = ImageDraw.Draw(im); q = [(x0 + k, y0), (x1, y0), (x1 - k, y1), (x0, y1)]; d.polygon([(a + 2, b_ + 2) for a, b_ in q], fill=(4, 6, 10)); d.polygon(q, fill=fill); d.line(q + [q[0]], fill=edge)

def uno(q):     # Tessera's, to its measures: 256x192 there, 240x160 here
    im = mart(); d = ImageDraw.Draw(im); P, PE, L, LE = (88, 88, 112), (48, 136, 208), (200, 238, 255), (64, 152, 224); D = (64, 64, 72)
    def word(x, y, w, at='l'): n = m.width(w); x = x if at == 'l' else x - n; m.text(im, x, y, w, 'small', D, (184, 190, 194))
    d.rectangle((2, 2, 80, 32), fill=PE); d.rectangle((4, 4, 78, 30), fill=P); t(im, 9, 3, 'Dinero'); t(im, 74, 16, '3000', at='r'); d.rectangle((86, 2, 237, 109), fill=LE); d.rectangle((88, 4, 235, 107), fill=L)
    for i, g in enumerate(G + [('Salir', None)]):
        y = 4 + i * 13; d.line((88, y + 12, 235, y + 12), fill=(150, 208, 240)); word(94, y - 2, g[0]); g[1] and word(230, y - 2, str(g[1]), 'r')
    d.rectangle((88, 17, 235, 29), outline=(248, 160, 48)); d.rectangle((89, 18, 234, 28), outline=(248, 160, 48)); d.rectangle((0, 112, 239, 159), fill=P); d.line((0, 112, 239, 112), fill=PE, width=2); put(im, pic(1), 22, 142); t(im, 6, 143, 'Tienes 3'); t(im, 58, 118, 'Restaura 20 PS a un Pokémon.')
    if q: d.rectangle((150, 84, 237, 109), fill=LE); d.rectangle((152, 86, 235, 107), fill=L); word(158, 90, 'x 05'); word(230, 90, '1000', 'r')
    return im
def dos(q):     # the same idea, our pieces
    im = b.backdrop(); im.paste(mart().crop((95, 0, 199, 108)), (136, 0)); d = ImageDraw.Draw(im); d.line((135, 0, 135, 108), fill=LINE); slant(im, 166, 4, 236, 21); d = ImageDraw.Draw(im); d.ellipse((178, 8, 186, 16), outline=YEL); d.line((182, 10, 182, 14), fill=YEL); t(im, 226, 5, '3000', at='r'); panel(im, 3, 4, 132, 104)
    for i, g in enumerate(G): y = 7 + i * 13 + (0 if i else 0); row(im, 6, 125, y, i == 1); t(im, 20, y - 2, g[0], W if i == 1 else b.T['ink']); t(im, 118, y - 2, str(g[1]), W if i == 1 else YEL, at='r')
    scroll(im, 127, 8, 100, .85); d = ImageDraw.Draw(im); d.rectangle((0, 108, 239, 143), fill=(14, 18, 30)); d.line((0, 108, 239, 108), fill=LINE); stand(im, 6, 125); put(im, pic(1), 21, 135); t(im, 46, 109, 'Poción', f='normal'); t(im, 46, 126, 'Restaura 20 PS a un Pokémon.', SOFT); t(im, 234, 111, 'Tienes x3', SOFT, at='r'); bar(im)
    if q: im = dim(im, 0, 108); panel(im, 150, 60, 236, 104); updown(im, 172, 64, 100, b.EDGE_ON); t(im, 172, 74, 'x05', f='normal', at='c'); t(im, 229, 66, 'Total', SOFT, at='r'); t(im, 229, 82, '1000', YEL, 'normal', 'r'); bar(im, left='¿Cuántas?')
    return im
def tres(q):    # shelves: everything at a glance
    im = b.backdrop(); d = ImageDraw.Draw(im); d.rectangle((0, 0, 239, 15), fill=(8, 10, 18)); d.line((0, 15, 239, 15), fill=LINE); t(im, 6, 0, 'Tienda'); t(im, 234, 0, 'Pueblo Escaso', SOFT, at='r')
    for r in range(2):
        d = ImageDraw.Draw(im); d.rectangle((4, 52 + r * 43, 235, 56 + r * 43), fill=(70, 92, 134)); d.line((4, 52 + r * 43, 235, 52 + r * 43), fill=(150, 190, 236)); d.rectangle((4, 57 + r * 43, 235, 58 + r * 43), fill=(6, 8, 14))
        for k in range(4):
            i = r * 4 + k; x = 6 + k * 58
            if i >= len(G): continue
            d = ImageDraw.Draw(im); on = i == 1
            if on: d.rounded_rectangle((x, 19 + r * 43, x + 53, 51 + r * 43), 4, fill=(8, 90, 140), outline=W)
            put(im, pic(i), x + 27, 51 + r * 43); w = m.width(str(G[i][1])) + 8; d = ImageDraw.Draw(im); d.rounded_rectangle((x + 27 - w // 2, 49 + r * 43, x + 27 + w // 2, 60 + r * 43), 3, fill=W if on else (18, 24, 40), outline=(150, 190, 236)); m.text(im, x + 28 - w // 2 + 3, 47 + r * 43, str(G[i][1]), 'small', (8, 60, 110) if on else YEL, None if False else ((190, 210, 230) if on else INK))
    panel(im, 4, 106, 235, 141); t(im, 12, 107, 'Poción', f='normal'); t(im, 12, 124, 'Restaura 20 PS a un Pokémon.', SOFT); t(im, 227, 109, 'Tienes x3', SOFT, at='r'); bar(im); money(im, 3000, 178)
    if q: im = dim(im, 0, 106); panel(im, 4, 106, 235, 141); put(im, pic(1), 24, 138); leftright(im, 48, 108, 124, b.EDGE_ON); t(im, 78, 115, 'x05', f='normal', at='c'); t(im, 124, 116, 'Total', SOFT); t(im, 226, 115, '1000', YEL, 'normal', 'r'); bar(im, left='¿Cuántas?')
    return im
def cuatro(q):  # the pause menu's carousel: one thing, large
    im = b.backdrop(); d = ImageDraw.Draw(im); d.polygon([(82, 0), (196, 0), (158, 143), (44, 143)], fill=(24, 58, 104)); d.line((82, 0, 44, 143), fill=LINE); d.line((196, 0, 158, 143), fill=LINE); t(im, 6, 3, 'Tienda', f='normal'); t(im, 234, 4, '2/7', SOFT, at='r')
    for i, x in ((0, 34), (2, 206)): g = pic(i, 1); a = np.array(g); a[..., :3] = a[..., :3] * .65; put(im, Image.fromarray(a.astype(np.uint8)), x, 78); t(im, x, 82, G[i][0], SOFT, at='c'); t(im, x, 94, str(G[i][1]), (170, 146, 70), at='c')
    d = ImageDraw.Draw(im); d.ellipse((84, 66, 156, 82), fill=(14, 36, 70), outline=b.EDGE_ON); put(im, pic(1, 2), 120, 76); leftright(im, 66, 174, 50, W); t(im, 120, 84, 'Poción', f='normal', at='c'); t(im, 120, 100, '200', YEL, 'normal', 'c'); d = ImageDraw.Draw(im); d.rectangle((0, 119, 239, 143), fill=(12, 16, 28)); d.line((0, 119, 239, 119), fill=(44, 60, 92)); t(im, 8, 123, 'Restaura 20 PS a un Pokémon.', SOFT); t(im, 232, 123, 'Tienes x3', at='r'); bar(im); money(im, 3000, 178)
    if q: d = ImageDraw.Draw(im); d.polygon([(82, 0), (196, 0), (165, 118), (51, 118)], fill=(24, 58, 104)); d.line((82, 0, 51, 118), fill=LINE); d.line((196, 0, 165, 118), fill=LINE); im = dim(im); button(im, 72, 40, 96, 24, '', True); updown(im, 120, 30, 74, b.EDGE_ON); t(im, 120, 44, 'x05', f='normal', at='c'); t(im, 120, 84, 'Total 1000', YEL, 'normal', 'c'); put(im, pic(1), 90, 62); bar(im, left='¿Cuántas?')
    return im
def cinco(q):   # leaning split: who sells on one side, what on the other
    im = Image.new('RGBA', (240, 160), (14, 18, 32, 255)); g = mart().crop((97, 14, 157, 62)); g = g.resize((180, 144), 0); mask = Image.new('L', (240, 160), 0); ImageDraw.Draw(mask).polygon([(0, 0), (112, 0), (74, 143), (0, 143)], fill=255); l = Image.new('RGBA', (240, 160)); l.alpha_composite(g, (0, 0)); im.paste(l, (0, 0), mask); d = ImageDraw.Draw(im); d.line((112, 0, 74, 143), fill=W, width=2); d.line((116, 0, 78, 143), fill=LINE, width=2)
    for i, g in enumerate(G):
        y = 6 + i * 15; x = 121 - round((y + 6) * 38 / 143); on = i == 1; d = ImageDraw.Draw(im); P = [(x + 4, y), (236, y), (232, y + 13), (x, y + 13)]; d.polygon(P, fill=(8, 90, 140) if on else (24, 30, 50)); on and d.line(P + [P[0]], fill=W); t(im, x + 10, y - 1, g[0], W if on else b.T['ink']); t(im, 226, y - 1, str(g[1]), W if on else YEL, at='r')
    d = ImageDraw.Draw(im); P = [(91, 113), (236, 113), (236, 141), (84, 141)]; d.polygon(P, fill=BACK); d.line(P + [P[0]], fill=(64, 84, 122)); put(im, pic(1), 106, 139); t(im, 122, 113, 'Restaura 20 PS'); t(im, 122, 126, 'a un Pokémon.', SOFT); t(im, 232, 126, 'x3', at='r'); bar(im); money(im, 3000, 178)
    if q: im = dim(im); slant(im, 128, 48, 232, 96, 12); updown(im, 162, 54, 90, b.EDGE_ON); t(im, 162, 64, 'x05', f='normal', at='c'); t(im, 216, 54, 'Total', SOFT, at='r'); t(im, 214, 70, '1000', YEL, 'normal', 'r'); bar(im, left='¿Cuántas?')
    return im
def seis(q):    # a basket: several things, one payment
    im = backdrop('bag', 'Tienda'); C = {0: 5, 1: 3} if q else {}; k = 1; panel(im, 5, 32, 158, 140); d = ImageDraw.Draw(im)
    for i, g in enumerate(G):
        y = 35 + i * 15; row(im, 8, 155, y, i == k, 13); t(im, 22, y - 1, g[0], W if i == k else b.T['ink']); t(im, 118, y - 1, str(g[1]), W if i == k else YEL, at='r'); n = C.get(i, 0)
        if i == k: leftright(im, 123, 149, y + 6, W); t(im, 136, y - 1, str(n), at='c')
        elif n: t(im, 136, y - 1, str(n), (130, 240, 170), at='c')
    panel(im, 162, 32, 235, 140, 17); t(im, 199, 34, 'Cesta', at='c')
    if q:
        for j, (i, n) in enumerate(C.items()): put(im, pic(i), 178, 78 + j * 29); t(im, 228, 60 + j * 29, f'x{n}', f='normal', at='r')
        d = ImageDraw.Draw(im); d.line((168, 113, 229, 113), fill=EDGE_); t(im, 168, 114, 'Total', SOFT); t(im, 229, 125, '1600', YEL, at='r')
    else: t(im, 199, 72, 'Vacía', SOFT, at='c'); t(im, 168, 114, 'Total', SOFT); t(im, 229, 125, '0', YEL, at='r')
    bar(im, [('A', 'Pagar'), ('B', 'Atrás')] if q else [('B', 'Atrás')]); d = ImageDraw.Draw(im); t(im, 17, 146, '3000'); d.ellipse((5, 148, 13, 156), outline=YEL); d.line((9, 150, 9, 154), fill=YEL); return im
EDGE_ = (64, 74, 100)
L = []
for i, (f, n) in enumerate(((uno, 'Como Tessera (Blanco y Negro 2)'), (dos, 'Sobre el mapa, con nuestro estilo'), (tres, 'Estantería'), (cuatro, 'Carrusel, como la pausa'), (cinco, 'Mitad mostrador, mitad lista'), (seis, 'Cesta: varias cosas y un solo pago'))): L += [(f'{i + 1}. {n}', f(0)), ('     cuántas' if i < 5 else '     con cosas dentro', f(1))]
sheet('tienda_opciones', L)
if MISSING: print(MISSING)
