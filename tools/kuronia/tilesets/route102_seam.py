# union102.py : what Oldale and Route 102 share over their seam, after what Oldale already shares with the others
import sys,pickle; sys.path[:0]=['/tmp/kt']
import a_rom3 as A3, a_rom2 as A, numpy as np, mundo as W
W.D['P']=pickle.load(open('/tmp/kt/c_P.pkl','rb')); W.D['O']=pickle.load(open('/tmp/kt/c_O.pkl','rb'))
for k in 'PO': W.AR[k]=W.arrs(k)
FR=dict(P=(46,53),O=(-10,-3)); clave=lambda c:(c[0].tobytes(),c[1].tobytes(),c[2])
def franja(k): a,b=FR[k]; return [(x,y) for x,y in W.cells(k) if a<=x<=b and 3<=y<=18]                 # what is seen from beside the seam
if __name__=='__main__':
    CP,CT,CM,CK=pickle.load(open('/tmp/kt/m_C2.pkl','rb')); ce={}
    for k in 'PO':
        n=0
        for p in franja(k): c=W.cell(k,*p,0); n+=clave(c) not in ce and clave(c) not in CK; ce.setdefault(clave(c),c)
        print(k,'celdas nuevas',n)
    nue=[c for q,c in ce.items() if q not in CK]; P,T,M,ids=A3.cocina(nue,0,CP,CT,CM); K2=dict(CK); K2.update({clave(c):i for c,i in zip(nue,ids)}); pickle.dump((P,T,M,K2),open('/tmp/kt/m_C3.pkl','wb'))
