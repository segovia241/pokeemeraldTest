# union103.py : what Oldale and Route 103 share over their seam: the three maps' common set, and after it the pieces of this seam
import sys,pickle; sys.path[:0]=['/tmp/kt']
import a_rom3 as A3, a_rom2 as A, numpy as np, mundo as W
W.D['N']=pickle.load(open('/tmp/kt/c_N.pkl','rb')); W.D['O']=pickle.load(open('/tmp/kt/c_O.pkl','rb'))
for k in 'NO': W.AR[k]=W.arrs(k)
FR=dict(N=(17,21),O=(-8,-3)); B=lambda k,p:'MB_TALL_GRASS' if k=='N' and p in W.D['N']['grass'] else 'MB_OCEAN_WATER' if k=='N' and p in W.D['N']['agua'] else 0
clave=lambda c:(c[0].tobytes(),c[1].tobytes(),c[2])
def franja(k): a,b=FR[k]; return [(x,y) for x,y in W.cells(k) if a<=y<=b and (k=='O' or 3<=x<=20)]      # what is seen from beside the seam
if __name__=='__main__':
    CP,CT,CM,CK=pickle.load(open('/tmp/kt/m_C.pkl','rb')); ce={}
    for k in 'NO':
        for p in franja(k): c=W.cell(k,*p,B(k,p)); ce.setdefault(clave(c),c)
    nue=[c for q,c in ce.items() if q not in CK]; print('celdas',len(ce),'nuevas',len(nue)); P,T,M,ids=A3.cocina(nue,0,CP,CT,CM); K2=dict(CK); K2.update({clave(c):i for c,i in zip(nue,ids)}); pickle.dump((P,T,M,K2),open('/tmp/kt/m_C2.pkl','wb'))
