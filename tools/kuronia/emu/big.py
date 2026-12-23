import sys
from PIL import Image
ids=[int(x) for x in sys.argv[1:-1]]; ims=[Image.open('m4/u%02d.png'%i).convert('RGB') for i in ids]
w,h=ims[0].size; cols=min(3,len(ims)); rows=(len(ims)+cols-1)//cols; k=2 if w<=240 else 1
out=Image.new('RGB',(cols*(w*k+4)+4, rows*(h*k+4)+4),(20,20,20))
for i,im in enumerate(ims): out.paste(im.resize((w*k,h*k),Image.NEAREST),(4+(i%cols)*(w*k+4),4+(i//cols)*(h*k+4)))
out.save(sys.argv[-1]); print(w,h)
