import math, itertools
from fractions import Fraction as F
from collections import deque
# 0 ships
d=1.0;u=(1/math.sqrt(2),-1/math.sqrt(2));P=(0,d);Q=(d*u[0],d*u[1]);PQ=math.dist(P,Q)
R=((d+PQ)*u[0],(d+PQ)*u[1]);v=(R[0]-P[0],R[1]-P[1])
print(0,'bearing',math.degrees(math.atan2(v[0],v[1]))%360,'east of south',math.degrees(math.atan2(v[0],-v[1])))
# 1
print(1,[L for L in range(1,1000) if F(300+L,20)==F(L,5)])
# 3 tickets
def digits(N): return sum(len(str(k)) for k in range(1,N+1))+sum(len(str(k)) for k in range(3,N+1,3))
sol=[N for N in range(1,3000) if digits(N)==3672];print(3,sol,[(N+N//3, N+N//3-3) for N in sol])
# 4 plane
mins={1:1,2:2,3:3,4:10,5:5,6:6,7:7,8:8,9:9,10:4,11:11,12:12}
x=sum(m*math.sin(math.radians(30*h)) for h,m in mins.items());y=sum(m*math.cos(math.radians(30*h)) for h,m in mins.items())
print(4,math.hypot(x,y),x,y)
# 6
p=F(4)/(F(12,10)*F(9,10)*F(9,10)-F(11,10)*F(11,10)*F(8,10));print(6,p,p*F(12,10)*F(8,10))
# 7 priest
tri=[t for t in itertools.combinations_with_replacement(range(1,101),3) if t[0]*t[1]*t[2]==2450]
from collections import Counter
cnt=Counter(sum(t) for t in tri);amb=[s for s,c in cnt.items() if c>1];print(7,amb,[t for t in tri if sum(t) in amb])
for priest in range(1,120):
    cand=[t for t in tri if sum(t)==64 and max(t)<priest]
    if len(cand)==1: print(7,'priest',priest,cand)
# 8 matchsticks 3x3
H=[('h',r,c) for r in range(4) for c in range(3)];Vv=[('v',r,c) for r in range(3) for c in range(4)];M=H+Vv
sq=[]
for s in (1,2,3):
    for r in range(4-s):
        for c in range(4-s):
            e=set()
            for k in range(s): e|={('h',r,c+k),('h',r+s,c+k),('v',r+k,c),('v',r+k,c+s)}
            sq.append(e)
best=None
for k in range(1,10):
    for rem in itertools.combinations(M,k):
        rs=set(rem)
        if all(s&rs for s in sq): best=(k,rem);break
    if best: break
print(8,len(M),len(sq),best)
# 9
print(9,1/(F(1,30)+F(1,20)))
# 10 cider BFS with drinking 2 once
cap=(15,10,6);start=(15,0,0,False);goal=(0,8,5,True);prev={start:None};q=deque([start])
while q:
    s=q.popleft();a=list(s[:3]);dr=s[3]
    nxt=[]
    for i in range(3):
        for j in range(3):
            if i!=j:
                amt=min(a[i],cap[j]-a[j]);t=a[:];t[i]-=amt;t[j]+=amt;nxt.append((*t,dr))
        if not dr and a[i]==2: t=a[:];t[i]=0;nxt.append((*t,True))
    for n in nxt:
        if n not in prev: prev[n]=s;q.append(n)
p=[];s=goal
while s: p.append(s);s=prev[s]
print(10,len(p)-1,p[::-1])
# 12 door light
def proj(y,z): t=3/(3-z);return (1-t,t*y)
pts=[proj(-.5,0),proj(.5,0),proj(.5,2),proj(-.5,2)]
A=abs(sum(pts[i][0]*pts[(i+1)%4][1]-pts[(i+1)%4][0]*pts[i][1] for i in range(4)))/2;print(12,pts,A)
# 13
print(13,[8*k for k in range(1,100) if 3*k+17==5*k-17])
# 14 
t=(12*60-2022)%(720);h=t*0.5;m=(t%60)*6;print(14,t//60,t%60,abs(h-m))
# 15
pr=[p for p in range(2,70) if all(p%d for d in range(2,p))]
print(15,[c for c in itertools.combinations(pr,4) if sum(c)==240])
# 16
print(16,[(H,H-(H-9)-(H-12)+0) for H in range(1,50) if (H-9)+(H-12)==11])
# brute: days types: RM/SA (rain morn, sun aft), SM/RA, SM/SA ; rain both impossible
for a in range(30):
  for b in range(30):
    for c in range(30):
      if a+b==11 and b+c==9 and a+c==12: print(16,'brute',a,b,c,'dry',c)
# 17
print(17,sum(range(1,10)),90-45)
# 18
def dark(n):
    s=0;num=1
    for k in range(1,n+1):
        for j in range(2*k-1):
            if j%2==0: s+=num
            num+=1
    return s
print(18,[(n,dark(n),n*(n+1)*(3*n*n-n+4)//12) for n in range(1,8)])
# 19 kangaroo
pos=0;n=1;nxt7=False;landed=False
LIM=3000
while n<LIM:
    c=n**3
    if pos>=c: n+=1;continue
    step=7 if nxt7 else 6
    np_=pos+step
    if np_==c: landed=True;print(19,'caught at',c);break
    if np_>c: nxt7=True;pos=np_;n+=1
        # may pass more cubes in same jump
    else: nxt7=False;pos=np_ if step==7 else pos+6*max(1,(c-pos)//6 if (c-pos)%6 else (c-pos)//6-1)
    if not nxt7 and pos<c and (c-pos)%6==0: pass
print(19,'landed?',landed,'n reached',n)
for u,v,D in ((1,5,100),(2,7,50),(0.5,3,10)):
    t=D/(v+u);print(5,u*t, D-(v-u)*t-u*t)
