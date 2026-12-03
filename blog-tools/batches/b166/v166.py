from fractions import Fraction as F
import itertools
# 0 elections
r=[(t1,t3) for t1 in range(1,500) for t3 in range(1,500) if t1%12==0 and t1%8==0 and t3%10==0 and F(7,12)*t1+F(5,8)*t1+F(3,10)*t3==F(5,12)*t1+F(3,8)*t1+F(7,10)*t3]
print('elect',r[:3],F(r[0][1],r[0][0]))
# 3
print('barb',[(a,b) for a in range(-300,301) for b in range(-300,301) if a!=b and b!=0 and a%b==0 and (a+b)+(a-b)+a*b+a//b==-100 and (a-b)+a*b+a//b==-100])
print('pow',5**23*16**7)
print('2^18-1',2**18-1)
# 6 ages
tr=[t for t in itertools.combinations_with_replacement(range(1,37),3) if t[0]*t[1]*t[2]==36]
from collections import Counter
c=Counter(sum(t) for t in tr); amb=[t for t in tr if c[sum(t)]>1]; print('ages',amb,[t for t in amb if t[2]>t[1]])
# 7 juice
beet=F(1,4)*F(6,10); tot=beet*5; car=tot-beet; print('juice',car/(F(75,100)/2),tot)
print('grand',[(p,g) for p in range(50,80) for g in range(50,80) if p>g and (p+g)*(p-g)+p+g==492])
# 12
for b2 in range(0,400):
    b=F(b2,2); f=(2*b+F(27,2))/3; T=2*f+2*b+F(39,2)
    if T==5*f+6 and T==5*b-F(13,2): print('choc',f,b,T)
# 14 rounding
def rd(x): return (x+5)//10*10
print('round',[(n,n+1,n+2,n+3) for n in range(10,97) if sum(range(n,n+4))<=100 and sum(rd(k) for k in range(n,n+4))==rd(sum(range(n,n+4)))+10 and sum(rd(k) for k in range(n,n+4))<=100])
print('round(any)',[(n) for n in range(10,97) if sum(rd(k) for k in range(n,n+4))==rd(sum(range(n,n+4)))+10 and max(rd(sum(range(n,n+4))),sum(rd(k) for k in range(n,n+4)))<=100])
# 15
g,d,f=18,8,12; print('park',g-11+5,d-1+11,f-3+6)
# 17 smart
def smart(n):
    s=str(n)
    return len(s)>=3 and all(int(s[i])==sum(map(int,s[:i])) for i in range(2,len(s)))
sm=[n for n in range(100,10**7) if smart(n)]; print('smart',sm[-2:],sum(1 for n in sm if 1000<=n<10000))
print('ufo13',sum(1 for n in range(221,1000001,221) if n%10 not in (0,5)))
