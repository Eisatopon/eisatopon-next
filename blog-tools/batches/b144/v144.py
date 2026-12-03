import itertools
from collections import Counter
sols=[]
for a in range(100,1000):
    for b in range(100,1000):
        ds=[int(d) for d in str(b)[::-1]]
        parts=[a*d for d in ds]
        if any(p<100 or p>999 for p in parts): continue
        pr=a*b
        if not 10000<=pr<=99999: continue
        s=str(a)+str(b)+''.join(map(str,parts))+str(pr)
        c=Counter(s)
        if len(s)==20 and all(c[str(d)]==2 for d in range(10)): sols.append((a,b,parts,pr))
print('1',len(sols),sols[:5])
# 2 Freudenthal 2..60
from collections import defaultdict
pairs=[(x,y) for x in range(2,61) for y in range(x,61)]
byP=defaultdict(list);byS=defaultdict(list)
for x,y in pairs: byP[x*y].append((x,y));byS[x+y].append((x,y))
Sgood={s for s,l in byS.items() if all(len(byP[x*y])>1 for x,y in l) and len(l)>1}
c1=[p for p in pairs if p[0]+p[1] in Sgood]
cP=Counter(x*y for x,y in c1)
c2=[p for p in c1 if cP[p[0]*p[1]]==1]
cS=Counter(x+y for x,y in c2)
print('2',[p for p in c2 if cS[sum(p)]==1])
seq=[-2,-2,5]*8+[-2]
print('3',sum(seq),all(sum(seq[i:i+3])>0 for i in range(23)))
def col(n):
    r=(n-1)%14
    return r+1 if r<8 else 15-r
print('6',[col(n) for n in range(1,24)],col(1000))
ach=set()
for p in itertools.permutations(range(1,10)):
    b,by,y,yk,k,kg,g,gr,r=p
    s=b+by
    if y+by+yk==s and yk+k+kg==s and kg+g+gr==s and gr+r==s: ach.add(s)
print('7',sorted(ach))
print('10',7*8*9)
print('12',2**50/200/100000)
print('13',[x for x in range(181) if 4*(180-x)==3*(200-x)])
n=2012;print('16',n*(n*n+1)//2, sum(range(n*(n-1)//2+1,n*(n+1)//2+1)))
import math;print('19',math.factorial(1+1+1+1))
