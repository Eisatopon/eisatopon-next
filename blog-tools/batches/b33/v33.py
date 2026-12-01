import itertools, math
from fractions import Fraction as F
# 0 cookies
ok=lambda n:any((n-6*a)%5==0 and n-6*a>=0 for a in range(n//6+1))
print('cookies 58',ok(58),'max impossible',max(n for n in range(1,200) if not ok(n)))
# 1 apartments
print('apts',[(k,80-k) for k in range(0,81) if (300+20*k)*(80-k)==35000])
# 2 dogs
for L,S,C in itertools.product([0,1],repeat=3):
    if (L or S or C) and (not(L and not S) or C) and ((C and S) or (not C and not S)) and (not C or L): print('dogs',L,S,C)
print('choc',0.9**5)
# 4 pingpong: DFS
names='MTS';target=(10,15,17);res=set()
def dfs(players,rest,cnt,g,hist):
    if g==21:
        if tuple(cnt)==target: res.add(hist[1])
        return
    a,b=players
    for loser in (a,b):
        c=list(cnt);c[a]+=1;c[b]+=1
        if any(c[i]>target[i] for i in range(3)):continue
        w=b if loser==a else a
        dfs((w,rest),loser,c,g+1,hist+[names[loser]])
for r in range(3):
    p=tuple(i for i in range(3) if i!=r); dfs(p,r,[0,0,0],0,[])
print('pingpong loser of game2',res)
# 6 gcd strategy: bits mod 64 then mod 3
def play(x):
    q=0;r=0  # know x ≡ r mod 2^k
    for k in range(6):
        # ask gcd(x+M, 2^(k+1)) with M≡-r mod 2^(k+1), M in 1..99
        mod=2**(k+1);M=(-r)%mod or mod
        g=math.gcd(x+M,mod);q+=1
        if g<mod: r=r+2**k  # x+M not divisible by 2^(k+1) -> bit k is 1
    cands=[y for y in range(1,100) if y%64==r%64]
    if len(cands)>1:
        g=math.gcd(x+3,3);q+=1  # M=3,N=3 -> tells x mod 3==0
        # use distinct mod3? cands differ by 64≡1 mod3, so need full residue: two queries? check
        cands=[y for y in cands if (math.gcd(y+3,3)==g)]
    return q,cands
bad=[x for x in range(1,100) if play(x)[1]!=[x] or play(x)[0]>7]
print('gcd bad',bad)
print('gens',sum([3,9,24,69,207,621,1863]))
# 8 dog
f=lambda x:x/13+math.hypot(13,20-x)/5
xs=min((f(i/10000),i/10000) for i in range(0,200001));print('dog',xs,20-65/12)
# 10
print('paint',1+F(3,4)/(F(1,4)+F(1,3)))
# 12 archery
vals=[40,39,24,23,17,16]
def combos(t):return [c for c in itertools.combinations_with_replacement(vals,6) if sum(c)==t]
for t in (120,110,100): print(t,combos(t))
# 14 coffee
milk=F(1,2)+3*F(1,4);cof=5-milk
print('coffee: milk jug empties',milk,'coffee left',4*milk-cof,'alt milk needed > jug',F(cof,4),milk)
print('hockey',[(W,T,L,W-L) for W in range(51) for L in range(51-W) for T in [50-W-L] if 3*W+T-L==76][:3])
# 17 partial sums
s=0;c=F(1)
for n in range(1,2001): c=c*(2*n-1)/(2*n); s+=c
print('walk partial sum',float(s))
# 19 apples: day t+3=3*day t, Monday t+7=2*Monday t => linear
import sympy as sp
a=sp.symbols('a0:30');eq=[sp.Eq(a[t+3],3*a[t]) for t in range(27)]+[sp.Eq(a[t+7],2*a[t]) for t in (0,7,14) if t+7<30]
print('apples',sp.solve(eq,a))
