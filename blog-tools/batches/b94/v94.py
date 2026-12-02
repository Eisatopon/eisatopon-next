import math
from sympy import isprime, divisors
# 2 elves
best=None
for js in range(11):
  for jb in range(11):
    tj=js*1+jb*6; tk=(10-js)*3+(10-jb)*5
    m=max(tj,tk)
    if best is None or m<best[0]: best=(m,js,jb,tj,tk)
print('2',best)
# 4 scenario B positive ints
res=[]
for P in range(1,20000):
    fs=[(a,P//a) for a in range(1,int(P**.5)+1) if P%a==0]
    sums=set(a+b for a,b in fs if not isprime(a+b-1) and a+b!=2)
    if sums=={136}: res.append((P,[f for f in fs if f[0]+f[1]==136]))
print('4',res[:10],len(res))
# 5 caves strategy
n=16
order=list(range(2,16))+list(range(15,1,-1))
ok=True
for start in range(1,17):
    pos={start}
    for day,c in enumerate(order):
        pos=pos-{c}
        if not pos: break
        pos={q for p in pos for q in (p-1,p+1) if 1<=q<=16}
    if pos: ok=False
print('5',ok,len(order))
# 7 loops
loops={'0':1,'6':1,'9':1,'8':2}
data="8809=6 7111=0 2172=0 6666=4 1111=0 3213=0 7662=2 9313=1 0000=4 2222=0 3333=0 5555=0 8913=3 8096=5 7777=0 9999=4 7756=1 6855=3 9881=5 5531=0".split()
print('7',all(sum(loops.get(c,0) for c in x.split('=')[0])==int(x.split('=')[1]) for x in data), sum(loops.get(c,0) for c in '2581'))
# 11
q,r=divmod(7375428413,125473);print('11',q,r)
