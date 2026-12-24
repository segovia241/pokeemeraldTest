# ruta_rom.py : Route 101 (approved sketch, option 2) -> layers and collisions for the ROM.
import sys; sys.path[:0]=['/tmp/kt']
import pickle; from ruta7 import *; import ruta as Q, villa as V
import json; ARB=json.load(open('/tmp/kt/arboles.json')) if __import__('os').path.exists('/tmp/kt/arboles.json') else None
Y0,Y1=-4,23                                              # the seams: Oldale above, Littleroot below
Q.FLR={k:[p for p in l if p[1]>1] for k,l in Q.FLR.items()}; Q.BUR=Q.BUR+[(6,20)]; Q.ROR=Q.ROR+[(9,20)]
Q.TR=[t for t in Q.TR if Y0<=t[1]<Y1]
if __name__=='__main__' and ARB is None: json.dump([list(t) for t in Q.TR],open('/tmp/kt/arb_R.json','w')); sys.exit()
Q.TR=sorted(Q.TR+[(x-2,y+28) for x,y in ARB['L'] if y<12]+[(x+2,y-30) for x,y in ARB['O'] if y>=14],key=lambda t:(t[1],t[0])); Q.tcR={(x+a,y+b) for x,y in Q.TR for a in (0,1) for b in (0,1)}
cesped.QUIETO[:]=[(13+Y0-9,13+Y0+8),(13+Y1-7,13+Y1+9)]
usa(2); W=M.OVR
SOL=solid(); LED=set(Q.LEDGE)
XN=sorted(x for x in range(5,16) if (x,Y0) in Q.sandR); XS=sorted(x for x in range(0,16) if (x,Y1) in Q.sandR)
def flood():
    q=[(7,16)]; w={(7,16)}
    while q:
        x,y=q.pop()
        for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if n not in w and n not in SOL and n not in LED and Y0<=n[1]<=Y1: w.add(n); q.append(n)
    return w
walk=flood(); xs=[p[0] for p in walk]; bx0,by0=min(xs)-8,Y0; bw,bh=max(xs)+9-bx0,Y1+1-by0
if __name__=='__main__':
    print('norte',XN,'sur',XS,'caja',bx0,by0,bw,bh,'x',min(xs),max(xs))
    print('    '+''.join('%3d'%x for x in range(-1,20)))
    for y in range(Y0,Y1+1): print('%3d '%y+''.join('  '+('L' if (x,y) in LED else 'g' if (x,y) in Q.GRASS and (x,y) in walk else 's' if (x,y) in Q.sandR and (x,y) in walk else '.' if (x,y) in walk else '~' if (x,y) in Q.lakeR else '#') for x in range(-1,20)))
    U,OV,F=M.town('KV','x'); BD_=W['beds']; W['beds']=[b for b in BD_ if b[0]=='f']; STAMPS['on']=False; M.town('KV','x'); F0=W['bare']; W['beds']=BD_   # the ground alone
    pickle.dump(dict(U=U,OV=OV,F=F,F0=F0,walk=walk,ledge=LED,grass=Q.GRASS&walk,box=(bx0,by0,bw,bh),lake=set(Q.lakeR),beds=W['beds'],XN=XN,XS=XS,Y0=Y0,Y1=Y1),open('/tmp/kt/c_R.pkl','wb'))
    shots(U,OV,F,bx0,by0,bw,bh).save('/tmp/ref/rom_art.png')
