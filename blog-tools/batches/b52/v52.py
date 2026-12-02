import itertools,math
from math import comb
# 0
print('0',[(s,e) for s in range(0,16) for e in range(0,11) if comb(s+e,s)==364])
# 2
print('2', 1/(1-0.98)*1)  # dry matter 1kg -> total 50
# 3 pixel check done separately: 17/25
print('3',17/25)
# 5 target
sols=[(a,b,c,d) for a in range(9) for b in range(7) for c in range(5) for d in range(4) if 11*a+13*b+21*c+23*d==90]
print('5',sols,[sum(s) for s in sols])
# 6 merchant
ratio=250/160;nuts=250/ratio;bags=168000/nuts;paid=bags*20/21;honest_bags=168000/250;honest_paid=honest_bags*20/21
print('6',nuts,bags,paid,honest_paid,6*(paid-honest_paid))
# 7
st=[False]*1001
for s in range(1,1001):
  for k in range(s,1001,s): st[k]=not st[k]
print('7',sum(st),[k for k in range(1,1001) if st[k]][-3:])
# 8
print('8',sum(1 for n in range(2,1000) if '1' not in str(n)),sum(1 for n in range(1,1001) if '1' not in str(n)))
# 9
d=0;n=0
while d<555: n+=1;d+=len(str(n))
print('9',n,d)
# 10 weights
vals=set()
for s in itertools.product([-1,0,1],repeat=3):
  v=s[0]*200+s[1]*300+s[2]*500
  if v>0: vals.add(v)
print('10',sorted(vals),[x for x in range(100,1001,100) if x not in vals])
# 13
print('13',24-9)
# 14
print('14',''.join(str(i) for i in range(1,1000)).count('1'))
# 15 lamps
best=[99,-1]
for r in itertools.combinations(range(5),2):
  for c in itertools.combinations(range(5),2):
    for dg in range(2):
      on=0
      for i in range(5):
        for j in range(5):
          t=(i in r)+(j in c)+((i==j) if dg==0 else (i+j==4))
          on+=t%2
      best[0]=min(best[0],on);best[1]=max(best[1],on)
print('15',best,best[0]*best[1])
# 11 tournament: proof of inconsistency (by hand):
# Bill scores in all 5 events with 6 pts -> 2+1+1+1+1, 2nd only in 100m (his best).
# Colin: no wins, scores in 3 events with 6 pts -> 2nd in three events: 200m (beat Bill & Douglas), and not 100m (Bill 2nd), not HJ -> 2nd in 200, 400, LJ.
# Then 2nd places: 100 Bill, 200/400/LJ Colin, HJ John or Douglas. Jackie: wins LJ (4), not in HJ, can only get 4 or 1 elsewhere -> 7 = 4+3 impossible.
print('11 inconsistent')
