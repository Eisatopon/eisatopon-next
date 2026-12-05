from itertools import permutations, product
import numpy as np
# 0
print('0',[D for D in range(151,2000) if D/2-150==(D-150)/5])
# 1
print('1',[(a,b,c) for a in range(1,10) for b in range(10) for c in range(1,10) if len({a,b,c})==3 and int(f'{a}{b*5}'.replace(str(b*5),str(b)*5))*c==a*int(str(b)*5+str(c))])
# 2 μπαχαρικά
names=['τσίλι','μοσχοκάρυδο','ρίγανη','τζίντζερ','πιπέρι']
sols=[]
for p in permutations(range(5)):  # p[i]= νέα θέση του i
    mv=[p[i]-i for i in range(5)]
    if -4 in mv and 3 in mv and p[2]<p[3] and sum(1 for m in mv if m==0)==1:
        sols.append(names[mv.index(0)])
print('2',set(sols))
# 3
print('3',27-378//18)
# 4 πινγκ πονγκ: 17 παιχνίδια
res=set()
def rec(seq,out,c,n):
    if n==17:
        if c==[12,8,14] and all('A' in g for g in seq[-7:]): res.add(seq[3])
        return
    on=[p for p in 'ABC' if p!=out]
    for loser in on:
        c2=c[:]
        for p in on: c2['ABC'.index(p)]+=1
        rec(seq+[(on[0] if loser==on[1] else on[1],loser)],loser,c2,n+1)
for o in 'ABC': rec([],o,[0,0,0],0)
print('4 4ο παιχνίδι (νικητής,ηττημένος)',res)
# 6 πυραμίδα προσήμων, βάση 21
N=21
x=np.arange(1<<N,dtype=np.uint32); tot=np.zeros(1<<N,dtype=np.int32); row=x.copy()
for L in range(N,0,-1):
    tot+=np.array([bin(0)],dtype=object).size*0+np.unpackbits(row.view(np.uint8).reshape(-1,4),axis=1).sum(axis=1).astype(np.int32) if False else 0
    r=row; cnt=np.zeros_like(tot)
    for b in range(L): cnt+=((r>>b)&1).astype(np.int32)
    tot+=cnt
    row=(r^(r>>1))&((1<<(L-1))-1) if L>1 else r
print('6',tot.max())
# 7
print('7',sum(k*k for k in range(1,11)))
# 13
for n in range(3,60,2):
    m=(n-1)//2
    for d0 in range(1,200):
        g0=2*d0+4*n-6
        if 3*(d0+2*m)==g0+2*m and 4*d0+12==g0+2*(n-8): print('13',n,d0,g0,g0+2*(n-1)-d0)
# 15
print('15',4*(9+4+1)+9+9)
# 17 R,B,Y σε 1234
sw={'R':(0,2),'B':(1,3),'Y':(0,3)}
def ap(s,k):
    i,j=sw[k]; s=list(s); s[i],s[j]=s[j],s[i]; return ''.join(s)
lev=[{'1234'}]
for _ in range(5): lev.append({ap(s,k) for s in lev[-1] for k in 'RBY'})
upto4=set().union(*lev[:5]); print('17',len(lev[5]-upto4))
# 18
print('18',[n for n in range(2,100) if n*(n-1)==506],308//22,198//22)
