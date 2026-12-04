import itertools,math,random,datetime
print('0',[t for t in range(50) if 8+14*t==140+2*t])
print('1',sum(7**k for k in range(2,7)))
def flea(t):
    for n in range(1,50):
        S=n*(n+1)//2
        if S>=t and (S-t)%2==0: return n
print('2',flea(12))
# brute confirm
print('2b',min(n for n in range(1,10) if any(sum(s*(i+1) for i,s in enumerate(sg))==12 for sg in itertools.product([1,-1],repeat=n))))
# 3 parity strategy
for _ in range(500):
    h=[random.randint(0,1) for _ in range(100)]  # index 0 = back
    said=[]; red_par=sum(h[1:])%2; said.append(red_par)
    ok=0
    for i in range(1,100):
        seen=sum(h[i+1:]); heard=sum(said[1:])
        g=(red_par-seen-heard)%2; said.append(g); ok+= g==h[i]
    assert ok==99
print('3 ok 99')
# 4
r=41-9; print('4 r',r,'tangent',math.sqrt(40**2-r**2), math.hypot(9,40))
print('6',2*math.hypot(24,7))
print('9 h yards',12/(2*math.pi),'m',12/(2*math.pi)*0.9144)
# 11
sol=[(A,B,C) for A,B,C in itertools.product([1,0],repeat=3) if A==(not B) and B==(not C) and C==((not A) and (not B))]
print('11',sol)
# 12 brute over birth date and today (non-leap context year 2023/2024 range)
d=datetime.date; res=set()
for by in range(2005,2015):
  for b in [d(by,1,1)+datetime.timedelta(k) for k in range(365)]:
    def age(on): return on.year-b.year-((on.month,on.day)<(b.month,b.day))
    for today in [d(2025,1,1)+datetime.timedelta(k) for k in range(365)]:
        if age(today-datetime.timedelta(2))==13 and age(d(today.year+1,12,31))==16: res.add(((b.month,b.day),(today.month,today.day)))
print('12',sorted(res))
# 13 60 shots at 1/min take 59 min
print('13 time for 60 shots',59,'min')
# 18
d_=1; T=2*d_/30; used=d_/15; print('18 remaining time',T-used)
