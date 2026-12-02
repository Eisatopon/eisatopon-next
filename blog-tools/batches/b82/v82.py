import itertools,math
from fractions import Fraction as F
# 0 Kirkman: known solution (letters a..o) — verify
sol="""abc dej fkn glo him
adf bhl cik ejo gmn
aeg bik cjl dmo fhn
ahj bmo cdn efi gkl
akm bdg cfo ehl ijn
aln beh cgm dik fjo
aio bfj ceg dhk lmn"""
days=[[set(t) for t in l.split()] for l in sol.splitlines()]
pairs=set();ok=True
for d in days:
    assert sorted(''.join(sorted(''.join(sorted(t)) for t in d)))==sorted('abcdefghijklmno'),d
    for t in d:
        for p in itertools.combinations(sorted(t),2):
            if p in pairs: ok=False
            pairs.add(p)
print('0',ok,len(pairs))
# 1
for m in range(60):
    for h in range(12):
        hp=F(5*h)+F(m,12)
        if hp.denominator==1 and (m-hp)%60==2: print('1',h,m)
# 5
print('5',[n for n in range(100000,1000000) if (lambda d:d[0]==d[2]+1 and d[1]==d[3]-1 and d[4]==d[2]-1 and d[5]==d[3]+1 and d[1]+d[2]==d[0] and sum(d)==30)(list(map(int,str(n))))])
# 8 / 14 exact
def times(cond):
    out=[]
    for t in range(0,43200*60):  # check on 1/60 s grid? use exact fractions instead
        break
# 8: hour==second, minute opposite
res8=[];res14=[]
for k in range(719):
    t=F(43200*k,719); h=t/43200; m=t/3600
    if (m-h-F(1,2))%1==0: res8.append(t)
for k in range(59*12):
    t=F(3600*k,59); h=t/43200; m=t/3600
    if (m-h-F(1,2))%1==0: res14.append(t)
print('8',res8,'14',[(float(t)/3600) for t in res14])
# 17 identical hands: times where swap valid: h=k/143; swapped time h'=12h mod 1
best=0
for k in range(143):
    h=F(k,143);h2=(12*h)%1
    d=abs(h-h2);d=min(d,1-d)*12
    best=max(best,d)
print('17',best,float(best), float(best%1*60))
# 11
print('11',abs(7*30+25-300))
# 13
pal=lambda n:str(n)==str(n)[::-1]
print('13',[n for n in range(13932,14300) if pal(n) and 120<n-13931<240])
# 4
print('4',2**3)
# 19 numeric
import random
for _ in range(3):
    A=complex(random.random(),random.random());B=complex(random.random(),random.random());C=complex(random.random(),random.random())
    f=lambda th: abs(((A-C)*complex(math.cos(th),-math.sin(th))).imag*((B-C)*complex(math.cos(th),-math.sin(th))).imag)
    th=max((i*math.pi/20000 for i in range(20000)),key=f)
    a=math.atan2((A-C).imag,(A-C).real);b=math.atan2((B-C).imag,(B-C).real)
    ang=abs((a-b+math.pi)%(2*math.pi)-math.pi)
    bis=(a+b)/2
    dd=lambda x:min(abs((th-x)%math.pi),math.pi-abs((th-x)%math.pi))
    print('19 angleACB',round(math.degrees(ang),1),'dev internal',round(math.degrees(dd(bis)),2),'external',round(math.degrees(dd(bis+math.pi/2)),2))
