import itertools,math,random
from fractions import Fraction as F
att=0
for x,y in itertools.product(range(6),repeat=2):
    for dx,dy in [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]:
        if 0<=x+dx<6 and 0<=y+dy<6: att+=1
print('1',F(att,36*35))
met={'A':'BCFG','B':'ACEFH','C':'ABE','E':'BCF','F':'ABEH','G':'AH','H':'BFG'}
print('4 symmetric',all(a in met[b] for a in met for b in met[a]))
V=list(met)
def interval(vs):
    vs=list(vs); n=len(vs)
    # try all orderings of 2n endpoints via permutations of start order & end... brute: assign intervals with integer endpoints 0..2n
    E={(a,b) for a in vs for b in met[a] if b in vs}
    import itertools
    rng=range(2*n)
    def rec(i,iv):
        if i==n:
            return True
        v=vs[i]
        for s in rng:
            for e in range(s,2*n):
                ok=True
                for j in range(i):
                    u=vs[j]; s2,e2=iv[u]
                    inter= not(e<s2 or e2<s)
                    if inter!=((v,u) in E): ok=False;break
                if ok:
                    iv[v]=(s,e)
                    if rec(i+1,iv): return True
                    del iv[v]
        return False
    return rec(0,{})
print('4 full interval?',interval(V))
print('4 removable:',[v for v in V if interval([u for u in V if u!=v])])
# 7 farm Monte Carlo for random convex pentagon
import numpy as np
P=np.array([[0,0],[60,0],[80,40],[30,70],[-10,35]],float)
def area(p): return 0.5*abs(sum(p[i][0]*p[(i+1)%5][1]-p[(i+1)%5][0]*p[i][1] for i in range(5)))
per=sum(np.linalg.norm(P[(i+1)%5]-P[i]) for i in range(5)); A=area(P)
def dseg(q,a,b):
    t=np.clip(np.dot(q-a,b-a)/np.dot(b-a,b-a),0,1); return np.linalg.norm(q-(a+t*(b-a)))
def inside(q):
    return all(np.cross(P[(i+1)%5]-P[i],q-P[i])>=0 for i in range(5))
rng=np.random.default_rng(1); N=200000; lo=P.min(0)-21; hi=P.max(0)+21
pts=rng.uniform(lo,hi,(N,2)); cnt=0
for q in pts:
    if inside(q) or min(dseg(q,P[i],P[(i+1)%5]) for i in range(5))<=20: cnt+=1
est=cnt/N*np.prod(hi-lo); print('7',est, A+20*per+400*math.pi)
sol=[]
for p in itertools.permutations(range(10),9):
    T,H,R,E,Fv,I,V_,G,Hh=p
print('9 brute')
letters='THREFIVG'
cnt=0
for p in itertools.permutations(range(10),8):
    d=dict(zip(letters,p))
    if d['T']==0 or d['F']==0 or d['E']==0: continue
    num=lambda w:int(''.join(str(d[c]) for c in w))
    if num('THREE')+num('FIVE')==num('EIGHT'): cnt+=1
print('9 solutions',cnt)
print('10',21/(20-6),'11',[x for x in range(51,200) if 6*(x-50)==2*x],'13',[x for x in range(4,30) if F(1,x)+F(1,x-3)==F(1,2)])
print('14',[p for p in itertools.product(range(10),repeat=5) if p[4]+p[2]==14 and p[3]==p[1]+1 and p[0]==2*p[1]-1 and p[1]+p[2]==10 and sum(p)==30])
# 15 library: day index 0..; weekday w0; Sunday=6
days='Δευ Τρι Τετ Πεμ Παρ Σαβ Κυρ'.split()
res=[]
for w0 in range(6):
    def visits(step):
        v=[0]; d=0
        while d<200:
            d+=step
            if (w0+d)%7==6: d+=1
            v.append(d)
        return set(v)
    common=sorted(visits(2)&visits(3)&visits(4))
    nxt=common[1]
    if (w0+nxt)%7==4: res.append(days[w0])
print('15',res)
for k in range(3):
    st=['no']*3; st[k]='money'
    tr=[st[0]!='money', st[0]=='money', st[2]!='money']
    print('17 box',k+1,sum(tr))
print('18',[3*3**k-3*2**k for k in range(1,8)])
print('19',[(n,4**(n-1)+1,4**(n-1)//2+1) for n in range(1,8)])
