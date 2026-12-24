# rev103.py : what the eye should not have to find: rocks on the bank, things nobody can reach with the people in place, lawn with no use
import sys,importlib; sys.path[:0]=['/tmp/kt']
def revisa(R):
    R.monta(); mar=R.MAR; dentro={p for p in mar if all((p[0]+a,p[1]+b) in mar for a in(-1,0,1) for b in(-1,0,1))}
    mal=[(x,y) for x,y in R.ARRECIFE+R.SUELTAS if not {(x,y),(x+1,y)}<=dentro]+[p for p in R.CHICAS if p not in dentro]; print('rocas en la orilla:',mal or 'ninguna')
    gente={tuple(g[-2:]) for g in R.GENTE if g[-2:]!=(11,19)}|set(getattr(R,'NADAN',[]))
    a=R.alcance((11,22),no=gente,surf=True,corte=True); junto=lambda p:any((p[0]+i,p[1]+j) in a for i,j in((1,0),(-1,0),(0,1),(0,-1)))
    print('objetos sin acceso:',[p for p in R.OBJ if p not in a] or 'ninguno','| bayas:',[p for p in R.BAYAS if not junto(p)] or 'bien','| gente sin acceso:',[p for p in gente if not junto(p)] or 'nadie','| llega al este:',(68,10) in a)
    sin=R.alcance((11,22),no=gente,surf=True); print('sin corte, el rincon sigue cerrado:',R.OBJ[1] not in sin)
    usado=set(R.sandR)|R.Q.GRASS|gente|set(R.OBJ)|{tuple(p[-2:]) for p in R.MONS}|{p for l in R.V.BD.values() for p in l}|set(R.CORTA)
    libre={p for p in a if p not in mar and p not in usado and -4<=p[1]<=20 and p[0]<=66}
    v=[(x,y) for x,y in sorted(libre) if all((x+i,y+j) in libre for i in range(3) for j in range(3))]; print('claros vacios de 3x3:',len(v),v); return mal,v
if __name__=='__main__': revisa(importlib.import_module(sys.argv[1]))
