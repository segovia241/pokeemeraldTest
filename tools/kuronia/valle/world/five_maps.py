import pickle,numpy as np
from PIL import Image
d={k:pickle.load(open(f'/tmp/rz/std_{k}.pk','rb'))['im'] for k in 'OAB'}; d['R']=pickle.load(open('/tmp/rz/ruta2.pk','rb'))['im']; d['L']=pickle.load(open('/tmp/rz/raiz9.pk','rb'))['im'][:29*16,64:64+512]
M=dict(O=(0,-34),A=(-61,-31),B=(6,-62),R=(0,0),L=(2,28)); x0=-61; y0=-62; S=np.zeros(((57+62)*16,(88+61)*16,3),np.uint8)
for k,(x,y) in M.items(): a=d[k]; S[(y-y0)*16:(y-y0)*16+a.shape[0],(x-x0)*16:(x-x0)*16+a.shape[1]]=a
Image.fromarray(S).save('/tmp/m/mundo5.png'); i=Image.fromarray(S)
c=lambda x,y,w,h:i.crop(((x-x0)*16,(y-y0)*16,(x-x0+w)*16,(y-y0+h)*16)).resize((w*32,h*32),0)
o=Image.new('RGB',(38*32+10,(14+14+20)*32+20)); o.paste(c(0,-7,38,14),(0,0)); o.paste(c(0,-41,38,14),(0,14*32+10)); o.paste(c(-12,-28,24,20),(0,28*32+20)); o.save('/tmp/m/z.png')
