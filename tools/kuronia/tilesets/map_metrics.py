import sys,struct,json,pickle; sys.path.insert(0,'/tmp/kt')
import numpy as np
from ha import *
T=0x6dbccc; RP='/home/claude/pokeemeraldTest/'
def runs(col):
    """lengths of straight stretches of the border between walkable and blocked"""
    out=[]
    for c in (col,col.T):
        e=c[1:]!=c[:-1]
        for r in range(e.shape[0]):
            n=0
            for x in range(e.shape[1]+1):
                if x<e.shape[1] and e[r,x] and (n==0 or c[r,x]==c[r,x-1]): n+=1
                else:
                    if n: out.append(n)
                    n=1 if x<e.shape[1] and e[r,x] else 0
    return np.array(out or [0])
def width(free):
    def h(f):
        o=np.zeros(f.shape,int)
        for y in range(f.shape[0]):
            x=0
            while x<f.shape[1]:
                if f[y,x]:
                    k=x
                    while k<f.shape[1] and f[y,k]: k+=1
                    o[y,x:k]=k-x; x=k
                else: x+=1
        return o
    return np.minimum(h(free),h(free.T).T)[free]
def sym(col):
    """best left-right mirror over axes near the middle, as agreement above what chance gives"""
    H,W=col.shape; best=0
    for ax in np.arange(W*.35,W*.65,.5):
        n=int(min(ax,W-ax)); 
        if n<4: continue
        i=int(np.floor(ax)); L=col[:,i-n:i]; Rr=col[:,int(np.ceil(ax)):int(np.ceil(ax))+n][:,::-1]; k=min(L.shape[1],Rr.shape[1]); L,Rr=L[:,-k:],Rr[:,-k:]
        a=(L==Rr).mean(); p,q=L.mean(),Rr.mean(); ch=p*q+(1-p)*(1-q); best=max(best,(a-ch)/(1-ch+1e-9))
    return best
def m(ids,col):
    H,W=ids.shape; f=~col; k=[]; top=[]
    for y in range(0,max(1,H-9)):
        for x in range(0,max(1,W-14)):
            if not f[min(y+5,H-1),min(x+7,W-1)]: continue
            s=ids[y:y+10,x:x+15]; u,c=np.unique(s,return_counts=True); k.append(len(u)); top.append(c.max()/s.size)
    r=runs(col); w=width(f); return dict(libre=100*f.mean(),simetria=100*sym(col),recta_media=r.mean(),recta_p90=np.percentile(r,90),recta_max=r.max(),ancho=np.median(w),pct1=100*(w==1).mean(),piezas=np.mean(k) if k else 0,comun=100*np.mean(top) if top else 0)
def ha_map(g,n):
    h=P(P(T+4*g)+4*n); l=header(h); w,H=u32(l),u32(l+4); a=np.array(struct.unpack_from('<%dH'%(w*H),R,P(l+12))).reshape(H,w); return a&1023,(a>>10&3)>0
lay={x['id']:x for x in json.load(open(RP+'data/layouts/layouts.json'))['layouts'] if x.get('id')}
G=json.load(open(RP+'data/maps/map_groups.json'))['gMapGroup_TownsAndRoutes']
def em(name):
    j=json.load(open(RP+f'data/maps/{name}/map.json')); L=lay[j['layout']]; p=L['blockdata_filepath']
    if name=='LittlerootTown':
        import subprocess; b=subprocess.run(['git','-C',RP,'log','--format=%H','--reverse','--','data/layouts/LittlerootTown/map.bin'],capture_output=True,text=True).stdout.split()[0]; d=subprocess.run(['git','-C',RP,'show',b+':data/layouts/LittlerootTown/map.bin'],capture_output=True).stdout; L=dict(width=20,height=20)
    else: d=open(RP+p,'rb').read()
    a=np.frombuffer(d,'<u2').reshape(L['height'],L['width']); return (a&1023).astype(int),(a>>10&3)>0
if __name__=='__main__':
    ks=['libre','simetria','recta_media','recta_p90','recta_max','ancho','pct1','piezas','comun']; print('%-26s'%'',*['%11s'%k for k in ks]); acc={}
    def show(n,v): print('%-26s'%n[:26],*['%11.1f'%v[k] for k in ks])
    for i,nm in enumerate(G[:50]):
        for src,fn in (('Adv',lambda:ha_map(0,i)),('Esm',lambda:em(nm))):
            try: ids,col=fn(); v=m(ids,col)
            except Exception as e: 
                if i<20: print(src,nm,'x',repr(e)[:60]); 
                continue
            kind='pueblo' if i<16 else 'ruta'; acc.setdefault((src,kind),[]).append(v)
            if i in (9,10,11,14,16,17): show(src+' '+nm,v)
    for k,l in acc.items(): show(f'MEDIA {k[0]} {k[1]} n={len(l)}',{q:np.mean([v[q] for v in l]) for q in ks})
    O=pickle.load(open('/tmp/kt/o3.pkl','rb')); gr=O['grid']; col=np.array([[ (x-8,y-5) not in O['seen'] and (x-8,y-5) not in O['lake'] for x in range(gr.shape[1])] for y in range(gr.shape[0])]); s=np.s_[5:33,8:36]; show('BOCETO nuevo',m(gr[s],col[s]))
    a=np.frombuffer(open(RP+'data/layouts/LittlerootTown/map.bin','rb').read(),'<u2').reshape(39,44)[s]; show('EN LA ROM (v6)',m((a&1023).astype(int),(a>>10&3)>0))
