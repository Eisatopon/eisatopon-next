import math, itertools, datetime
from fractions import Fraction as F
# 0 BYR+RYB+YYY = 1YRY, distinct digits
s=[]
for Y,R,B in itertools.permutations(range(10),3):
    if 100*B+10*Y+R + 100*R+10*Y+B + 111*Y == 1000+100*Y+10*R+Y and B and R and Y: s.append((Y,R,B))
print('#0',s)
s2=[]
for Y,R,B in itertools.product(range(10),repeat=3):
    if 100*B+10*Y+R + 100*R+10*Y+B + 111*Y == 1000+100*Y+10*R+Y and B and R and Y: s2.append((Y,R,B))
print('#0 nondistinct',s2)
# 3
f=[1,1]
for i in range(10): f.append(f[-1]+f[-2])
print('#3',f[10])
# 5
p=1.0
for i in range(120): p*=(1000-i)/1000
print('#5',p)
# 6 Cheryl
D=[(5,15),(5,16),(5,19),(6,17),(6,18),(7,14),(7,16),(8,14),(8,15),(8,17)]
def m_of(d): return [x for x in D if x[0]==d[0]]
def d_of(d,S): return [x for x in S if x[1]==d[1]]
S1=[d for d in D if len(m_of(d))>1 and all(len(d_of(e,D))>1 for e in m_of(d))]
S2=[d for d in S1 if len(d_of(d,D))>1 and len(d_of(d,S1))==1]
S3=[d for d in S2 if len([e for e in S2 if e[0]==d[0]])==1]
print('#6',S3)
# 9
cnt=0; last=None
d=datetime.date(2001,1,1)
while d<=datetime.date(2100,12,31):
    yy=d.year%100
    if d.day+d.month==yy and d.year<2100: cnt+=1; last=d
    d+=datetime.timedelta(1)
print('#9',last,cnt)
# 10 palindromic times on 12h clock h:mm
T=[]
for h in range(1,13):
    for m in range(60):
        s=f'{h}{m:02d}'
        if s==s[::-1]: T.append(((h%12)*60+m,f'{h}:{m:02d}'))
T.sort()
gaps=[((T[(i+1)%len(T)][0]-T[i][0])%720,T[i][1],T[(i+1)%len(T)][1]) for i in range(len(T))]
print('#10',min(gaps),len(T))
# 11
print('#11',sum(range(1,31)))
# 12
def ang(h,m):
    H=(h%12)*30+m/2; M=6*m; return (M-H)%360
print('#12',[ang(11,0),ang(4,0),ang(7,30),ang(9,20)])
# 16
a=3;b=-2+a;x=15;y=x*b; print('#16',x,y,x+y,(-12)+9*a==y)
# 17 greedy keep 92 digits
s=''.join(str(i) for i in range(1,101)); k=len(s)-100
res=[];start=0
for i in range(k):
    end=len(s)-(k-i)
    best=max(s[start:end+1]); j=s.index(best,start,end+1)
    res.append(best); start=j+1
r=''.join(res); print('#17',len(s),r[:20],'...',r[-10:],len(r))
# 18
print('#18',[(A,50*A//(50-A)) for A in range(10,50) if (50*A)%(50-A)==0 and 100<=50*A//(50-A)<=999])
# 19
print('#19',[x for x in range(1,10000) if x==2*sum(map(int,str(x)))])
