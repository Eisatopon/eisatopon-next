from itertools import permutations, product
from math import gcd
# lakes: edges A-P1 x2, P1-P2 x2, P2-B x2
E=[('A','P1'),('A','P1'),('P1','P2'),('P1','P2'),('P2','B'),('P2','B')]
cnt=0
def go(u,used):
  global cnt
  if len(used)==6: cnt+=1;return
  for i,(a,b) in enumerate(E):
    if i in used: continue
    if u in (a,b): go(b if u==a else a, used|{i})
go('A',frozenset());print('lake walks',cnt)
# dates
days=[31,29,31,30,31,30,31,31,30,31,30,31]
c=[sum(1 for d in range(1,days[m]+1) if gcd(m+1,d)==1) for m in range(12)];print('strange per month',c,min(c))
# game to 30
def losing(moves,target=30):
  L={}
  for s in range(target,-1,-1):
    if s==target: L[s]=True;continue   # player to move at target already lost
    L[s]=not any((s+m)<=target and L[s+m] for m in moves)
  return L
for mv in ((1,2),(1,3,4)):
  L=losing(mv);print(mv,'start losing for mover:',L[0],'losing totals',[s for s in range(31) if L[s]])
# 12 contest
for o in permutations('AEFG'):
  pos={p:i+1 for i,p in enumerate(o)}
  t=[pos['A'] not in (1,4), pos['E']!=4, pos['F']==1, pos['G']==4]
  if sum(t)==3: print('contest order',o)
# 19 weights: compositions 2a+3b+5c=14 with a,b,c>=1
for a,b,c in product(range(1,8),repeat=3):
  if 2*a+3*b+5*c==14:
    w=[2]*a+[3]*b+[5]*c
    one=set();two=set()
    for s in product((0,1),repeat=len(w)): one.add(sum(x*y for x,y in zip(s,w)))
    for s in product((-1,0,1),repeat=len(w)): two.add(abs(sum(x*y for x,y in zip(s,w))))
    print('weights',w,'one-pan missing',[k for k in range(1,15) if k not in one],'two-pan missing',[k for k in range(1,15) if k not in two])
