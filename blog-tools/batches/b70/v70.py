import itertools,math
from collections import deque
for e in ['1+2+3-4+5+6+78+9','12+3-4+5+67+8+9','1+2+3+4+5+6+7+8*9','123-45-67+89']: print('0',e,eval(e))
print('1',3*8+6,7*4+21,32-5*3)
# 2
s=(1,0,0,0,0);seen={s:0};q=deque([s])
while q:
  x=q.popleft()
  if sum(x)==0: print('2',seen[x]);break
  for c in itertools.combinations(range(5),3):
    y=list(x)
    for i in c: y[i]^=1
    y=tuple(y)
    if y not in seen: seen[y]=seen[x]+1;q.append(y)
t=-5+math.sqrt(75);print('3',t,int(t),round((t-int(t))*60,2))
print('4',[n for n in range(1,200) if n*(n+1)==6162])
# 5
both=[t for t in range(0,600) if t%3==0 and t%2==0 and (t//3)%2==1 and (t//2)%2==1];print('5',both[:3])
h=[x for x in range(1,50) if x*x==(x-2)**2+36];print('8',h)
print('9 X,Z',10,30,25*8==5*40,9*10==3*30)
from fractions import Fraction as F
print('11',(F(2,3)+F(3,2))/(F(1,3)+F(1,2)))
print('15',11/6*12)
# 16
cnt=0;corner=0
for p in itertools.permutations(range(1,10)):
  g=[p[0:3],p[3:6],p[6:9]]
  L=[sum(r) for r in g]+[sum(g[r][c] for r in range(3)) for c in range(3)]+[g[0][0]+g[1][1]+g[2][2],g[0][2]+g[1][1]+g[2][0]]
  if all(v==15 for v in L):
    cnt+=1
    if 1 in (g[0][0],g[0][2],g[2][0],g[2][2]): corner+=1
print('16',cnt,corner)
x=F(77,352);print('17',x,618+192*x)
L=[]
for p in itertools.permutations([1,1,2,2,3,3,4,4]):
  s=''.join(map(str,p))
  if all(s.rindex(str(d))-s.index(str(d))==d+1 for d in range(1,5)): L.append(s)
print('18',sorted(set(L)))
print('19',6/(5/60))
