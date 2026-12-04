from itertools import permutations, product
from collections import defaultdict
Qs=['Τ']*4+['Κ']*4+['Π']; order=[0,1,2,3,0,1,2,3,0]
def run(variant,strict):
    def sims(perm):
        res=set()
        for r1,r2 in product([0,1],repeat=2):
            ans=[]
            for i,(q,c) in enumerate(zip(Qs,order)):
                a=perm[c]
                if a=='Λ': v=(q=='Λ')
                elif a=='Τ': v=not(q=='Τ')
                elif a=='Π': v=ans[-1] if ans else bool(r1)
                else:
                    if i==0: v=bool(r2)
                    elif variant=='self': v=(Qs[i-1]=='Κ')
                    else: v=(perm[order[i-1]]==Qs[i-1])  # για το ζώο που ρωτήθηκε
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
for v in ['self','prev']:
    for st in [True,False]:
        print(v,st,run(v,st))
