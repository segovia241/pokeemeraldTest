"""roles.py : who each person of every map is, and the picture that goes with it. Safe to run again; todo.sh runs it before building.
Trainers go by their class (src/data/trainers.party); the rest, by the name of their script."""
import json,glob,re,os,sys,collections; os.chdir(os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')); G='OBJ_EVENT_GFX_'
CLASE={('Battle Girl','Female'):'KURONIA_BATTLE_GIRL',('Parasol Lady','Female'):'KURONIA_PARASOL_LADY',('Guitarist','Male'):'KURONIA_GUITARIST',('Pkmn Breeder','Male'):'KURONIA_BREEDER_M',('Pkmn Breeder','Female'):'KURONIA_BREEDER_F',('Psychic','Female'):'KURONIA_PSYCHIC_F',('School Kid','Female'):'TWIN',('Rich Boy','Male'):'RICH_BOY',('Bug Catcher','Male'):'BUG_CATCHER'}
GUION=[(r'^Clerk(Far|Mid)?(Left|Right)$','WOMAN_3','KURONIA_CLERK_F'),(r'^(CoinsClerk|LotteryClerk|PrizeCorner\w+|Greeter|\w*Attendant)$','BEAUTY','LINK_RECEPTIONIST')]
MAPA={('OldaleTown_House2','Man','BOY_2'):'MAN_2',('OldaleTown_House1','Woman','GIRL_1'):'WOMAN_1',('OldaleTown_Mart','Woman','GIRL_1'):'WOMAN_1',('PetalburgCity_House1','Woman','GIRL_1'):'WOMAN_1',('Route111','SecretPowerMan','BOY_1'):'MAN_4'}
def entrenadores():
    T={}
    for b in re.split(r'^=== ',open('src/data/trainers.party').read(),flags=re.M)[1:]:
        c=re.search(r'^Class: (.+)$',b,re.M); g=re.search(r'^Gender: (.+)$',b,re.M); T[b.split(' ===')[0]]=(c.group(1) if c else '',g.group(1) if g else '')
    return T
def debe(m,o,blq,T):
    g=o.get('graphics_id','').replace(G,''); s=o.get('script','').split('EventScript_')[-1]; t=re.search(r'trainerbattle\w*\s+(TRAINER_\w+)',blq.get(o.get('script'),''))
    if t and t.group(1) in T: return CLASE.get(T[t.group(1)],g)
    if (m,s,g) in MAPA: return MAPA[m,s,g]
    for p,de,a in GUION:
        if g==de and re.match(p,s): return a
    if g=='NINJA_BOY' and o.get('trainer_type')=='TRAINER_TYPE_NONE' and 'Pyramid' not in m and 'Dome' not in m: return 'LITTLE_BOY'      # Emerald's stand-in for any small child
    return g
def main():
    T=entrenadores(); C=collections.Counter()
    for f in sorted(glob.glob('data/maps/*/map.json')):
        m=f.split('/')[2]
        if m.endswith('_Frlg'): continue
        s=open(f).read(); O=json.loads(s).get('object_events') or []; p=f'data/maps/{m}/scripts.inc'; blq={q.split('::')[0]:q for q in re.split(r'^(?=\w+::)',open(p).read(),flags=re.M)} if os.path.exists(p) else {}
        it=iter(O)
        def cambia(x):
            o=next(it); assert o['graphics_id']==x.group(2),(m,x.group(2)); n=debe(m,o,blq,T); v=x.group(2).replace(G,'')
            if n!=v: C[v,n]+=1
            return x.group(1)+G+n if n!=v else x.group(0)
        O=[o for o in O if 'graphics_id' in o]; it=iter(O); n=re.sub(r'("graphics_id": ")(\w+(?:\([^"]*\))?)',cambia,s)
        if n!=s: json.loads(n); open(f,'w').write(n)
    for (a,b),k in sorted(C.items()): print(f'{k:3} {a} -> {b}')
if __name__=='__main__': main()
