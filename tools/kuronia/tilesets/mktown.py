# mktown.py PLAN WxH PICKLE OUT.py : a town's plan (oldale.py...) with the pieces and rules of remaster.py. Then: python3 OUT.py DIR
import sys
plan,size,pk,dst=sys.argv[1:5]; Wd,Ht=size.split("x")
s=open('/tmp/kt/town3.py').read()
def between(a,b):
    i=s.index(a); return s[i:s.index(b,i)]
head=s[:s.index("# The layout is that of Littleroot")].replace("OX, OY, W, H = 8, 5, 44, 39",f"OX, OY, W, H = 8, 5, {Wd}, {Ht}")
trees=between("cells = {(x + a, y + b) for x, y in wood","def shade(")
shade=between("def shade(","house = cut(")
slim=between("def slim(x, y):","SLIM = [")
bench=between("# A bench of our own","bench = art(")+"bench = art(BENCH, K, 32, 32)\n"
i=s.index("# A big tree's crown is 3 pixels wider"); crown=s[i:s.index("_r = np.random.default_rng(3)")]
tail=s[s.index("beh = {**{d: 0x69 for d in doors}"):s.index("if '--write' in sys.argv:")]
p=open(plan).read()
for k,v in dict(TREES=trees,SHADE=shade,SLIM=slim,BENCH=bench,CROWN=crown).items(): p=p.replace('#'+k+'#\n',v)
out=head+p+tail
out=out.replace('range(6) if part == 0 else range(10)','range(6) if part == 0 else range(13)').replace('/tmp/kt/o3.pkl',pk).replace("{**{d: 0x69 for d in doors}, (10, 0): NORTH_WARP, (11, 0): NORTH_WARP}","dict(BEH)")
out=out.replace("import pickle; pickle.dump(dict(grid=grid","import pickle; pickle.dump(dict(corners_=corners,slims_=SLIM_LOG,bushes_=BUSH_LOG,benchraw=bench,wood=wood,open_=open_,doors=doors,grid=grid")
open(dst,'w').write(out)
