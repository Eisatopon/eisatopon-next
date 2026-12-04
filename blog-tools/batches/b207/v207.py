import itertools,math
from fractions import Fraction as F
# 0 muddy-children style for small n: all n have errors; announcement; resign at meeting n
def sim(n):
    # worlds: subsets with error (nonempty after announcement); actual all n
    worlds=[w for w in itertools.product([0,1],repeat=n) if any(w)]
    actual=tuple([1]*n); t=0
    while True:
        t+=1
        def knows(i,w,W): return len({v[i] for v in W if all(v[j]==w[j] for j in range(n) if j!=i)})==1
        res=[i for i in range(n) if knows(i,actual,worlds)]
        if res: return t,len(res)
        worlds=[w for w in worlds if not any(knows(i,w,worlds) and w[i] for i in range(n))]
print('0',[sim(n) for n in range(1,6)])
print('2',[n for n in range(2,400) if all(n%d==1 for d in (3,5,7)) and all(n%d!=1 for d in (2,4,6,8))])
print('3 minutes',[t for t in range(60) if 6*t==120])
print('4',9999**2,10000**2)
seq=[458,45,90,9,18,36,72,7,14]
ok=all((b==2*a) or (b==a//10) for a,b in zip(seq,seq[1:])); print('7',ok)
x=F(1); ints=[]
for i in range(14):
    if x.denominator==1: ints.append(x)
    x=x+1/x
print('8',ints)
print('9',21+16+21)
cnt=0
for n in range(20000,100000):
    if set(str(n))<=set('02468') and set(str(n+24680))<=set('02468'): cnt+=1
print('10',cnt)
print('11',[(W,6000-W) for W in range(6001) if 6*W==10*(6000-W)])
s='6437051928'
print('12',max(int(''.join(c)) for c in itertools.combinations(s,5)))
sol=[]
for x in range(1,2000):
    for b in range(1,x):
        h=math.isqrt(x*x-b*b)
        if h*h!=x*x-b*b: continue
        b1=b-14; h1=h+8; b2=b+21; h2=h-27
        if b1>0 and h2>0 and b1*b1+h1*h1==x*x and b2*b2+h2*h2==x*x: sol.append((x,b,h))
print('14',sol)
print('15',F(3*math.comb(7,2),math.comb(10,3)))
