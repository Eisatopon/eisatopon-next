from fractions import Fraction as F
from itertools import permutations,product
import sympy as sp
T=sp.symbols("T")
sol=[sp.nsimplify(r) for r in sp.Poly(sp.together(1/(T+6)+1/(T+1)+1/(T+sp.Rational(1,2))-1/T).as_numer_denom()[0],T).nroots() if abs(sp.im(r))<1e-12 and sp.re(r)>0];print("0",sol,[1/(1/(s+6)+1/(s+1)) for s in sol])
print('1',5**5)
x=sp.symbols('x',positive=True);print('2',sp.solve(x**2-5*sp.Rational(45,4),x))
# 4 grid
from functools import lru_cache
blocked={((3,4),(3,5))}
@lru_cache(None)
def f(i,j):
    if (i,j)==(6,6):return 1
    s=0
    if i<6: s+=f(i+1,j)
    if j<6 and ((i,j),(i,j+1)) not in blocked: s+=f(i,j+1)
    return s
print('4',f(0,0))
# 6 3*GPTOB=RPGOB
S=[]
for G,P,Tt,O,B,R in permutations(range(10),6):
    if G==0 or R==0:continue
    a=int(f'{G}{P}{Tt}{O}{B}');c=int(f'{R}{P}{G}{O}{B}')
    if 3*a==c:S.append((a,c))
print('6',S)
# 8 archery
V=[16,17,23,24,39,40];res=[]
def rec(i,rem,cur):
    if rem==0: res.append(tuple(cur));return
    if i==len(V) or rem<0:return
    for k in range(rem//V[i]+1): rec(i+1,rem-k*V[i],cur+[V[i]]*k)
rec(0,100,[]);print('8',res)
# 10 inheritance
for n in range(1,30):
    for tot in range(1000,200000,1000):
        rem=tot;sh=[]
        ok=True
        for k in range(1,n+1):
            s=1000*k+F(rem-1000*k,10);sh.append(s);rem-=s
        if rem==0 and len(set(sh))==1: print('10',n,tot,sh[0])
b=sp.symbols('b');print('11',sp.solve(b**2-(2*b+4)-(3*b+2),b))
print('12',[n for n in range(1,30) if 200<n*n<300])
p,q=1,1
for _ in range(5): p,q=p+2*q,p+q
print('13',p,q)
S=[]
for d in permutations(range(1,7)):
    if (10*d[0]+d[1])*d[2]==100*d[3]+10*d[4]+d[5]: S.append(d)
print('15',S)
R=1220;w={'Ρεβέκκα':1220,'Μαρία':1320,'Χαρούλα':1420}
for perm in permutations(w):
    tot=2*w[perm[0]]+w[perm[1]]+1.5*w[perm[2]]
    if sum(w.values())+tot==10000: print('16 Ιάκωβος-',perm[0],'Ραφαήλ-',perm[1],'Άγγελος-',perm[2])
# 17 self-descriptive 9-digit (digit i counts i)
def gen(pos,cur,s):
    if pos==9:
        if all(cur.count(i)==cur[i] for i in range(9)): print('17',''.join(map(str,cur)))
        return
    for d in range(0,10-s):
        if pos==0 and d==0: continue
        gen(pos+1,cur+[d],s+d)
gen(0,[],0)
nx={'A':'BE','D':'AF','B':'CE','C':'DF','E':'BD','F':'CD'}
for p in permutations('ABCDEF'):
    if p[0] in 'AF' and p[-1]=='B' and all(p[i+1] in nx[p[i]] for i in range(5)): print('18',''.join(p))
print('19',[ (6-i)**(i+1) for i in range(6)])
