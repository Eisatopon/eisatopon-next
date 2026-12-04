import itertools, math
from fractions import Fraction as F
# #0 seven sacks, <=100 coins per sack: Σc_i d_i over permutations d of 0..6 takes <= 2101 values < 5040
print('#0 max Σc_i d_i <=',100*21,'values<=',2101,'perms',math.factorial(7))
# small analogue: 3 sacks, up to N coins each: injective possible iff ...
def inj(n,N):
    for c in itertools.product(range(N+1),repeat=n):
        s=set(sum(ci*di for ci,di in zip(c,p)) for p in itertools.permutations(range(n)))
        if len(s)==math.factorial(n): return c
print('#0 analogue n=3, N=2:',inj(3,2),' N=1:',inj(3,1))
# #2
sol=[(L,O,V,E) for L in range(-20,21) for O in range(-20,21) for V in range(-20,21) for E in range(-20,21) if L*L+O*O==122 and L+O==12 and V*V+E*E==170 and V+E==14]
print('#2',sol,{L*O*V*E for L,O,V,E in sol})
# #3 fish
fish={'πράσινο 4x4':16,'πορτοκαλί 5x4':20,'μικρό 3':3,'ροζ 13':13,'κόκκινο 4x3':12,'μωβ 2x2':4}
print('#3',[k for k,v in fish.items() if (sum(fish.values())-v)%3==0 and k!='μικρό 3'])
# #4 carousel (yellow 7 opposite red 23)
res=[]
for order in ('YBR','YRB'):
    for y in range(1,99):
        for b in range(1,100-y):
            r=100-y-b; cnt=dict(Y=y,B=b,R=r); pos={}; p=0
            for col in order:
                for i in range(1,cnt[col]+1): pos[(col,i)]=p; p+=1
            def opp(a,bb): return a in pos and bb in pos and (pos[a]-pos[bb])%100==50
            if opp(('B',7),('R',3)) and opp(('Y',7),('R',23)): res.append((order,y,b,r))
print('#4',res)
# #5 Φ/Ε + ΒΡ/ΑΛΩ = 1 (7 distinct letters)
S=[]
for Fi,E,B,R,A,L,W in itertools.permutations(range(10),7):
    if E==0 or B==0 or A==0: continue
    if F(Fi,E)+F(10*B+R,100*A+10*L+W)==1: S.append((Fi,E,B,R,A,L,W))
print('#5 seven letters',len(S),S[:10])
S2=[]
for Fi,E,B,R,A,L in itertools.permutations(range(10),6):
    if E==0 or B==0 or A==0: continue
    if F(Fi,E)+F(10*B+R,100*A+10*L+B)==1: S2.append((Fi,E,B,R,A,L))
print('#5 post version (ΑΛΒ)',len(S2),S2[:10])
# #6
print('#6',[(p,q) for p in range(10,100) for q in range(10,100) if q>p and p*q-(p+q)==359 and len(set(f'{p}{q}'))==4])
# #7
n=next(n for n in range(1,50) if n*(n+3)//2==90)
s=''.join('2'*k+'a' for k in range(1,n+1)); assert len(s)==90
print('#7 n',n,[a for a in range(10) if a!=2 and sum(int(ch) if ch!='a' else a for ch in s)%9==0])
# #9
h=0;best=0;k=0
while True:
    k+=1
    for _ in range(13): h+=1; best=max(best,h)
    h-=k
    if h<=0: break
print('#9 max',best,'back to ground after group',k,'h',h)
# #11
def rect(L,C): return sum(1 for a in range(L+1) for b in range(a+1,L+1) for c in range(C+1) for d in range(c+1,C+1))
print('#11',rect(2,3),rect(8,8),all(rect(L,C)==L*(L+1)*C*(C+1)//4 for L in range(1,7) for C in range(1,7)))
# #12
print('#12',[(m,sum(map(int,str(m)))) for m in range(1,10**6) if int('1'+str(m)+'1')-m==14789])
# #13
import datetime
def beautiful(d): s=d.strftime('%d%m%y'); return len(set(s))==6
days=[datetime.date(2025,1,1)+datetime.timedelta(i) for i in range(365)]
print('#13 April',[d.day for d in days if d.month==4 and beautiful(d)],'year',sum(beautiful(d) for d in days))
# #14
print('#14',[(nn,s0,1989-nn+1,s0+nn-1) for nn in range(1,100) for s0 in range(1,2000) if nn*(2*s0+nn-1)==2*1989 and 1989-nn+1<=1939])
# #15
outs=set()
for diffs in itertools.product((1,-1),repeat=8):
    for a1 in range(1,14):
        a=[a1]
        for d in diffs: a.append(a[-1]+d)
        if min(a)>=1 and sum(a)==13: outs.add(a[-1])
print('#15 a9 possible',outs)
# #16
print('#16',[(v,1680//v,v-4) for v in range(5,1681) if 1680%v==0 and (v-4)*(1680//v+1)==1680])
# #18
import numpy as np
N=2_000_000;x=np.linspace(-2,2,N+1);f=(x**3*np.cos(x/2)+0.5)*np.sqrt(np.maximum(4-x*x,0))
I=(f[:-1]+f[1:]).sum()/2*(4/N)
print('#18',I,math.pi)
# #19
print('#19',F(180)/F(3,4))
