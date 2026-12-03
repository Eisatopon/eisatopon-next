import itertools, math
from fractions import Fraction as F
# 1 calculator
def step(x): return ((x+4)/4-4)*4
s=[x for x in range(-200,200) if (lambda a:a[0]+a[1]+a[2]+a[3])([x,step(x),step(step(x)),step(step(step(x)))])==80]
print('calc',s,[x,step(x),step(step(x)),step(step(step(x)))] if s and (x:=s[0]) is not None else '')
# 3 swim
print('swim',[x for x in range(1,2000) if 8*(4*x-200)==5*(5*x+100)])
# 7 cookies: rate b/a (said b in a, true a in b) -> manager: 300*b/a cookies ; true rate a/b per min
print('cook',sorted({F(300)*F(b,a) for a in range(1,200) for b in range(1,200) if F(300*b,a)/F(a,b)==432}))
# 9 torque
print('bal', 10*2, 5*5)
# 10 swimmer
t=lambda x: math.hypot(30,x)/30+(80-x)/50
print('canal',min((t(x/100),x/100) for x in range(0,8001)), {o:round(t(o),4) for o in [20,22.5,25,27.5,30]})
# 12 chains
ops=[[('/',2),('+',4),('-',3),('/',7)],[('*',4),('-',2),('/',2),('+',2)],[('+',6),('-',2),('-',1),('/',4)],[('*',5),('-',1),('/',7),('*',4)]]
def chains(o):
    r=[]
    for a in range(1,21):
        c=[F(a)]
        for op,v in o:
            x=c[-1]; c.append(x/v if op=='/' else x+v if op=='+' else x-v if op=='-' else x*v)
        if all(y.denominator==1 and 1<=y<=20 for y in c) and len(set(c))==5: r.append(tuple(int(y) for y in c))
    return r
C=[chains(o) for o in ops]; print('rows',C)
sol=[p for p in itertools.product(*C) if len(set(sum(p,())))==20]; print('chains',sol)
# 14 wood
print('wood',F(19,5))
# 16,19 subtraction
def sub(first,digits):
    out=[]
    for p in itertools.permutations(digits):
        a=first*100+p[0]*10+p[1]; b=int(''.join(map(str,p[2:5]))); c=int(''.join(map(str,p[5:8])))
        if a-b==c: out.append((a,b,c))
    return out
r16=sub(5,[1,2,3,4,6,7,8,9]); r19=sub(9,[1,2,3,4,5,6,7,8]); print('sub16',len(r16),r16[:6]); print('sub19',len(r19),r19[:6])
# 17
A=''.join(map(str,range(1,101))); print('digit90',A[89],len(A))
# 18
ys=[y for y in range(1241) if round(100*y/1240-0.5+0.5) and 45.5<=100*y/1240<46.5]; ns=[n for n in range(1241) if 30.5<=100*n/1240<31.5]
print('ufo',min(ys),max(ys),1240-max(ys)-max(ns),1240-min(ys)-min(ns))
print('box ratio if double=height', 1, F(9,4)*F(1,2), F(1,4)*3)
