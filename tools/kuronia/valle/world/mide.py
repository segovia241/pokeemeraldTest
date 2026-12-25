import pickle,numpy as np,sys; from ver_c import dibuja,D; from pals import lab
from PIL import Image
a=pickle.load(open('/tmp/rz/std_P.pk','rb'))['im']; b=dibuja('P'); e=np.sqrt(((lab(a)-lab(b))**2).sum(-1)); print(sys.argv[1],'tiles',len(D['J']['P'][0]),'error',round(e.mean(),3),'>10: %.4f >20: %.4f'%((e>10).mean(),(e>20).mean())); Image.fromarray(b).save(f'/tmp/m/P_{sys.argv[1]}.png')
