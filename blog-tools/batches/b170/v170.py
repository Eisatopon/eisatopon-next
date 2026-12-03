import itertools, datetime
from fractions import Fraction as F
print('enc',[(a,a*3//8) for a in range(10,100) if a*3%8==0 and 10<=a*3//8<100 and sorted(str(a))==sorted(str(a*3//8))])
t0=datetime.datetime(2024,4,2,12)
print('clocks',t0+datetime.timedelta(hours=720/1.5),t0+datetime.timedelta(hours=720/0.5),t0+datetime.timedelta(hours=720/2))
print('sav',[s for s in range(0,30) if s+(s+3)+(s+8)+(s+29)==84])
def rd(x,b): return (x+b//2)//b*b
print('round',[n for n in range(1000,10000) if n+rd(n,10)+rd(n,100)+rd(n,1000)==5443])
x=F(1)
for f in [F(1,2),F(1,5),F(1,3),F(1,3),F(1,3)]: x/=f
print('leon',x)
print('alarm',[(3*x,x) for x in range(1,100) if x+30==3*x])
# grandkids inconsistency check
print('kids',[m for m in range(9,40) if (m-8)+(m+2)+(m-1)==13])
s13=[datetime.date(2010,m,13) for m in range(1,13) if datetime.date(2010,m,13).weekday()==5]; print('sat13',s13)
ok=set()
for fd in range(1,32):
    f=datetime.date(2010,1,fd); d=f
    while d.year==2010:
        if sum(1 for s in s13 if f<s<=d)==1 or sum(1 for s in s13 if f<=s<d)==1: ok.add(d.month)
        d+=datetime.timedelta(1)
print('michael months',sorted(ok))
print('bikes',[(a,a+1) for a in range(1,50) if 2*(a+1+5)==4*a])
print('3dig',[n for n in range(100,1000) if int(str(n)[0])==3*int(str(n)[1]) and int(str(n)[2])==int(str(n)[0])-4])
def chain(ops,vals):
    sols=[]
    for p in itertools.permutations(vals):
        ok=True
        for (o,v),a,b in zip(ops,p,p[1:]):
            r={'/':F(a,v),'+':a+v,'-':a-v,'*':a*v}[o]
            if r!=b: ok=False;break
        if ok: sols.append(p)
    return sols
print('chain7',chain([('/',2),('+',5),('-',1),('/',2),('+',2),('-',4)],range(1,8)))
for st in (0,1,2):
    print('chain8',st,chain([('+',4),('/',3),('-',1),('*',4),('/',2),('+',3),('-',1)],range(st,st+8)))
s=''.join(str(7*k) for k in range(1,11)); print(s,len(s))
cands=[''.join(s[i] for i in c) for c in itertools.combinations(range(len(s)),len(s)-11)]
print('mult7 max',max(cands),'min(no lead0)',min(c for c in cands if c[0]!='0'),'min any',min(cands))
def pers(n):
    k=0
    while n>=10:
        p=1
        for c in str(n): p*=int(c)
        n=p;k+=1
    return k
print('pers3',next(n for n in range(1,10**5) if pers(n)==3))
best=0
for L in range(2,11):
    for c in itertools.permutations('9876543210',L):
        if c[0]=='0': continue
        n=int(''.join(c))
        if n%2 and n>best and pers(n)==1: best=n
print('pers1 odd',best)
b2=max(int(''.join(c)) for L in range(2,10) for c in itertools.permutations('987654321',L) if int(c[-1])%2==0 and pers(int(''.join(c)))==1)
print('pers1 even',b2)
print('umb',[(9*k,4*m) for k in range(1,7) for m in range(1,15) if 9*k+4*m==58])
u={'rm':385,'rs':105,'rl':25}
for a,b,c in [(4,4,18),(3,2,43),(6,1,1)]: print('dw',a*385+b*105+c*25)
print('likes',[(A,M,p,q) for A in range(1,52) for M in range(1,52) for p in range(1,33) for q in [33-p] if q>=1 and A+M+33==52 and M>max(A,p,q)])
