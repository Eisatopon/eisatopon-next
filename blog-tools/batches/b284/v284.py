from itertools import permutations as P, product, combinations
# 2
w={('A','B'):2,('A','E'):7,('A','C'):3,('A','D'):2,('B','C'):3,('B','E'):2,('B','D'):7,('C','D'):3,('C','E'):3,('D','E'):2}
d=lambda x,y:w.get((x,y)) or w[(y,x)]
best=None;Y=set()
for p in P('ABCDE'):
    b,g,wh,y,r=p
    t=d(b,g)+d(g,wh)+d(wh,y)+2*d(y,r)+d(y,b)
    if best is None or t<best: best=t;Y={y}
    elif t==best: Y.add(y)
print(2,best,sorted(Y))
# 3
c=0
for A,B,C,D,E,F in product(range(10),repeat=6):
    if A>D and B>E and C>F and D>0 and 100*(A+D)+10*(B+E)+C+F==1234:
        # tile counts: each digit at least 3 tiles -> no digit more than 3 times ok
        if max([A,B,C,D,E,F].count(x) for x in range(10))<=3: c+=1
print(3,c)
# 6 greedy max number with digit sum 200 from subsequence
N=''.join(map(str,range(1,51)))
from functools import lru_cache
import sys; sys.setrecursionlimit(10000)
@lru_cache(None)
def best(i,s):
    # max-length then lexicographic: return best string from N[i:] with digit sum s (or None)
    if s==0: return ''
    if i>=len(N): return None
    a=best(i+1,s)
    dg=int(N[i]); b=None
    if dg<=s:
        r=best(i+1,s-dg)
        if r is not None: b=N[i]+r
    cands=[x for x in (a,b) if x is not None]
    if not cands: return None
    return max(cands,key=lambda x:(len(x.lstrip('0')) if x else 0, x)) if True else None
M=best(0,200)
print(6,M[:10],len(M),sum(map(int,M)))
# 7 Venn: K,M(mayo),U(mustard)
sol=[]
for reg in product(range(126),repeat=0): pass
for all3 in range(0,48):
    none=all3/2
    if none!=int(none): continue
    two=2*all3
    KU=32; UM=5; KM=two-KU-UM
    if KM<0: continue
    Konly=82-KU-KM-all3; Monly=47-UM-KM-all3; Uonly=80-KU-UM-all3
    if min(Konly,Monly,Uonly)<0: continue
    if Konly+Monly+Uonly+two+all3+none==125: sol.append(all3)
print(7,sol)
# 9
names=['Ha','Sl','Do','Dp','Sn','Gr','Ba']
for p in P(range(1,8)):
    q=dict(zip(names,p))
    if q['Sl']-q['Ha']!=q['Dp']-q['Do'] or q['Sl']-q['Ha']<=0: continue
    if q['Sl']%2 or q['Gr']%2 or q['Dp']%2==0: continue
    if not(q['Sn']>q['Dp'] and q['Do']>q['Sl']): continue
    print(9,sorted(names,key=q.get))
# 12
sc=[40,39,24,23,17,16]
from itertools import combinations_with_replacement as CR
for T in (120,110,100): print(12,T,[c for c in CR(sc,6) if sum(c)==T])
# 14
R=[(n,'L' if n%2 else 'R') for n in range(1,200)]
S=[(2+2*k,'L' if k%2==0 else 'R') for k in range(100)]
Tm=[(3+3*k,'L' if k%2==0 else 'R') for k in range(70)]
dR=dict(R);dS=dict(S);dT=dict(Tm)
com=[n for n in range(1,200) if n in dR and n in dS and n in dT]
print(14,com[0],[n for n in com if dR[n]==dS[n]==dT[n]=='R'][:1],[n for n in com if dR[n]==dS[n]==dT[n]=='L'][:1])
