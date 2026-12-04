import itertools
from fractions import Fraction as F
s='85522'
orig=sorted({int(s[:i]+d+s[i:]) for i in range(6) for d in '0123456789' if not (i==0 and d=='0') and int(s[:i]+d+s[i:])%3==0})
print('desp',len(orig),orig)
print('fence',[k for k in range(16,29) if F(32,10)*(k-16)+F(29,10)*(28-k)==36])
def tram(n,steps=10000):
    for _ in range(steps):
        if n==0: return 'empty'
        n = n-7 if n>=7 else n+5
    return 'never'
print('tram300',tram(300),'never set',[n for n in range(1,400) if tram(n)=='never'])
print('shapes',[(o,q,d) for o in range(1,10) for q in range(10) for d in range(1,10) if len({o,q,d})==3 and 3*(100*o+10*q+d)==111*d])
best=0
for N in range(17,60):
    occ=set(range(5,8))|set(range(N-9,N-6))
    if occ&set([]) : pass
    if min(occ)<1 or N-9<=7: continue
    free=[i for i in range(1,N+1) if i not in occ]
    # place 4 buses (3 consecutive free spots), after which no 3 consecutive free remain
    starts=[i for i in range(1,N-1) if all(j in free for j in (i,i+1,i+2))]
    for c in itertools.combinations(starts,4):
        used=set()
        ok=True
        for st in c:
            sp={st,st+1,st+2}
            if sp&used: ok=False;break
            used|=sp
        if not ok: continue
        rem=set(free)-used
        if not any(all(j in rem for j in (i,i+1,i+2)) for i in range(1,N-1)): best=max(best,N)
print('buses',best)
print('clap T',[t for t in range(0,16) if (90-t)%7==0],'P',[t for t in range(0,16) if (90-t)%13==0])
print('dog',(70+90)//2)
print('AB',[(a,b,111*a+b) for a in range(1,10) for b in range(10) if a!=b and 111*a+b==100*a+10*b+1])
from sympy import primerange
P=list(primerange(2,200))
res=[]
for k in (3,4,5):
    for c in itertools.combinations(P[:30],k):
        S=set(c)
        if all(p+q-7 in S for p,q in itertools.combinations(c,2)): res.append(c)
print('primes all-pairs',res)
res2=[c for c in itertools.combinations(P[:25],3) if any(p+q-7 in c for p,q in itertools.combinations(c,2))]
print('primes some-pair count',len(res2),res2[:5])
# expected children
import random
random.seed(1);N=10**6;t=0
for _ in range(N):
    k=1;f=random.random()<.5
    while True:
        k+=1
        if (random.random()<.5)!=f: break
    t+=k
print('kids',t/N)
print('n',[(p,q,r,p*q*r) for p,q,r in itertools.combinations(list(primerange(2,1000)),3) if (p+1)*(q+1)*r-p*q*r==915])
# chess score sequences
half=[F(k,2) for k in range(0,15)]
cnt=set()
def rec(seq):
    if len(seq)==8:
        s=sorted(seq)
        if sum(s)!=28: return
        if all(sum(s[:k])>=F(k*(k-1),2) for k in range(1,9)) and s[6]==sum(s[:4]): cnt.add(sum(s[:4]))
        return
    lo=0 if not seq else seq[-1]+F(1,2)
    for v in half:
        if v>=lo and v<=7: rec(seq+[v])
rec([])
print('chess L values',cnt)
