import itertools
from fractions import Fraction as F
# 1 bridge
import heapq
t=[1,2,5,10];start=(frozenset(range(4)),0);dist={start:0};pq=[(0,0,start)];c=0
while pq:
  d,_,s=heapq.heappop(pq);L,side=s
  if not L and side==1: print('1',d);break
  here=L if side==0 else frozenset(range(4))-L
  for k in (1,2):
    for g in itertools.combinations(here,k):
      nL=L-set(g) if side==0 else L|set(g);st=(frozenset(nL),1-side);nd=d+max(t[i] for i in g)
      if nd<dist.get(st,1e9):dist[st]=nd;c+=1;heapq.heappush(pq,(nd,c,st))
# 2 max path DP
n=12;from functools import lru_cache
@lru_cache(None)
def best(mask,last):
  if mask==(1<<n)-1: return 0
  return max(abs(last-j)+best(mask|1<<j,j) for j in range(n) if not mask>>j&1)
print('2',max(best(1<<i,i) for i in range(n))*10)
# 8
def isprime(x): return x>1 and all(x%d for d in range(2,int(x**.5)+1))
sols=[]
for p in itertools.permutations(range(10)):
  A,B,C,D,E,Fv,G,H,I,J=p
  if A==0: continue
  if (A+B+C+D+E)%6 or (Fv+G+H+I+J)%5 or (A+C+E+G+I)%9 or (B+D+Fv+H+J)%2: continue
  if (10*A+B)%3 or (10*C+D)%4 or (10*E+Fv)%7 or (10*G+H)%8 or (10*I+J)%10: continue
  if not(isprime(10*Fv+E) and isprime(10*H+C) and isprime(10*J+A)): continue
  sols.append(''.join(map(str,p)))
print('8',sols)
# 10
print('10',sum(1 for p in itertools.permutations(range(5)) if p[0]!=0 and p[4]!=0))
# 11 crossword
def lr(a,o1,b,o2,c):
  def ap(x,o,y):
    if o=='*':return x*y
    if o=='/':return F(x,1)/y
    if o=='+':return x+y
    return x-y
  return ap(ap(F(a),o1,b),o2,c)
def std(a,o1,b,o2,c):
  return eval(f'F({a}){o1}F({b}){o2}F({c})')
for name,ev in [('lr',lr),('std',std)]:
  out=[]
  for p in itertools.permutations(range(1,10)):
    a,b,c,d,e,f,g,h,i=p
    if ev(a,'*',b,'/',c)==2 and ev(d,'+',e,'-',f)==2 and ev(g,'*',h,'+',i)==22 and ev(a,'-',d,'*',g)==7 and ev(b,'+',e,'/',h)==2 and ev(c,'-',f,'+',i)==13: out.append(p)
  print('11',name,out)
# 14 Smith Jones Robinson
names=['Smith','Robinson','Jones']
res=[]
for jobs in itertools.permutations(['fireman','brakeman','engineer']):
  J=dict(zip(names,jobs))
  for homes in itertools.permutations(['Detroit','Chicago','between']):  # passengers Mr. names homes
    Hm=dict(zip(names,homes))
    brake=[n for n in names if J[n]=='brakeman'][0]
    if Hm['Robinson']!='Detroit': continue
    # brakeman's nearest neighbour (lives between) earns 3x brakeman; Mr. Jones earns 20000 -> 20000 not divisible by 3 -> neighbour not Jones
    if Hm['Jones']=='between': continue
    # passenger with same name as brakeman lives in Chicago
    if Hm[brake]!='Chicago': continue
    # Smith beats the fireman -> Smith not fireman
    if J['Smith']=='fireman': continue
    res.append((J,Hm))
for r in res: print('14',r)
# 16 magic square
fixed={(0,3):19,(1,2):6,(2,2):11,(3,0):23}
balls=[5,14,7,1,16,3,8,25,31,21,4,2]
cells=[(r,c) for r in range(4) for c in range(4) if (r,c) not in fixed]
sols=[]
def ok(g):
  lines=[[(r,c) for c in range(4)] for r in range(4)]+[[(r,c) for r in range(4)] for c in range(4)]+[[(i,i) for i in range(4)],[(i,3-i) for i in range(4)]]
  for L in lines:
    vals=[g.get(x) for x in L]
    if None not in vals and sum(vals)!=49: return False
    if None in vals and sum(v for v in vals if v is not None)>=49: return False
  return True
def bt(k,g,used):
  if k==len(cells): sols.append(dict(g));return
  for b in balls:
    if b in used: continue
    g[cells[k]]=b
    if ok(g): bt(k+1,g,used|{b})
    del g[cells[k]]
bt(0,dict(fixed),set())
print('16',len(sols),[[s[(r,c)] for c in range(4)] for r in range(4)] if sols else None) if (s:=sols[0] if sols else None) else print('16 none')
