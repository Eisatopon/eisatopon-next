import math, itertools, random
from fractions import Fraction as F
import sympy as sp
# #0
T=sp.symbols('T',positive=True); s=sp.solve(sp.Eq((T+1)**3,T*(T+2)**2),T); print('#0',s,[float(x)*60 for x in s])
Tn=float(s[0]); print(' check',math.log((Tn+1)/Tn),2*math.log((Tn+2)/(Tn+1)))
# #1
ok={a*6+b*9+c*20 for a in range(30) for b in range(30) for c in range(10)}
print('#1',max(n for n in range(200) if n not in ok))
# #3
print('#3',F(3)-F(8,3),F(5)-F(8,3))
# #4
f=[1,1]
for i in range(30): f.append(f[-1]+f[-2])
print('#4',f[20])
# #5 exact: times U(0,3),U(0,5),U(0,7)
x=sp.symbols('x')
def pfirst(a,others):
    # density 1/a on [0,a]; P(others > x)
    expr=sp.Integer(1)/a
    for o in others: expr*= sp.Piecewise((1-x/o, x<o),(0,True))
    return sp.integrate(expr,(x,0,a))
pa=pfirst(3,[5,7]); pb=pfirst(5,[3,7]); pc=pfirst(7,[3,5]); print('#5',pa,pb,pc,pa+pb+pc,[float(v) for v in (pa,pb,pc)])
# #6 numeric Steiner optimum: two points symmetric (100,y),(100,200-y)
best=min((4*math.hypot(100,y)+ (200-2*y),y) for y in [i/1000 for i in range(0,100001)])
print('#6',best,200*(1+math.sqrt(3)), 400*math.sqrt(2))
# #7
print('#7',50*math.sqrt(2)/3, 25*math.sqrt(2)-12)
# #8
print('#8',(math.sqrt(math.factorial(3)+3)+(1j)**2)**3/2)
# #9 simulate
W=1700; v1=700; v2=1000
def p1(t): # ferry1 from bank 0
    d=v1*t
    if d<=W: return d
    t2=t-W/v1-10
    return W if t2<0 else W-v1*t2
def p2(t):
    d=v2*t
    if d<=W: return W-d
    t2=t-W/v2-10
    return 0 if t2<0 else v2*t2
prev=None;meets=[]
for i in range(0,600000):
    t=i/10000; dd=p1(t)-p2(t)
    if prev is not None and prev*dd<=0 and prev!=dd: meets.append((round(t,3),round(p1(t),1)))
    prev=dd
print('#9',meets[:4])
# #10
print('#10',max((10*k+20*t,k,t) for k in range(100) for t in range(100) if 10*k+5*t<=600 and 5*k+5*t<=360 and 5*k+20*t<=1080))
# #12 simulate 7-race procedure
def proc(sp_):
    groups=[list(range(5*i,5*i+5)) for i in range(5)]
    for g in groups: g.sort(key=lambda h:-sp_[h])
    winners=sorted(range(5),key=lambda i:-sp_[groups[i][0]])
    g=[groups[i] for i in winners]
    first=g[0][0]
    cand=[g[0][1],g[0][2],g[1][0],g[1][1],g[2][0]]
    cand.sort(key=lambda h:-sp_[h])
    return [first,cand[0],cand[1]]
for _ in range(20000):
    spd=random.sample(range(1000),25); top=sorted(range(25),key=lambda h:-spd[h])[:3]
    assert proc(spd)==top
print('#12 7-race procedure ok')
# #15
print('#15',math.log(85/75),math.log(85/75)*60)
# #17
sols=[p for p in itertools.permutations([1,3,5,7,9]) if 10*p[0]+p[1]==p[2]*(10*p[3]+p[4])]
print('#17',sols)
# #18
th=math.asin((2/5)**(1/3)); print('#18',15*math.cos(th)-6/math.tan(th),(15**(2/3)-6**(2/3))**1.5, max(15*math.cos(a)-6/math.tan(a) for a in [i/100000 for i in range(1,157079)]))
