import itertools,math
from fractions import Fraction as F
# 2
c=0
for p in itertools.permutations(range(1,10)):
  if 100*(p[0]+p[3]+p[6])+10*(p[1]+p[4]+p[7])+p[2]+p[5]+p[8]==888: c+=1
print('2',c)
# 3
sols=[]
for p in itertools.permutations([2,3,4,6,8,9]):
  if F(7,p[0]*p[1])+F(5,p[2]*p[3])-F(1,p[4]*p[5])==1: sols.append(p)
print('3',sols)
# 4
print('4',[(D,B,C) for D in range(10) for B in range(10) for C in range(10) if len({D,B,C})==3 and D>0 and C>0 and 100*D+10*B+C-(10*C+D)==10*C+B])
# 5
print('5',[(P,Q,R,S,P+Q+R+S) for P in range(1,10) for Q in range(10) for R in range(10) for S in range(10) if 8000+100*Q+S-(1000*P+10*R+2)==2008])
# 7
def run(n):
  st=[0]*(n+1)
  for k in range(1,n+1):
    for m in range(k,n+1,k): st[m]^=1
  pr=[q for q in range(2,n+1) if all(q%d for d in range(2,int(q**.5)+1))]
  for q in pr: st[q]^=1
  return sum(st[1:])
print('7',300-run(300),run(1000))
# 8
print('8',[n for n in range(0,500,24) if n//2+n//3+n//8==69 and n%2==0 and n%3==0 and n%8==0],[(b,20-b) for b in range(21) if 5*b+3*(20-b)==92])
# 10
for p in itertools.permutations([4,6,7,8,9]):
  B,L,M,S,V=p
  if B==4 and V==9 and S<L<M: print('10',dict(zip('BLMSV',p)))
# 12
op=lambda m,n:m*n-1
print('12',op(3**op(2,5),3**op(1,4)))
# 13
sq=lambda s:s[2:]+s[:2];tr=lambda s:s[0]+s[2]+s[1]+s[3];print('13',sq(tr('3579')))
# 14
print('14',[k for k in range(9990,10001) if 99990000<=k*k<=99999999])
# 16 cross: vertical v0 (top), shared=h1, v2 (bottom); horizontal h0 h1 h2 h3
res=set()
for p in itertools.permutations([1,2,4,4,6,8]):
  top,h0,h1,h2,h3,bot=p
  V=100*top+10*h1+bot;H=1000*h0+100*h1+10*h2+h3
  if 2*V==H: res.add((V,H))
print('16',res)
# 17
print('17',sum(int(c) for c in ('12345'*400)))
# 19
P=0;M=12;pp=[];mm=[]
for i in range(1,40):
  P+= [1,1,-1][(i-1)%3]; M+= [-1,-1,1][(i-1)%3]
  pp.append(P);mm.append(M)
  if P==M: print('19 step',i,'pos',P,'time',3*(i-1));break
print(pp[:12],mm[:12])
