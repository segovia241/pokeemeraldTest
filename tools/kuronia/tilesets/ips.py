import sys
def load(p):
    d=open(p,'rb').read(); assert d[:5]==b'PATCH'; i=5; rec=[]
    while d[i:i+3]!=b'EOF':
        o=int.from_bytes(d[i:i+3],'big'); n=int.from_bytes(d[i+3:i+5],'big'); i+=5
        if n: rec.append((o,d[i:i+n])); i+=n
        else: rec.append((o,d[i+2:i+3]*int.from_bytes(d[i:i+2],'big'))); i+=3
    return rec
def merge(rec):
    out=[]
    for o,b in sorted(rec):
        if out and out[-1][0]+len(out[-1][1])>=o-8 and out[-1][0]+len(out[-1][1])<=o: out[-1][1].extend(bytes(o-out[-1][0]-len(out[-1][1]))+b)
        else: out.append([o,bytearray(b)])
    return out
def lz(b,i):
    if b[i]!=0x10: return
    n=int.from_bytes(b[i+1:i+4],'little'); i+=4; o=bytearray()
    try:
        while len(o)<n:
            f=b[i]; i+=1
            for k in range(8):
                if len(o)>=n: break
                if f&(0x80>>k):
                    x=b[i]<<8|b[i+1]; i+=2; L=(x>>12)+3; D=(x&0xfff)+1
                    if D>len(o): return
                    for _ in range(L): o.append(o[-D])
                else: o.append(b[i]); i+=1
    except IndexError: return
    return bytes(o[:n])
if __name__=='__main__':
    m=merge(load(sys.argv[1])); print(len(m),'regions')
    for o,b in m:
        if len(b)<64: 
            print(hex(o),len(b),b[:16].hex()); continue
        s=[]
        for i in range(0,len(b)-8,4):
            if b[i]==0x10 and b[i+1]==0 and b[i+3]==0 and b[i+2]>=8:
                r=lz(b,i)
                if r and len(r)%32==0: s.append((hex(o+i),len(r)))
        print(hex(o),len(b),s[:10])
