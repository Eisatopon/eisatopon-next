from fractions import Fraction as F
import math, random
def exprs(nums):
    if len(nums)==1: yield nums[0],str(nums[0]);return
    for i in range(1,2**len(nums)-1):
        L=[nums[j] for j in range(len(nums)) if i>>j&1];R=[nums[j] for j in range(len(nums)) if not i>>j&1]
        for x,ex in exprs(L):
            for y,ey in exprs(R):
                yield x+y,f'({ex}+{ey})';yield x-y,f'({ex}-{ey})';yield x*y,f'({ex}×{ey})'
                if y!=0: yield x/y,f'({ex}÷{ey})'
for t,ns in [(25200,[5,6,3,14,20]),(58,[3,5,2,10,13]),(234,[1,7,6,12,16]),(86,[6,5,5,15,14]),(10752,[8,2,4,12,14]),(448,[4,8,8,12,16])]:
    best=None
    for v,e in exprs([F(x) for x in ns]):
        if v==t and (best is None or len(e)<len(best)): best=e
    print(t,best)
# pizza theorem numeric
def area_sector(px,py,a1,a2,n=4000):
    # area of region between rays from P at angles a1..a2 inside unit circle
    s=0;da=(a2-a1)/n
    for i in range(n):
        a=a1+(i+.5)*da;dx,dy=math.cos(a),math.sin(a)
        b=px*dx+py*dy;c=px*px+py*py-1;t=-b+math.sqrt(b*b-c)
        s+=t*t/2*da
    return s
for _ in range(3):
    px,py=random.uniform(-.6,.6),random.uniform(-.6,.6);th=random.uniform(0,1)
    ar=[area_sector(px,py,th+k*math.pi/4,th+(k+1)*math.pi/4) for k in range(8)]
    print('pizza',round(sum(ar[0::2]),5),round(sum(ar[1::2]),5))
print('lamps',[k*k for k in range(1,40) if k*k<=1001][-1],len([k for k in range(1,40) if k*k<=1001]))
# trick 1-70
bad=[]
for n in range(1,71):
    x=F(n,7)
    while x.denominator==1: x=x/7
    s=str(float(x))
    from decimal import Decimal,getcontext
    getcontext().prec=40
    dec=str(Decimal(x.numerator)/Decimal(x.denominator)).split('.')
    if len(dec)<2: bad.append(n);continue
    d=dec[1]
    if not('14' in d[:12] and sum(map(int,d[:6]))==27): bad.append(n)
print('trick bad',bad)
