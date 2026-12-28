"""Sheet of the new battle backgrounds, with the real sprites and boxes of the ROM over them (cl_*.png, taken with a clear background)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI]; RAIZ = os.path.normpath(AQUI + '/../../..'); os.chdir(RAIZ)
from fondos import *
from PIL import ImageDraw, ImageFont
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22); capa = lambda n: Image.open(f'{AQUI}/cl_{n}.png')
def escena(f, c): im = Image.new('RGBA', (240, 160), (24, 24, 24, 255)); im.paste(f, (0, 0)); im.alpha_composite(capa(c)); return im.convert('RGB')
def hoja(L, cols, f):
    W, H = 480, 320; S_ = Image.new('RGB', (cols * (W + 16) + 16, -(-len(L) // cols) * (H + 52) + 12), (24, 26, 34)); d = ImageDraw.Draw(S_)
    for i, (t, im) in enumerate(L): x, y = 16 + i % cols * (W + 16), 44 + i // cols * (H + 52); d.text((x, y - 32), t, (255, 255, 255), F); S_.paste(im.resize((W, H), 0), (x, y))
    S_.save(f)
if __name__ == '__main__':
    L = []
    for t, n, b, h, hb, c in (('Hierba · día', 'campo', 'hierba', 0, None, 'combate'), ('Hierba · tarde', 'campo', 'hierba', 1, None, 'combate'), ('Hierba · noche', 'campo', 'hierba', 2, None, 'combate'), ('Camino (entrenador)', 'campo', 'camino', 0, None, 'entrenador'), ('Bosque', 'bosque', 'hierba', 0, None, 'salvaje'), ('Mar', 'mar', 'agua', 0, None, 'combate'),
                              ('Playa', 'mar', 'arena', 0, None, 'entrenador'), ('Ciudad', 'ciudad', 'camino', 0, None, 'entrenador'), ('Montaña', 'roca', 'rocas', 0, None, 'salvaje'), ('Nieve', 'nieve', 'nieve', 0, None, 'combate'), ('Cueva', 'cueva', 'cueva', 0, 0, 'salvaje'), ('Interior', 'interior', 'cueva', 0, 1, 'entrenador')):
        f, e = fondo(n, b, h, hb); print(t, round(float(e), 2)); L.append((t, escena(f, c)))
    hoja(L, 2, 'previews/batalla/fondos_nuevos_boceto.png')
