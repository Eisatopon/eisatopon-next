import itertools, sympy as sp
from fractions import Fraction as F
# 2 melons
print('melons',[(b,65-b) for b in range(66) if F(b,4)+F(65-b,5)==15 and b%4==0 and (65-b)%5==0])
# 3 newspaper: build sheets
sheets=[{2*k-1,2*k,33-2*k,34-2*k} for k in range(1,9)]
print('paper',[s for s in sheets if 25 in s], sheets[0])
# 5 time: t hours now (0..24), minutes resolution
print('time',[m for m in range(24*60) if 2*(24*60-m-120)==(24*60-m-60)])
# 7 shapes
c,t,p=sp.symbols('c t p'); s=sp.solve([3*c+t-89, 2*c+p+t-103, c+2*t+p-108],[c,t,p]); print('shapes',s, s[c]+s[t]+2*s[p])
# 10 division layout
sol=[]
for d in range(100,1000):
  for a in range(1,10):
    for b in range(0,10):
      q=100*a+80+b; N=d*q
      if not (100000<=N<=999999): continue
      s=str(N)
      p1=d*a
      if not(1000<=p1<=9999): continue
      # first partial dividend: first 4 digits of N, minus p1 -> remainder, bring down 5th digit -> 3-digit
      r1=int(s[:4])-p1
      if r1<0 or r1>=d: continue
      x2=r1*10+int(s[4])
      if not(100<=x2<=999): continue
      if not(100<=d*8<=999): continue
      r2=x2-d*8
      if r2<0 or r2>=d: continue
      x3=r2*10+int(s[5])
      if not(1000<=x3<=9999): continue
      if x3!=d*b or not(1000<=d*b<=9999): continue
      # subtraction lines widths: first minus result line '-----'? ignore
      sol.append((N,d,q))
print('div',sol)
# 11 code
code=lambda n:''.join(str(2*int(ch)) for ch in str(n))
print('code',[code(x) for x in (236,748,951,3604)], code(5213))
# 12 knight/knave/spy
roles=list(itertools.permutations(['K','N','S']))
def ok(role,claim_true):
  return {'K':[True],'N':[False],'S':[True,False]}[role]
def stmts():
  A=[('C','N'),('C','S')]; B=[('A',r) for r in 'KNS']; C=[('B',r) for r in 'KNS']
  return A,B,C
A,B,C=stmts()
idx={'A':0,'B':1,'C':2}
def consistent(rs,sa,sb,sc):
  for who,(tgt,r) in zip('ABC',(sa,sb,sc)):
    tv = rs[idx[tgt]]==r
    if tv not in ok(rs[idx[who]],tv): return False
  return True
# judge: knows (sa,sb,sc); judge can identify spy: all consistent role assignments share spy
from collections import defaultdict
judge_ok=[]
for sa in A:
  for sb in B:
    for sc in C:
      spies={rs.index('S') for rs in roles if consistent(rs,sa,sb,sc)}
      if len(spies)==1: judge_ok.append((sa,sb,sc,spies.pop()))
# logician: knows judge succeeded; can't determine spy overall; knowing sa can
allsp={x[3] for x in judge_ok}
print('logician initial spies',allsp)
for sa in A:
  sp_={x[3] for x in judge_ok if x[0]==sa}; print('A said',sa,sp_)
# 13 statements
for T in itertools.product([0,1],repeat=10):
  nf=10-sum(T)
  if all(T[k-1]==(nf==k) for k in range(1,11)): print('stmts',T)
# 14 pi
import mpmath; mpmath.mp.dps=30; print('pi',mpmath.nstr(mpmath.pi,20))
# 15 ages
tr=[(a,b,c) for a in range(1,37) for b in range(a,37) for c in range(b,37) if a*b*c==36]
from collections import Counter
cnt=Counter(sum(x) for x in tr); amb=[x for x in tr if cnt[sum(x)]>1]
print('ages',amb,[x for x in amb if x[2]>x[1]])
# 17
print('op',[(a*a+b*b) for a,b in [(1,1),(3,5),(6,9),(10,14),(15,19)]])
# 18
r=[]
for P in itertools.permutations('123456789'):
  a=int(''.join(P[:5])); b=int(''.join(P[5:]))
  if a-b==33333: r.append((a,b))
print('33333',r)
# 19
print('mil',[(a,10**6//a) for a in range(1,1001) if 10**6%a==0 and '0' not in str(a)+str(10**6//a)])
