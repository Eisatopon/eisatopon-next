from fractions import Fraction as F
import itertools, datetime
def exprs(nums):
    if len(nums)==1: yield nums[0],str(nums[0]);return
    for i in range(1,2**len(nums)-1):
        L=[nums[j] for j in range(len(nums)) if i>>j&1];R=[nums[j] for j in range(len(nums)) if not i>>j&1]
        for x,ex in exprs(L):
            for y,ey in exprs(R):
                yield x+y,f'({ex}+{ey})';yield x-y,f'({ex}-{ey})';yield x*y,f'({ex}×{ey})'
                if y!=0: yield x/y,f'({ex}÷{ey})'
for t,ns in [(537,[7,8,9,18,16]),(52,[3,9,4,15,13]),(858,[7,4,7,13,13]),(15,[3,1,4,11,16]),(1516,[5,4,8,11,17]),(145,[1,3,8,16,12]),(413,[6,8,4,13,17])]:
    best=None
    for v,e in exprs([F(x) for x in ns]):
        if v==t and (best is None or len(e)<len(best)): best=e
    print(t,best)
print('5',[(a,b,c) for a in range(10) for b in range(10) for c in range(1,10) if len({a,b,c})==3 and 111*(a+b+c)==1000*c+110*b+a])
# 6 josephus every 15th among 30, remove 15
pos=list(range(30));i=0;rem=[]
while len(rem)<15:
    i=(i+14)%len(pos);rem.append(pos.pop(i))
s=''.join('Γ' if k in rem else 'Ε' for k in range(30));print('6',s)
# 7
print('7',[y for y in range(2009,2020) if datetime.date(y,5,27).weekday()==5][:1])
print('8',2**30-1)
# 1 friday 13: month 13th weekday offsets
for leap in (False,True):
    y=2012 if leap else 2013
    print('1',leap,sorted(set(datetime.date(y,m,13).weekday() for m in range(1,13))))
# 11
print('11',F(7,2)*10, F(7,2)*10+F(8,3)*9)
# 14 ages
tr=[t for t in itertools.combinations_with_replacement(range(1,37),3) if t[0]*t[1]*t[2]==36]
from collections import Counter
c=Counter(sum(t) for t in tr);print('14',[(t,sum(t)) for t in tr if c[sum(t)]>1])
# 19
q=list(range(1,11))
while len(q)>1:
    q.append(q.pop(0));q.pop(0)
print('19',q)
