import itertools,random,math
from fractions import Fraction as F
from math import isqrt,lcm
t=[n for n in range(1,10**7) if (n*n-n)%(10**len(str(n)))==0] if False else None
# efficient automorphic: n^2≡n mod 10^k
res=[]
for k in range(1,8):
    M=10**k
    for r in range(M//10 if k>1 else 1, M):
        pass
# smarter: solutions of n(n-1)≡0 mod 10^k are n≡0/1 mod 2^k and 5^k
for k in range(1,8):
    M=10**k
    for a in (0,1):
        for b in (0,1):
            n=next(x for x in range(M) if x%2**k==a and x%5**k==b) if False else None
from sympy.ntheory.modular import crt
for k in range(1,8):
    for a in (0,1):
        for b in (0,1):
            n=int(crt([2**k,5**k],[a,b])[0])
            if 10**(k-1)<=n<10**k: res.append(n)
res=sorted(set(res)); print('0',len(res),res)
assert all(n*n%10**len(str(n))==n for n in res)
# 2 self-referential choices: truth vector consistent
opts='abcdef'
sols=[]
for T in itertools.product([0,1],repeat=6):
    a,b,c,d,e,f=T
    ok = a==(b and c and d and e and f) and b==(not(c or d or e or f)) and c==(a and b) and d==(a+b+c==1) and e==(not(a or b or c or d)) and f==(not(a or b or c or d or e))
    if ok: sols.append(T)
print('2',sols)
# 4 smallest positive, each op once, numbers once
ops=['*','+','/','-']
best_np=None;best_p=None
def allparen(ts):
    if len(ts)==1: yield ts[0]; return
    for i in range(1,len(ts),2):
        for l in allparen(ts[:i]):
            for r in allparen(ts[i+1:]): yield f'({l}{ts[i]}{r})'
vals_np=set();vals_p=set()
for nums in itertools.permutations([4,5,6,7,8]):
    for op in itertools.permutations(ops):
        toks=[str(nums[0])]
        for o,n in zip(op,nums[1:]): toks+= [o,'F(%d)'%n]
        toks[0]='F(%s)'%toks[0]
        v=eval(''.join(toks)); vals_np.add(v)
        for e in allparen(toks):
            try: vals_p.add(eval(e))
            except ZeroDivisionError: pass
print('4 noparen',min(v for v in vals_np if v>0),' paren',min(v for v in vals_p if v>0))
# 6
l=[]
for k in range(1,31):
    rest=[d for d in range(1,32) if d not in (k,k+1)]
    N=1
    for d in rest: N=lcm(N,d)
    if N%k and N%(k+1): l.append((k,k+1))
print('6',l)
# 8 harmonic
print('8',[n for n in range(2,2000) if sum(F(1,k) for k in range(1,n+1)).denominator==1][:3] if False else 'check below')
H=F(1)
for n in range(2,400):
    H+=F(1,n); assert H.denominator!=1
print('8 none up to 400')
# 9 square 12 circles 4 per side sum 25: corners c0..c3, sides 2 each
cnt=0;ex=None
for corners in itertools.combinations(range(1,13),4):
    rest=[x for x in range(1,13) if x not in corners]
    for cp in itertools.permutations(corners):
        if cp[0]!=min(cp): continue
        need=[25-cp[i]-cp[(i+1)%4] for i in range(4)]
        # partition rest into 4 pairs with sums need
        def rec(i,avail):
            if i==4: return [[]]
            out=[]
            for p in itertools.combinations(sorted(avail),2):
                if sum(p)==need[i]:
                    for r in rec(i+1,avail-set(p)): out.append([p]+r)
            return out
        for r in rec(0,set(rest)):
            cnt+=1; ex=ex or (cp,r)
print('9',cnt,ex)
# 11
random.seed(3); N=10**6; ok=0
for _ in range(N):
    x,y=sorted((random.random(),random.random())); a,b,c=x,y-x,1-y
    ok+= max(a,b,c)<0.5
print('11',ok/N)
# 14 billiard
x=y=0; dx=dy=1; hits=0
while True:
    x+=dx;y+=dy
    if (x,y) in [(0,0),(12,0),(0,10),(12,10)]: break
    h=False
    if x in (0,12): dx=-dx; h=True
    if y in (0,10): dy=-dy; h=True
    hits+=h
print('14',hits,(x,y))
print('16',[n for n in range(1000,10000) if n==int(str(n)[2])*int(str(n)[3])**int(str(n)[0])])
N=int('4'*2022+'8'*2021+'9'); r=isqrt(N); print('17',r*r==N, str(r)[:5], len(str(r)), str(r)==('6'*2021+'7'))
# 18
a,b=F(1,12),F(1,15); assert 2*a+5*b==F(1,2) and 3*(a+b)==F(45,100); print('18 ok')
