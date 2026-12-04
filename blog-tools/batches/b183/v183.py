import itertools
from fractions import Fraction as F
print('ages',[(m,84-m) for m in range(1,84) if (i:=84-m)<m and m==2*(2*i-m)])
print('trees',3600//80*3)
print('red',[(a,b,c,d,42*(10*a+8),2000+100*b+10*c+d) for a in range(10) for b in range(10) for c in range(10) for d in range(10) if 42*(10*a+8)==2000+100*b+10*c+d and (a+b+c+d)%2])
print('squirrel min',10*1+9*2,'(diet first)',10+9*2, 'max: unbounded')
# 4 decimals: D digits distinct, J two same digits; both with k digits before & after; sum 11.11
best=None
for D in range(0,10000):
    # D as ab.cd (2+2) or a.b (1+1)
    for fmt in ('2','1'):
        if fmt=='2':
            if D<1000 or D>9999: continue
            ds=f'{D:04d}'; dval=F(D,100)
        else:
            if D>99 or D<10: continue
            ds=f'{D:02d}'; dval=F(D,10)
        if len(set(ds))!=len(ds): continue
        J=F(1111,100)-dval
        if J<=0: continue
        for jf in ('2','1'):
            n=J*(100 if jf=='2' else 10)
            if n.denominator!=1: continue
            n=int(n); js=f'{n:04d}' if jf=='2' else f'{n:02d}'
            if len(js)!=(4 if jf=='2' else 2): continue
            if jf=='2' and js[0]=='0': continue
            if jf=='1' and js[0]=='0': continue
            if len(set(js))==1 or (jf=='2' and len(set(js))==2 and False): pass
            if len(set(js))!=1: continue
            if best is None or dval>best[0]: best=(dval,ds,js)
print('dec(identical digits)',best)
best=None
for D in range(1000,10000):
    ds=f'{D}'; dval=F(D,100)
    if len(set(ds))!=4: continue
    J=F(1111,100)-dval
    if J<=0: continue
    for jf,mul,L in (('2',100,4),('1',10,2)):
        n=J*mul
        if n.denominator!=1: continue
        js=str(int(n))
        if len(js)!=L: continue
        if len(set(js))==2 and all(js.count(c)>=1 for c in set(js)) and (L==2 or len(set(js))<=2):
            if best is None or dval>best[0]: best=(dval,ds,js,jf)
print('dec(two digits)',best)
def duc(N):
    k=1;rem=N;sh=[]
    while rem>0:
        if rem<k: return None
        t=k+F(rem-k,7)
        if t.denominator!=1: return None
        sh.append(t); rem-=t; k+=1
    return sh if len(set(sh))==1 else None
print('ducats',[(N,len(duc(N))) for N in range(1,500) if duc(N)])
print('rabbits',F(84,56)/2)
print('beans',[(p,m,c) for p in range(24) for m in range(24) for c in range(24) if p>m and p<=23/2 and m==2*c and p+m+2*c==23])
print('clock: hours per day 8..22? count',len(range(8,23)))
