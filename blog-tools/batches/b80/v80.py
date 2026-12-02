from fractions import Fraction as F
from math import comb
# 0 long division search
sols=[]
for d in range(100,1000):
    for D in range(100000,1000000):
        pass
    break
# quotient Q = D/d with exactly 4 decimals terminating, integer part 4 digits
import itertools
res=[]
for d in range(100,1000):
    # D/d * 10^4 integer
    g=10**4
    from math import gcd
    step=d//gcd(d,g)
    lo=100000;start=((lo+step-1)//step)*step
    for D in range(start,1000000,step):
        q=D*g//d
        if not (10**7<=q<10**8): continue
        qs=str(q)
        if qs[-1]=='0': continue
        nz=[int(c) for c in qs if c!='0']
        if len(nz)!=5: continue
        prods=[d*c for c in nz]
        if all(100<=p<1000 for p in prods[:4]) and 1000<=prods[4]<10000:
            res.append((D,d,qs[:4]+','+qs[4:],qs))
print('0 count',len(res),res[:10])
print('3',[n**3-6 for n in range(2,7)])
print('5',comb(30,15),comb(32,16))
# 6 corner sums
cs=sorted({a+b+c for a in (1,6) for b in (2,5) for c in (3,4)});print('6',cs,[(x,27-x) for x in cs if 27-x in cs])
# 7 coconuts
def smallest(n):
    N=1
    while True:
        x=N;ok=True
        for i in range(n):
            x-=1
            if x<=0 or x%n: ok=False;break
            x-=x//n
        if ok and x%n==0 and x>0: return N,x
        N+=1
for n in range(2,6): print('7',n,smallest(n),n**(n+1)-n+1)
# 8
print('8',[(x,y) for x in range(100) for y in range(100) if 100*y+x-5==2*(100*x+y)])
# 9
ds=lambda n:sum(map(int,str(n)))
n=1
while not(ds(n)%17==0 and ds(n+1)%17==0): n+=1
print('9',n,ds(n),ds(n+1))
# 13
print('13',6+7+8+4)
# 16
print('16',[(a-b,a+b) for a,b in [(6,4),(9,2),(8,5),(5,2),(7,6)]])
# 17
R=[(2,3),(5,5)];c=0
for s in range(1,9):
    for r in range(9-s):
        for q in range(9-s):
            if not any(r<=a<r+s and q<=b<q+s for a,b in R): c+=1
print('17',c)
# 19
w=sum(1 for n in range(100,1000) if ds(n)==15);print('19',w,F(w,900))
# 12
print('12',[len(w) for w in 'one two three four five six seven eight nine ten eleven'.split()])
