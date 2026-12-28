"""Noom's choice: the greens of palette 13 (lawn, tall grass, trees) and everything else as it was. Beside the maps of now."""
import nature_palettes_sketch_2 as M, nature_palettes_sketch as N; from PIL import Image,ImageDraw,ImageFont
V={k:v for k,v in next(v for t,v in M.P.items() if t.startswith('13')).items() if k in('cesped','alta','claro','oscuro')}
CE0,NAT0=set(N.CE),set(N.NAT)
def pinta(n): N.CE=set(CE0); N.NAT=set(NAT0); return M.cambia(Image.open(N.R_+f'previews/mapa/album/{n}.png').convert('RGB'),V)
if __name__=='__main__':
    ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24); L=[('Ruta 102','ruta102',(15,5,41,21),[('nate',0,24,12),('youngster',-2,33,10),('bug_catcher',0,18,10)]),('Ciudad Petalia','petalia',(12,1,38,17),[('nate',0,22,13),('woman_4',0,27,14)]),('Ruta 104','ruta104',(10,58,36,74),[('nate',0,23,61),('boy_1',0,27,73)]),('Villa Raíz','villa_raiz',(5,9,31,25),[('nate',0,16,13)])]
    w,h=26*32,16*32; o=Image.new('RGB',(2*w+10,len(L)*(h+42)),(22,26,36)); d=ImageDraw.Draw(o)
    for i,(t,n,c,q) in enumerate(L):
        for j,(e,im) in enumerate((('ahora',Image.open(N.R_+f'previews/mapa/album/{n}.png').convert('RGB')),('verdes de la 13',pinta(n)))):
            x,y=j*(w+10),i*(h+42); d.text((x+8,y+7),f'{t} · {e}',font=ft,fill=(250,240,200)); o.paste(N.gente(im,q).crop([v*16 for v in c]).resize((w,h),0),(x,y+42))
    o.save(N.R_+'previews/mapa/paleta_verdes_13.png'); print(o.size)
