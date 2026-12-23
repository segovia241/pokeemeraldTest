import sys
from PIL import Image
a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
ims = [Image.open('m4/u%02d.png' % i).resize((360, 240), Image.NEAREST) for i in range(a, b + 1)]
rows = (len(ims) + 2) // 3
sheet = Image.new('RGB', (360 * 3 + 8, 244 * rows), (40, 40, 40))
for i, im in enumerate(ims): sheet.paste(im, ((i % 3) * 364, (i // 3) * 244))
sheet.save(out)
