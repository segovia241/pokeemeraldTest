# bwh.py : NoomEngine's Black 2 / White 2 buildings (glb) drawn as flat sprites for the sketches.
import numpy as np, trimesh, math, json, struct, os
from PIL import Image
R='/home/claude/segovia241/NoomEngine/_templates/project_base/graphics/bw2_campo/props/exterior/'
def tris(path, off=(0,0,0), sc=1):
    raw=open(R+path+'/model.glb','rb').read(); J=json.loads(raw[20:20+struct.unpack('<I',raw[12:16])[0]]); tex={}
    for m in J['materials']:
        r=m.get('pbrMetallicRoughness',{}).get('baseColorTexture'); 
        if r: t=J['textures'][r['index']]; sp=J['samplers'][t['sampler']]; tex[m['name']]=(np.array(Image.open(os.path.join(R,J['images'][t['source']]['uri'].split('props/exterior/')[-1])).convert('RGBA')),sp.get('wrapS',10497),sp.get('wrapT',10497))
    s=trimesh.load(R+path+'/model.glb')
    for node in s.graph.nodes_geometry:
        T,gn=s.graph[node]; g=s.geometry[gn]; name=g.visual.material.name
        if name=='h_kage': continue                      # the shadow on the ground
        v=trimesh.transform_points(g.vertices,T)*sc+np.array(off); uv=g.visual.uv
        for f in g.faces: yield v[f],uv[f],tex.get(name)
def wrap(i,n,mode):
    if mode==33071: return np.clip(i,0,n-1)
    if mode==33648: i=i%(2*n); return np.where(i<n,i,2*n-1-i)
    return i%n
def render(parts,scale=.8,pitch=48,ss=4):
    c,s=math.cos(math.radians(pitch)),math.sin(math.radians(pitch)); T=[t for p in parts for t in tris(*(p if isinstance(p,tuple) else (p,)))]
    P=[(np.stack([v[:,0],v[:,2]*s-v[:,1]*c,v[:,1]*s+v[:,2]*c],1)*[scale*ss,scale*ss,1],u,t) for v,u,t in T]; A=np.concatenate([p[0] for p in P]); lo=A.min(0)[:2]-ss*2; hi=A.max(0)[:2]+ss*2; w,h=(np.ceil((hi-lo)/ss).astype(int)*ss); I=np.zeros((h,w,4),float); Z=np.full((h,w),-1e9)
    for v,u,t in P:
        q=v[:,:2]-lo; a=(q[1,0]-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(q[1,1]-q[0,1])
        if abs(a)<1e-6: continue
        x0,y0=np.floor(q.min(0)).astype(int); x1,y1=np.ceil(q.max(0)).astype(int)+1; X,Y=np.meshgrid(np.arange(max(x0,0),min(x1,w))+.5,np.arange(max(y0,0),min(y1,h))+.5)
        b=((X-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(Y-q[0,1]))/a; g=((q[1,0]-q[0,0])*(Y-q[0,1])-(X-q[0,0])*(q[1,1]-q[0,1]))/a; e=1-b-g; k=(b>=-1e-4)&(g>=-1e-4)&(e>=-1e-4); z=e*v[0,2]+b*v[1,2]+g*v[2,2]
        if t is None: col=np.full(X.shape+(4,),200.)
        else:
            U=e*u[0,0]+b*u[1,0]+g*u[2,0]; V=1-(e*u[0,1]+b*u[1,1]+g*u[2,1]); t,wu,wv=t; H,W=t.shape[:2]; col=t[wrap(np.floor(V*H).astype(int),H,wv),wrap(np.floor(U*W).astype(int),W,wu)].astype(float)
        yi,xi=Y.astype(int),X.astype(int); k&=(z>Z[yi,xi])&(col[...,3]>127); I[yi[k],xi[k]]=col[k]; Z[yi[k],xi[k]]=z[k]
    I[...,3]=(I[...,3]>0)*255; al=I[...,3:]/255; f=lambda a:a.reshape(h//ss,ss,w//ss,ss,-1).mean((1,3)); aa=f(al); rgb=f(I[...,:3]*al)/np.maximum(aa,1e-6); o=np.dstack([rgb,(aa[...,0]>.5)*255]).astype(np.uint8); im=Image.fromarray(o,'RGBA')
    q=im.convert('RGB').quantize(24,dither=0).convert('RGB'); q.putalpha(im.getchannel('A')); a=np.array(q); m=a[...,3]>0; p=np.pad(m,1); edge=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); a[edge,:3]=(a[edge,:3]*.35).astype(np.uint8); im=Image.fromarray(a); return im.crop(im.getbbox())
if __name__=='__main__':
    o=Image.new('RGBA',(1500,900),'#6b9');x=y=h=0
    for n in ['compartidos/t06_house_01','compartidos/t06_house_02','compartidos/t06_house_03','compartidos/t06_house_04','aspertia_city/c12_house_01','aspertia_city/c12_house_02','aspertia_city/c12_build_01','comunes/thouse_01','mobiliario/pc_01','compartidos/d22_farm_01','compartidos/t06_ctower_01','puertas/door_normal01','puertas/door_normal02','puertas/door_normal03','puertas/door_c12_01','puertas/door_pc','puertas/door01','arboles/plant_01']:
        m=render([n]);print(n,m.size);m=m.resize((m.width*3,m.height*3),0)
        if x+m.width>1500:x=0;y+=h+4;h=0
        o.alpha_composite(m,(x,y));x+=m.width+6;h=max(h,m.height)
    o.convert('RGB').save('/tmp/ref/bwh.png')
