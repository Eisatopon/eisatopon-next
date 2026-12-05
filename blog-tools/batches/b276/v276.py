from fractions import Fraction as F
from itertools import product, permutations
import math, random, cmath
# 0 ρολόγια: για t και t+30 λεπτά οι άκρες είναι συμμετρικές ως προς το κέντρο
random.seed(3)
for trial in range(200):
    D=complex(random.uniform(-5,5),random.uniform(-5,5))
    cl=[(complex(random.uniform(-5,5),random.uniform(-5,5)),random.uniform(.1,1),random.uniform(0,2*math.pi)) for _ in range(50)]
    Sc=sum(abs(D-c) for c,_,_ in cl)
    best=max(sum(abs(D-(c+r*cmath.exp(1j*(a+2*math.pi*k/720)))) for c,r,a in cl) for k in range(720))
    assert best>Sc
print('0 ok')
# 2 Nim
b=[5,6,7,8]; x=5^6^7^8
print('2',[(i,b[i]-(b[i]^x)) for i in range(4) if b[i]^x<b[i]])
# 4 σελίδες
ps=[p for p in range(1,200) if any(60*(p-1)<N<=60*p and 57*(p+1)<N<=57*(p+2) for N in range(1,20000))]
print('4',ps,min(ps)+max(ps))
# 5
print('5',F(18)/F(5,2))
# 6 βόλεϊ: 15 αγώνες χωρίς την Άννα
pl='ΒΧΔΕΦ'; from itertools import combinations
M=[]
for out in pl:
    rest=[p for p in pl if p!=out]; a=rest[0]
    for b_ in rest[1:]:
        p1=(a,b_); p2=tuple(x for x in rest if x not in p1); M.append((p1,p2))
res=set()
for o in product([0,1],repeat=15):
    w={p:6 for p in pl}
    for (p1,p2),r in zip(M,o):
        for q in (p1 if r==0 else p2): w[q]+=1
    if w['Δ']==12 and w['Φ']==18: res.add(w['Β'])
print('6 νίκες Βασίλη',res)
# 7
m=1
for k in range(2,2023): m=k+(m/2+F(1,2))
print('7',m)
# 8
def chain(n):
    return 1+max([chain(d) for d in range(1,n) if n%d==0],default=0)
print('8',chain(72))
# 9 γράφημα
E9=[('A','s'),('s','u1'),('s','d1'),('u1','u2'),('d1','d2'),('u2','u3'),('d2','d3'),('u3','u4'),('d3','d4'),('u4','t'),('d4','t'),('t','B')]
for c in '1234': E9+=[('u'+c,'d'+c),('d'+c,'u'+c)]
cnt=0
def dfs(v,used):
    global cnt
    if v=='B': cnt+=1; return
    for i,(a,b_) in enumerate(E9):
        if a==v and i not in used: dfs(b_,used|{i})
dfs('A',frozenset()); print('9',cnt)
# 10
sols=set()
for p in permutations([3,6,9,12]):
    A,B,C,D=p
    st=[A==2*D,B==3*D,C==4*D,D!=3]
    if sum(st)==2:
        sols.add(math.prod(v for v,s in zip(p,st) if not s))
print('10',sols)
# 11 12 νομίσματα: μη προσαρμοστικό σχήμα
W=[({1,2,3,4},{5,6,7,8}),({1,2,3,5},{4,9,10,11}),({1,6,9,12},{2,7,10,4})]
def out(c,s):
    return tuple((1 if c in L else -1 if c in R else 0)*s for L,R in W)
sig=[out(c,s) for c in range(1,13) for s in (1,-1)]
print('11 διακριτά',len(set(sig))==24 and (0,0,0) not in sig)
# 12 Plinko
blocked_a={(4,1),(0,2),(3,2),(4,3)}; blocked_b={(3,1),(4,0),(2,3),(4,4)}
from functools import lru_cache
@lru_cache(None)
def f(a,b):
    if (a,b)==(5,5): return 1
    return (f(a+1,b) if a<5 and (a,b) not in blocked_a else 0)+(f(a,b+1) if b<5 and (a,b) not in blocked_b else 0)
print('12',f(0,0))
# 13 βασιλιάς και ιππότες: 101 θέσεις, βασιλιάς 0
res=set()
for m in range(1,101):
    for st in range(101):
        S={(st+3*j)%101 for j in range(m)}
        if 0 in S: continue
        x=[1 if i in S else 0 for i in range(101)]
        w=lambda k:[i for i in range(101) if x[(i-k)%101]!=x[i]]
        w1,w3=w(1),w(3)
        if len(w1)==64 and 0 not in w1 and len(w3)==2 and 0 not in w3:
            res.add(100-m)
print('13 ιππότες με κοτόπουλο',res)
# 14 Hamming: το πολύ μία αλλαγή, 16 μηνύματα
syn=lambda bits:(lambda s:s)(0) 
def S(x):
    s=0
    for i in range(15):
        if x>>i&1: s^=(i+1)
    return s
ok=True
for x in random.sample(range(1<<15),3000):
    for m in range(16):
        opts=[x]+[x^(1<<i) for i in range(15)]
        if not any(S(y)==m for y in opts): ok=False
print('14 16 μηνύματα πάντα εφικτά',ok)
# 15
print('15',9*9-18*3)
# 16
print('16',sum(40//math.gcd(40,k) for k in range(1,40)))
# 17
print('17',(137%30)*2)
# 18
rev=lambda n:int(str(n)[::-1])
print('18',[(m,m-27) for m in range(27,150) if rev(m)==m-27])
# 19
print('19',60-10)
