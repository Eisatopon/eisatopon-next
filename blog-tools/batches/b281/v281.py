from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import Counter
import math, random, datetime
# 0 Monty Hall
random.seed(1); N=200000; w=0
for _ in range(N):
    car=random.randrange(3); pick=random.randrange(3)
    opened=[d for d in range(3) if d!=pick and d!=car][0] if pick!=car else random.choice([d for d in range(3) if d!=pick])
    sw=[d for d in range(3) if d not in (pick,opened)][0]; w+=sw==car
print('0 αλλαγή κερδίζει',w/N)
# 1 Λυδία
def digits_ok(seq):
    s=set(''.join(map(str,seq))); t=seq[0]
    for x in seq[1:]:
        t+=x; s|=set(str(t))
    return set('123456789')<=s
best=None
for k in range(1,8):
    for seq in product(range(1,10),repeat=k):
        if digits_ok(seq): best=(k,seq);break
    if best: break
print('1',best)
# 3
print('3',sum(j-i for i in range(11) for j in range(i+1,11)))
# 6
v=F(35,3600); t=1/(v-F(1,3600)); print('6',t,float(t))
# 7 καπετάνιος
ages=Counter(); per_birth=[]
for y in range(1901,2001):
    for m,d in [(1,15),(3,15)]:
        b=datetime.date(y,m,d); s=set()
        for a in range(30,61):
            if y+a>2015: break
            if datetime.date(y+a,m,d).weekday()==b.weekday(): s.add(a)
        per_birth.append((y,m,tuple(sorted(s))))
print('7 δείγμα',per_birth[:4])
print('7 κοινές σε όλους',set.intersection(*[set(s) for _,_,s in per_birth if s]))
# 8
def maxn():
    best=0
    for n in range(2,60):
        par=list(range(n))
        def f(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        for i in range(n):
            for d in (11,16):
                if i+d<n: par[f(i)]=f(i+d)
        if len({f(i) for i in range(n)})>1: best=n
    return best
print('8',maxn())
# 9
print('9',40000-max(int(''.join(p)) for k in range(0,6) for p in permutations(str(x) for x in range(k,k+5)) if int(''.join(p))<40000 and p[0]!='0'))
# 10
print('10',min(a for a in range(2,50) for x in range(1,a) if math.isqrt(a*a+x*x-a*x)**2==a*a+x*x-a*x))
# 11
def first_bad():
    st={d:20 for d in '012345678'}
    for n in range(1,1000):
        need=Counter(str(n).replace('9','6'))
        if any(st[d]<c for d,c in need.items()): return n
        for d,c in need.items(): st[d]-=c
print('11',first_bad())
# 12 αμφίσημοι αριθμοί γενεθλίων
mp={}
for m in range(1,13):
    for d in range(1,32):
        try: datetime.date(2024,m,d)
        except: continue
        mp.setdefault(f'{d}{m}',[]).append((d,m))
print('12',{k:v for k,v in mp.items() if len(v)>1})
# 13
import numpy as np
r=np.random.default_rng(1); M=400000
cuts=np.sort(r.random((M,6)),axis=1); pieces=np.diff(np.hstack([np.zeros((M,1)),cuts,np.ones((M,1))]),axis=1)
print('13',np.mean(pieces.max(axis=1)<0.5),57/64)
# 14
print('14',[(g,(20*g-1)//(g+6)) for g in range(1,1000) if (20*g-1)%(g+6)==0])
# 16
best=0
for V,Fa in product(range(10,16),repeat=2):
    v=[V==14,Fa==12]; f=[Fa==13,V==13]
    for v3,f3 in product([0,1],repeat=2):
        v3_true=not(all(f) and f3) if True else None
        # v3: «Η Φαίδρα δεν λέει πάντα αλήθεια» αληθής ⇔ κάποια δήλωση της Φ ψευδής
        if v3!=(not(all(f+[f3]))): continue
        if f3!=(not(all(v+[v3]))): continue
        best=max(best,sum(v+f)+v3+f3)
print('16',best)
# 17
for n in range(7,30): print('17',n,'Τιμ',3+n-6,'Πατ',n-3+6) if n==10 else None
# 19
s=[F(6),F(15)]
while len(s)<100: s.append(s[-1]/s[-2]*2)
print('19',s[99])
# 2 πέντε ενδείξεις, κάθε ψηφίο ακριβώς 3 φορές: γρήγορη αναζήτηση
def times_from(rem):
    # όλες οι έγκυρες ενδείξεις από το πολυσύνολο rem
    out=[]
    lim=[(0,2),None,(0,5),(0,9),(0,5),(0,9)]
    def go(i,s,r):
        if i==6: out.append(s); return
        for d in range(10):
            if r[d]==0: continue
            if i==0 and d>2: continue
            if i==1 and s[0]=='2' and d>3: continue
            if i in (2,4) and d>5: continue
            r[d]-=1; go(i+1,s+str(d),r); r[d]+=1
    go(0,'',rem); return out
def can3(rem,used):
    rem=rem[:]
    def go(k,last):
        if k==0: return sum(rem)==0
        for t in times_from(rem):
            if t<=last or t in used: continue
            for ch in t: rem[int(ch)]-=1
            ok=go(k-1,t)
            for ch in t: rem[int(ch)]+=1
            if ok: return True
        return False
    return go(3,'')
tosec=lambda t:int(t[:2])*3600+int(t[2:4])*60+int(t[4:])
ALL=sorted((f'{h:02d}{m:02d}{s:02d}' for h in range(24) for m in range(60) for s in range(60)),key=tosec)
best=None
cand=[]
for a in ALL[:20000]:
    for b in reversed(ALL[-20000:]):
        cand.append((tosec(b)-tosec(a),a,b)) if False else None
# διάσχιση κατά φθίνουσα διαφορά: για κάθε d από το μέγιστο προς τα κάτω
import heapq
E_=[t for t in ALL]; 
def ok_pair(a,b):
    rem=[3]*10
    for ch in a+b: rem[int(ch)]-=1
    if min(rem)<0 or a==b: return False
    return can3(rem,{a,b})
# υποψήφιες: πρώιμες (πρώτες 3000) και αργές (τελευταίες 3000)
early=[t for t in ALL[:3000]]; late=[t for t in ALL[-3000:]][::-1]
h=[(-(tosec(late[0])-tosec(early[0])),0,0)]; seen={(0,0)}
while h:
    nd,i,j=heapq.heappop(h)
    if ok_pair(early[i],late[j]):
        d=-nd; print('2',early[i],late[j],f'{d//3600:02d}:{d%3600//60:02d}:{d%60:02d}'); break
    for ni,nj in ((i+1,j),(i,j+1)):
        if ni<len(early) and nj<len(late) and (ni,nj) not in seen:
            seen.add((ni,nj)); heapq.heappush(h,(-(tosec(late[nj])-tosec(early[ni])),ni,nj))
