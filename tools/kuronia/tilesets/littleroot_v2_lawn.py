import sys; sys.path[:0]=['/tmp/kt']
import villa2 as Q, villa as V, cesped; from villa2 import *
G0=V.TONE['ground']; STATE=dict(level=0)
def ground(im):
    g=G0(im); return g if not STATE['level'] else cesped.detail(g,STATE['level'],avoid=used|set(V.SL)|set(V.BUSH)|set(V.ROCK)|{(x,y) for l in V.BD.values() for x,y in l},gold=list(M.OVR['tree']))
V.TONE['ground']=ground
if __name__=='__main__':
    F_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n); R3=[]
    for l in range(4): STATE['level']=l; setup2(); R3.append(shots(*M.town('KV','x'),-4,-2,30,28))
    o=Image.new('RGB',(1460,1460),'#14161c'); d=ImageDraw.Draw(o)
    for k,t in enumerate(('Antes: plano','1  textura y matas','2  + manchas de tono y tréboles','3  + florecitas y hojas doradas')): x,y=k%2*732,k//2*730; o.paste(R3[k].crop((60,60,425,403)).resize((730,686),0),(x,y+42)); d.text((x+8,y+9),t,font=F_(22),fill='#ffd24a')
    o.save('/tmp/ref/cesped.png')
    P='/home/claude/pokeemeraldTest/previews/mapa/'; R3[3].crop((200,40,480,240)).resize((1400,1000),0).save('/tmp/ref/z.png'); o.save(P+'villa_raiz_cesped.png')
    for k,m in enumerate(R3):
        a=np.array(m)//8; t=set()
        for y in range(0,a.shape[0]-7,8):
            for x in range(0,a.shape[1]-7,8): q=a[y:y+8,x:x+8]; t.add(min(q.tobytes(),q[:,::-1].tobytes(),q[::-1].tobytes(),q[::-1,::-1].tobytes()))
        print('nivel',k,'tiles',len(t),'colores',len(np.unique(a.reshape(-1,3),axis=0)))
    STATE['level']=3; setup2(); M.EXTRA[:]=[(who('nate'),11,6),(who('lass'),15,11),(who('youngster'),15,19),(who('scientist_m'),6,18),(who('mom'),6,9)]
    for p,dd,x,y in (('lotad','D',10,15),('surskit','R',12,16),('taillow','R',12,10),('skitty','D',18,11),('zigzagoon','R',11,20)): M.EXTRA.append((mon(p)[dd][0],x,y))
    m=shots(*M.town('KV','x'),-4,-2,30,28); m.resize((m.width*3,m.height*3),0).save(P+'villa_raiz_compacta_boceto.png')
