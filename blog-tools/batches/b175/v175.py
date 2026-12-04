import itertools, math
from fractions import Fraction as F
print('yellow',[n for n in range(100,1000) if len(set(str(n)))==3 and '0' not in str(n) and F(sum(int(''.join(p)) for p in itertools.permutations(str(n))),6)==370 and (lambda l:len(l)==3 and F(sum(l),3)==205)([int(''.join(p)) for p in set(itertools.permutations(str(n))) if int(''.join(p))<n])])
print('king',[(g,s,2*g,3*s,60+2*g+3*s) for g in range(0,200) for s in range(0,100) if 40<3*s<100 and (2*g)%7==0 and 60+F(2*g,7)+s==2*g-F(2*g,7)+3*s-s])
print('tulip',F(100,math.comb(30,2)))
print('cows',[(X,r,r) for r in range(0,200) for X in [840-14*r] if X+28*r==1400])
f=lambda n:1+n+math.comb(n,2)+math.comb(n,3)
print('pizza',f(22),f(23),[n for n in range(1,40) if f(n)>=1826][0])
best=max(((a+b+c),a,b,c) for a in range(0,84) for b in range(0,56) for c in range(0,46) if 12*a+18*b+22*c==1000); print('bags',best)
sol=[]
for p in itertools.permutations('0123456'):
    if p[0]=='0': continue
    s=''.join(p)
    if all(int(s[:k])%k==0 and int(s[-k:])%k==0 for k in range(2,7)): sol.append(s)
print('7dig',sol)
print('clock',abs((4*30+42*0.5)-42*6))
print('hank', 60//40+(250-100)//40+(380-290)//40)
print('usa',math.sqrt(321e6/3)/1000)
print('pal',[(a,b,a+b) for a in range(10,100) for b in range(100,1000) if str(a)==str(a)[::-1] and str(b)==str(b)[::-1] and 1000<=a+b<10000 and str(a+b)==str(a+b)[::-1]])
print('digits',len(''.join(map(str,range(1,2025)))))
print('bench',[(b,s,d) for b in range(1,50) for s in range(1,50) for d in range(1,50) if 4*b*s==140 and b*s*d==280 and s*d*10==560])
