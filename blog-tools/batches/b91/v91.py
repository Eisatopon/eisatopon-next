import itertools, math
from sympy import symbols, solve, Matrix, nsimplify, Rational
# 0 balance brute force
def subsets_sums(ws):
    d={}
    for r in range(1,len(ws)):
        for c in itertools.combinations(ws,r): d.setdefault(sum(c),c)
    return d
bad=0;cnt=0
for m in range(1,6):
  for n in range(1,6):
    for B in range(1,m*n):
      Ls=[c for c in itertools.combinations(range(1,B+1),m) if sum(c)==B]
      Rs=[c for c in itertools.combinations(range(1,B+1),n) if sum(c)==B]
      for L in Ls:
        sl=subsets_sums(L)
        for R in Rs:
          cnt+=1
          sr=subsets_sums(R)
          if not (set(sl)&set(sr)): bad+=1; print('0 counter',L,R) if bad<5 else None
print('0 cases',cnt,'counterexamples',bad)
# 7 buses
print('7',[(n,33*n+1,(33*n+1)//(n-1)) for n in range(2,2000) if (33*n+1)%(n-1)==0 and (33*n+1)//(n-1)>33])
# 10
print('10 minutes',60+40+30)
# 12 sheep
print('12',set((n*n%10, (n*n//10)%2) for n in range(1,1000) if (n*n//10)%2==1))
# 16
P=[p for p in range(2,40) if all(p%q for q in range(2,p))]
print('16',[(a,b,c) for a in P for b in P for c in P if 3*a+4*b+5*c==100 and a+b+c in P and sum(map(int,str(a+b+c)))==11])
# 14
M=Matrix([[1,-2,2],[2,-3,1],[-3,2,6]]);print('14 det',M.det(),M.nullspace())
# 17
x,y=symbols('x y')
e1=(x-1)*(x*y-4)-(y-2)*(x*y-3); e2=(y-2)*(7-x**2-y**2)-(3-x-y)*(x*y-4)
sols=solve([e1,e2],[x,y],dict=True)
good=[]
for s in sols:
    X,Y=s[x],s[y]
    try:
        den=[X*Y-3,X*Y-4,7-X**2-Y**2]
        if all(abs(complex(d))>1e-12 for d in den): good.append((X,Y))
    except Exception as ex: pass
print('17',good)
# 19 watermelons: group size g, group price p, single price s; integers
res=[]
for g in range(2,11):
  for p in range(1,10):
    for s in range(1,10):
      inc=[]
      for N in (10,20,30):
        opts=set(k*p+(N-k*g)*s for k in range(N//g+1))
        inc.append(opts)
      common=inc[0]&inc[1]&inc[2]
      if common: res.append((g,p,s,sorted(common)[:3]))
print('19',res[:10])
