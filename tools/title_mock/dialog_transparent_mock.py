"""The message box, black and see-through, over real captures: a band from y = 116 to 159 with a white line on its third row and another on the third from the end."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..'); D = 'tools/title_mock/dialog_captures/'
def banda(n, a):
    m, t = (np.array(Image.open(f'{D}{n}_{k}.png').convert('RGB')).astype(int) for k in 'ab'); o = t.copy(); z = m[116:]; o[116:] = z * (1 - a)
    f = np.abs(t[120:158] - t[125, 3]).sum(2) > 24; f[:, :8] = f[:, 232:] = False; o[120:158][f] = t[120:158][f]; o[[118, 157]] = 255; return Image.fromarray(o.clip(0, 255).astype(np.uint8))
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22); L = [('Ahora', Image.open(D + '0_b.png').convert('RGB')), ('1 · Negro al 50 %', banda(0, .5)), ('1 · sobre hierba', banda(1, .5)), ('2 · Negro al 70 %', banda(0, .7))]
S = Image.new('RGB', (1008, 2 * 372 + 12), (24, 26, 34)); d = ImageDraw.Draw(S)
for i, (t, m) in enumerate(L): x, y = 16 + i % 2 * 496, 44 + i // 2 * 372; d.text((x, y - 32), t, (255, 255, 255), F); S.paste(m.resize((480, 320), 0), (x, y))
S.save('previews/menu/dialogo_transparente_boceto.png')
