import itertools,math,random
from fractions import Fraction as F
print('a',[a for a in range(-50,50) if F(a+6)*2/3*4-5==19])
# 1
vals=[v for v in range(-300,301) if v and 252%abs(v)==0]
sums=set()
for c in itertools.combinations(vals,7):
    if math.prod(c)==-252: sums.add(sum(c))
print('koul sums',sums,[7*289-s for s in sums])
ds=lambda n:sum(map(int,str(n)))
print('1953',[(y,1953-y) for y in range(1850,1953) if ds(y)==1953-y],[(y,1952-y) for y in range(1850,1953) if ds(y)==1952-y])
# 3 brute small graphs
import networkx as nx
ok=True
for n in range(2,8):
    for G in nx.graph_atlas_g():
        if G.number_of_nodes()!=n or G.number_of_edges()==0: continue
        bad=any(G.degree(u)==G.degree(v) and set(G[u])&set(G[v]) for u,v in itertools.combinations(G,2))
        if not bad and not any(G.degree(v)==1 for v in G): ok=False;print('counter',G.edges())
print('graph claim',ok)
# 6 cube roots integers
def cbrt(v): return math.copysign(abs(v)**(1/3),v)
print('cbrt',[(x,y) for x in range(-200,201) for y in range(-200,201) if x!=1 and y!=1 and abs(cbrt(x*y)-cbrt(x)-cbrt(y))<1e-9])
print('frac8',F(1,2))
# 9 numeric
for _ in range(3):
    t,s=random.uniform(0.1,3),random.uniform(0.1,3); P=2*math.pi; r=math.sqrt(5)
    print('9', (t**P*t**r)/(s**(-P)/s**r), (t*s)**(P+r))
# 11 birds
res=[]
for N in range(1,2000):
    g=N//4; r1=N-g; rd=r1//5; r2=r1-rd; b=r2//3
    if g+rd+b==79: res.append(N)
print('birds',res)
# 14
res=set()
for a in (1,-1):
    for b in (2,-2):
        c=F(4,a*b); res.add((c+b)*(a+b))
print('A',res)
# 15 flea
fin=set();visited=set([12])
for p in itertools.permutations([2,5,6]):
    pos=12; seq=[]
    for d,s in zip(p,(1,-1,1)):
        pos=(pos+s*d-1)%12+1; seq.append(pos)
    fin.add(pos); visited|=set(seq)
print('flea final',sorted(fin),'never',sorted(set(range(1,13))-visited))
# 16
caps={'Σαπφώ':20,'Σαββίνα':29,'Μαριάνθη':31,'Μελπομένη':49,'Μόνικα':51}
print('caps',[c for k in range(1,5) for c in itertools.combinations(caps,k) if sum(caps[x] for x in c)==60])
# 17
roads={'συνεχής':(40,80,50),'στικτός':(35,60,150),'διακεκομμένος':(45,100,100)}
for k,(L,v,t) in roads.items(): print(k,L/v*60,'min',L*15+t)
# 18
r=[]
for digs in itertools.combinations(range(10),7):
    inc=int(''.join(map(str,sorted(digs)))) if min(digs)>0 else None
    dec=int(''.join(map(str,sorted(digs,reverse=True))))
    if inc and inc+dec==11001000: r.append(digs)
print('opt7',r)
