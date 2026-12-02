import random
from collections import Counter
worst={}
for trial in range(20000):
  n=random.randint(2,7)
  pos=Counter(random.randint(0,random.randint(0,4)) for _ in range(n))
  a=min(pos);b=max(pos);lo=a;hi=b;steps=0
  while True:
    ks=[k for k in pos if pos[k]>0 and pos.get(k+1,0)>0]
    if not ks: break
    k=random.choice(ks);pos[k]-=1;pos[k+1]-=1;pos[k-1]+=1;pos[k+2]+=1;steps+=1
    lo=min(lo,k-1);hi=max(hi,k+2)
    assert steps<10**5
  worst[n]=max(worst.get(n,0),a-lo,hi-b)
print(sorted(worst.items()))
