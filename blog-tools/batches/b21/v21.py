from itertools import permutations, combinations
from fractions import Fraction as F
# 0 books: 9 positions in 3 stacks of 3; colour multiset RRRWWWBBB
arr=set(permutations('RRRWWWBBB'));good=0
for a in arr:
  ok=all(a[3*s+i]!=a[3*s+i+1] for s in range(3) for i in range(2))
  good+=ok
p=F(good,len(arr));print('books',good,len(arr),p,p.numerator+p.denominator)
# 1
c4=sum(1 for c in combinations(range(1,8),4) if sum(c)%2==0)
c3=sum(1 for c in combinations(range(1,8),3) if sum(c)%2==0);print('even4',c4,'even3',c3)
# 3
g=len([n for n in range(100000) if n%78==0]);b=len([n for n in range(100000) if n%77==0 and n%78])
print('tickets',g,b,g-b)
# 5 puzzle
T=3+sum(F(3*(1000-x),1000+x) for x in range(2,1000))
print('puzzle min',float(T),'hours',float(T)/60)
# 16 circle: alternate underlined u=sum of neighbours, nonunderlined = product
# sequence a0 (non-underlined? ) solve: let pattern ... brute generic: a_{i+1} determined by a_{i-1},a_i
def run(x,y,first_underlined):
  seq=[x,y]
  for i in range(2,1002):
    # element i-1 condition determines a_i: if i-1 underlined: a_{i-1}=a_{i-2}+a_i ; else a_{i-1}=a_{i-2}*a_i
    und=((i-1)%2==0)==first_underlined
    if und: seq.append(seq[-1]-seq[-2])
    else: seq.append(F(seq[-1])/seq[-2])
  return seq
for fu in (True,False):
  s=run(F(2),F(3),fu)
  print('period check',fu,[s[i] for i in range(10)], s[1000]==s[0] and s[1001]==s[1], sum(s[:1000]))
# 17 lockers
cnt=0
for n in range(1,1000):
  cnt+=str(n).count('2')
  if cnt==106: print('lockers',n)
