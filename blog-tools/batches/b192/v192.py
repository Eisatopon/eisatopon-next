import itertools,random
from fractions import Fraction as F
def isp(n): return n>1 and all(n%k for k in range(2,int(n**.5)+1))
p=[(a,999-a) for a in range(2,500) if isp(a) and isp(999-a)]; print('0',p); assert p==[(2,997)]
print('1',387**3)
print('2 y=100,z=100')
# 3 handshakes small cases: n couples incl host couple (0,1); host=0 asks the other 2n-1 people
def hs(n):
    V=2*n; partner=lambda v:v^1
    E=[(a,b) for a in range(V) for b in range(a+1,V) if b!=partner(a)]
    res=set()
    for mask in range(1<<len(E)):
        d=[0]*V
        for i,(a,b) in enumerate(E):
            if mask>>i&1: d[a]+=1;d[b]+=1
        if len(set(d[1:]))==V-1: res.add(d[0])
    return res
print('3',[(n,hs(n)) for n in (2,3)])  # expect n-1
# 4
callers=0; informed=1
while informed<100: callers+=1; informed+=3
print('4 callers',callers,'non-callers',100-callers)
# 5 salaries
s=[random.randint(800,3000) for _ in range(9)]; r=random.randint(0,10**9); t=r
for x in s: t+=x
assert F(t-r,9)==F(sum(s),9); print('5 ok')
# 6
from math import prod
byprod={}
for c in itertools.combinations(range(1,8),5): byprod.setdefault(prod(c),set()).add(sum(c)%2)
amb=[k for k,v in byprod.items() if len(v)==2]; print('6',amb); assert amb==[420]
# 7
d=1; t=d/10+d/5+d/30+d/15; print('7',4*d/t)
# 8
print('8',F(24+8,8))
# 9 X,Y speeds; meet at t; X needs 1 more min, Y 4 more
for t in [F(k,10) for k in range(1,100)]:
    if t*t==4: print('9 t',t,'X total',t+1,'Y total',t+4)
# 11
for _ in range(2000):
    w=[random.random() for _ in range(4)]; S=sum(w); pbb,pb_,p_b,p__=[x/S for x in w]  # blond&blue, blond&notblue, notblond&blue, neither
    blond=pbb+pb_; blue=pbb+p_b
    assert (pbb/blue>blond)==(pbb/blond>blue)
print('11 ok')
# 12
for a,b in itertools.product('HT',repeat=2):
    g1=a; g2='H' if b=='T' else 'T'   # 1 guesses other's = own ; 2 guesses other's = opposite of own
    assert g1==b or g2==a
print('12 ok')
# 13
s=[p for p in itertools.permutations('123456789') if all(int(''.join(p[:k]))%k==0 for k in range(1,10))]
print('13',[''.join(x) for x in s]); assert len(s)==1
# 14 ΥΕ×ΜΕ=ΤΤΤ distinct digits
s=[(y,e,m,t) for y,e,m,t in itertools.permutations(range(10),4) if y and m and t and (10*y+e)*(10*m+e)==111*t]
print('14',s,{e+m+t+y for y,e,m,t in s})
# 15 days 0=Mon..6=Sun
res=[]
for day in range(7):
  for alexA in (True,False):  # alexA: Alexis lies Mon-Wed
    lA=set(range(0,3)) if alexA else set(range(3,6)); lS=set(range(3,6)) if alexA else set(range(0,3))
    truthA= day not in lA; truthS= day not in lS
    s1 = 5 in lA; s2 = (day+1)%7 in lS; s3 = 6 in lA
    if s1==truthA and s2==truthS and s3==truthA: res.append((day,alexA))
print('15',res)
# 17 squares in k x k grid
sq=lambda k:sum((k-i+1)**2 for i in range(1,k+1)); print('17',sq(2),sq(5))
# 18
assert all(((n*n+n)//n+17-n)/6==3 for n in range(1,200)); print('18 ok')
