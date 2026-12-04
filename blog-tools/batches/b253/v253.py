import sys; sys.set_int_max_str_digits(100000)
import math, itertools
from fractions import Fraction as F
# 0 nuggets
ok=lambda n:any(n-6*a-9*b>=0 and (n-6*a-9*b)%20==0 for a in range(n//6+1) for b in range(n//9+1))
print(0,max(n for n in range(1,500) if not ok(n)))
# 1 TV game
s=[(W,L,n) for n in range(4,200) for W in range(1,300) for L in range(1,W) if (n-3)*W+3*L==231 and 3*W+(n-3)*L==176]
print(1,s)
# 2
x=4444**4444;A=sum(map(int,str(x)));B=sum(map(int,str(A)));print(2,A,B,sum(map(int,str(B))))
# 3 look and say
t='1';mx=0;run=0
for i in range(55):
    mx=max(mx,max(map(int,t)));run=max(run,max(len(list(g)) for _,g in itertools.groupby(t)))
    t=''.join(str(len(list(g)))+k for k,g in itertools.groupby(t))
print(3,mx,'max run',run)
# 4 darts: board radius 170, triple ring 99..107 mm
p=(107**2-99**2)/20/170**2;print(4,p,p**3,1/p**3)
# 9
def reach(n):
    S={0}
    for k in range(1,n+1): S={s+k for s in S}|{s-k for s in S}
    return 100 in S
print(9,[n for n in range(1,40) if reach(n)])
# 10
print(10,math.factorial(8))
# 11 spiders
for legs in itertools.product((6,7,8),repeat=4):
    T=sum(legs);ok=all((T==c)==(l!=7) for l,c in zip(legs,(25,26,27,28)))
    if ok: print(11,legs,T)
# 13
print(13,F(50*50*25,2500-625),F(50*50*25,2500-625)-25)
# 14
v=(45+36)*5280/3600;print(14,'ft',v*6,'m',v*6*0.3048,'mi',v*6/5280)
# 15
w=[50];
for k in range(2,6): w.append((50+k-1)*k-(50+k-2)*(k-1))
print(15,w)
# 16 BFS jugs
from collections import deque
st=(0,0);prev={st:None};q=deque([st])
while q:
    a,b=q.popleft()
    for n in [(5,b),(a,3),(0,b),(a,0),(a-min(a,3-b),b+min(a,3-b)),(a+min(b,5-a),b-min(b,5-a))]:
        if n not in prev: prev[n]=(a,b);q.append(n)
end=[s for s in prev if s[0]==4][0];path=[]
while end: path.append(end);end=prev[end]
print(16,path[::-1])
# 17 moon
R=93e6;w1=2*math.pi/365;w2=2*math.pi/27
print(17,'convex until',R*(w1/w2)**2,'loop from',R*w1/w2)
def props(r):
    ts=[i*0.01 for i in range(0,36500)]
    cur=[];rad=[]
    for t in ts:
        dx=-R*w1*math.sin(w1*t)-r*w2*math.sin(w2*t);dy=R*w1*math.cos(w1*t)+r*w2*math.cos(w2*t)
        ddx=-R*w1**2*math.cos(w1*t)-r*w2**2*math.cos(w2*t);ddy=-R*w1**2*math.sin(w1*t)-r*w2**2*math.sin(w2*t)
        cur.append(dx*ddy-dy*ddx)
        # angular velocity about Sun: x*dy-y*dx
        x=R*math.cos(w1*t)+r*math.cos(w2*t);y=R*math.sin(w1*t)+r*math.sin(w2*t);rad.append(x*dy-y*dx)
    return min(cur)>0,min(rad)>0
for r in (239e3,500e3,520e3,6.8e6,6.95e6): print(17,r,props(r))
# 18
c=sum(1 for _ in [0]);from collections import Counter
dp=Counter({0:1})
for _ in range(10):
    nd=Counter()
    for s,v in dp.items():
        for f in range(1,7): nd[s+f]+=v
    dp=nd
print(18,dp[12],F(dp[12],6**10))
# 19 bachet
sols=[w for w in itertools.combinations_with_replacement(range(1,41),4) if sum(w)==40 and all(any(sum(c*x for c,x in zip(cs,w))==m for cs in itertools.product((-1,0,1),repeat=4)) for m in range(1,41))]
print(19,sols)
# 8 questions in the spirit of the show
print(8,'cats',3*(100/100)/(3/3)*1, [n*(n+1) for n in range(1,7)], F(110-100,2))
