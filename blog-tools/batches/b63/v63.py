import itertools
from fractions import Fraction as F
# 0
tri=lambda x,y:x*y-1;sq=lambda x,y:x+y+1;print('0',sq(tri(2,3),4))
# 1
for ops in itertools.product('+-',repeat=8):
  if ops.count('-')!=1: continue
  e='1'+''.join(o+str(i) for o,i in zip(ops,range(2,10)))
  if eval(e)==33: print('1',e)
# 2 blind bartender: verify strategy with adversarial rotation
# state: tuple of 4 bools (up), positions 0..3 around; diag pairs (0,2),(1,3); adj (0,1),(1,2)...
def done(s): return all(s) or not any(s)
def moves():
  return []
# strategy steps: (pair_type, action(fn on two values)->new two values)
def step_diag_up(a,b): return (True,True)
def step_adj_up(a,b): return (True,True)
def step_diag_fix(a,b):
  if a and b: return (False,True)   # turn one down
  return (True,True)
def step_adj_flip(a,b): return (not a, not b)
def step_diag_flip(a,b): return (not a, not b)
strat=[('d',step_diag_up),('a',step_adj_up),('d',step_diag_fix),('a',step_adj_flip),('d',step_diag_flip)]
from itertools import product
worst=0;ok=True
def explore(s,k):
  global ok,worst
  if done(s): worst=max(worst,k);return
  if k==len(strat): ok=False;return
  typ,fn=strat[k]
  pairs=[(0,2),(1,3)] if typ=='d' else [(0,1),(1,2),(2,3),(3,0)]
  for (i,j) in pairs:
    for (p,q) in [(i,j),(j,i)]:
      t=list(s);t[p],t[q]=fn(s[p],s[q]);explore(tuple(t),k+1)
for s in product([True,False],repeat=4): explore(s,0)
print('2',ok,worst)
# 5 safe
D=[1,6,7,8,9];sols=[]
for a,b,c,d in itertools.product(D,repeat=4):
  p1=10*a+b;p2=10*c+d
  if p2>20: continue
  if a+c!=8: continue
  p3=10*b+a;p4=4*p3
  if p4>99: continue
  e,f=divmod(p4,10)
  if e not in D or f not in D: continue
  if d*f!=p1+1: continue
  sols.append((p1,p2,p3,p4))
print('5',sols)
# 6
seq=[1,2,3,3,2,1,4,2,3,1,4,2,2,3,3,1,4,1,1,3,2,3,4,1]
a=m=o=0
for x in seq:
  if x==1:a+=1
  elif x==2:m+=1
  elif x==3:o+=1
  else:a-=1;m-=1
  assert a>=0 and m>=0
print('6',a,m,o,a+m+o)
# 8
print('8',F(1,2),1-F(4,6)**2,1-F(5,6)**3)
# 9 GET+THE=MATH, T=3
for p in itertools.permutations([0,1,2,4,5,6,7,8,9],5):
  G,E,H,M,A=p;T=3
  if G==0 or M==0: continue
  if (100*G+10*E+T)+(100*T+10*H+E)==1000*M+100*A+10*T+H: print('9',G,E,H,M,A,1000*M+100*A+10*T+H)
# 10
a=F(1,3)+F(1,5);print('10',(a+1)*15)
# 12
c=0
for p in itertools.permutations(range(1,10)):
  if 100*(p[0]+p[3]+p[6])+10*(p[1]+p[4]+p[7])+p[2]+p[5]+p[8]==555: c+=1
print('12',c)
# 15 wallet
names='EIDTM';res=set()
for c in names:
  for E2,I5,I6,X in itertools.product([0,1],repeat=4):
    if c=='E' and E2: continue
    st={'E':[c!='E',E2,c=='T'],'I':[c!='I',I5,I6],'D':[c!='D',X,c=='T'],'T':[c!='T',c=='M',c!='T'],'M':[c!='M',c=='I',not X]}
    if all(sum(v)==2 for v in st.values()): res.add(c)
print('15',res)
# 16 Josephus
n=30;people=list(range(1,31));idx=0;out=[]
while len(out)<15:
  idx=(idx+8)%len(people);out.append(people.pop(idx))
print('16 removed',sorted(out),'safe',sorted(people))
# 17
sols=[]
for p in itertools.permutations(range(10)):
  d=[None]+list(p)  # d[1..10]
  if d[3]!=0: continue
  if any(d[i]==i for i in range(1,11)): continue
  s=d[5]+d[10]
  if s not in (0,1,4,16) : continue
  if d[9]+d[10] not in (0,1,8): continue
  if d[2]%2: continue
  if d[4]+d[6]+d[8]>9: continue
  if d[2]+d[5] not in (0,1,3,6,10,15): continue
  pos={v:i for i,v in enumerate(d) if v is not None}
  if abs(pos[8]-pos[9])!=2: continue
  if abs(pos[3]-pos[9])!=1: continue
  if abs(pos[3]-pos[0])==1: continue
  sols.append(''.join(map(str,p)))
print('17',sols)
