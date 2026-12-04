from itertools import permutations, product
from collections import defaultdict
Qs=['Τ']*4+['Κ']*4+['Π']; order=[0,1,2,3,0,1,2,3,0]
def run(gv,pv,strict):
    def sims(perm):
        res=set()
        for rs in product([0,1],repeat=4):
            ans=[]; ri=iter(rs)
            for i,(q,c) in enumerate(zip(Qs,order)):
                a=perm[c]
                if a=='Λ': v=(q=='Λ')
                elif a=='Τ': v=not(q=='Τ')
                elif a=='Π':
                    if pv=='last': v=ans[-1] if ans else bool(next(ri))
                    else: v=ans[i-4] if i>=4 else bool(next(ri))  # δική του προηγούμενη
                else:
                    if gv=='own': v=(Qs[i-4]=='Κ') if i>=4 else bool(next(ri))
                    elif gv=='self': v=(Qs[i-1]=='Κ') if i else bool(next(ri))
                    else: v=(perm[order[i-1]]==Qs[i-1]) if i else bool(next(ri))
                ans.append(v)
            res.add(tuple(ans))
        return res
    perms=[''.join(p) for p in permutations('ΛΤΠΚ')]
    obs=defaultdict(set)
    for p in perms:
        for s in sims(p): obs[s].add(p)
    out=set()
    for s in obs:
        c=lambda k:set().union(*[obs[t] for t in obs if t[:k]==s[:k]])
        c4,c8,c9=c(4),c(8),c(9)
        g=lambda C:{p.index('Κ') for p in C}; j=lambda C:{p.index('Τ') for p in C}
        ok=len(g(c4))==1 and len(c8)>1 and len(j(c8))==1 and len(c9)==1 and s[8]
        if strict: ok=ok and len(j(c4))>1
        if ok: out.add((s,tuple(c9)))
    return out
for gv in ['own','self','prev']:
  for pv in ['last','own']:
    for st in [True,False]:
        r=run(gv,pv,st); print(gv,pv,st,len(r),{x[1] for x in r})
