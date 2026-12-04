from itertools import permutations, product
from fractions import Fraction as F
from collections import defaultdict
# 0 ζώα: Λ αλήθεια, Τ ψέμα, Π επαναλαμβάνει την τελευταία απάντηση (αν πρώτη: τυχαία),
# Κ απαντά ειλικρινά την προηγούμενη ερώτηση (για τον εαυτό της· αν πρώτη: τυχαία)
Qs=['T']*4+['K']*4+['P']
order=[0,1,2,3,0,1,2,3,0]
def sims(perm):
    res=set()
    for r1,r2 in product([0,1],repeat=2):
        ans=[];
        for i,(q,c) in enumerate(zip(Qs,order)):
            a=perm[c]
            if a=='Λ': v=(q=='Λ') if False else (a==q)
            if a=='Λ': v=(q=='Λ')
            elif a=='Τ': v=not(q=='Τ')
            elif a=='Π': v=ans[-1] if ans else bool(r1)
            else: v=(('Κ'==Qs[i-1]) if i>0 else bool(r2))
            ans.append(v)
        res.add(tuple(ans))
    return res
Qs=['Τ']*4+['Κ']*4+['Π']
perms=[''.join(p) for p in permutations('ΛΤΠΚ')]
obs=defaultdict(set)
for p in perms:
    for s in sims(p): obs[s].add(p)
sols=[]
for s in obs:
    def cands(k): return set().union(*[obs[t] for t in obs if t[:k]==s[:k]])
    c4,c8,c9=cands(4),cands(8),cands(9)
    gir=lambda C:{p.index('Κ') for p in C}; jac=lambda C:{p.index('Τ') for p in C}
    if len(gir(c4))==1 and len(jac(c4))>1 and len(c4)>1 and len(jac(c8))==1 and len(c8)>1 and len(c9)==1 and s[8]==True:
        sols.append((s,c9))
print('0',sols)
# 1 αυτοαναφορικό: Q10 είτε λέξη είτε αριθμός
S=[]
for q4 in range(-40,41):
  q1=q4*q4
  if q4==0: continue
  for q2,q6 in product(range(0,11),range(1,11)):
    for q3,q5,q7,q9 in product([True,False],repeat=4):
      for q10 in ['λέξη','σωστό','λάθος']+list(range(-50,200)):
        nums=[q1,q2,q4,q6]+([q10] if isinstance(q10,int) else [])
        # q8 μέσος όρος μαζί με τον εαυτό του: q8=(sum+q8)/(k+1) => q8=sum/k
        q8=F(sum(nums),len(nums)); allnums=nums+[q8]
        if q1!=sum(allnums): continue
        A=[q1,q2,q3,q4,q5,q6,q7,q8,q9,q10]
        if q2!=sum(1 for a in A if a is True or a=='σωστό'): continue
        if q3!=all(x>0 for x in allnums): continue
        if q5!=all(q1>x for x in allnums[1:] ): continue
        same=sum(1 for a in A if (type(a)==type(q6) or isinstance(a,F)) and not isinstance(a,bool) and a==q6)
        if q6!=same: continue
        if q7!=(q6>q2): continue
        if q9!=(q8==(q6-q2)-q6*q4): continue
        S.append(A)
print('1',len(S)); [print('  ',a) for a in S[:10]]
