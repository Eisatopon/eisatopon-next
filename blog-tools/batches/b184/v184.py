import itertools
from fractions import Fraction as F
import numpy as np
# 0 grid
sols=[]
for d in range(-20,21):
  for g in range(-20,21):
    for i in range(-20,21):
      a,c,e=4,8,10; b=12; f=e-d; h=g+i
      if d==a+g and f==c+i and e==b+h and a+e+i==c+e+g: sols.append((d,f,g,h,i))
print('grid',sols)
print('plots',[(s,s*s,400,s*20) for s in [30]], 570/1900*900,570/1900*400,570/1900*600)
print('paths',[(L,W,w) for w in range(1,20) for L in range(1,300) for W in range(1,300) if L*w==228 and W*w-w*w==117 and L*w-w*w==219])
# 3 king graph chromatic 5x5
cells=[(r,c) for r in range(5) for c in range(5)]
def colorable(k):
    col={}
    def rec(i):
        if i==len(cells): return True
        r,c=cells[i]
        for x in range(k):
            if all(col.get((r+dr,c+dc))!=x for dr in (-1,0,1) for dc in (-1,0,1) if (dr,dc)!=(0,0)):
                col[(r,c)]=x
                if rec(i+1): return True
                del col[(r,c)]
        return False
    return rec(0)
print('colors',min(k for k in range(1,6) if colorable(k)))
nums=[int(''.join(p)) for p in itertools.permutations('1234')]
print('forgot',sum(nums),[(a,b) for a,b in itertools.combinations(nums,2) if a+b==sum(nums)-58126])
for G in (1,2,3):
    print('gold',G,sum([not (G!=3), not (G!=2), not (G==3)]))
print('bag',[x for x in range(1,200) if 2*(2*(2*x-40)-40)-40==0],'steady',40)
print('cake',[(c,c+F(2,5)) for c in [F(k,100) for k in range(1,500)] if F(48,5)/c==F(4,3)*F(48,5)/(c+F(2,5)) and (F(48,5)/c).denominator==1])
print('cube',10+14+15+21+15+14)
cnt=0
def play(seq):
    a=b=0;run=None;r=0
    for x in seq:
        if x=='A': a+=1
        else: b+=1
        r = r+1 if x==run else 1; run=x
        if r>=3 or a==4 or b==4: return True
    return False
ends=set()
for L in range(1,10):
    for t in itertools.product('AB',repeat=L):
        seq=('A','A')+t
        if play(seq) and not play(seq[:-1]): ends.add(seq)
print('tennis',len(ends))
print('donut',[(c,(5*c-F(6,10)-2*c)/3) for c in [F(11,10)] if 4*c+F(1,2)==5*c-F(6,10)])
print('walk',[ (s,i) for s in [F(k,10) for k in range(1,300)] for i in [F(k,10) for k in range(1,300)] if 4*(1/s+1/i)==1 and 5/i+2/s==1])
def ok(n):
    s=str(n); return len(set(s))==10 and all(int(s[:k])%k==0 for k in range(1,11))
r=[]
for p in itertools.permutations('123456789'):
    s=''.join(p)+'0'
    if ok(int(s)): r.append(s)
print('10dig',r)
