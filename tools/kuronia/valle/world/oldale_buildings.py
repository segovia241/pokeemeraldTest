import numpy as np
from PIL import Image
from scipy import ndimage as nd
i=np.array(Image.open('/tmp/rz/nuevo_O.png').convert('RGB')).astype(int)
for n,(x0,y0,x1,y1) in dict(escaso_tienda=(225,161,288,224),escaso_rojo=(390,141,461,224),escaso_centro=(369,284,450,369),escaso_azul=(182,317,253,400)).items():
    a=i[y0:y1,x0:x1]; r,g,b=a[...,0],a[...,1],a[...,2]; fuera=((g>r+12)&(g>b+12))|((r>200)&(g>170)&(b<170)&(r>b+45))
    if 'tienda' in n: fuera|=(r>b+30)&(np.mgrid[0:a.shape[0],0:a.shape[1]][0]<48)
    if 'centro' in n: fuera|=(b>r+60)&(np.mgrid[0:a.shape[0],0:a.shape[1]][1]<8)
    lb,k=nd.label(fuera); borde=set(lb[0])|set(lb[-1])|set(lb[:,0])|set(lb[:,-1]); f=np.isin(lb,list(borde-{0})); lb,k=nd.label(~f); s=np.bincount(lb.ravel()); s[0]=0; m=lb==s.argmax(); m=nd.binary_fill_holes(m)
    o=np.dstack([a,m*255]).astype(np.uint8); Image.fromarray(o).save(f'/tmp/kt/mg/casas/{n}.png'); print(n,o.shape)
z=Image.open('/tmp/kt/kz.png').convert('RGBA').crop((1040,1006,1104,1056)); a=np.array(z); a[a[...,3]<200]=0; Image.fromarray(a).save('/tmp/kt/mg/casas/escaso_arco.png')
S=Image.new('RGBA',(330,100),(255,0,255,255)); x=0
for n in 'tienda rojo centro azul arco'.split(): b=Image.open(f'/tmp/kt/mg/casas/escaso_{n}.png'); S.alpha_composite(b,(x,2)); x+=b.width+3
S.resize((1650,500),0).convert('RGB').save('/tmp/m/z.png')
for n,cajas in dict(escaso_azul=[(11,2,20,11),(61,4,71,18),(0,8,6,15)],escaso_rojo=[(66,66,71,82)],escaso_centro=[(0,4,5,11),(0,68,6,76),(6,74,14,81)]).items():
    f=f'/tmp/kt/mg/casas/{n}.png'; a=np.array(Image.open(f).convert('RGBA'))
    for x0,y0,x1,y1 in cajas:
        z=a[y0:y1,x0:x1]; q=z.astype(int); tejado=(q[...,2]>q[...,0]+25)&(q[...,2]>q[...,1]) if 'azul' in n else np.zeros(z.shape[:2],bool)
        if 'azul' in n and x0==61: tejado|=np.mgrid[y0:y1,x0:x1][1]<62
        z[~tejado]=0
    Image.fromarray(a).save(f)
