from collections import defaultdict
pairs=[(x,y) for x in range(2,100) for y in range(x,100) if x+y<100]
byP=defaultdict(list);byS=defaultdict(list)
for p in pairs: byP[p[0]*p[1]].append(p);byS[sum(p)].append(p)
# 1. G (product) cannot find
s1=[p for p in pairs if len(byP[p[0]*p[1]])>1]
# 2. A (sum) knew G couldn't: all pairs with that sum have ambiguous product
goodS={s for s in byS if all(len(byP[q[0]*q[1]])>1 for q in byS[s])}
s2=[p for p in s1 if sum(p) in goodS]
# 3. G now knows: among pairs with his product, exactly one has sum in goodS
s3=[p for p in s2 if sum(1 for q in byP[p[0]*p[1]] if sum(q) in goodS)==1]
# 4. A now knows: among pairs with his sum, exactly one in s3
s4=[p for p in s3 if sum(1 for q in byS[sum(p)] if q in s3)==1]
print(s4)
# 9 computers: types T(ruth),L(ie),R(andom); find question to one computer X about others, decide which to buy
import itertools
perms=list(itertools.permutations('TLR'))
# question: ask computer 0 "Is computer 1 the random one?" ; answers possible
def answers(asked,truth):
    t=asked
    if t=='T': return {truth}
    if t=='L': return {not truth}
    return {True,False}
for qtype in 'TLR':
  for buy_yes in (1,2):
    buy_no=3-buy_yes
    ok=True
    for p in perms:
        truth=(p[1]==qtype)
        for a in answers(p[0],truth):
            b=buy_yes if a else buy_no
            if p[b]=='L': ok=False
    print('9 ask comp0: is comp1',qtype,'? yes->buy',buy_yes,'no->buy',buy_no,ok)
