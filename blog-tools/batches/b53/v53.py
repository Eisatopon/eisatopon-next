import itertools
from fractions import Fraction as F
# 0
print('0',[23*2**k for k in range(5)])
# 2 balance: R=Y+P+B, P=Y+B, R=3B -> B=2Y
import sympy as sp
R,Y,P,B=sp.symbols('R Y P B',positive=True);print('2',sp.solve([R-Y-P-B,P-Y-B,R-3*B],[R,P,B]))
# 3
print('3',[(9,7),(14,18),(27,21),(28,36)],[a+b for a,b in [(9,7),(14,18),(27,21),(28,36)]],[a-b for a,b in [(9,7),(14,18),(27,21),(28,36)]])
# 7
print('7',[2*n for n in (1,2,3,100)])
# 10 exponents a^b+c^d+e^f digits 1-6
vals=[(a**b+c**d+e**f,(a,b,c,d,e,f)) for a,b,c,d,e,f in itertools.permutations(range(1,7))]
print('10 min',min(vals),'max',max(vals))
# 11
print('11',(2**2)**3)
# 12
A=(1.5,3);Bp=(1,0);C=(3.5,1)
ar=abs(A[0]*(Bp[1]-C[1])+Bp[0]*(C[1]-A[1])+C[0]*(A[1]-Bp[1]))/2;print('12',F(ar).limit_denominator(100)/8)
# 13 EGG*HAM=OMELET
for E_,G,H,A_,M in itertools.permutations(range(10),5):
  if E_==0 or H==0: continue
  p=(100*E_+11*G)*(100*H+10*A_+M);s=str(p)
  if len(s)!=6: continue
  O,M2,E2,L,E3,T=map(int,s)
  if M2!=M or E2!=E_ or E3!=E_ or O==0: continue
  d={'E':E_,'G':G,'H':H,'A':A_,'M':M,'O':O,'L':L,'T':T}
  if len(set(d.values()))==8: print('13',d,100*E_+11*G,100*H+10*A_+M,p)
# 14 PIE*PIE = FRUIT ; PIE*PIE=BERRY
for P_,I,E_ in itertools.permutations(range(10),3):
  if P_==0: continue
  n=100*P_+10*I+E_;s=str(n*n)
  if len(s)!=5: continue
  F_,Rr,U,I2,T=map(int,s)
  if I2==I and len({P_,I,E_,F_,Rr,U,T})==7: print('14 FRUIT',n,n*n)
  Bb,E2,R1,R2,Y=map(int,s)
  if E2==E_ and R1==R2 and len({P_,I,E_,Bb,R1,Y})==6: print('14 BERRY',n,n*n)
# 15
num,den='1630','4542';res=set()
for i,j in itertools.combinations(range(4),2):
  a=list(num);a[i],a[j]=a[j],a[i]
  for k,l in itertools.combinations(range(4),2):
    b=list(den);b[k],b[l]=b[l],b[k]
    x,y=int(''.join(a)),int(''.join(b))
    if 3*x==y: res.add((''.join(a),''.join(b)))
print('15',res)
# 16
seq=[]
k=1
while len(seq)<300: seq+= ['α']*k+['β']*2*k+['ε']*3*k+['θ'];k+=1
print('16',seq[194])
# 17
c=0;res=[]
for n in range(1,20000):
  c+=str(n).count('1')
  if c==1988: res.append(n)
print('17',res)
# 5 toaster: 2 slots, actions sequential (insert 3, flip 4, remove 3), a side needs 30s continuous on heat
import functools
best=[10**9,None]
def dfs(t,slots,done,log):
  # slots: list of (slice, side_down(0/1), start_time) or None; done: dict slice->set of toasted sides; t: hands free time
  if t>=best[0]: return
  if all(len(done[s])==2 for s in done) and all(x is None for x in slots) and len(done)==3:
    best[0]=t;best[1]=log;return
  for i,sl in enumerate(slots):
    if sl is None:
      for s in range(3):
        if s in done and (len(done[s])==2 or any(x and x[0]==s for x in slots)): continue
        if s not in done and len(done)>=3: continue
        if s in done and any(x and x[0]==s for x in slots): continue
        ts=done.get(s,set())
        if s in done and len(ts)==0: continue  # removed untoasted? skip
        side=0 if 0 not in ts else 1
        ns=list(slots);ns[i]=(s,side,t+3);nd=dict(done);nd.setdefault(s,set())
        nd[s]=set(nd[s])
        dfs(t+3,ns,nd,log+[('in',s,side,t)])
    else:
      s,side,st=sl;ready=max(t,st+30)
      nd={k:set(v) for k,v in done.items()};nd[s].add(side)
      if len(nd[s])<2:
        ns=list(slots);ns[i]=(s,1-side,ready+4);dfs(ready+4,ns,nd,log+[('flip',s,ready)])
      ns=list(slots);ns[i]=None;dfs(ready+3,ns,nd,log+[('out',s,ready)])
dfs(0,[None,None],{},[])
print('5',best)
