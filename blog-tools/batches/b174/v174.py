import itertools
from fractions import Fraction as F
print('cement',[(L,75*L) for L in range(1,1000) if 90*L-2400==75*L])
sol=[]
for p in itertools.permutations(range(9)):
    if all(p[p[i]]==(i+1)%9 for i in range(9)): sol.append(p)
print('agents',len(sol),[i+1 for i in range(9) if sol[0][i]==6])
codes=[n for n in range(1000,10000) if n%15==0 and str(n)[1:3] in ('44','77','47','74')]
print('codes',len(codes),sorted({str(n)[0] for n in codes}))
print('teresa',[n for n in range(1000,10000) for a,b,c,d in [str(n)] if n+int(a+d+c+b)==3332 and n+int(c+b+a+d)==7886])
print('box',[(a,x,u) for a in range(0,10) for x in range(10) for u in range(10) if 100*a+72+308+10*x==470+u])
print('shapes',[(c,t,s,q,t+c-s+q) for c in range(20) for t in range(20) for s in range(30) for q in range(20) if c+t==8 and s-q==q and c-t==4 and q+s==12])
print('bread',[(a,y,t) for a in range(101) for y in range(101) for t in [100-a-y] if t>=0 and 8*a+2*y+t==400 and t>max(a,y)])
print('circle',(F(1,2)+F(1,3)+F(1,4))%1,(-(F(1,2)+F(1,4)+F(1,6)))%1)
print('teach',[(A,x) for A in range(20,80) for x in range(20,100) if 7*A+21+25==8*A and (8*A+16-x)==7*A])
print('shelves',[(a,b,c,d) for a in range(60) for b in range(60) for c in range(60) for d in [a+4] if a+b==47 and b+c==48 and a+b+c+d==100])
n=10;print('sticks',2*n*(n+1)-4*n)
print('wine',[(x,100-x) for x in range(1,100) if (lambda a,b:(lambda a2,b2:(a2+b2/4-22, b2*3/4))(a,b))(F(3,4)*x,100-x+F(1,4)*x)==(lambda a,b:(lambda a2,b2:(b2*3/4,b2*3/4))(a,b))(F(3,4)*x,100-x+F(1,4)*x) ])
print('pairs',sum(1 for a in range(1,50) if a%3==0 or (100-a)%3==0))
def steps(n):
    k=0
    while n>=10: n=sum(map(int,str(n)));k+=1
    return k
print('steps3',next(n for n in range(1,10**6) if steps(n)==3))
