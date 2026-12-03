import itertools
print('0',next(n for n in range(2,10**4) if sum(int(d)**3 for d in str(n))==n))
C=['K','Gy','R','Pu','Pk','Y','Bl','Gr','O']
rows=[(['K','Gy','R','Pu'],0,2),(['Pk','R','Pu','Y'],1,1),(['Bl','Gr','Pk','O'],0,1),(['Pu','Pk','O','Bl'],0,1),(['O','Y','Gy','Pk'],2,1)]
def score(g,s):
    b=sum(x==y for x,y in zip(g,s))
    from collections import Counter
    cg=Counter(x for x,y in zip(g,s) if x!=y);cs=Counter(y for x,y in zip(g,s) if x!=y)
    w=sum(min(cg[c],cs[c]) for c in cg)
    return b,w
sols=[s for s in itertools.product(C,repeat=4) if all(score(g,s)==(b,w) for g,b,w in rows)]
print('5',sols)
from fractions import Fraction as F
print('12',sum(range(-33,66)),len(range(-33,66)))
print('14',2*169)
a=[2,9,20,37,64,107];d=[a[i+1]-a[i] for i in range(5)];dd=[d[i+1]-d[i] for i in range(4)];print('17',d,dd,107+d[-1]+dd[-1]+dd[-2])
s='234567898765432';best=(0,)
for cuts in itertools.combinations(range(1,len(s)),4):
    parts=[s[i:j] for i,j in zip((0,)+cuts,cuts+(len(s),))]
    p=1
    for x in parts:p*=int(x)
    best=max(best,(p,parts))
print('19',best)
print('7',6+3,12+4,7+6,5+5)
