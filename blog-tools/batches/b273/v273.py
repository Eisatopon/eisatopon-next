from fractions import Fraction as F
from itertools import product, permutations
import math, datetime, numpy as np
# 0 κατσίκα: κτίριο [0,10]x[0,10], πάσσαλος (5,0). Γεωδαισιακή απόσταση
def geo(px,py):
    d=lambda a,b,c,e:np.hypot(a-c,b-e)
    out=np.full(px.shape,np.inf)
    m=py<=0; out[m]=d(px,py,5,0)[m]
    m=(px<=0)&(py>0); out[m]=(5+d(px,py,0,0))[m]
    m=(px>=10)&(py>0); out[m]=(5+d(px,py,10,0))[m]
    m=(py>=10)&(px>0)&(px<10); out[m]=np.minimum(15+d(px,py,0,10),15+d(px,py,10,10))[m]
    return out
def Aform(x):
    A=math.pi*x*x/2
    if x>5: A+=math.pi*(x-5)**2/2
    if x>15:
        r=x-15; A+=math.pi*r*r/2
        if r>5: A-=r*r*math.acos(5/r)-5*math.sqrt(r*r-25)
    return A
h=0.02; g=np.arange(-30,40,h); X,Y=np.meshgrid(g,g)
inside=(X>0)&(X<10)&(Y>0)&(Y<10)
G=geo(X,Y)
for x in (3,10,18,22,25):
    num=np.sum((G<=x)&~inside)*h*h
    print('0',x,round(num,2),round(Aform(x),2))
# 1 Παρασκευή 13
mx=0;res=set()
for y in range(2000,2400):
    ms=[m for m in range(1,13) if datetime.date(y,m,13).weekday()==4]
    mx=max(mx,len(ms))
    if len(ms)==3: res.add(tuple(ms))
print('1',mx,res)
# 2
seq=[1]
k=2
while len(seq)<3000:
    seq+=list(range(2,k+1))+list(range(k-1,0,-1)); k+=1
print('2',seq[:22],seq[2024])
# 4
t=F(90)/F(11,2); s=t*60; print('4',t,float(s), divmod(round(s),60))
# 5 Σίσυφος
from collections import defaultdict
dist={1:F(1)}
for day in range(2):
    nd=defaultdict(F)
    for n,p in dist.items():
        for outs in product([(0,F(1,10)),(1,F(1,2)),(2,F(2,5))],repeat=n):
            nd[sum(o[0] for o in outs)]+=p*math.prod([o[1] for o in outs],start=F(1))
    dist=nd
print('5',dist[2],float(dist[2]))
# 7 ψηφοφορία: κατατάξεις (Α=Χουαρίζμι, Ε=Ευκλείδης, Κ=Κάντορ)
R=list(permutations('ΑΕΚ'))
sols=set()
def comps(t,k,lo=1):
    if k==1:
        if t>=lo: yield (t,)
        return
    for i in range(lo,t-lo*(k-1)+1):
        for r in comps(t-i,k-1,lo): yield (i,)+r
for n in comps(20,6):
    pref=lambda a,b:sum(c for c,r in zip(n,R) if r.index(a)<r.index(b))
    if pref('Α','Ε')==11 and pref('Ε','Κ')==14 and pref('Κ','Α')==12:
        fp={c:sum(m for m,r in zip(n,R) if r[0]==c) for c in 'ΑΕΚ'}
        w=max(fp.values())
        if list(fp.values()).count(w)==1: sols.add((w,max(fp,key=fp.get)))
        else: sols.add(('ισοπαλία',w))
print('7',sols)
# 8 καπέλα: θέσεις 1(μπροστά)..5
H=set(permutations(['Κ','Υ','Τ','Ξ','Ξ']))
roles={'Κ','Υ','Τ','Ξ'}
def poss(world,i,W):  # ρόλοι που θεωρεί δυνατούς το παιδί i (βλέπει 0..i-1) στους κόσμους W
    return {w[i] for w in W if w[:i]==world[:i]}
W=set(H)
W={w for w in W if poss(w,1,W)==roles}              # παιδί 2
W={w for w in W if 'Κ' not in poss(w,2,W)}          # παιδί 3
W={w for w in W if 'Ξ' not in poss(w,3,W)}          # παιδί 4
W={w for w in W if poss(w,4,W)=={'Τ'}}             # παιδί 5
print('8',W,[ (w.index('Υ')+1)*(w.index('Κ')+1) for w in W])
# 9
print('9',[n for n in range(1,100) if (n-5)%10==0 and n>=6 and (n-6)%7==0])
# 10
print('10',sum(1 for h in range(24) for m in range(60) if '2' in f'{h:02d}{m:02d}'))
# 11
print('11',len({n-sum(map(int,str(n))) for n in range(0,20000)}&set(range(0,10001))))
# 12
c=0
for p in permutations(['Μ','Π','μ','γ','λ','κ']):
    if {p[0],p[5]}!={'Μ','Π'}: continue
    if p.index('μ')<p.index('γ') and p.index('λ')==p.index('κ')+1: c+=1
print('12',c)
# 13 πινακίδες: πραγματικές αποστάσεις γνησίως φθίνουσες, ακέραιες 1..9, ακριβώς 3 σωστές
seen=[8,6,2,7,3,4]; r=set()
from itertools import combinations
for d in combinations(range(9,0,-1),6):
    if sum(a==b for a,b in zip(d,seen))==3: r.add(d)
print('13',r,{d[2] for d in r})
# 14
print('14',[D for D in range(1,200,2) if D not in (35,59) and 2*len([h for h in range(min(D,35)+2,max(D,35),2)])==len([h for h in range(min(D,59)+2,max(D,59),2)])])
# 15 Ζαχαρίας: θέσεις σε km από Γιαννιτσά
W_=[('Τίνα',8,0,1),('Λουκία',9,0,1),('Λίλια',10,0,1),('Δημήτρης',11,0,1),('Ζωή',8,20,-1),('Γιώργος',9,20,-1)]
pos=lambda w,t:w[2]+w[3]*5*(t-w[1])
def follow(start):
    cur=start; t=F(cur[1]); trace=[cur[0]]
    while True:
        # επόμενη συνάντηση με αντίθετα κινούμενο που έχει ξεκινήσει και δεν έχει φτάσει
        best=None
        for w in W_:
            if w[3]==cur[3]: continue
            # λύνουμε pos(cur)=pos(w)
            # cur: x=c0+c3*5(t-c1), w: x=w0+w3*5(t-w1)
            a=5*cur[3]-5*w[3]; b=w[2]-5*w[3]*w[1]-cur[2]+5*cur[3]*cur[1]
            tm=F(b)/a
            x=pos(cur,tm)
            if tm>t and tm>=max(w[1],cur[1]) and 0<x<20 and (best is None or tm<best[0]): best=(tm,w)
        if best is None:
            return trace, ('Γουμένισσα' if cur[3]==1 else 'Γιαννιτσά')
        t,cur=best; trace.append(cur[0])
for s in W_[:4]: print('15',follow(s))
# 16 αυτοκίνητο: θέσεις Ο(οδηγός),Σ | Α,Μ,Δ πίσω
people=['μ','π','γ','α','κ']; adj={('Ο','Σ'),('Α','Μ'),('Μ','Δ')}
seats=['Ο','Σ','Α','Μ','Δ']; c=0
for p in permutations(people):
    s=dict(zip(seats,p))
    if s['Ο'] not in 'μπ' or s['Σ'] in 'ακ': continue
    inv={v:k for k,v in s.items()}
    if (inv['π'],inv['γ']) in adj or (inv['γ'],inv['π']) in adj: continue
    c+=1
print('16',c)
# 17
N=F(90)/F(3,4); print('17',N,N-max(N/2,40,N/4))
# 18 γάτα
c=0
for m in product('ΚΜΨ',repeat=7):
    if m[2]!='Ψ': continue
    if any(m[i]==m[i+1] for i in range(6)): continue
    if any(m[i]=='Ψ' and 'Ψ' in m[i+1:i+3] for i in range(7)): continue
    c+=1
print('18',c)
# 19 ψύλλος
def ok(n):
    for dirs in product('HV',repeat=n-2):
        D=['H','V']+list(dirs)
        for grp in 'HV':
            idx=[i+1 for i in range(n) if D[i]==grp]
            fixed=1 if grp=='H' else 2
            others=[i for i in idx if i!=fixed]
            if not any(fixed+sum(s*i for s,i in zip(sg,others))==0 for sg in product([1,-1],repeat=len(others))): break
        else: return True
    return False
print('19',[n for n in range(2,9) if ok(n)][:1])
