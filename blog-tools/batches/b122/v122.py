from itertools import permutations,product
from math import gcd,isqrt
def crypt(a,b,c):
    L=sorted(set(a+b+c));sols=[]
    for p in permutations(range(10),len(L)):
        m=dict(zip(L,p))
        if any(m[w[0]]==0 for w in (a,b,c)):continue
        v=lambda w:int(''.join(str(m[x]) for x in w))
        if v(a)+v(b)==v(c):sols.append((v(a),v(b),v(c)))
    return sols
print('2',crypt('WASH','YOUR','HANDS'))
print('4',crypt('WORLD','PEACE','PRAYER'))
print('5',crypt('DUTY','FREE','STORE'))
# 6
import re
r=re.compile(r'^1\d2\d3\d4\d5\d6\d7\d8\d9\d0$')
lo,hi=isqrt(1020304050607080900),isqrt(1929394959697989990)+1
s=[n for n in range(lo//10*10,hi+1,10) if r.match(str(n*n))]
print('6',s)
# 0 graph
L=[[3,4,10,12],[2,14,13],[4,9,16],[16,6,7],[2,12,8,7],[13,11,5],[8,15,5,1]]
print('0',[sum(l) for l in L],sorted(set(sum(L,[])))==list(range(1,17)))
# 7 triangle inversion
import itertools
T=[(2*i-r,r) for r in range(4) for i in range(r+1)]  # (x,y) lattice: x step 2
best=0
for dx in range(-8,9):
    for dy in range(-8,9):
        inv=set((x+dx,-y+dy) for x,y in T)
        best=max(best,len(inv&set(T)))
print('7 moves',10-best)
# 10 diagonal cubes count by sampling exact crossing
from fractions import Fraction as F
def cubes(a,b,c):
    ts=set([F(0),F(1)])
    for n in (a,b,c):
        for k in range(1,n): ts.add(F(k,n))
    ts=sorted(ts);cells=set()
    for t0,t1 in zip(ts,ts[1:]):
        m=(t0+t1)/2;cells.add((int(m*a),int(m*b),int(m*c)))
    return len(cells)
print('10',cubes(2,3,4))
print('9', 2011-1)
print('14',[n for n in range(1,100) if F(12,n)-F(12,n+2)==1])
print('17',sum(1 for x1 in range(4) for x2 in range(x1+1,4) for y1 in range(3) for y2 in range(y1+1,3)))
# 8 archer: one per minute from 12:00, 60 arrows -> last at 12:59
print('8 last minute', 59)
# 3 dissection areas
def area(P):return abs(sum(P[i][0]*P[i-1][1]-P[i-1][0]*P[i][1] for i in range(len(P))))/2
print('3',area([(0,0),(10,0),(15,5),(10,10),(0,10)]),area([(5,0),(15,5),(10,15),(0,10)]))
# 19
import math
print('19', 20*math.sqrt(2)-9.5, '<=19')
