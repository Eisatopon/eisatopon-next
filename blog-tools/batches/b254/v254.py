import itertools, math
from fractions import Fraction as F
# 0 umbrellas. t[x] = owner of the umbrella x took. who(o) = person who took o's umbrella
res={}
for t in itertools.permutations(range(6)):
    if any(t[i]==i for i in range(6)): continue
    who=lambda o:t.index(o)
    A,B,C,D,E,Fx=range(6)
    c1 = t[A]==who(B)
    c2 = t[t[C]]==who(D)
    c3 = who(E)!=t[Fx]
    if c1 and c2 and c3: res.setdefault(who(A),[]).append(t)
print(0,{ 'ABCDEF'[k]:len(v) for k,v in res.items()})
# 2
print(2,F(1,1)/(F(1,8)-F(1,20)))
# 3
print(3,1/(F(2,20)-F(1,25)))
# 5
for k in range(1,200):
    if 3*k%1==0 and (k-6)*4==3*k-6:
        G=F(5,2)*k;print(5,'both',k,'Fr',3*k,'Ge',G,'total',3*k+G-k)
# 6
for n in range(1,400):
    for p in range(1,n,2):
        if n*(n+1)//2-(2*p+1)==15000 and p+1<=n: print(6,n,p,p+1)
# 7 film: T=4(R2^2-36)/(R1^2-16) with R2=1.5R1
for R1 in (5,7,10,20): R2=1.5*R1;print(7,R1,4*(R2**2-36)/(R1**2-16))
# 8 secret santa: f(f(i))=i+1 mod 9
sols=[f for f in itertools.permutations(range(9)) if all(f[f[i]]==(i+1)%9 for i in range(9)) and all(f[i]!=i for i in range(9))]
print(8,len(sols),[i+1 for i in range(9) if sols[0][i]==6])
# 11
print(11,F(65000+250*136,33))
# 12 1770: loser pays each other what they had (doubles them)
for a in range(1,73):
  for b in range(1,73-a):
    c=72-a-b;x=[a,b,c]
    for L in range(3):
        o=[i for i in range(3) if i!=L]
        for i in o: x[L]-=x[i];x[i]*=2
    if x==[24,24,24] : print(12,a,b,c)
# 13 dutch
sq=[(x,y) for x in range(1,64) for y in range(1,x) if x*x-y*y==63]
print(13,sq)
names_m=['Χέντρικ','Έλας','Κορνήλιος'];names_w=['Γκούρτρυν','Κατρούν','Άννα']
for ms in itertools.permutations(sq):
  for wperm in itertools.permutations(range(3)):
    m={names_m[i]:ms[i][0] for i in range(3)}
    w={names_w[wperm[i]]:ms[i][1] for i in range(3)}
    if m['Χέντρικ']-w['Κατρούν']==23 and m['Έλας']-w['Γκούρτρυν']==11:
        print(13,[(names_m[i],names_w[wperm[i]]) for i in range(3)],m,w)
# 14 beans backwards
x=[128]*7
for L in reversed(range(7)):
    for i in range(7):
        if i!=L: x[i]//=2 if x[i]%2==0 else print('odd!')
    x[L]=7*128-sum(x[i] for i in range(7) if i!=L)
print(14,x)
y=x[:]
for L in range(7):
    for i in range(7):
        if i!=L: y[L]-=y[i];y[i]*=2
print(14,'check',y)
# 15
print(15,1/(F(1,600)+F(1,900)))
# 17 cyclists: m,l in m/min
m,l=F(300),F(500);print(17,4*m==3200-4*l,16*m==16*l-3200, m*60/1000,l*60/1000)
# 19
print(19,24/(2*math.pi*math.cos(math.pi/4)),24/(math.pi*math.sqrt(2)))
