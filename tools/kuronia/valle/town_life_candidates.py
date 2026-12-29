"""Pieces for a town that feels lived in (Noom, 28 Dec 2026, on the first town's sixth sketch: "lo veo muerto, necesitamos mas tiles"). All from
the sheet Noom sent, Magiscarf's "Tileset ver.3" (tools/kuronia/tilesets/magiscarf/, CC BY-NC-SA 3.0, credited): numbered here so that he says
which ones go in (PASOS_MAPA_NUEVO.md, 'Tiles permitidos': a piece is shown first and not used until he approves it).
Writes previews/mapa/primer_pueblo_piezas_opciones.png. Boxes are in the sheet's cells of 16: column, row, columns, rows."""
from PIL import Image,ImageDraw,ImageFont
S=Image.open('/home/claude/pokeemeraldTest/tools/kuronia/tilesets/magiscarf/tileset_ver3.png').convert('RGBA')
C=[('Mesas, sillas y bancos',(110,66,9,10)),('Jardineras de flores',(100,66,4,8)),('Jardineras: nevada, brotes, tierra',(100,77,4,8)),('Macizos de flores',(106,66,4,8)),('Carteles verdes',(103,75,8,3)),('Girasoles',(103,77,8,6)),
   ('Faroles de piedra y macetas',(114,77,5,4)),('Roca nevada y enredadera',(111,77,3,4)),('Hojas, calabazas, espantapájaros',(111,81,8,4)),('Hornos de piedra',(110,85,8,6)),('Cajas',(112,90,7,7)),('Barriles',(110,90,2,7)),
   ('Leña',(106,91,4,7)),('Tendederos',(106,97,13,4)),('Arcos con flores',(90,86,15,6)),('Cercas y portón',(90,92,15,6)),('Rocas con musgo y nieve',(90,66,10,6)),('Setas y matas',(103,83,6,3))]
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); K=2; cols=3; cw=520; rows=[]; x=y=0; hmax=0; o=Image.new('RGB',(cols*cw,4000),'#3a4a40'); d=ImageDraw.Draw(o)
for i,(t,(c,r,w,h)) in enumerate(C):
    if i%cols==0 and i: y+=hmax+44; hmax=0
    X=i%cols*cw+10; im=S.crop((c*16,r*16,(c+w)*16,(r+h)*16)).resize((w*16*K,h*16*K),0); d.text((X,y+6),f'{i+1}. {t}',font=f(18),fill='#ffd24a'); o.paste(im,(X,y+32),im); hmax=max(hmax,h*16*K)
o.crop((0,0,cols*cw,y+hmax+50)).save('/home/claude/pokeemeraldTest/previews/mapa/primer_pueblo_piezas_opciones.png')
