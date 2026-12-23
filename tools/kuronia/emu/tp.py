# tp.py IN.sav OUT.sav group map x y : continue the save at that place (uses the game's own "continue warp")
import struct,sys
d=bytearray(open(sys.argv[1],'rb').read()); g,m,x,y=map(int,sys.argv[3:7]); best={}
for i in range(28):
    s=i*4096
    if d[s+0xff8:s+0xffc]!=b'\x25\x20\x01\x08': continue
    id_,ck=struct.unpack_from('<HH',d,s+0xff4); c=struct.unpack_from('<I',d,s+0xffc)[0]
    if id_ not in best or c>best[id_][0]: best[id_]=(c,s,ck)
def csum(s,n):
    t=sum(struct.unpack_from('<%dI'%(n//4),d,s))&0xffffffff; return ((t>>16)+t)&0xffff
def edit(id_,ops):
    c,s,ck=best[id_]
    ns=[n for n in range(4,0xff4+1,4) if csum(s,n)==ck]
    assert ns,(id_,hex(ck)); n=ns[-1]
    for o,b in ops: d[s+o:s+o+len(b)]=b
    struct.pack_into('<H',d,s+0xff6,csum(s,n)); print('seccion',id_,'tam',hex(n))
print('pos',struct.unpack_from('<hhbbbxhh',d,best[1][1]))
edit(0,[(9,bytes([d[best[0][1]+9]|1]))]); edit(1,[(0xc,struct.pack('<bbbxhh',g,m,-1,x,y))])
open(sys.argv[2],'wb').write(d)
