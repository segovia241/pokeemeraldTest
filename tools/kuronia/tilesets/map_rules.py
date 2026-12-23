import pickle,sys; import numpy as np
O=pickle.load(open(sys.argv[1],'rb')); OX,OY=8,5; H,W=O['over'].shape[0]//16,O['over'].shape[1]//16
c=lambda a,x,y:a[y*16:y*16+16,x*16:x*16+16]
full=np.array([[ (c(O['cover'],x,y)!=-1).any() or (c(O['over'],x,y)!=-1).any() or (x-OX,y-OY) in O['lake'] for x in range(W)] for y in range(H)])
tuft=np.array([[ not (c(O['ground'],x,y)==O['grass']).all() and (x-OX,y-OY) not in O['sand'] for x in range(W)] for y in range(H)])
r=[];bad={}
for x,y in O['seen']:
    X,Y=x+OX,y+OY
    if Y<5 or Y+5>H: continue
    v=full[Y-5:Y+5,X-7:X+8]; t=(full|tuft)[Y-5:Y+5,X-7:X+8]; r.append((v.mean(),t.mean()))
    for n,q in dict(NO=np.s_[:3,:3],NE=np.s_[:3,-3:],SO=np.s_[-3:,:3],SE=np.s_[-3:,-3:]).items():
        if not t[q].any(): bad.setdefault(n,[]).append((x,y))
r=np.array(r); print('lleno medio %.0f%% min %.0f%% | con matas %.0f%% min %.0f%% | casillas <60%%: %d de %d'%(*(100*np.array([r[:,0].mean(),r[:,0].min(),r[:,1].mean(),r[:,1].min()])),(r[:,1]<.6).sum(),len(r)))
print('esquinas vacias',{k:len(v) for k,v in bad.items()},[v[:6] for v in bad.values()])
w=[(t,p) for t,p in zip(r[:,1],[q for q in O['seen'] if q[1]+OY>=5 and q[1]+OY+5<=H])]; print(sorted(w)[:12])
