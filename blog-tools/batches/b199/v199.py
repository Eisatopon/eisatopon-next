import itertools,random,math
from fractions import Fraction as F
print('2',F(1,math.comb(10,4)))
# 5 seven sevens
sols=[]
for x in range(10000,100000):
    s=str(x)
    if s[2]!='7': continue
    for a,b,c,d,e in itertools.product(range(1,10),repeat=5) if False else []: pass
# smarter: choose digits independently
def rows_ok():
    pass
for x in range(10000,100000):
    s=str(x)
    if s[2]!='7': continue
    cand={}
    for dgt in range(10):
        cand[dgt]=str(x*dgt)
    E=[d for d in range(10) if len(cand[d])==6 and cand[d][1]=='7']
    D=[d for d in range(10) if len(cand[d])==5 and cand[d][4]=='7']
    C=[d for d in range(10) if len(cand[d])==6 and cand[d][:2]=='77']
    B=[d for d in range(10) if len(cand[d])==5]
    A=[d for d in range(10) if len(cand[d])==6 and cand[d][4]=='7']
    if not (E and D and C and B and A): continue
    for a in A:
      for b in B:
        for c in C:
          for d in D:
            for e in E:
              m=int(f'{a}{b}{c}{d}{e}'); p=str(x*m)
              if len(p)==10 and p[8]=='7': sols.append((x,m,x*m))
print('5',sols)
# 7
from itertools import permutations
cnt=set(); cnt1000=set()
for p in permutations(range(1,10)):
    a=p[0]*100+p[1]*10+p[2]; b=p[3]*100+p[4]*10+p[5]; c=p[6]*100+p[7]*10+p[8]
    t=tuple(sorted((a,b,c)))
    if a+b+c==999: cnt.add(t)
    if a+b+c==1000: cnt1000.add(t)
print('7',len(cnt),sorted(cnt)[0],len(cnt1000))
# 10 toast: 4 slices 2 sides each, pan 3 per minute -> lower bound ceil(8/3)=3 ; schedule
sched=[{'A1','B1','C1'},{'A2','B2','D1'},{'C2','D2'}]
assert set().union(*sched)=={f'{s}{k}' for s in 'ABCD' for k in '12'}; print('10 ok 3')
# 11
for reward in ['lollipop','gum','choc','car']:
    S = reward=='choc'
    ok = (S and reward in ('lollipop','gum')) or ((not S) and reward in ('choc','car'))
    print('11',reward,ok)
# 12 days 0=Mon
for today in range(7):
    if (today+2-4)%7==3: print('12 today',today,'yesterday',(today-1)%7)
# 13 parenthesizations
toks=['9','+','12','/','3','+','4','/','2','+','1','*','2']
def exprs(ts):
    if len(ts)==1: yield ts[0]; return
    for i in range(1,len(ts),2):
        for l in exprs(ts[:i]):
            for r in exprs(ts[i+1:]): yield f'({l}{ts[i]}{r})'
res={}
for e in set(exprs(toks)):
    v=eval(e.replace('/','*F(1)/'))
    res.setdefault(v,[]).append(e)
for t in (2,8,11,12): print('13',t,len(res.get(F(t),[])), sorted(res.get(F(t),[]),key=len)[:2])
# 14 simulation
random.seed(1); g=b=0
for fam in range(200000):
    while True:
        if random.random()<.5: b+=1;break
        g+=1
print('14',g/(g+b))
# 16
s=[]
for n in range(100,1000):
    d=str(n)
    def info(g):
        right=sum(g[i]==d[i] for i in range(3)); common=len(set(g)&set(d)); return right,common-right
    if len(set(d))==3 and info('682')==(1,0) and info('614')==(0,1) and info('296')==(0,2): s.append(n)
print('16',s)
# 17
sol=[]
for legs in itertools.product([6,7,8],repeat=4):
    tot=sum(legs); claims=[28,27,26,25]
    if all((legs[i]!=7)==(claims[i]==tot) for i in range(4)): sol.append(legs)
print('17',sol)
# 18
coins=[F(math.comb(3,k),8) for k in range(4)]
dice=[F(math.comb(3,k))*F(1,3)**k*F(2,3)**(3-k) for k in range(4)]
cards=[F(math.comb(13,k)*math.comb(39,3-k),math.comb(52,3)) for k in range(4)]
p=sum(a*b*c for a,b,c in zip(coins,dice,cards)); print('18',p,float(p))
