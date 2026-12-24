# route103_layers.py (c_103.py) : Route 103 (approved sketch: clearing 1, wood 2) -> layers and collisions for the ROM. Seam with Oldale below: row 21 here, row -9 there.
import sys,json,pickle,os; sys.path[:0]=['/tmp/kt']
from ruta103 import *
import ruta as Q, villa as V, cesped
Y0,Y1,K=-6,21,30; BX,BW,ESTE=-4,82,70
Q.TR=[t for t in Q.TR if t[1]<=Y1]
if not os.path.exists('/tmp/kt/arb_O2.json') or '--arboles' in sys.argv: json.dump([list(t) for t in Q.TR],open('/tmp/kt/arb_N.json','w'))
O_=[(x,y+K) for x,y in json.load(open('/tmp/kt/arb_O2.json')) if y>=-8] if os.path.exists('/tmp/kt/arb_O2.json') else []
Q.TR=sorted(Q.TR+[t for t in O_ if -22<t[0]<60],key=lambda t:(t[1],t[0]))
_c={(x+a,y+b) for x,y in Q.TR for a in(0,1) for b in(0,1)}
Q.TR=sorted(Q.TR+[(x,y) for y in range(Y1+1,36,2) for x in range(28,94,2) if not {(x,y),(x+1,y)}&_c and not {(x,y-1),(x+1,y-1),(x,y),(x+1,y)}&MAR],key=lambda t:(t[1],t[0]))
Q.tcR={(x+a,y+b) for x,y in Q.TR for a in(0,1) for b in(0,1)}
cesped.QUIETO[:]=[(13+Y1-7,13+Y1+9)]
H0=huerto; import ruta103 as R
R.huerto=lambda:H0()[:3]                                       # the soil alone: berries, balls, the little tree and people are objects
monta(); W=M.OVR; arr={(x+k,y) for x,y in ARRECIFE+SUELTAS for k in(0,1)}|set(CHICAS)|TOPE
CUEVA=(38,5)
b0=set(BAYAS); BAYAS[:]=[]; todo=alcance((11,21),surf=True,corte=True)|{(x,y) for x,y in b0}; BAYAS[:]=sorted(b0)
tierra={p for p in todo if p not in MAR and Y0<=p[1]<=Y1 and p[0]<=ESTE}; agua={p for p in todo if p in MAR and p not in arr and Y0<=p[1]<=Y1}
if __name__=='__main__':
    props=list(W['props'])
    U,OV,F=M.town('KV','x'); BD_=W['beds']; W['beds']=[b for b in BD_ if b[0]=='f']; STAMPS['on']=False; M.town('KV','x'); F0=W['bare']
    W['props']=[p for p in props if (p[1],p[2]) in MAR and p[0].size==(16,16) and p[0] is not PENITA]; _,_,FM=M.town('KV','x'); W['props']=props; W['beds']=BD_
    f0=np.array(F0); fm=np.array(FM)
    for x,y in MAR:
        X,Y=(x+17)*16,(y+13)*16
        if 0<=Y<f0.shape[0]-15 and 0<=X<f0.shape[1]-15: f0[Y:Y+16,X:X+16]=fm[Y:Y+16,X:X+16]
    print('caja',BX,Y0,BW,Y1-Y0+1,'tierra',len(tierra),'agua',len(agua),'borde',sorted(p for p in tierra if p[1] in(Y0,Y1) or p[0] in(BX,BX+BW-1)),[p for p in agua if p[1]<=Y0 or p[1]>=Y1])
    pickle.dump(dict(U=U,OV=OV,F=F,F0=Image.fromarray(f0),walk=tierra|agua,tierra=tierra,agua=agua,lake=set(MAR),hondo=set(HONDO),ledge=set(LEDGE),grass=Q.GRASS&tierra,box=(BX,Y0,BW,Y1-Y0+1),beds=W['beds'],door=[],cueva=CUEVA,bayas=sorted(b0)),open('/tmp/kt/c_N.pkl','wb'))
    m=shots(U,OV,F,BX,Y0,BW,Y1-Y0+1); m.save('/tmp/ref/rom_art.png'); d=ImageDraw.Draw(m,'RGBA')
    for x,y in tierra|agua: d.rectangle(((x-BX)*16,(y-Y0)*16,(x-BX)*16+15,(y-Y0)*16+15),fill=(255,40,40,90) if (x,y) in tierra else (255,255,60,70))
    m.resize((m.width*2,m.height*2),0).save('/tmp/ref/z.png')
