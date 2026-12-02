import itertools, math
from fractions import Fraction as F
for J in range(20,120):
    if J%2: continue
    L=J//2;A=J-29
    for K in range(1,100):
        if F(L+3)==F(3,4)*(K+3) and F(K-1)==F(3,2)*(A-1): print('family J,L,K,A',J,L,K,A,'diff',K-L)
print('birthdays',[(d,m,d2,m2) for d in range(1,32) for m in range(1,13) for d2 in range(1,32) for m2 in range(1,13) if (d,m)!=(d2,m2) and 13*d+33*m==13*d2+33*m2][:3])
s=[1,1]
while len(s)<20:
    t=s[-1]+s[-2]; s.append(t if t<=20 else abs(s[-1]-s[-2]))
print('jerseys',s,s[19])
print('shelves',120-(167-120))
# 7 bureau: verify construction for 50 and bound
import random
N=10;H=[(r,c) for r in range(0,10,2) for c in range(10)]
sal={}
for r in range(10):
    for c in range(10):
        sal[(r,c)]=(1000-10*c) if r%2==0 else 0+c+r*10  # even rows high, decreasing to the right
def nb(r,c): return [(r+a,c+b) for a in(-1,0,1) for b in(-1,0,1) if (a or b) and 0<=r+a<10 and 0<=c+b<10]
cnt=sum(1 for p in sal if sum(1 for q in nb(*p) if sal[q]>=sal[p])<=1)
print('bureau high-paid',cnt)
for n in range(1,30):
    mu=97-n
    if (n*mu+98+70)==(n+2)*(mu-1): print('tests total',n+2)
c=F(92,100)**2*F(94,100);w=2*F(6,100)*F(92,100)*F(8,100);print('lie',c/(c+w),float(c/(c+w)))
for P in range(2,40,2):
    M=P//2+2;Y=P//2-2
    if not (P>M>Y>0): continue
    ages=[P,M,Y];old=[a-6 for a in ages]
    if min(old)<=0: continue
    if any(old[i]*3==old[j] for i in range(3) for j in range(3) if i!=j): print('girls',P,M,Y,'6 years ago',old)
print('starbucks',sum(math.comb(3+k,3) for k in range(6)))
print('gold',[3*R for R in range(1,200) if R%3==2 and R%4==3 and R%5==0][0])
S=[110,112,113,114,115,116,117,118,120,121]
for w in itertools.combinations(range(40,100),5):
    if sorted(a+b for a,b in itertools.combinations(w,2))==S: print('boxes',w)
# 15 candies
cols='WYGRB';sets=list(itertools.combinations(cols,3));res=set()
for Al,Va,An,Ni in itertools.product(sets,repeat=4):
    if 'R' not in Va or 'G' in Ni or 'Y' not in An: continue
    if len(set(An)&set(Al))!=1 or len(set(An)&set(Va))!=1: continue
    if sum('R' in x for x in (Al,Va,An,Ni))!=2: continue
    if set(Al)!=set(Ni): continue
    res.add(Va)
print('candies Vasilis',res)
# 17
from collections import deque
q=deque(range(1,1989));total=sum(q)
while len(q)>1:
    a=q.popleft();b=q.popleft();q.append(a+b);total+=a+b
print('erase total',total)
n=4*26**4+20*26**3+11*26**2+4*26+17;sec=2*(n+1)
print('cryptex attempts',n+1,'sec',sec,'days',sec/86400)
print('climb miles',6*2*2)
