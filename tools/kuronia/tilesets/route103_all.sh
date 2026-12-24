set -e; cd /tmp/kt; export UMB
rm -f arb_O2.json; python3 c_103.py --arboles >/dev/null; python3 c_oldale_norte.py >/dev/null; python3 c_103.py | cut -c1-200; python3 c_oldale_norte.py | tail -5; python3 union103.py | tail -2; UMB=18 python3 c_oldale2_tiles.py | tail -3 | cut -c1-120; python3 c_103_tiles.py | tail -4 | cut -c1-120
python3 -c "
from PIL import Image
b=Image.open('/tmp/ref/t_N.png').convert('RGB'); o=Image.open('/tmp/ref/t_O2.png').convert('RGB'); w=Image.new('RGB',(b.width,b.height+o.height)); w.paste(b,(0,0)); w.paste(o,(-96,b.height)); z=Image.new('RGB',(1120,1330)); z.paste(w.crop((60,180,560,b.height+160)).resize((1000,856),0),(0,0)); z.paste(b.crop((b.width-560,180,b.width,410)).resize((1120,460),0),(0,866)); z.save('/tmp/ref/z.png')"
