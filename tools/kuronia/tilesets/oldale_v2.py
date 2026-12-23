import skins; from skins import *
R='/home/claude/pokeemeraldTest/graphics/object_events/pics/people/kuronia/'
def who(f,i=0):
    m=Image.open(R+f+'.png'); h=m.height; w=32 if h==32 else 16; a=np.array(m.convert('RGBA')); a[(a==a[0,0]).all(-1)]=0; return Image.fromarray(a).crop((i*w,0,i*w+w,h))
from vida_m import mon
skins.LAWN=('tes','red',None); skins.OVR.update(signs=[(8,5),(13,0),(1,9)],clear={(8,5),(15,8),(16,8)},logs=[(2,9),(15,8)])
base=town('KV','KE')
skins.EXTRA[:]=[(who('clerk_m'),4,11),(who('lass'),17,16),(who('veteran_m'),10,13),(who('artist'),0,10),(who('nate'),12,8)]
for p,d,x,y in (('zigzagoon','R',6,18),('taillow','R',6,8),('skitty','D',12,16)): skins.EXTRA.append((mon(p)[d][0],x,y))
im=town('KV','KE'); im.resize((1200,1200),0).save('/tmp/ref/final.png'); base.resize((1200,1200),0).save('/tmp/ref/final_base.png')
