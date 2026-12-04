import itertools,math,random
from fractions import Fraction as F
# 0: rolling circle radius r around fixed radius R: rotations=(R+r)/r
print('0',F(1+1,1))
# 1: shoemaker ledger
boots,cash=6,0
cash+=20; cash-=14; cash-=20   # receives 20 small from tailor for fake, gives 14 change, repays tailor 20
print('1 loss', boots-cash)  # value lost = boots + net cash
assert boots-cash==20
# 2 liars
res=set()
for A,B in itertools.product([1,0],repeat=2):
    said_liar = (not B) if B else (not (not B))   # B says "I am a liar" ? truthful->false statement, liar-> statement true
    # B can say "I am a liar" only if statement value == B's truthfulness
    b_can = ((not B)==bool(B))   # never
    reported_true = b_can
    if bool(A)!=reported_true: continue  # A's report must match his type
    res.add(A)
print('2 first native truthful?',res); assert res=={0}
# 3 only horses, sheep, pigs
s=[(h,sh,p) for h in range(20) for sh in range(20) for p in range(20) if h+sh+p>0 and sh+p==2 and h+p==2 and h+sh==2]
print('3',s); assert s==[(1,1,1)]
# 4 tournament for 32 stones
def two_heaviest(w):
    cnt=0; beaten={i:[] for i in range(len(w))}; rnd=list(range(len(w)))
    while len(rnd)>1:
        nr=[]
        for a,b in zip(rnd[::2],rnd[1::2]):
            cnt+=1; win,lose=(a,b) if w[a]>w[b] else (b,a); beaten[win].append(lose); nr.append(win)
        rnd=nr
    c=beaten[rnd[0]]; best=c[0]
    for x in c[1:]: cnt+=1; best=x if w[x]>w[best] else best
    return rnd[0],best,cnt
for _ in range(2000):
    w=random.sample(range(1000),32); a,b,c=two_heaviest(w)
    s_=sorted(range(32),key=lambda i:-w[i]); assert (a,b)==(s_[0],s_[1]) and c==35
print('4 ok 35')
# 5
s=[(a,b,c) for a in range(1,7) for b in range(1,a+1) for c in range(1,b+1) if a**3+b**3+c**3==216]
print('5',s); assert s==[(5,4,3)]
# 6
D=[2,4,5,7,8,13,15,17,19]; ks=set()
for a,b,c in itertools.combinations(range(1,19),3):
    p=[0,a,b,c,19]; d=sorted(y-x for x,y in itertools.combinations(p,2))
    for k in range(8,14):
        if d==sorted(D+[k]): ks.add(k)
print('6',ks); assert ks=={12}
# 7 Goodman
sol=[]
for A,B,G in itertools.product([1,0],repeat=3):
    alpha_said_hunter = False  # nobody says "I am a hunter"
    if B!= (alpha_said_hunter==True): continue
    if B!=(G==0): continue
    if G!=(A==1): continue
    sol.append((A,B,G))
print('7',sol); assert sol==[(1,0,1)]
# 9 Smith: drive time d each way min; usual arrival T at station. early 60 min.
sols=set()
for d in range(1,60):
    for w in range(1,61):
        # chauffeur leaves to arrive at T; meets Smith at time T-60+w ; chauffeur at that time has driven (T-60+w)-(T-d) = w-60+d minutes
        x=w-60+d
        if not (0<x<d): continue
        home=(T:=0)-60+w+x   # back home time; usual home T+d
        if (T+d)-home==10: sols.add(w)
print('9',sols); assert sols=={55}
# 10 missing two determined by sum and sum of squares
seen={}
for a,b in itertools.combinations(range(1,101),2):
    k=(a+b,a*a+b*b); assert k not in seen; seen[k]=1
print('10 ok', sum(range(101)), sum(i*i for i in range(101)))
# 11 socks
cols=[2,20,31]
def guaranteed(n):
    return all(any(c>=2 for c in pick) for pick in itertools.product(*[range(min(x,n)+1) for x in cols]) if sum(pick)==n)
m=min(n for n in range(1,10) if guaranteed(n)); print('11',m); assert m==4
# 12
r=math.sqrt(7500*math.sqrt(3)/math.pi); print('12',r, math.pi*r*r/6, 2500*math.sqrt(3)*2/2/2, 100*math.sqrt(3)/2)
assert abs(math.pi*r*r/6 - (math.sqrt(3)/4*100**2)/2)<1e-9 and r<50*math.sqrt(3)
# 13: sag 75 = half length -> distance 0
print('13', 150/2==100-25)
# 15
print('15',30-10-1)
# 17
E=F(2,3)*36/F(3,5); print('17',E); assert E==40
# 18
n=7; L=1
while n%199: n=n*10+7; L+=1
q=n//199; print('18',L,q%10000, [ (int('7'*m)//199)%10000 for m in range(L,4*L,L) if int('7'*m)%199==0]); assert q%10000==6823
# 19
s=[(x,y,z) for x,y,z in itertools.permutations(range(10),3) if x and y and (100*x+10*z+y)+(100*x+10*y+z)==100*y+10*z+x]
print('19',s); assert len(s)==1
