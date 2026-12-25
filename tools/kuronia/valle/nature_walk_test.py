import sys; sys.path[:0]=['/home/claude/pokeemeraldTest/tools/kuronia/valle']; sys.argv=['x']
import io,contextlib; import nature_three_maps as t
def al(ok,s):
    v={s}; p=[s]
    while p:
        x,y=p.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q not in v and ok(*q): v.add(q); p.append(q)
    return v
for n,k,ini,fin in(('ruta102','A',(60,16),(8,12)),('escaso','O',(18,33),(0,18)),('escaso','O',(18,33),(21,0)),('ruta103','B',(15,27),(24,13)),('ruta103','B',(46,15),(74,15))):
    with contextlib.redirect_stdout(io.StringIO()): m=getattr(t,n)(); b=t.base(k)
    for h in(1,0):
        nu=al(lambda x,y:m.pasa(x,y) and (h or not m.HI[y,x]) and (x,y) not in m.REP,ini); vi=al(lambda x,y:0<=x<m.W and 0<=y<m.H and b['ande'][y,x] and (h or b['p']['b'][y,x]!=2),ini)
        print(n,ini,fin,'con' if h else 'sin','hierba: antes',fin in vi,'ahora',fin in nu)
    if n=='escaso' and fin[0]==0: print('puertas',{q:(q[0],q[1]+1) in nu for q in map(tuple,b['ev']['puertas'].values())},'gente',[q for q in b['gente'] if not any((q[0]+a,q[1]+c) in nu for a,c in((0,1),(1,0),(-1,0),(0,-1)))])
