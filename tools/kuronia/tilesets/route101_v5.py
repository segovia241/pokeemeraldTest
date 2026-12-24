# ruta5.py : Route 101, easier to walk up: the grass to cross is next to the path, wide and short, and nothing narrows the way out.
import sys; sys.path[:0]=['/tmp/kt']
import ruta4 as Z; from ruta4 import *; import ruta as Q, villa as V
def pasos(a,b,no=()):
    s=solid()|set(no); q=[(a,0,0)]; v={a}
    for p,n,h in q:
        if p==b: return n
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            c=(p[0]+dx,p[1]+dy)
            if c in s or c in v or not -3<=c[1]<=28: continue
            if c in Q.LEDGE:
                if dy!=1: continue
                c=(c[0],c[1]+1)
                if c in s or c in v: continue
            v.add(c); q.append((c,n+1,h))
setup3(); antes=pasos((7,18),(10,0)),pasos((10,0),(7,18))
Q.sandR={p for p in Q.sandR if p[1]>=12 or p[1]<=2}|R_({3:[(9,11)],4:[(8,11)],5:[(7,10)],6:[(5,9)],7:[(4,8)],8:[(4,7)]})|R_({12:[(5,8)],13:[(5,8)]})
Q.LEDGE=[(x,10) for x in range(7,11)]
quita=[t for t in Q.TR if t in ((8,6),(10,7))]; Q.TR=sorted([t for t in Q.TR if t not in quita]+[(10,6)],key=lambda t:(t[1],t[0])); Q.tcR={(x+a,y+b) for x,y in Q.TR for a in (0,1) for b in (0,1)}
Q.GRASS={p for p in Q.GRASS if p[0]>11 or p[1]<6 and p[0]<6 or p[1]>14}|R_({8:[(1,2)],9:[(0,6)],10:[(0,6)],11:[(0,5)],12:[(0,2)],13:[(1,2)],14:[(1,1)]})|{(3,6),(3,5),(4,5),(9,8),(10,9)}
Q.GRASS-={(0,9),(6,11),(5,5)}
Q.SLR=[p for p in Q.SLR if p not in ((7,9),(7,10),(8,11),(7,11)) and not(6<=p[0]<=8 and 8<=p[1]<=11)]; Q.ROR=[p for p in Q.ROR if p!=(4,11)]+[(9,12)]; Q.BUR=[b for b in Q.BUR]+[(10,11)]
Q.SIGNS=[(8,2),(4,13)]; Q.FLR['w']=[(8,9),(3,15)]; Q.FLR['o']=[(6,4),(11,12)]; Q.FLR['b']=Q.FLR['b']+[(2,7)]
Q.GRASS-=Q.sandR|set(Q.LEDGE)|set(Q.SIGNS)|{(x+a,y) for x,y in Q.LOG for a in (0,1)}|set(Q.STUMP)|set(Q.ROR)
GENTE=[(who('nate'),7,15),(who('youngster'),12,2),(who('lass'),10,13)]; MONS=[('taillow','R',6,7),('wurmple','R',16,13),('lotad','D',13,9),('zigzagoon','R',2,10),('poochyena','L',5,14)]
if __name__=='__main__':
    setup3(); sur,nor=(7,18),(10,0); r=reach(sur); land={p for p in r if 0<=p[1]<=18}; G=Q.GRASS
    print('pasos subir/bajar antes',antes,'ahora',pasos(sur,nor),pasos(nor,sur),'bajar sin hierba',pasos(nor,sur,G),'| sin hierba',nor in reach(sur,G),'| hierba %.0f%%'%(100*len(G&land)/len(land)),len(land),'libre',len(land-G-Q.sandR),'fuera',sorted(G-r),[p[-2:] for p in GENTE+MONS if tuple(p[-2:]) not in r|Q.lakeR])
    setup3(GENTE+[(mon(p)[d][0],x,y) for p,d,x,y in MONS]); U=M.town('KV','x'); P='/home/claude/pokeemeraldTest/previews/mapa/'
    m=shots(*U,-6,-4,31,27); m.resize((m.width*3,m.height*3),0).save(P+'ruta101_v5_boceto.png'); m.crop((60,40,420,390)).resize((1080,1050),0).save('/tmp/ref/z.png')
