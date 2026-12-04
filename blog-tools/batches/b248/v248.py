import itertools, math
from fractions import Fraction as F
# #1
t=F(12,5); print('#1',t, 1-t/4==2*(1-t/3))
# #2 thief; unknowns: met(A,C), thief knew, D drives
res=[]
for thief in 'ABCD':
    for met,knew,drives in itertools.product([0,1],repeat=3):
        A=[met, thief=='B', not knew]
        B1=thief!='D'
        D3=thief=='A'
        B=[B1, not D3, thief!='B']
        C=[not met, thief!='B', drives]
        D=[not B1, not drives, D3]
        if sum(A+B+C+D)==6: res.append((thief,met,knew,drives,A,B,C,D))
print('#2',sorted(set(r[0] for r in res)),len(res))
# #3 Josephus 30, every 9th removed, 15 removed
circle=list(range(1,31)); i=0; out=[]
while len(out)<15:
    i=(i+8)%len(circle); out.append(circle.pop(i))
safe=sorted(circle); print('#3 safe positions',safe)
# #4
def auto(s): return all(s.count(str(d))==int(c) for d,c in enumerate(s))
small=[n for n in range(1,10**7) if auto(str(n))]; print('#4',small[:5], auto('6210001000'))
# #7 cookies: eaten 6 plain, 12 choc; each >=1 total
sol=[]
for Kp in range(1,7):
    for Lp in range(0,7):
        Lc=2*Lp
        if Lp+Lc==0: continue
        tot=Kp+Lp+Lc
        for Sp in range(0,7):
            Sc=tot-Sp
            for Mp in range(0,7):
                Mc=tot-Mp
                if min(Sc,Mc)<0: continue
                for Ip in range(0,7):
                    Ic=12-Lc-Sc-Mc
                    if Ic<0 or Kp+Lp+Sp+Mp+Ip!=6 or Ip+Ic<1: continue
                    if Sc>Mc: sol.append(dict(K=(Kp,0),I=(Ip,Ic),L=(Lp,Lc),M=(Mp,Mc),S=(Sp,Sc)))
print('#7',sol)
# #9 Monty Hall
import random
w=0
for _ in range(100000):
    car=random.randrange(3); pick=random.randrange(3)
    opened=random.choice([d for d in range(3) if d!=pick and d!=car]); sw=[d for d in range(3) if d not in (pick,opened)][0]; w+=sw==car
print('#9',w/100000)
# #11
print('#11',{(n*n)%100 for n in range(5,10**4,10)})
# #12
D=[100*a+10*b+c for a in (2,3,5,6) for b in (2,3,5,6) for c in (2,3,5,6)]
S=[]
for g in D:
    a=2*g
    if a not in D: continue
    k=int(str(g)[::-1])
    if k not in D: continue
    for e in D:
        if e>a and sorted(str(e))==sorted(str(a)) and str(e)[0]==str(a)[0] and e!=a:
            for r in D:
                for l in D:
                    names=[a,e,g,k,l,r]
                    if r==min(names) and len(set(names))==6: S.append((a,e,g,k,l,r))
print('#12 count',len(S), sorted(set((s[0],s[1],s[2],s[3],s[5]) for s in S))[:10])
# #15 ants
print('#15 100 s')
# #17
print('#17',100-(73+28+21-12-9-8+3))
# #18 kangaroos: positions start 0, target 1; round: x1=p; x_{i}=2x_{i-1}-x_i
import sympy as sp
def rounds(R):
    ps=sp.symbols(f'p0:{R}'); x=[sp.Integer(0)]*10
    for r in range(R):
        x[0]=ps[r]
        for i in range(1,10): x[i]=2*x[i-1]-x[i]
    eqs=[sp.Eq(xi,1) for xi in x]
    return sp.solve(eqs,ps,dict=True)
for R in range(1,11):
    s=rounds(R); print('#18 rounds',R,'solvable' if s else 'no', s[:1] if R==10 else '')
# #19 spotting
names=['Βασίλης','Θωμάς','Γιώργος','Στέφανος','Δημήτρης']
cols=['κόκκινο','πράσινο','μπλε','κίτρινο','πορτοκαλί']
ages=[21,23,31,36,40]; planes=[26,86,123,174,250]; trains=[5,42,45,98,105]
sols=[]
for pos in itertools.permutations(range(5)):  # pos[i] position of names[i]
    P=dict(zip(names,pos))
    if P['Δημήτρης']!=0: continue
    for ag in itertools.permutations(ages):
        A=dict(zip(names,ag))
        if A['Θωμάς']!=36: continue
        who=lambda p:[n for n in names if P[n]==p][0]
        if A[who(2)]!=31: continue
        if A[who(4)]!=A['Βασίλης']-8: continue
        for pl in itertools.permutations(planes):
            PL=dict(zip(names,pl))
            if PL['Δημήτρης']!=26 or PL['Στέφανος']!=250 or PL[who(4)]!=174: continue
            for tr in itertools.permutations(trains):
                T=dict(zip(names,tr))
                if T['Στέφανος']!=105 or T[who(2)]!=42: continue
                if T['Βασίλης']!=PL['Βασίλης']-44: continue
                if T['Γιώργος']!=T['Βασίλης']-37: continue
                if T['Δημήτρης']!=PL['Δημήτρης']+72: continue
                for co in itertools.permutations(cols):
                    C=dict(zip(names,co))
                    if C['Γιώργος']!='κίτρινο' or C[who(2)]!='μπλε': continue
                    g=[n for n in names if C[n]=='πράσινο'][0]
                    if P[g]==0 or A[who(P[g]-1)]-A[g]!=19: continue
                    rd=[n for n in names if C[n]=='κόκκινο'][0]
                    if A[rd]!=40 or abs(P[rd]-2)==1: continue
                    o=[n for n in names if C[n]=='πορτοκαλί'][0]
                    if abs(P[o]-2)!=1 or abs(P[o]-P['Δημήτρης'])==1 or T[o]!=45: continue
                    sols.append((P,A,PL,T,C))
print('#19',len(sols)); 
for s in sols: print([(n,s[0][n],s[1][n],s[2][n],s[3][n],s[4][n]) for n in names])
