from fractions import Fraction as F
from itertools import product, permutations, combinations
import math
# 0 κότα
pile=2024; counted=0
while pile>0:
    pile-=1; counted+=1
    if counted%4==0: pile+=1
print('0',counted)
# 2 σαμπάνια: πυραμίδα 5 ορόφων, όροφος k (0=κορυφή) έχει (k+1)x(k+1)
levels=5
def simulate():
    # ποσότητα ανά ποτήρι, προσθέτουμε σταδιακά με ακρίβεια κλασμάτων: υπολογίζουμε ροές για χυμένη ποσότητα V
    pass
# ροή: κάθε ποτήρι (k,i,j) δίνει 1/4 σε (k+1,i,j),(k+1,i+1,j),(k+1,i,j+1),(k+1,i+1,j+1)
def state(V):
    amt={(0,0,0):V}; full=True; waste=F(0); fill={}
    for k in range(levels):
        nxt={}
        for (kk,i,j),a in amt.items():
            f=min(a,F(1)); fill[(k,i,j)]=f; over=a-f
            if over>0:
                if k==levels-1: waste+=over
                else:
                    for di,dj in ((0,0),(1,0),(0,1),(1,1)):
                        nxt[(k+1,i+di,j+dj)]=nxt.get((k+1,i+di,j+dj),0)+over/4
        for i in range(k+1):
            for j in range(k+1): fill.setdefault((k,i,j),F(0))
        amt={k_:v for k_,v in nxt.items()}
    return fill,waste
# βρίσκουμε το ελάχιστο V ώστε όλα γεμάτα: δυαδική αναζήτηση με κλάσματα και μετά ακριβής υπολογισμός
f341,w341=state(F(341)); print("2 V=341 όλα γεμάτα",all(v==1 for v in f341.values()),"σπατάλη",w341)
lo,hi=F(0),F(0)
# 3
res=[]
t=0
for n in range(1,3000):
    t+=n; s=str(t)
    if len(s)==6:
        for k in range(1,6):
            L,R=s[:k],s[k:]
            if R[0]=='0': continue
            if int(L)==2*int(R): res.append(t)
print('3',res)
# 5 ακέραιο τρίγωνο με γωνίες α, 5α
sols=[]
for q in range(2,400):
    for p in range(1,q):
        if math.gcd(p,q)!=1: continue
        cA=F(p,q)
        if not (cA>F(0)): continue
        A=math.acos(p/q)
        if 6*A>=math.pi: continue
        # sin5A/sinA, sin6A/sinA είναι πολυώνυμα του cosA (Chebyshev U)
        def U(n,x):
            a,b=F(1),2*x
            if n==0: return a
            for _ in range(n-1): a,b=b,2*x*b-a
            return b
        a,b,c_=F(1),U(4,cA),U(5,cA)
        L=math.lcm(a.denominator,b.denominator,c_.denominator)
        sides=sorted([int(a*L),int(b*L),int(c_*L)])
        g=math.gcd(*sides); sides=[s//g for s in sides]
        if all(s>0 for s in sides) and sides[0]+sides[1]>sides[2]: sols.append((sides,p,q))
sols.sort(key=lambda s:max(s[0]))
print('5',sols[:5])
# 6 κλεψύδρες 8 και 11
from collections import deque
st=(0,0,0)  # (χρόνος, άμμος πάνω στην 8, πάνω στην 11) — στην αρχή άμμος κάτω, γυρίζουμε ελεύθερα
times=set(); seen=set()
q=deque([(0,0,0)])
while q:
    t,a,b=q.popleft()
    if t>40 or (t,a,b) in seen: continue
    seen.add((t,a,b)); times.add(t)
    for fa,fb in product([0,1],repeat=2):
        A=8-a if fa else a; B=11-b if fb else b
        run=[x for x in (A,B) if x>0]
        if not run: continue
        d=min(run)
        q.append((t+d,max(A-d,0),max(B-d,0)))
print('6',[x for x in (12,14,16,21) if x in times])
# 7
for L in range(6):
    claims=[2,3,4,3,5]; truth=sum(1 for c in claims if c==L)
    if 5-truth==L: print('7 συνεπές',L)
# 8
print('8',[n for n in (23,24,25,26) if math.gcd(n+1,42)==1])
# 9 καντίνες: πλέγμα 3x3 κόμβων, x: 0,12,21 · y: 0,6,21
X=[0,12,21];Y=[0,6,21]; nodes=[(x,y) for x in X for y in Y]
d=lambda p,q:abs(p[0]-q[0])+abs(p[1]-q[1])
print('9',min(sum(d(p[i],p[i+1]) for i in range(8)) for p in permutations(nodes)))
# 10
print('10',min(60*(F(a,b)+F(c,d_)+F(e,f)) for a,b,c,d_,e,f in permutations(range(1,7))))
# 11 τόξα: κόμβοι A,P,Q,R με διπλές ακμές
E=[('A','P',0),('A','P',1),('P','Q',0),('P','Q',1),('Q','R',0),('Q','R',1)]
cnt=0
def go(v,used):
    global cnt
    if len(used)==6: cnt+=1; return
    for i,(a,b,_) in enumerate(E):
        if i in used: continue
        if a==v: go(b,used|{i})
        elif b==v: go(a,used|{i})
go('A',frozenset()); print('11',cnt)
# 16
names='ΑΒΚΔΕ'
ok=[]
for w in product([1,0],repeat=5):
    A,B,K,D,Em=w
    st=[ (K==D), (not Em) or A, ((5-sum(w))%2==0), (not(A and B and K)), not(A and K)]
    if all(s==bool(x) for s,x in zip(st,w)): ok.append(w)
print('16',ok)
print('16 A',any(w[0] and w[2] for w in ok),'B',all(w[3] for w in ok),'C',all(not w[1] for w in ok),'D',any(sum(w)==1 for w in ok))
