# every map at every light of the day
import sys,subprocess; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/eventos']; sys.argv=['x']
import probar as P; from juego import *
from PIL import Image,ImageDraw,ImageFont
P.G=G=Juego(); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
S={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['arm-none-eabi-nm',RAIZ+'/pokeemerald.elf'],text=True).splitlines() if len(l.split())==3 and l.split()[2] in('gLocalTime','gTimeOfDay','sHoursOverride')}
H=[(6,0),(7,0),(8,0),(9,0),(12,0),(19,30),(20,30),(23,0)]; N=['Amanecer','Mañana','Mañana','Hacia el día','Día','Atardecer','Anocheciendo','Noche']
def hora(h,m):
    """the game's own clock says h:m"""
    G.e.emu_minute(0); G.run(200); d=lambda:(G.e.emu_r8(S['gLocalTime']+2)*60+G.e.emu_r8(S['gLocalTime']+3))
    return d()
L=[('Villa Raíz','LittlerootTown',17,13),('Ruta 101','Route101',19,13),('Pueblo Escaso','OldaleTown',21,16),('Ruta 102','Route102',26,14),('Ruta 103','Route103',24,18),('Centro','OldaleTown',25,23)] if not globals().get('LL') else LL
def hoja(fn,L=L,H=H,N=N,z=1.5):
    w,h=int(240*z),int(160*z); o=Image.new('RGB',(150+len(H)*(w+6),40+len(L)*(h+6)),'#14161c'); d=ImageDraw.Draw(o)
    for j,(hh,mm) in enumerate(H): d.text((154+j*(w+6),10),f'{N[j]}  {hh}:{mm:02d}',font=f,fill='#ffd24a')
    for i,(t,m,x,y) in enumerate(L):
        M=P.Mapa(m); x,y=min(M.libre,key=lambda q:abs(q[0]-x)+abs(q[1]-y)); d.text((6,60+i*(h+6)),t,font=f,fill='#7fe3b0')
        for j,(hh,mm) in enumerate(H):
            G.e.emu_minute(DES+hh*60+mm); P.pon(m,x,y,vs={P.REPEL:250},fs={0x4000:0}); G.run(260)
            if i==0: print((hh,mm),'juego',G.e.emu_r8(S['gLocalTime']+2),G.e.emu_r8(S['gLocalTime']+3),'franja',G.e.emu_r8(S['gTimeOfDay']))
            im=G.foto().convert('RGB'); o.paste(im.resize((w,h),0 if z==int(z) else Image.LANCZOS),(150+j*(w+6),36+i*(h+6))); CR[t,hh,mm]=im
    o.save(fn)
DES=300; CR={}
if __name__=='__main__':
    P.pon('Route101',19,13,vs={P.REPEL:250},fs={0x4000:0}); 
    G.e.emu_minute(12*60); P.pon('Route101',19,13,vs={P.REPEL:250},fs={0x4000:0}); G.run(200); a=G.e.emu_r8(S['gLocalTime']+2)*60+G.e.emu_r8(S['gLocalTime']+3); print('a las 12 el juego dice',a//60,a%60)
    hoja('/tmp/m/horas.png')
