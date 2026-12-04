import math, random, itertools
from fractions import Fraction as F
# 0
tw=math.degrees(math.asin(math.sin(math.radians(45))*3/4));print(0,tw,3*math.tan(math.radians(45))-3*math.tan(math.radians(tw)))
# 1
print(1,586-250+2428)
# 3 coconuts 5 sailors, monkey gets 1 each time including morning
def ok(N,s=5):
    for _ in range(s):
        if N%s!=1: return False
        N=N-1-(N-1)//s
    return N%s==1
print(3,next(N for N in range(1,10**6) if ok(N)))
# 4
print(4,420*F(30,35))
# 5 monty simulation
random.seed(1);w=0;T=200000
for _ in range(T):
    car=random.randrange(3);pick=random.randrange(3)
    opened=random.choice([d for d in range(3) if d!=pick and d!=car])
    sw=[d for d in range(3) if d not in (pick,opened)][0];w+=sw==car
print(5,w/T)
# 6
print(6,sum(1 for d0 in range(1,10) for inc in itertools.product((1,2),repeat=6) if d0+sum(inc)<=9))
# 7
print(7,[(a,a+2) for a in range(1,99,2) if 4*a+8==100])
# 8
print(8,'1 rad vs pi/3',1<math.pi/3, 'threshold r>',1-math.pi/6)
# 9 simulate
calls={0:0}  # agent -> calls made
informed=1;t=0;active=[0]
agents=[{'calls':0}]
while informed<600:
    t+=1;new=0
    for a in agents:
        if a['calls']<3 and informed+new<600: a['calls']+=1;new+=1
    agents+= [{'calls':0} for _ in range(new)];informed+=new
print(9,t,informed)
# 10
seq=['K','L','M','N','R','N','M','L'];print(10,seq[(78-1)%8])
# 12
print(12,2024%3,[n for n in range(2024,2030) if n%3==1][0])
# 13
print(13,1+2+3+4+5+6+7+8*9)
# 16
print(16,F(2,3)/F(1)/(F(1,3)/2))
# 18
print(18,max(w for w in range(1,1000) if F(w+3,2*w+4)>F(503,1000)))
# 19
print(19,[g for g in range(1,50) if 14*(2*g-1)==546])
# 11 parity brute
def last(y,g):
    import random
    while y+g>1:
        bag=['Y']*y+['G']*g;a,b=random.sample(bag,2)
        if a==b: 
            if a=='Y': y-=2
            else: g-=2
            g+=1
        else: g-=1
    return 'Y' if y==1 else 'G'
print(11,all(last(y,g)==('Y' if y%2 else 'G') for y in range(0,8) for g in range(0,8) if y+g>=1 for _ in range(20)))
