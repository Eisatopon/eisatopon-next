from itertools import permutations,product
import math
print('5',[(m,math.isqrt(m*(m+1)//2)) for m in range(51,500) if math.isqrt(m*(m+1)//2)**2==m*(m+1)//2])
P={'A':'RKYGB','B':'KGYBR','C':'RGBKY','D':'GBRYK','E':'BRKYG','F':'KBYRG','G':'RGKBY','H':'KGBRY','I':'KYBGR','J':'YBRKG','K':'YBKGR','L':'BKYRG','M':'BGRKY','N':'RYGBK','O':'GRYBK'}
can=lambda s:min(s[i:]+s[:i] for i in range(5))
from collections import defaultdict
g=defaultdict(list)
for k,s in P.items(): g[can(s)].append(k)
print('11',dict(g))
# 12
L='ABCDEFGHI'
def v(w,m): return int(''.join(str(m[c]) for c in w))
sols=[]
for p in permutations(range(10),9):
    m=dict(zip(L,p))
    if 0 in (m['A'],m['D'],m['G'],m['I']): continue
    if v('ABCB',m)-v('DEFC',m)!=v('GAFB',m): continue
    if v('DH',m)*v('AB',m)!=v('IEI',m): continue
    if v('GGE',m)+v('DEBB',m)!=v('DHDG',m): continue
    if v('ABCB',m)!=v('DH',m)*v('GGE',m): continue
    if v('DEFC',m)+v('AB',m)!=v('DEBB',m): continue
    if v('GAFB',m)-v('IEI',m)!=v('DHDG',m): continue
    sols.append(m)
print('12',len(sols),[{k:m[k] for k in L} for m in sols])
S={1,3,8,120}
print('17',[x for x in range(0,2000) if x not in S and all(math.isqrt(x*s+1)**2==x*s+1 for s in S)])
# 18
cards=[(r,s) for r in 'KQ' for s in 'HS']
res=[]
for t in permutations([(r,s) for r in 'KQJ' for s in 'HSDC'],3):
    pass
def ok(t):
    def cnt(i,side,pred):
        rng=range(i+1,3) if side=='R' else range(0,i)
        return sum(pred(t[j]) for j in rng)
    c1=any(t[i][0]=='K' and 1<=cnt(i,'R',lambda c:c[0]=='Q')<=2 for i in range(3))
    c2=any(t[i][0]=='Q' and 1<=cnt(i,'L',lambda c:c[0]=='Q')<=2 for i in range(3))
    c3=any(t[i][1]=='H' and 1<=cnt(i,'L',lambda c:c[1]=='S')<=2 for i in range(3))
    c4=any(t[i][1]=='S' and 1<=cnt(i,'R',lambda c:c[1]=='S')<=2 for i in range(3))
    return c1 and c2 and c3 and c4
allc=[(r,s) for r in 'KQJ' for s in 'HSDC']
print('18',[t for t in permutations(allc,3) if ok(t)])
inc=lambda n:list(str(n))==sorted(str(n))
print('10',[n for n in range(10,10**6) if inc(n) and inc(n*n)][-12:])
