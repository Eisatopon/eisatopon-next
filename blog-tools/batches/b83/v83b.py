from functools import lru_cache
import itertools
def matchings(lst):
    if not lst: yield [];return
    a=lst[0]
    for i in range(1,len(lst)):
        b=lst[i];rest=lst[1:i]+lst[i+1:]
        for m in matchings(rest): yield [(a,b)]+m
@lru_cache(None)
def best(teams):
    teams=tuple(sorted(teams))
    if len(teams)==1: return 0
    res=99
    for M in matchings(list(teams)):
        cost=sum(1 for a,b in M if abs(a-b)>4)
        if cost>=res: continue
        choices=[]
        for a,b in M:
            if a==1: choices.append((1,))
            elif b==1: choices.append((1,))
            else: choices.append((a,b))
        sub=min(best(tuple(sorted(w))) for w in itertools.product(*choices)) if len(teams)<=8 else None
        if sub is None:
            sub=99
            for w in itertools.product(*choices):
                v=best(tuple(sorted(w)))
                if v<sub: sub=v
                if cost+sub>=res: pass
        res=min(res,cost+sub)
    return res
# speed: precompute best for 8-sets lazily; for 16 use branch & bound ordering by cost
teams=list(range(1,17))
ms=sorted(matchings(teams),key=lambda M:sum(1 for a,b in M if abs(a-b)>4))
print('matchings',len(ms))
res=99
for M in ms:
    cost=sum(1 for a,b in M if abs(a-b)>4)
    if cost>=res: break
    choices=[(1,) if 1 in (a,b) else (a,b) for a,b in M]
    for w in itertools.product(*choices):
        v=cost+best(tuple(sorted(w)))
        if v<res: res=v;print('new best',res,M,sorted(w))
        if res==cost: break
print('12',res)
def recon(teams):
    teams=tuple(sorted(teams))
    if len(teams)==1: return []
    target=best(teams)
    for M in matchings(list(teams)):
        cost=sum(1 for a,b in M if abs(a-b)>4)
        choices=[(1,) if 1 in (a,b) else (a,b) for a,b in M]
        for w in itertools.product(*choices):
            if cost+best(tuple(sorted(w)))==target:
                return [(M,sorted(w))]+recon(tuple(sorted(w)))
for r in recon((1,3,5,7,9,11,13,15)): print(r)
