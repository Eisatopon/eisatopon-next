from itertools import permutations,product
from fractions import Fraction as F
import math
# 0 nim
print(0,1^2^3)
# 1
sol=[(a,b,c) for a in range(-50,51) for b in range(-50,51) for c in [-4-4*a-2*b] if 40<64*a+16*b+4*c+5<50 and 240<216*a+36*b+6*c+5<250]
print(1,[(s,343*s[0]+49*s[1]+7*s[2]+5) for s in sol])
# 2
nx={'S':'UK','U':'KJ','K':'JA','J':'AS','A':'SU'}
cnt=0
def rec(s):
    global cnt
    if len(s)==12:
        cnt+= s[11]=='A'; return
    for c in nx[s[-1]]:
        pos=len(s)+1
        if (c=='A')!=(pos in(3,6,12)): continue
        rec(s+c)
for c0 in 'SUKJ': rec(c0)
print(2,cnt, 'UJAUKASKJSKA')
# 3
print(3,[k for k in range(2,60,2) for a in [F(2450-k*(k-1),2*k)] if a.denominator==1 and a>0])
# 4: S speeds s,2s ; N n,2n. S reaches bridge at 600/s, comes back 50 m in 25/s; N at 550 at same time
s=F(1);n=550/(F(600)+25)*s
tS=600/s+300/s
# N position at tS
t1=600/n
pos= 600-(tS-t1)*2*n if tS>t1 else n*tS
print(4,'N dist from school',pos,'behind', pos)
# 5
print(5,[n for n in range(1,20) if (n-1)**3==125])
# 6
names=['E','G','N','Eu','Y']
res=[]
for rk in permutations(range(1,6)):
    R=dict(zip(names,rk))
    if R['Y']==1 or R['E']==1: continue
    if not (R['E']<R['Eu']): continue
    if not (min(R['N'],R['Y'])<R['Eu']<max(R['N'],R['Y'])): continue
    # 'ακριβώς η μεσαία' check exact middle?
    for rm in permutations(range(1,6)):
        Rm=dict(zip(names,rm))
        if any(Rm[x]==R[x] for x in names): continue
        if any(abs(R[x]-R[y])==1 and abs(Rm[x]-Rm[y])==1 for x in names for y in names if x<y): continue
        for tb in permutations(range(1,6)):
            T=dict(zip(names,tb))
            if any(T[x]==R[x] for x in names): continue
            if any(abs(R[x]-R[y])==1 and abs(T[x]-T[y])==1 for x in names for y in names if x<y): continue
            if T['Eu']==5 or abs(T['G']-T['E'])!=1 or T['N']==Rm['N']: continue
            res.append((R,Rm,T))
print(6,len(res)); [print(r) for r in res[:5]]
# 7
print(7,[(b,g,p,y) for b in range(1,20) for g in range(1,20) for p in range(1,20) for y in range(1,20) if p+b+g==13 and b+g+y==17 and p+g+y==19 and len({b,g,p,y})==4])
# 9
print(9,len({a+b+c for a in range(1,676) for b in range(a+1,676) for c in [None] } ) if False else len({x for x in range(6,676*3) if 6<=x<=674+675+673}) )
# 10
x=(-0.02+math.sqrt(0.0004+4*0.975*1.084))/2; print(10,(x-1)*100)
# 12
print(12,sum(i for i in range(1,2025) if '7' not in str(i)))
# 14
c=0;i=0
while c<400:
    i+=1
    if i%9==0 or '9' in str(i): c+=1
print(14,i)
# 18
r=37;d=2*math.sqrt(r*r-35*35)
th=2*math.acos(d/2/r); A=r*r*(th-math.sin(th)); print(18,d,100*A/(math.pi*r*r))
# 19
for a2 in range(1,200):
    a=F(a2,12)
    dd=(100-5*a)/10
    if dd>0 and 7*(2*a+dd)==3*a+9*dd: print(19,[a+k*dd for k in range(5)])
