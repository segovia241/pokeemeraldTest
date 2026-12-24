import pickle,numpy as np
from PIL import Image
from ver_c import dibuja
F=dict(P='std_P',O='std_O',A='std_A',B='std_B',R='ruta2',L='raiz9')
for k,n in F.items():
    a=pickle.load(open(f'/tmp/rz/{n}.pk','rb'))['im'].astype(int); a=a[:29*16,64:576] if k=='L' else a; b=dibuja(k); Image.fromarray(b).save(f'/tmp/rz/c_{k}.png'); d=abs(a-b.astype(int)).max(-1); print(k,'media',round(d.mean(),2),'>32',round((d>32).mean(),4))
