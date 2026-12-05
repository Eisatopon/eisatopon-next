from collections import defaultdict,Counter
import itertools,math
# 2
S=[0,1,3,8,12,18]; d=sorted(min((a-b)%31,(b-a)%31) for a,b in itertools.combinations(S,2)); print(2,d,len(set(d)))
# 7
for dd in range(0,100):
  for c in range(0,100):
    if 100*c+dd-350==2*(100*dd+c): print(7,dd,c)
# 17 Freudenthal
pairs=[(x,y) for y in range(2,100) for x in range(y+1,100) if x+y<=100]
P=defaultdict(list); Sm=defaultdict(list)
for p in pairs: P[p[0]*p[1]].append(p); Sm[sum(p)].append(p)
s2=[s for s in Sm if all(len(P[a*b])>1 for a,b in Sm[s])]
c3=[p for p in pairs if sum(p) in s2]
P3=defaultdict(list)
for p in c3: P3[p[0]*p[1]].append(p)
c4=[p for p in c3 if len(P3[p[0]*p[1]])==1]
S4=Counter(sum(p) for p in c4)
print(17,[p for p in c4 if S4[sum(p)]==1])
# 19 union area
def area(cs,N=1500):
    xs=[-10+20*i/N for i in range(N)]; ys=[-5+15*j/N for j in range(N)]
    h=(20/N)*(15/N); return h*sum(1 for x in xs for y in ys if any((x-a)**2+(y-b)**2<=25 for a,b in cs))
A=[(-5,0),(0,5),(5,0)]
a3=area(A); print(19,round(a3,1), round(a3-area([(-5,0),(5,0)]),1), round(a3-area([(0,5),(5,0)]),1))
r=5
lens=2*r*r*math.acos(math.sqrt(50)/(2*r))-math.sqrt(50)/2*math.sqrt(4*r*r-50)
print('exact3',3*math.pi*25-2*lens, 'two touching',2*math.pi*25)
