import itertools
from fractions import Fraction as F
# 4
n=0
for k in range(1,3000):
    s=str(k)
    if s.count('2')*2>len(s): n+=1
    if k==2022: print('#4',n); break
# 6 2_3 + ___ = ___ with digits 1,4,5,6,7,8,9
sol=[]
for p in itertools.permutations([1,4,5,6,7,8,9]):
    a=200+10*p[0]+3; b=100*p[1]+10*p[2]+p[3]; c=100*p[4]+10*p[5]+p[6]
    if a+b==c: sol.append((a,b,c))
print('#6',sol)
# 8 ages brute
res=[]
for I in range(0,60):
  for J in range(0,100):
    for m in range(0,66):
      for interp in (1,2):
        ok1 = (J+1==2*(I+1)) if interp==1 else (J+1==2*I)
        if not ok1: continue
        t=66-m
        if J+t+I+t!=66: continue
        s=J+I+12
        if s>0 and (m+6)%s==0: res.append((interp,J,I,m))
print('#8',res)
# 11
sq={i*i for i in range(1,14)}; cu={i**3 for i in range(1,6)}; fo={i**4 for i in range(1,4)}
print('#11',sorted({tuple(sorted((a,b,c))) for a in sq for b in cu for c in fo if a+b+c==180}))
# 12
for car in (1,2,3):
    st=[car==1, car!=2, car!=1]
    if sum(st)==1: print('#12',car)
# 13 counts MD,FD,MN,FN
def ok(MD,FD,MN,FN): return (MN+FN>MD+FD) and (MD>MN) and (MN>FN) and FD>=1
comps=[(a,b,c,d) for a in range(17) for b in range(17) for c in range(17) for d in range(17) if a+b+c+d==16 and ok(a,b,c,d)]
out=set()
for a,b,c,d in comps:
    for k,cat in enumerate(['MD','FD','MN','FN']):
        v=[a,b,c,d]
        if v[k]==0: continue
        v[k]-=1
        if ok(*v): out.add((a,b,c,d,cat))
print('#13 comps',comps,'speaker',out)
# 14
print('#14',sum(7**k for k in range(1,6)))
# 15
f=lambda x:sum(int(c)**3 for c in str(x))
print('#15',[x for x in range(2,1000) if f(f(x))==x][:5])
# 18
print('#18',[(Fa,C) for C in range(0,56) for Fa in [55-C] if Fa-2==4*(C-6)+2])
# 19
n=F(7)/(F(5,6)-F(4,5)); tot=F(2,5)*2*n; print('#19 n',n,'A alone',n/2,'got',tot/2,'loss',n/2-tot/2,'B alone',n/3)
# 1
print('#1',F(6,10)/F(2,10))
