import itertools, math
from fractions import Fraction as F
print('91',all((n*1001)%91==0 for n in range(100,1000)))
print('stamps',[(k,F(303*35,28-5*k)) for k in range(1,6) if (F(303*35,28-5*k)).denominator==1 and (F(2,10)*F(303*35,28-5*k)).denominator==1 and (F(k,7)*F(303*35,28-5*k)).denominator==1])
def char(N):
    k=1;rem=N;sh=[]
    while rem>0:
        if rem<100*k: return None
        t=100*k+F(rem-100*k,10); sh.append(t); rem-=t; k+=1
    return sh if len(set(sh))==1 else None
print('isidora',[(N,len(char(N)),char(N)[0]) for N in range(100,20000,10) if char(N)])
G=None
for g in range(0,200):
    for r in range(0,50):
        if g+10*r==80 and g+15*r==90: G=(g,r)
print('sheep G,r',G, 'cost', sorted((F(G[0],n-G[1])*90+150*n,n) for n in range(3,20))[:3])
best=max(int(''.join(p)) for L in range(1,11) for p in itertools.permutations('0123456789',L) if p[0]!='0' and all(int(a)*int(b)%2 for a,b in itertools.combinations(p,2)) and sum(map(int,p))%2==0 and (L>=2))
print('odd',best)
print('cars',[(x,3*x-9,(3*x-9)/2) for x in range(6,40) if 15 in (x,x-3,x-6) and (3*x-9)%2==0 and (3*x-9)//2>20])
print('garden',[2*(a+b+c+p+q+r) for b in [F(k,2) for k in range(1,6)] for p in [3-b] for q in [2-b] for a in [3-q] for c in [6-q] for r in [4-b] if min(a,b,c,p,q,r)>0][:3])
from sympy import factorint
def ok9(n):
    s=str(n); rv=int(s[::-1])
    a,b=int(s[0]),int(s[1])
    mult = (b!=0 and a%b==0) or (a!=0 and b%a==0)
    return n%4==0 and s[1]!='0' and rv%4==0 and mult and sum(factorint(n).values())==4
print('two-digit',[n for n in range(10,100) if ok9(n)])
print('caps',[(a,b,570) for a in range(1,2000) for b in range(1,2000) if 4*a==b+570 and 5*b==a+570])
def sig(n): return sum(d for d in range(1,n+1) if n%d==0)
print('div',[(n,sig(2*n)) for n in range(1,200,2) if sig(n)==78])
# princess: positions of P, D, E among doors 1..3
insc=lambda pos: {1: pos['E']==3, 2: pos['P']==1, 3: pos['D']==2}
res=[]
for perm in itertools.permutations('PDE'):
    pos={perm[i]:i+1 for i in range(3)}
    t=insc(pos)
    if t[pos['P']] and not t[pos['D']]: res.append(pos)
print('princess',res)
print('goose',[(g,w,F(144,100)*g) for g in [F(k,2) for k in range(1,200)] for w in [100-g] if F(12,10)*(g+w/2)==105])
tr=[]
for p in itertools.permutations(range(1,10)):
    a,b,c=p[:3],p[3:6],p[6:]
    if 1 in a and all(x%2 for x in c) and sum(a)==sum(b)==sum(c) and list(a)==sorted(a) and list(b)==sorted(b) and list(c)==sorted(c): tr.append((a,b,c))
print('train',tr)
print('sheep2',[(4*(m+8),3*m) for m in range(0,100) if 4*(m+8)-3*m==42])
