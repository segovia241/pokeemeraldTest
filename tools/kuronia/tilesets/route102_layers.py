# c_102.py : Route 102 -> layers and collisions for the ROM. Seam with Oldale at the right: column 53 here, column -10 there.
import sys,pickle; sys.path[:0]=['/tmp/kt']
from ruta102 import *; import ruta102 as R
X0,X1,Y0,Y1=-7,XE,-5,21
R.SOLO_TIERRA=True; W=monta() or M.OVR; W=M.OVR
b0=sorted(BAYAS); tierra={p for p in alcance((XE,11))|alcance((0,7)) if p[0]<=XE}
tierra|=set(BAYAS)
tierra|={(x,y) for x in range(X0,1) for y in (6,7,8)}
if __name__=='__main__':
    props=list(W['props']); U,OV,F=M.town('KV','x'); BD_=W['beds']; W['beds']=[b for b in BD_ if b[0]=='f']; STAMPS['on']=False; W['props']=props; M.town('KV','x'); F0=W['bare']; W['beds']=BD_
    agua=set(LAKE); print('tierra',len(tierra),'agua',len(agua),'este',sorted(p for p in tierra if p[0]==XE),'oeste',sorted(p for p in tierra if p[0]==X0),'borde',sorted(p for p in tierra if p[1] in(Y0,Y1)))
    pickle.dump(dict(U=U,OV=OV,F=F,F0=F0,walk=tierra,tierra=tierra,agua=agua,lake=agua,hondo=set(),ledge=set(LEDGE),grass=Q.GRASS&tierra,box=(X0,Y0,X1-X0+1,Y1-Y0+1),beds=W['beds'],door=[],bayas=b0,oeste=[(0,y) for y in (6,7,8)]),open('/tmp/kt/c_P.pkl','wb'))
    v=pickle.load(open('/tmp/kt/c_O_103.pkl','rb')); v['walk']=set(v['walk'])|{(x,y) for x in range(-10,-2) for y in (10,11)}; pickle.dump(v,open('/tmp/kt/c_O.pkl','wb'))
    a=shots(U,OV,F,40,-5,14,27); b=shots(v['U'],v['OV'],v['F'],-10,-5,14,27); o=Image.new('RGB',(28*16,27*16)); o.paste(a,(0,0)); o.paste(b,(14*16,0)); o.resize((o.width*2,o.height*2),0).save('/tmp/ref/z.png')
