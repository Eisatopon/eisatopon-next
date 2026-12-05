from fractions import Fraction as F
from itertools import product,combinations
print(3,next(n for n in range(1,2000) if 1-(364/365)**n>0.5))
# 4 αναμενόμενες αδελφές για οικογένειες n παιδιών
for n in range(1,7):
    sb=sg=nb=ng=0
    for kids in product('BG',repeat=n):
        b=kids.count('B'); g=n-b; sb+=b*g; nb+=b; sg+=g*(g-1); ng+=g
    print(4,n,F(sb,nb) if nb else '-',F(sg,ng) if ng else '-')
# 5 τρία ζευγάρια
def ok(side):
    men={p[1] for p in side if p[0]=='M'}
    return all(not men or ('M',w) in side for (s,w) in side if s=='W')
P=frozenset((s,i) for s in 'MW' for i in range(3))
start=(P,0); prev={start:None}; q=[start]
for st in q:
    L,b=st; here=L if b==0 else P-L
    for k in (1,2):
        for grp in combinations(here,k):
            g=set(grp)
            if not ok(g): continue
            NL=L-g if b==0 else L|g
            if ok(NL) and ok(P-NL):
                ns=(frozenset(NL),1-b)
                if ns not in prev: prev[ns]=st; q.append(ns)
end=(frozenset(),1); n=0; s=end
while prev[s]: s=prev[s]; n+=1
print(5,n)
days=['Δε','Τρ','Τε','Πε','Πα','Σα','Κυ']
print(6,[days[d] for d in range(7) if days[(d+1)%7] not in('Κυ','Σα') and days[(d-1)%7] not in('Τε','Τρ') and days[d] not in('Δε','Πε')])
pa=F(3,4)*F(3,4); pb=F(1,4)*F(1,4); print(8,pa/(pa+pb))
# 12 κατασκευή 21 γραμμών
A=[(0,i) for i in range(1,8)]; B=[(0,i) for i in range(8,15)]; C=[(i,i+7) for i in range(1,8)]
def conn(E):
    par=list(range(15))
    def f(x):
        while par[x]!=x: x=par[x]
        return x
    for a,b in E: par[f(a)]=f(b)
    return len({f(x) for x in range(15)})==1
print(12,conn(A+B),conn(A+C),conn(B+C),len(A+B+C))
print(14,abs(30*2+0.5*30-6*30))
print(16,3*6)
lion_lies={0,1,2}; uni_lies={3,4,5}
def says(lies,d,stmt): return stmt if d not in lies else not stmt
print(19,[days[d] for d in range(7) if says(lion_lies,d,((d-1)%7) in lion_lies) and says(uni_lies,d,((d-1)%7) in uni_lies)])
print(18,F(12,12+6))
