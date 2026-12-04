import itertools, math
from fractions import Fraction as F
print('eggs',[n for n in range(1,151) if all(n%k==k-1 for k in range(2,7)) and n%7==0])
s='987654321'; res=[]
for m in itertools.product([0,1],repeat=8):
    e=s[0]+''.join(('+' if b else '')+c for b,c in zip(m,s[1:]))
    if eval(e)==99: res.append((e,sum(m)))
print('plus',res)
print('hair',math.ceil(7500000/500001))
print('fish',[(t,h,b) for b in range(1,2000) for t in [125] for h in [F(125)+F(b,2)] if b==h+t])
L={0,1,2}; U={3,4,5}  # lie days Mon=0
d=['Δ','Τρ','Τε','Π','Πα','Σ','Κ']
def stmt(lies,day): truth=((day-1)%7 in lies); return truth if day not in lies else not truth
print('lion',[d[x] for x in range(7) if stmt(L,x) and stmt(U,x)])
x=F(100,9); print('bike',x/10+(20-x)/4, x/5+(20-x)/8)
print('cards',[c for a,b in [(2,6),(3,4)] for c in [(a,b)+t for t in itertools.combinations(range(b+1,a+9),3) if sum(t)==25 and max(t)==a+8]])
sol=[]
for p in range(1,1000):
    for c in range(5,60):
        if c-c//5==c-4 and (c//5)==4 and (c-c//5)*p==1995:
            for b in range(1,60):
                n=c+b
                if (n-n//5)*p==4410: sol.append((c,b,p))
print('zoo',sol)
# pizza: P=7, P&M=4, P&M&O=3, M=8, M&O not P=2, only O=1
# P only parts: P total 7 = Ponly + P&M(4 incl 3 with O) + P&O not M
# unknown P&O not M -> assume 0? compute possible
for po in range(0,4):
    ponly=7-4-po
    if ponly<0: continue
    monly=8-4-2
    total=ponly+monly+1+4+2+po
    print('pizza po',po,'none',25-total)
print('gerb',[(m,F(7,5)*m) for m in [F(k,10) for k in range(1,100)] if 2*m+F(7,5)*m==F(102,10)])
g=[]
for a in range(1,100):
    for b in range(a+1,100):
        G=math.gcd(a,b); Lc=a*b//G
        nums=[a,b,G,Lc]
        if len(set(nums))==4 and Lc<100:
            mx,mn=max(nums),min(nums)
            if mx%mn==0 and mx//mn==math.gcd(*nums): g.append((a,b,G,Lc))
print('gcd',g)
# liars group of 4 same answer k: honest count h; honest say h, liars say !=h. all same: either all honest(h=4 says 4) or all liars (say k!=0)
g4=[h for h in range(0,5) for k in range(0,5) if (h==4 and k==4) or (h==0 and k!=0)]
print('group4 honest options',sorted(set(g4)))
ans=[0,1,3,3,3,3,4]
print('group7',[h for h in range(0,8) if ans.count(h)==h])
