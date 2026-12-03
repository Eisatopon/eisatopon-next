import itertools
from fractions import Fraction as F
# 0 balance: C,S,T with 2C=3T+3S, C+S=9T
from sympy import symbols,solve
C,S,T=symbols('C S T'); s=solve([2*C-3*T-3*S, C+S-9*T],[C,S]); print('bal',s, 'C+T=',(s[C]+T))
opts={'A':s[C]+s[S],'B':T+s[S],'C':T+3*s[S],'D':s[S]+4*T,'E':s[S]+2*s[C]}; print({k:v for k,v in opts.items()})
x=symbols('x'); print('box',solve((2+x)/4-(x-F(1,2))/9,x))
# 5
st='';n=0
while '555' not in st: n+=1; st+=str(n)
print('555 first n',n,len(st), [m for m in range(n,n+200) if ''.join(map(str,range(1,m+1))).count('555')==1][:3])
print('tri', 3**(2**2)+27*3**2, [a for a in range(0,10) if 4*3**a==3**(2**2)+27*3**2])
# 8 bottles
for N in range(75,400,3):
    k=N//3; price=[8]*k+[6.5]*k+[5]*k
    if abs(sum(price[:25])-sum(price[-25:])-33)<1e-9: print('bottles',N)
# 9 rounding
r=[]
for a in range(1,1000):
    for b in range(a,1000):
        ra,rb=int(F(a,10)+F(1,2))*10,int(F(b,10)+F(1,2))*10
        if ra*b==rb*a and ra*rb-a*b==295 and ra+rb-a-b==6: r.append((a,b,ra,rb))
print('round',r)
# 10
ds=lambda n:sum(map(int,str(n)))
import math
pr=lambda n:math.prod(map(int,str(n)))
tri=lambda n:abs(int(str(n)[0])-int(str(n)[1])) if len(str(n))==2 else None
print('shapes',ds(214),pr(48),tri(27),'->',ds(6754239),pr(ds(6754239)),tri(pr(ds(6754239))))
# 11
print('juice',F(2,3)+2*F(4,5),F(1,3)+2*F(1,5))
# 12
import math; print('buckets',math.hypot(2400,1000))
# 14
x=0
for _ in range(5): x=2*(x+1)
print('cookies',x)
print('15', F(22+20+18,4))
print('16',[n for n in range(1,10000) if all(n%d==d-1 for d in range(2,11))])
N,D=symbols('N D'); print('pigs',solve([N*D-(N-75)*(D+20),N*D-(N+100)*(D-15)],[N,D]))
# 18
names=['Μαίρη','Γεωργία','Μυρσίνη','Γαβριηλία']
for k in (1,3):
    res=[]
    for culprit in names:
        st=[culprit=='Γεωργία', culprit=='Γαβριηλία', culprit!='Μυρσίνη', not (culprit=='Γαβριηλία')]
        if sum(st)==(1 if k==1 else 3): res.append(culprit)
    print('students true=',1 if k==1 else 3,res)
print('gauss',sum(range(1000,10**6+1)))
