# ruta4.py : Route 101, smaller again: three columns and four rows less than ruta3.py.
import sys; sys.path[:0]=['/tmp/kt']
from ruta3 import *; import ruta as Q, villa as V
C4,R4={2,7,16},{5,10,16,20}
mp=lambda p:None if p[0] in C4 or p[1] in R4 else (p[0]-sum(d<p[0] for d in C4),p[1]-sum(d<p[1] for d in R4)); mm=lambda s:{q for q in map(mp,s) if q}; ml=lambda l:[q for q in map(mp,l) if q]
cor={(x,y) for x in (7,8) for y in range(16,42)}
OLD=dict(sand=Q.sandR,lake=Q.lakeR)
Q.OPEN=mm(Q.OPEN)|cor|{(x,y) for x in range(6,10) for y in range(30,42)}; Q.sandR=mm(Q.sandR)|cor; Q.lakeR=mm(Q.lakeR)
Q.TR=wood()+[(8,6),(10,7)]; Q.TR.sort(key=lambda t:(t[1],t[0])); Q.tcR={(x+a,y+b) for x,y in Q.TR for a in (0,1) for b in (0,1)}
Q.LEDGE=ml(Q.LEDGE); Q.GRASS=mm(Q.GRASS)-Q.lakeR; Q.SLR=ml(Q.SLR); Q.BUR=ml(Q.BUR); Q.ROR=ml(Q.ROR); Q.FLR={k:ml(l) for k,l in Q.FLR.items()}
Q.LOG=[(5,3),(9,16)]; Q.STUMP=[(14,13)]; Q.SIGNS=[(9,2),(5,12)]; Q.LILYR={(13,8):39,(14,10):40}
Q.GRASS|={(16,12),(17,12),(13,16),(8,9),(8,8),(3,5),(4,5),(14,5),(1,8),(12,3),(2,15),(4,16),(7,3)}; Q.GRASS-={(5,9),(3,11)}; Q.BUR=[b for b in Q.BUR if b!=(9,16)]
Q.GOLD=[(16,15),(0,4)]
Q.GRASS-={(x+a,y) for x,y in Q.LOG for a in (0,1)}|set(Q.STUMP)|Q.sandR|set(Q.LEDGE)
GENTE=[(who('nate'),7,15),(who('youngster'),11,3),(who('lass'),10,13)]; MONS=[('taillow','R',6,6),('wurmple','R',16,13),('lotad','D',13,9),('zigzagoon','R',4,6),('poochyena','L',5,11)]
if __name__=='__main__':
    setup3(); sur,nor=(7,25),(10,-2); r=reach(sur); H_=max(p[1] for p in tcR and Q.OPEN if p[1]<25); land={p for p in r if 0<=p[1]<=18}; G=Q.GRASS
    print('sube',nor in r,'| sin hierba',nor in reach(sur,G),'| baja sin hierba',sur in reach(nor,G),'| hierba %.0f%%'%(100*len(G&land)/len(land)),len(land),'libre',len(land-G-Q.sandR),'| fuera',sorted(G-r),[p[-2:] for p in GENTE+MONS if tuple(p[-2:]) not in r|Q.lakeR],'repisa',Q.LEDGE,'x',min(p[0] for p in land),max(p[0] for p in land),'perdidos',[p for p in Q.SLR if p not in V.SL])
    setup3(GENTE+[(mon(p)[d][0],x,y) for p,d,x,y in MONS]); U=M.town('KV','x'); P='/home/claude/pokeemeraldTest/previews/mapa/'
    m=shots(*U,-6,-4,31,27); m.resize((m.width*3,m.height*3),0).save(P+'ruta101_v4_boceto.png'); m.resize((m.width*2,m.height*2),0).save('/tmp/ref/z.png')
