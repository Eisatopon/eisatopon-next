import itertools,sys,io,contextlib
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,'/tmp/claude-0')
with contextlib.redirect_stdout(io.StringIO()): from v127 import solve
P=[sum(k*k for k in range(1,n+1)) for n in range(1,3000)]; T=[n*(n+1)*(n+2)//6 for n in range(1,10000)]
print('PT',sorted(set(P)&set(T))[:5])
print('cubes',F(17,21)**3+F(37,21)**3)
pairs=[(a,b) for a in range(2,100) for b in range(a+1,100) if a+b<100]
sc=Counter(a+b for a,b in pairs)
Bunk=lambda s:sc[s]>1
st1=[x for x in pairs if Bunk(sum(x))]
Cknew=lambda p:all(Bunk(a+b) for a,b in pairs if a*b==p)
st2=[x for x in st1 if Cknew(x[0]*x[1])]
c2=Counter(sum(x) for x in st2); st3=[x for x in st2 if c2[sum(x)]==1]
c3=Counter(x[0]*x[1] for x in st3); st4=[x for x in st3 if c3[x[0]*x[1]]==1]
print('sumprod B-first',len(st3),st4)
s=solve([(['RED','BLUE'],'BUOL')],100); print('RED',len(s),s[:2])
print('zoo',[(g,m,l) for g in range(10) for m in range(10) for l in range(10) if m+l==2 and g+l==2 and g+m==2])
print('zeros',sum(str(n).count('0') for n in range(0,601)))
print('dice',Counter(abs(a-b) for a in range(1,7) for b in range(1,7)))
print('age',48+48/12+48*7/365.25+48/365.25+48/24/365.25)
print('animals',[(15-b-r,b,r) for r in range(0,8) for b in range(0,14) if 2*b+4*r==26 and 15-b-r>=0])
print('cards',all((2*v+1)*5+s-5==10*v+s for v in range(1,14) for s in range(1,5)))
