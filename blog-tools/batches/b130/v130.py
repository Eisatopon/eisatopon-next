from itertools import permutations
import math
def prodgrid(rows,cols,given):
    S=[]
    for p in permutations(range(1,10)):
        g=[p[0:3],p[3:6],p[6:9]]
        if all(g[i][j]==v for (i,j),v in given.items()) and all(math.prod(g[i])==rows[i] for i in range(3)) and all(math.prod(g[i][j] for i in range(3))==cols[j] for j in range(3)): S.append(g)
    return S
print('2ex',prodgrid([18,96,210],[15,432,56],{}))
print('2a',prodgrid([24,210,72],[28,108,120],{(0,2):2,(1,0):7}))
print('2b',prodgrid([40,189,48],[48,45,168],{}))
print('3',sum(1 for a in range(3) for b in range(6) for c in range(11) if 50*a+20*b+10*c==100))
n=20096;k=1
while k*(k+1)//2<n:k+=1
i=n-k*(k-1)//2;print('4 diag',k,'row',k-i+1,'col',i)
exec(open('v127.py').read().split("P={")[0])
for e in [(['BLUE','BROWN','YELLOW'],'PURPLE'),(['BLUE','GREEN','PINK'],'PURPLE'),(['GREEN','ORANGE','RED'],'YELLOW')]:
    S=solve([e]);print(e[1],len(S),[[val(w,s) for w in e[0]+[e[1]]] for s in S][:3])
from fractions import Fraction as F
print('7',1-F(5,6)**2)
import numpy as np
def med(T):
    A,B,C=T
    return [ (np.linalg.norm(B-C)**0+0)*0+0 for _ in []] 
def M(T):
    # side lengths of median triangle from sides
    a,b,c=T
    return (0.5*math.sqrt(2*b*b+2*c*c-a*a),0.5*math.sqrt(2*a*a+2*c*c-b*b),0.5*math.sqrt(2*a*a+2*b*b-c*c))
T=(3.0,5.0,7.0);X=T
for _ in range(4): X=M(X)
print('15',sorted(X),[x/y for x,y in zip(sorted(X),sorted(T))])
print('16',1/(4/36+8/48))
sols=set()
def rec(rem,k,mx,cur):
    if k==0:
        if rem==0: sols.add(tuple(cur))
        return
    for o in range(1,min(mx,rem)+1,2): rec(rem-o,k-1,o,cur+[o])
rec(20,8,20,[]);print('19',len(sols),sorted(sols))
# 12
def sq(m): return int(math.isqrt(m))**2==m
def cb(m): return round(m**(1/3))**3==m
def d2(m): return str(m)[1]
for lo,hi in [(11,1299),(10,1300)]:
    res=[]
    for N in range(lo,hi+1):
        A1=not(N<500);A2=not sq(N);A3=cb(N)
        C=[m for m in range(lo,hi+1) if (m<500)==A1 and sq(m)==A2 and cb(m)==A3]
        C1=[m for m in C if d2(m)=='1']
        if len(C1)!=1: continue
        if d2(N)=='1':
            if C1[0]!=N: res.append(N)
        else:
            C0=[m for m in C if d2(m)!='1']
            if len(C0)==1 and C0[0]!=N: res.append(N)
    print('12',lo,hi,res)
