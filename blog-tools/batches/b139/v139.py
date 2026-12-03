import itertools,math,random
from fractions import Fraction as F
h=3.0;x=4*h/3;print('0',math.hypot(h,x),3*h-x)
# 1
m=F(360)/F(13,2);print('1',float(m),'min', float((m%1)*60),'s')
# 3
a=1;import cmath
B=complex(0,-2);P=complex(math.sqrt(3),-1);print('3',abs(B),abs(P),abs(B-P))
# 4
def sim(p):
    tot=0;N=200000
    for _ in range(N):
        d=-1;n=1
        while d!=0:
            d+=1 if random.random()<p else -1;n+=1
            if n>10000: break
        tot+=n
    return tot/N
for p in (0.6,0.75): print('4',p,sim(p),2*p/(2*p-1))
print('6',next(n for n in range(1,10**6) if n%17==3 and n%11==4 and n%6==5))
print('9',[sum(F(1,x) for x in s)==1 for s in [(2,6,8,12,20,24,30),(3,5,6,8,10,20,40),(2,4,8,16,36,48,72),(2,4,8,16,32,34,544),(3,4,6,9,13,18,156)]])
print('12',[n for n in range(100,1000) if n*int(str(n)[::-1])==396396 and str(n)[0]>str(n)[2]])
c=0
for H in range(24):
    for M in range(60):
        for S in range(60):
            s=f'{H:02d}{M:02d}{S:02d}'
            if s[:3]==s[3:]: c+=1
print('13',c)
perms=sorted(int(''.join(p)) for p in itertools.permutations('012345') if p[0]!='0');print('14',perms[501])
print('15',sum(1 for t in itertools.product('23',repeat=7) if '33' not in ''.join(t)))
print('16',sum(1 for n in range(10000,100000) if n%3==0 and '3' in str(n)))
# 17 boustrophedon diagonals: diagonal d (1-based) has d cells; order per image
def pos(n):
    d=1
    while d*(d+1)//2<n: d+=1
    i=n-d*(d-1)//2   # 1..d
    # d=2: 2->(1,2),3->(2,1): even d goes from top-right down-left
    if d%2==0: r,cc=i,d-i+1
    else: r,cc=d-i+1,i
    return r,cc
print('17',[pos(k) for k in range(1,11)],pos(2008))
print('19',[(a,b,c) for a in range(3,50) for b in range(a+1,100) for c in range(b+1,200) if F(1,a)+F(1,b)+F(1,c)==F(1,2)])
print('11',[(w,w**2) for w in [cmath.exp(2j*math.pi/3)]],abs(cmath.exp(2j*math.pi/3)**4-cmath.exp(2j*math.pi/3)))
