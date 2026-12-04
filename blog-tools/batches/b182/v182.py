import itertools, math, random, re
from fractions import Fraction as F
print('robots',sum(1 for a,b in itertools.combinations(range(1,21),2) if a%2==b%2 and ((a%2==1 and len(str(a))==len(str(b))) or (a%2==0 and str(a)[0]==str(b)[0]))))
# 1 seven sevens: A=5-digit with 3rd digit 7; m=5 digits
def match(n,pat):
    s=str(n); return len(s)==len(pat) and all(p=='*' or p==c for p,c in zip(pat,s))
pats=['*7****','****7','77****','*****','****7*']  # partials for m5,m4,m3,m2,m1
sols=[]
for A in range(10000,100000):
    if str(A)[2]!='7': continue
    cand=[[d for d in range(10) if match(A*d,p)] for p in pats]
    if not all(cand): continue
    for m5,m4,m3,m2,m1 in itertools.product(*cand):
        m=int(f'{m1}{m2}{m3}{m4}{m5}')
        if m1==0: continue
        if match(A*m,'********7*'): sols.append((A,m,A*m))
print('sevens',sols[:5],len(sols))
# 2 parentheses
toks=['9','+','12','/','3','+','4','/','2','+','1','*','2']
def exprs(ts):
    if len(ts)==1: yield ts[0]; return
    for i in range(1,len(ts),2):
        for l in exprs(ts[:i]):
            for r in exprs(ts[i+1:]): yield f'({l}{ts[i]}{r})'
vals={}
for e in set(exprs(toks)):
    try: v=eval(e.replace('/','/'))
    except ZeroDivisionError: continue
    vals.setdefault(round(v,9),[]).append(e)
for t in (2,8,11,12): print('paren',t,len(vals.get(t,[])),vals.get(t,[])[:2])
random.seed(3);N=10**6;c=0
for _ in range(N):
    a=sorted(random.random() for _ in range(5)); g=[a[i+1]-a[i] for i in range(4)]+[1-a[4]+a[0]]
    c+= max(g)>=.5
print('fish',c/N,5/16)
# soldiers BFS
from collections import deque
start=(3,2,0); goal=(0,0,1)
seen={start:0};q=deque([start])
while q:
    s,b,side=q.popleft()
    for ds,db in [(1,0),(0,1),(0,2)]:
        if side==0: ns,nb=s-ds,b-db
        else: ns,nb=s+ds,b+db
        if 0<=ns<=3 and 0<=nb<=2:
            t=(ns,nb,1-side)
            if t not in seen: seen[t]=seen[(s,b,side)]+1; q.append(t)
print('soldiers',seen[goal])
print('hens',60+30+20,[(60//a,60//b) for a in range(1,61) for b in range(1,61) if 60%a==0 and 60%b==0 and 60//a+60//b==45 and 60//a==2*(60//b)])
print('kids',[(i,i+5,m,m+3) for i in range(0,20) for m in range(0,30) if i+i+5+m+m+3==30 and i<min(i+5,m,m+3) and (max(i-3,-1)<0) and sum(max(x-3,0) for x in (i,i+5,m,m+3))+0==19 and i<3])
print('flies',[(m,a) for m in range(1,20) for a in range(1,20) if 6*m+8*a==100])
print('8s',8+8/8+8*8-8)
print('mean nondistinct',F(751,625),'distinct',F(625*626//2+126,625))
def divs(n): return [d for d in range(1,n+1) if n%d==0]
print('six',[n for n in range(1,5000) if len(divs(n))==6 and divs(n)[1]+divs(n)[-2]==54])
from sympy import isprime
print('beautiful',sorted({str(p)[-1] for p in (a**3-b**3 for a in range(1,300) for b in range(0,a)) if isprime(p)}))
print('chess',[(p,p+4+5) for p in range(0,30) if 8*p-32==24])
