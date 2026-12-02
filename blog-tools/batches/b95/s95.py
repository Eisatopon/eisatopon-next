import itertools
from fractions import Fraction as F
exec(open('v95.py').read().split('sols=set()')[0].split('# 11')[1])
digs=['6','2','3','3','5']
found=set()
for perm in set(itertools.permutations(digs)):
    # split into groups (concatenation of consecutive in perm)
    for cuts in itertools.product([0,1],repeat=4):
        groups=[];cur=perm[0]
        for d,c in zip(perm[1:],cuts):
            if c: cur+=d
            else: groups.append(cur);cur=d
        groups.append(cur)
        if len(groups)>4: continue
        for v,e in ex([F(int(g)) for g in groups]):
            if v==903: found.add(e)
print(len(found),sorted(found,key=len)[:8])
