import itertools, math, datetime
from fractions import Fraction as F
# #1
tau=F(4,12); print('#1',20+60*tau,16+72*tau)
# #2
days=['Δευτέρα','Τρίτη','Τετάρτη','Πέμπτη','Παρασκευή','Σάββατο','Κυριακή']
def st(d):
    D=lambda k: days[(d+k)%7]
    return [D(0) not in ('Πέμπτη','Παρασκευή','Σάββατο'), D(-1)=='Κυριακή', D(1)=='Κυριακή' and D(-1)!='Κυριακή', D(2)=='Σάββατο', D(-2)=='Πέμπτη', D(1)=='Σάββατο', D(2)!='Παρασκευή']
print('#2',[days[d] for d in range(7) if sum(st(d))==1])
# #3 river: 3 men, 2 chimps, 1 gorilla; boat <=2, rower must be man or gorilla; on each bank chimps>men forbidden if men>0
from collections import deque
start=(3,2,1,0); goal=(0,0,0,1)
def ok(m,c):
    return m==0 or c<=m
prev={start:None};q=deque([start])
while q:
    u=q.popleft()
    if u==goal: break
    m,c,g,b=u
    sm,sc,sg=(m,c,g) if b==0 else (3-m,2-c,1-g)
    for dm in range(3):
        for dc in range(3):
            for dg in range(2):
                if not 1<=dm+dc+dg<=2 or dm>sm or dc>sc or dg>sg or dm+dg==0: continue
                if dm>0 and dc>dm: continue
                nm,nc,ng=(m-dm,c-dc,g-dg) if b==0 else (m+dm,c+dc,g+dg)
                if ok(nm,nc) and ok(3-nm,2-nc):
                    v=(nm,nc,ng,1-b)
                    if v not in prev: prev[v]=(u,(dm,dc,dg)); q.append(v)
path=[];x=goal
while prev[x]: x,mv=prev[x]; path.append(mv)
print('#3',len(path),list(reversed(path)))
# #4
print('#4',10000/10*12)
# #5 12 coins fixed scheme (non-adaptive, classic): each coin labelled by a vector in {L,R,-}^3
labels=['LLR','LRL','LR-','L-R','RLL','RL-','R-L','-LR','--L','-L-','L--','RRR'] if False else None
# search a valid non-adaptive scheme
vecs=[v for v in itertools.product((1,-1,0),repeat=3) if any(v)]
cand=[]
for v in vecs:
    if tuple(-x for x in v) not in cand and v not in cand: cand.append(v)
# cand has 13 vectors up to sign; pick 12 with signs so each weighing has 4 left,4 right
found=None
for drop in range(13):
    S=[cand[i] for i in range(13) if i!=drop]
    for signs in itertools.product((1,-1),repeat=12):
        V=[tuple(s*x for x in v) for s,v in zip(signs,S)]
        if all(sum(1 for v in V if v[w]==1)==4 and sum(1 for v in V if v[w]==-1)==4 for w in range(3)):
            found=V;break
    if found: break
outs=set()
for i,v in enumerate(found):
    for h in (1,-1): outs.add(tuple(h*x for x in v))
print('#5 scheme',found, 'distinct outcomes',len(outs)==24)
# #6 three consecutive months each with exactly 4 Sundays must include February
bad=0;cnt=0
for y in range(2000,2400):
    for m in range(1,13):
        mons=[((y*12+m-1+k)//12,(y*12+m-1+k)%12+1) for k in range(3)]
        def sundays(Y,M):
            d=datetime.date(Y,M,1); n=0
            while d.month==M:
                n+=d.weekday()==6; d+=datetime.timedelta(1)
            return n
        if all(sundays(Y,M)==4 for Y,M in mons):
            cnt+=1
            if not any(M==2 for _,M in mons): bad+=1
print('#6 triples',cnt,'without Feb',bad)
# #10 friendship cycle: men P,A,G,Pa ; women M,E,An,El ; cycle alternating
men=['Πέτρος','Αλέξανδρος','Γιάννης','Παύλος']; wom=['Μαρία','Ελένη','Άννα','Έλλη']
sols=[]
for mp in itertools.permutations(wom):          # man i -> woman mp[i]
    for wp in itertools.permutations(men):      # woman j -> man wp[j]
        f={}
        for i,m in enumerate(men): f[m]=mp[i]
        for j,w in enumerate(wom): f[w]=wp[j]
        # single cycle of length 8
        x='Πέτρος';seen=set()
        for _ in range(8): seen.add(x); x=f[x]
        if len(seen)!=8 or x!='Πέτρος': continue
        inv={v:k for k,v in f.items()}
        if f[f['Πέτρος']]!='Αλέξανδρος': continue
        # Γιάννης receives from a girl who is friend (gives) to... "girl who is friend with the man who is friend with Ελένη": girl g with f[g]=Γιάννης ; g... statement: Γιάννης δέχεται φιλία από μια κοπέλα που είναι φίλη με τον άντρα που είναι φίλος με την Ελένη -> inv[Γιάννης]=g and f[g]=man x with f[x]=Ελένη -> x=Γιάννης => f[Γιάννης]=Ελένη
        if f['Γιάννης']!='Ελένη': continue
        # Μαρία δέχεται από τον άντρα που δέχεται από το κορίτσι που δέχεται από τον Παύλο
        if inv['Μαρία']!=f[f['Παύλος']]: continue
        if f['Άννα']=='Παύλος' or inv['Άννα']==inv['Έλλη'] if False else (f['Άννα']=='Παύλος'): continue
        if inv['Άννα']==inv[f[inv['Έλλη']]] if False else False: pass
        # "δεν δέχεται φιλία από τον άντρα που είναι φίλος με την Έλλη": the man friend of Έλλη is inv['Έλλη']; Άννα not from him -> inv['Άννα'] != inv['Έλλη'] (automatic) ... interpret 'φίλος με' = gives to
        sols.append((f['Γιάννης'],inv['Γιάννης'],dict(f)))
print('#10',len(sols),set((a,b) for a,b,_ in sols))
# #11 clocks
for Y in (1979,1980):
    for day in range(1,32):
        d=datetime.datetime(Y,1,day,12)+datetime.timedelta(hours=2160)
        if d.month==5: print('#11',Y,'Jan',day,'->',d.date())
# #12
w=[81,84,87,88.5,93]; print('#12',sorted(a+b for a,b in itertools.combinations(w,2)))
# #14
print('#14',143-11)
# #15
print('#15 45-2x=24 ->',[x for x in range(1,10) if 45-2*x==24])
# #17 cake numbers
print('#17',[sum(math.comb(n,k) for k in range(4)) for n in range(7)])
# #16 Cheryl
D=[(5,15),(5,16),(5,19),(6,17),(6,18),(7,14),(7,16),(8,14),(8,15),(8,17)]
from collections import Counter
dc=Counter(d for _,d in D)
s1=[x for x in D if all(dc[d]>1 for m,d in D if m==x[0])]
dc2=Counter(d for _,d in s1); s2=[x for x in s1 if dc2[x[1]]==1]
mc=Counter(m for m,_ in s2); s3=[x for x in s2 if mc[x[0]]==1]
print('#16',s3)
# #19 common knowledge simulation small
def sim(blue,N):
    # standard induction: all blue leave at minute n
    return blue
print('#19 n blue leave at minute n')
