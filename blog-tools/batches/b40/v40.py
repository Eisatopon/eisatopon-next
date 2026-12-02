import itertools, math, random, datetime
from fractions import Fraction as F
from math import gcd
# 0 fractions game: strategy check with random Kimon play
fr=[F(a,b) for b in range(2,101) for a in range(1,b) if gcd(a,b)==1]
print('N fractions',len(fr))
partner={}
for x in fr:
    if x!=F(1,2): partner[x]=1-x
ok=True
for t in range(300):
    signs={F(1,2):random.choice((1,-1))}
    free=[x for x in fr if x not in signs]
    random.shuffle(free)
    for x in free:
        if x in signs: continue
        s=random.choice((1,-1));signs[x]=s
        p=partner[x]
        signs[p]= -s if x in (F(1,4),F(3,4)) else s
    tot=sum(s*x for x,s in signs.items())
    if tot.denominator!=1: ok=False
print('fractions strategy integer',ok)
print('check',[(d,s) for d in range(100) for s in range(100) if 98*s-199*d==5])
print('bus extra',1400//4*4-1400//70*7)
print('fav',[x for x in range(1,40) if {x,x/2,x+6,x-10,2*x}=={6,8,16,22,32}])
cnt=0
for n in range(10**6,10**7):
    s=str(n)
    if ''.join(ch for ch in s if ch in '134')=='143': cnt+=1
print('romantic',cnt)
# 7 dogs: G sleeps -> P eats ; L not sleep -> P not eat ; not(G and L)
for G,L,Pe in itertools.product((0,1),repeat=3):
    if (not G or Pe) and (L or not Pe) and not(G and L): print('dogs state G,L,Peats',G,L,Pe)
print('tree',sum(1 for A,B,C,D,E in itertools.product(range(1,7),repeat=5) if A>=B and A>=C and C>=D and C>=E))
# 9 coins: verify strategy
ok=True
for fake in range(4):
    for h in (1,-1):
        w=[0,0,0,0,0];w[fake]=h  # reds 0..3, blue 4
        s1=(w[0]+w[1])-(w[2]+w[4])
        if s1==0: r=(3, 1 if w[3]-w[4]>0 else -1)
        elif s1>0:
            s2=w[0]-w[1]
            r=(0,1) if s2>0 else (1,1) if s2<0 else (2,-1)
        else:
            s2=w[0]-w[1]
            r=(0,-1) if s2<0 else (1,-1) if s2>0 else (2,1)
        if r!=(fake,h): ok=False
print('coins2',ok)
print('bayes',F(8,64))
H=0;n=0
while H<20: n+=1;H+=1/n
print('books for 10 lengths',n)
print('picnic',[(a,p,a*p) for a in range(26,300) for p in range(1,100) if a*p==(a-10)*(p+1)==(a-25)*(p+3)])
print('pharaoh',7**4,7**4*7*7)
print('eggs',F(10*9*8*10*9*8,20*19*18*17*16*15),F(1,math.comb(20,10)))
print('life',4*365,50*52,180*8)
v=-1200+math.sqrt(1200**2+122500);print('cars v',v)
# 18 passwords
months=['Ιαν','Φεβ','Μαρ','Απρ','Μαϊ','Ιουν','Ιουλ','Αυγ','Σεπ','Οκτ','Νοε','Δεκ']
d=datetime.date(2003,1,1);hist=[months[0]];
while True:
    d=d+datetime.timedelta(days=90);m=months[d.month-1]
    if m in hist[-11:]: print('password fails at',d,m,'passwords used',len(hist));break
    hist.append(m)
print('pool fill',1000/8+1500/6,'drain',1500/4+1000/2,'total',1000/8+1500/6+1500/4+1000/2)
