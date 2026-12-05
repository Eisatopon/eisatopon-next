from itertools import combinations,combinations_with_replacement as cwr
from fractions import Fraction as F
def bfs(items,ok_side,ok_boat,need_rower):
    full=frozenset(items); start=(full,0); dist={start:0}; q=[start]
    for st in q:
        L,b=st; here=L if b==0 else full-L
        for k in (1,2):
            for g in combinations(sorted(here),k):
                g=set(g)
                if not ok_boat(g): continue
                NL=L-g if b==0 else L|g
                if ok_side(NL) and ok_side(full-NL):
                    ns=(frozenset(NL),1-b)
                    if ns not in dist: dist[ns]=dist[st]+1; q.append(ns)
    return dist.get((frozenset(),1))
# λύκος-κατσίκι-λάχανο (ο άνθρωπος + 1)
items=['M','W','G','C']
def side(s): 
    if 'M' in s: return True
    return not ({'W','G'}<=s or {'G','C'}<=s)
print(0,'λύκος',bfs(items,side,lambda g:'M' in g,1))
# αδέρφια
items=['b0','b1','b2','s0','s1','s2']
def side2(s):
    men={x for x in s if x[0]=='b'}
    return all(not men or ('b'+x[1]) in s for x in s if x[0]=='s')
print(0,'αδέρφια',bfs(items,side2,side2,1))
W={'A':2,'B':2,'c':1,'d':1}
print(0,'οικογένεια',bfs(list(W),lambda s:True,lambda g:sum(W[x] for x in g)<=2,1))
# Ιώσηπος 30
n=30; circle=list(range(n)); pos=0; order=[]
c=circle[:]; i=0
while len(c)>1:
    i=(i+9)%len(c); order.append(c.pop(i))
first=set(order[:14]); B=order[14]
# νέα μέτρηση από B προς τα πίσω: B μετρά 1
c=[x for x in range(n) if x not in first]  # 16 παιδιά
idx=c.index(B); 
while len(c)>1:
    idx=(idx-9)%len(c); out=c.pop(idx); idx=idx%len(c) if c else 0
    # μετά την αφαίρεση, η μέτρηση συνεχίζει από τον επόμενο προς τα πίσω
    idx=(idx-1)%len(c)+1 if False else idx
print(3,'κληρονόμος B;',c[0]==B, c)
print(6,['Κυ','Δε','Τρ','Τε','Πε','Πα','Σα'][(0+9)%7])
print(7,[(a,b,c) for a in range(10) for b in range(10) for c in range(10) if (100*a+72)+(300+10*b+8)==470+c])
print(9,F(8)/(3-F(8,3)))
r=[]
for h in range(0,13):
    for m in range(60):
        s=f'{h}{m:02d}'
        if all(int(s[i+1])-int(s[i])==1 for i in range(len(s)-1)): r.append(f'{h}:{m:02d}')
print(10,r)
n=210; print(11,F(n,30), F(n,2)-F(4*n,5)/2)
sc=[16,17,23,24,39,40]
print(13,[c for k in range(1,10) for c in cwr(sc,k) if sum(c)==100])
print(14,F(1,1)/F(3,2))
print(15,[x for x in range(1000,10000) if x%19==0 and x%519==0])
tr=[(a,b,c) for a in range(1,37) for b in range(a,37) for c in range(b,37) if a*b*c==36]
from collections import Counter
cnt=Counter(sum(t) for t in tr); amb=[t for t in tr if cnt[sum(t)]>1]; print(18,amb,[t for t in amb if t[1]<t[2]])
