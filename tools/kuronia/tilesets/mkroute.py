s=open('/tmp/kt/town3.py').read()
def between(a,b):
    i=s.index(a); return s[i:s.index(b,i)]
head=s[:s.index("# The layout is that of Littleroot")]
head=head.replace("OX, OY, W, H = 8, 5, 44, 39","OX, OY, W, H = 8, 5, 44, 44")
rim=between("for x, y in sorted(lake):\n    w = lambda","# The wood: trees").replace("(b > 0 and a == 0)","(b > 0 and a == 0)")
trees=between("corners = set()" if "corners = set()" in s else "cells = {(x + a, y + b) for x, y in wood","def shade(")
if "def tree(" in trees: trees=trees[:trees.index("def tree(")]
slim=between("def slim(x, y):","SLIM = ["); 
i=s.index("# A big tree's crown is 3 pixels wider"); j=s.index("_r = np.random.default_rng(3)"); crown=s[i:j]
crown=crown[:crown.index("t = at(10, 13)")] if "t = at(10, 13)" in crown else crown
tail=s[s.index("beh = {**{d: 0x69 for d in doors}"):s.index("if '--write' in sys.argv:")]
route=open('/tmp/kt/route101.py').read()
out=head+route.replace('#RIM#',rim).replace('#TREES#',trees).replace('#SLIM#',slim).replace('#CROWN#',crown)+tail
out=out.replace('range(6) if part == 0 else range(10)','range(6) if part == 0 else range(11)')+open('/tmp/kt/route_write.py').read()
out=out.replace("/tmp/kt/o3.pkl","/tmp/kt/o4.pkl").replace("{**{d: 0x69 for d in doors}, (10, 0): NORTH_WARP, (11, 0): NORTH_WARP}","dict(BEH)")
open('/tmp/kt/r101.py','w').write(out)
