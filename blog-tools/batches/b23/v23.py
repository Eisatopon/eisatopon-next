from itertools import permutations, combinations
from fractions import Fraction as F
import math
# pigs sim
p=200;d=0
while p>0:
  d+=1;p-=1
  if d%4==0:p+=2
  if d%9==0:p-=3
  if d%16==0:p+=4
  if d%25==0:p-=5
  if d%36==0:p+=6
print('pigs empty day',d,p)
# card 12345 cuts
s='12345'
for i,j in combinations(range(1,5),2):
  parts=[s[:i],s[i:j],s[j:]]
  vals=sorted({int(''.join(q)) for q in permutations(parts)})
  for a in vals:
    for b in vals:
      if a-b==28926: print('cut',parts,a,b)
# no monotone >3
def lis(seq,cmp):
  n=len(seq);L=[1]*n
  for i in range(n):
    for j in range(i):
      if cmp(seq[j],seq[i]): L[i]=max(L[i],L[j]+1)
  return max(L)
q=[3,2,1,6,5,4,9,8,7];print('mono',lis(q,lambda a,b:a<b),lis(q,lambda a,b:a>b))
# self-describing
sols=[]
def rec(pref,rem):
  if len(pref)==10:
    if rem==0 and all(pref.count(i)==pref[i] for i in range(10)): sols.append(''.join(map(str,pref)))
    return
  for dgt in range(0,rem+1): rec(pref+[dgt],rem-dgt)
rec([],10);print('selfdesc',sols)
# marbles: nondecreasing steps 0/1, 6 bags total 119, split 58/61
res=set()
for k in range(1,40):
  for steps in __import__('itertools').product([0,1],repeat=5):
    b=[k];[b.append(b[-1]+s) for s in steps]
    if b[-1]-b[0]!=sum(steps): pass
    if sum(b)!=119: continue
    # consecutive integers: all values between min and max present
    if set(range(min(b),max(b)+1))-set(b): continue
    for c in combinations(range(6),3):
      if sum(b[i] for i in c)==58: res.add(tuple(b))
print('marbles',res)
# diamonds longest chain in union of multiples of 22,25 with steps 1..10
U=[n for n in range(0,30000) if n%22==0 or n%25==0];S=set(U)
best=0
L={}
for n in reversed(U):
  L[n]=1+max([L[n+s] for s in range(1,11) if n+s in S] or [0])
  best=max(best,L[n])
print('longest chain (evenings)',best,[n for n in U if L[n]==best][:5])
# chicks
print('chicks',[n for n in range(3,100) if n*(n-2)==840])
print('2^30',2**30,3**30)
