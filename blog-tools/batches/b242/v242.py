import itertools, math, random
from fractions import Fraction as F
# #0
print('#0',[(n,n*(n+36)) for n in range(1,200) if n*(n+36)-80==53*n+4], (21*57)//10%10)
# #1
T=F(10,2); print('#1',T, T==(1+3+6+T)/3)
# #2
print('#2',[d for d in range(1,30) if (d-6)+(d-3)==5])
# #3 zebra
P=list(itertools.permutations(range(5)))
for col in P:
    red,green,ivory,yellow,blue=col
    if green!=ivory+1: continue
    for nat in P:
        eng,spa,ukr,nor,jap=nat
        if eng!=red or nor!=0 or abs(nor-blue)!=1: continue
        for drink in P:
            coffee,tea,milk,oj,water=drink
            if coffee!=green or ukr!=tea or milk!=2: continue
            for smoke in P:
                og,kools,chest,lucky,parl=smoke
                if kools!=yellow or lucky!=oj or jap!=parl: continue
                for pet in P:
                    dog,snails,fox,horse,zebra=pet
                    if spa!=dog or og!=snails or abs(chest-fox)!=1 or abs(kools-horse)!=1: continue
                    nm={eng:'Άγγλος',spa:'Ισπανός',ukr:'Ουκρανός',nor:'Νορβηγός',jap:'Ιάπωνας'}
                    print('#3 water',nm[water],'zebra',nm[zebra])
# #4
print('#4',2*53, min(n for n in range(2,60) if n*(n-1)//2>=53))
# #5 partition
from math import lcm
parts=[5,7,8,9,11,13,45]; print('#5',sum(parts),lcm(*parts),lcm(*parts)>300000)
# #6
print('#6',30/5*2, 5*3*30)
# #7
print('#7',[(g,k) for g in range(1,20) for k in range(1,20) if g-1==k and g==2*(k-1)])
# #8
print('#8',[(A,B,C,D) for A,B,C,D in itertools.permutations(range(10),4) if A>B>C>D and int(f'{A}{B}{C}{D}')-int(f'{D}{C}{B}{A}')==int(f'{B}{D}{A}{C}')])
# #9: any closed knight walk from white square: alternates colors, length even 2k, k black landings -> 2k-2k=0
# brute check on small walks on 8x8 from h1 (white): random closed walks
def col(x,y): return (x+y)%2  # a1=(0,0) black -> col 0 black
st=(7,0); assert col(*st)==1
mv=[(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
ok=True
for _ in range(2000):
    p=st;gain=0;steps=0
    for _ in range(40):
        p=random.choice([(p[0]+a,p[1]+b) for a,b in mv if 0<=p[0]+a<8 and 0<=p[1]+b<8]); steps+=1
        if col(*p)==0: gain+=2
        if p==st: 
            if gain-steps!=0: ok=False
    pass
print('#9 net zero on every return',ok)
# #12 airplane: exact enumeration small n then MC
def prob(n,trials=None):
    seats=list(range(n)); hits=0; tot=0
    perms=itertools.permutations(range(n),n-1) if trials is None else (random.sample(range(n),n-1) for _ in range(trials))
    for occ in perms:   # passenger i (assigned seat i, i=0..n-2) sits at occ[i]; Michael assigned n-1; Aristi = passenger 0
        where={s:i for i,s in enumerate(occ)}
        s=n-1; moved=False
        while s in where:
            p=where[s]
            if p==0: moved=True
            s=p  # p moves to own seat p
        hits+=moved; tot+=1
    return F(hits,tot)
print('#12',[(n,prob(n)) for n in range(2,8)], float(prob(100,200000)))
# #15
x=F(1)
for _ in range(7): x=1+F(1)/x
print('#15',x)
# #16
print('#16',6+6*F(5,2))
# #17
print('#17',F(485*96,97))
# #18
print('#18',41*10/5)
