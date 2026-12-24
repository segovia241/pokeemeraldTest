# c_oldale_norte.py : Oldale's rows above y=1 drawn again, open to Route 103; the rest of the map stays as it was, cell by cell
import sys,json,pickle; sys.path[:0]=['/tmp/kt']
src=open('/tmp/kt/c_oldale.py').read(); src=src.replace('"a(11,12,-20,13)"','"a(11,12,-20,-6); a(11,13,-2,-1); a(11,12,-1,13)"'); i=src.index("if ARB is None"); j=src.index("wc={(x+a,y+b)")
N='json.load(open("/tmp/kt/arb_N.json"))'
src=src[:j]+f"json.dump([list(t) for t in TREES],open('/tmp/kt/arb_O2.json','w'))\nTREES[:]=sorted([t for t in TREES if t[1]>=-8]+[(x,y-30) for x,y in {N} if y>=14 and x<40],key=lambda t:(t[1],t[0])); cesped.QUIETO.append((0,13-3))\n"+src[j:]
a="block|={(x,-3) for x in range(6,14)}|{(-4,10),(-4,11)}"; assert src.count(a)==1; src=src.replace(a,"block|={(-4,10),(-4,11)}")
src=src.replace("/tmp/kt/c_O.pkl","/tmp/kt/c_O_nuevo.pkl"); exec(compile(src,'c_oldale_norte','exec'))
import numpy as np
v,n=(pickle.load(open(f'/tmp/kt/{f}.pkl','rb')) for f in('c_O_viejo','c_O_nuevo')); c=(1+13)*16
for q in('U','OV','F','F0'):
    a,b=np.array(v[q]),np.array(n[q]); print(q,'filas de abajo iguales',(a[c:]==b[c:]).mean().round(4)); a=a.copy(); a[:c]=b[:c]; v[q]=Image.fromarray(a)
v['walk']=n['walk']; v['beds']=[t for t in v['beds'] if t[2]>=1]+[t for t in n['beds'] if t[2]<1]; pickle.dump(v,open('/tmp/kt/c_O.pkl','wb'))
print('sale por',sorted(p for p in v['walk'] if p[1]==-8))
