from itertools import combinations,product
from math import comb
print(3,(20-5)/3)
print(5,next(k for k in range(20) if 2**k>=1000))
# 6 ποντίκια: λύση για όλα τα a
for a in range(0,9):
    x=dict(TL=a,TR=8-a,LR=a-4,LT=11-a,RT=a-5,RL=10-a)
    if min(x.values())>=0: print(6,a,'T-L',x['TL']+x['LT'],'T-R',x['TR']+x['RT'],'L-R',x['LR']+x['RL'])
P=[(i,j) for i in range(6) for j in range(6)]
print(7,sum(1 for a,b,c in combinations(P,3) if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])!=0))
print(8,len(str(2**1995))+len(str(5**1995)))
print(13,[w for w in range(31) if 48*w==12*(30-w)])
print(19,[(n,n*n//(n+5)) for n in range(1,200) if n*n%(n+5)==0])
# 14 κάλτσες: ελάχιστο k ώστε κάθε επιλογή k καλτσών (14 κ,16 κο,4 μ) δίνει 2 ζεύγη
def pairs(c): return sum(x//2 for x in c)
cap=(14,16,4)
print(14,min(k for k in range(1,35) if all(pairs(c)>=2 for c in product(*(range(m+1) for m in cap)) if sum(c)==k)))
print(15,120/24,'6394')
print(17,(100-60)/5)
