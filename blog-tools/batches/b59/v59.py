import itertools,math,heapq
# 2 football: teams M,G,L; matches subset of pairs each once; goals>=1 each team each match
T=['M','G','L'];target={'M':8,'G':14,'L':9}
pairs=[('M','G'),('M','L'),('G','L')]
sols=[]
for sub in range(1,8):
  ps=[pairs[i] for i in range(3) if sub>>i&1]
  for sc in itertools.product(itertools.product(range(1,15),repeat=2),repeat=len(ps)):
    pts={t:0 for t in T}
    for (a,b),(x,y) in zip(ps,sc):
      pts[a]+=x+(10 if x>y else 5 if x==y else 0);pts[b]+=y+(10 if y>x else 5 if x==y else 0)
    if pts==target: sols.append(list(zip(ps,sc)))
print('2',sols)
# 9 farmer min cost
cost={None:5,'G':8.5,'W':9.5,'C':6}
def safe(bank):return not(('G' in bank and 'C' in bank) or ('W' in bank and 'G' in bank))
start=(frozenset('GWC'),0);goal=(frozenset(),1)
dist={start:0};pq=[(0,0,start)];cnt=0
while pq:
  d,_,s=heapq.heappop(pq)
  if s==goal: print('9',d);break
  left,side=s;here=left if side==0 else frozenset('GWC')-left
  for item in [None,'G','W','C']:
    if item and item not in here: continue
    nl=set(left)
    if item:(nl.discard(item) if side==0 else nl.add(item))
    nl=frozenset(nl);ns=1-side
    unattended=nl if ns==1 else frozenset('GWC')-nl
    if not safe(unattended): continue
    st=(nl,ns);nd=d+cost[item]
    if nd<dist.get(st,1e9): dist[st]=nd;cnt+=1;heapq.heappush(pq,(nd,cnt,st))
# 6 zebra
from itertools import permutations as P
H=range(5);res=[]
for col in P(H):
  red,green,ivory,yellow,blue=col
  if green!=ivory+1: continue
  for nat in P(H):
    eng,spa,ukr,nor,jap=nat
    if eng!=red or nor!=0 or abs(nor-blue)!=1: continue
    for dr in P(H):
      coffee,tea,milk,oj,water=dr
      if coffee!=green or ukr!=tea or milk!=2: continue
      for sm in P(H):
        og,kools,chest,lucky,parl=sm
        if kools!=yellow or lucky!=oj or jap!=parl: continue
        for pet in P(H):
          dog,snails,fox,horse,zebra=pet
          if spa!=dog or og!=snails or abs(chest-fox)!=1 or abs(kools-horse)!=1: continue
          res.append((nat,water,zebra))
names=['Άγγλος','Ισπανός','Ουκρανός','Νορβηγός','Γιαπωνέζος']
for nat,w,z in res: print('6 water',names[nat.index(w)],'zebra',names[nat.index(z)])
print('6 n',len(res))
# 15 satellite
rp,ra=6,12;l=2*rp*ra/(rp+ra);print('15',l-1)
# 18 professors: culprit + unknown booleans
names=['F','G','H','I','J'];out=set()
for c in names:
  for funnyF,presH,gooddone in itertools.product([0,1],repeat=3):
    st={'F':[c!='F',not funnyF,c=='H'],'G':[c!='G',(c!='G') and not gooddone,c=='J'],
        'H':[c!='H',presH,c!='I'],'I':[c!='I',funnyF,c=='J'],'J':[c!='J',not (c=='J'),c=='F']}
    if all(sum(v)==2 for v in st.values()): out.add(c)
print('18',out)
# 19 sticks
seqs=set(itertools.permutations([3,3,5,5]));tot=list(itertools.permutations([3,3,5,5]))
par=[s for s in tot if s[0]==s[2] and s[1]==s[3]];print('19',len(par),len(tot))
# 5 hearts
h=lambda a,b:a*b/math.sqrt(a*a+b*b);s=lambda k:1/math.sqrt(k)
print('5',h(h(h(s(1),s(7)),h(s(3),s(5))),h(h(s(2),s(8)),h(s(4),s(6)))))
# 4 bikes schedule
x=18.75;y=60/7
print('4',x/30+(30-x)/6,y/20+(x-y)/6+(30-x)/30,y/6+(30-y)/20, y/6>=y/20, y/20+(x-y)/6>=x/30)
