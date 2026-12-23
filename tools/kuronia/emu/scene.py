# escena.py IN OUT x y gender [v:var=val | f:flag=0/1 ...] : continue in Littleroot at (x, y) with that story state
import struct,sys
d=bytearray(open(sys.argv[1],'rb').read()); x,y,g=map(int,sys.argv[3:6]); best={}
for i in range(28):
    s=i*4096
    if d[s+0xff8:s+0xffc]!=b'\x25\x20\x01\x08': continue
    id_=struct.unpack_from('<H',d,s+0xff4)[0]; c=struct.unpack_from('<I',d,s+0xffc)[0]
    if id_ not in best or c>best[id_][0]: best[id_]=(c,s)
def cs(s,n): t=sum(struct.unpack_from('<%dI'%(n//4),d,s))&0xffffffff; return ((t>>16)+t)&0xffff
size={}
for k,(c,s) in best.items():
    ck=struct.unpack_from('<H',d,s+0xff6)[0]; size[k]=[n for n in range(3968,0,-4) if cs(s,n)==ck][0]
FL,VA=4720,5020
def at(o): return best[1+o//3968][1]+o%3968
d[best[0][1]+8]=g; d[best[0][1]+9]|=1; struct.pack_into('<bbbxhh',d,at(0xc),int(__import__('os').environ.get('GRUPO','0')),int(__import__('os').environ.get('MAPA','9')),-1,x,y)
for a in sys.argv[6:]:
    k,r=a.split(':'); i,v=map(int,r.split('='))
    if k=='v': struct.pack_into('<H',d,at(VA+2*i),v)
    else: q=at(FL+i//8); d[q]=d[q]&~(1<<i%8)|(v<<i%8)
for k,(c,s) in best.items(): struct.pack_into('<H',d,s+0xff6,cs(s,max(size[k],0) if k in(0,) else 3968 if k<4 else size[k]))
open(sys.argv[2],'wb').write(d)
