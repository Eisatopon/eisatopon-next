import math,random,itertools
R={'A':[(0,0),(1,4),(3,4),(4,5),(7,6)],'B':[(0,0),(1,2),(3,3),(4,2),(7,6)],'C':[(0,0),(1,1),(3,2),(4,4),(7,6)],'D':[(0,0),(4,1),(7,6)]}
print('10',{k:round(sum(math.dist(p[i],p[i+1]) for i in range(len(p)-1)),4) for k,p in R.items()})
print('6',14*60/56)
# 9 Monte Carlo rectangle 2x1 and 3x1
for W,H in [(2,1),(3,1),(1,1)]:
    c=0;N=400000
    for _ in range(N):
        x,y=random.uniform(-W/2,W/2),random.uniform(-H/2,H/2)
        d0=x*x+y*y
        if all(d0<(x-a)**2+(y-b)**2 for a in (-W/2,W/2) for b in (-H/2,H/2)): c+=1
    print('9',W,H,c/N)
best=min((a+b+c+d,(a,b,c,d)) for a in range(21) for b in range(12) for c in range(8) for d in range(6) if 25*a+45*b+65*c+85*d==500)
print('11',best)
print('13',[n for n in range(2,40) if n*(n-1)==240])
# 16 Tuesdays even 3 times: Tuesdays on 2,16,30
print('16','16 Tue ->21 is', ['Tue','Wed','Thu','Fri','Sat','Sun','Mon'][(21-16)%7])
print('17',10+50-20)
s=1;print('18',1+math.sqrt(3), 'vs X',2*math.sqrt(2),'vs U 3')
# 4 spider: unfolding distance scaled
print('4',math.hypot(6,8)*0.25*4/4, math.hypot(1.5,2)*4)
# 0
print('0',80*100/(40+60))
