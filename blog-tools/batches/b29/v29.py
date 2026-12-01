from itertools import permutations, product, combinations
import networkx as nx
# 0 buckets
best=min((a+b+c,a,b,c) for a in range(10) for b in range(30) for c in range(35) if 16*a+5*b+4*c==119);print('buckets',best)
# 2 octopus
for legs in product((6,7,8),repeat=4):
  T=sum(legs);claims=[28,27,26,25]
  if all((legs[i]!=7)==(claims[i]==T) for i in range(4)): print('octopus',legs,T)
# 5
sols=[]
for n in range(10000,100000):
  s=str(n)
  if sum(a==b for a,b in zip(s,'20489'))==2 and sum(a==b for a,b in zip(s,'15673'))==3: sols.append(n)
print('guess max',max(sols),len(sols))
# 8 queue
q=list(range(1,11))
while len(q)>1:
  q.append(q.pop(0)); q.pop(0)
print('queue last',q)
# 9 boxes
B=[28,51,135,67,123,29,56,38,79];T=sum(B)
ways=set()
for assign in product(range(3),repeat=9):
  sums=[0,0,0]
  for b,a in zip(B,assign): sums[a]+=b
  if sums[0]==sums[1]==sums[2]:
    groups=frozenset(frozenset(i for i in range(9) if assign[i]==g) for g in range(3));ways.add(groups)
print('boxes ways',len(ways),T)
for w in ways: print([sorted(B[i] for i in g) for g in w])
# 10
print('passengers',[n for n in range(1,1001) if n%7==4 and n%11==7 and n%13==10])
# 12 palindromes
cnt=0
for half in product('ABC',repeat=6):
  s=''.join(half)+''.join(half[:5][::-1])
  if all(not(s[i]==s[i+1]==s[i+2]) for i in range(9)): cnt+=1
print('palindromes',cnt)
# 15 numbers: distinct digits, one all odd, other all even (leading nonzero)
res=[]
odds=[int(''.join(p)) for p in permutations('13579')]
evens=[int(''.join(p)) for p in permutations('02468') if p[0]!='0']
for o in odds:
  for e in evens:
    s=o+e;d=abs(o-e)
    if str(s).startswith('11') and s%10==1 and str(d).startswith('2') and d%100==11: res.append((o,e,s,d))
print('fiveDigit',res)
# 19 patrol 4x3 grid
G=nx.grid_2d_graph(4,3);odd=[v for v in G if G.degree(v)%2]
def pm(o):
  if not o: return 0
  a=o[0];return min(nx.shortest_path_length(G,a,o[k])+pm(o[1:k]+o[k+1:]) for k in range(1,len(o)))
print('patrol',G.number_of_edges()+pm(odd),'edges',G.number_of_edges())
