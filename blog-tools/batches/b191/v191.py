import itertools,math
from fractions import Fraction as F
# 0 four prisoners: 1 sees 2,3 ; 2 sees 3; 2R2B
res=set()
for w in set(itertools.permutations('RRBB')):
    # 1 knows iff 2,3 same colour
    one_knows = w[1]==w[2]
    if one_knows: res.add(('1',w)); continue
    # 2 knows: given 1 silent -> 2,3 differ -> 2 = opposite of 3
    res.add(('2',w))
print('0 always freed; speaker: ', {s for s,_ in res})
# 1 squares in isosceles right triangle legs 1
a1=F(1,4)            # side 1/2
s=math.sqrt(2)/3; a2=s*s  # side along hypotenuse: hyp=sqrt2 = 3s
print('1',float(a1),a2); assert a1>a2
# also verify a2 numerically: square with side on hypotenuse: hyp = s + s + s
# 2
seq=sorted(sum(5**i for i in range(10) if m>>i&1) for m in range(1,1024))
print('2',seq[74]); assert seq[74]==15756
# 3
c=sum(1 for p in itertools.permutations(range(6)) if abs(p.index(0)-p.index(1))!=1); print('3',c); assert c==480
# 4 Markov stationary
pr=F(1,6)/(F(4,5)+F(1,6)); print('4',pr); assert pr==F(5,29)
# 5
print('5',60//5-60//6)
# 7 three hats: worlds where all raise hands; who can deduce after a pause (nobody knows immediately)
W=[w for w in itertools.product('RB',repeat=3) if all('R' in [w[j] for j in range(3) if j!=i] for i in range(3))]
def knows(i,w,Ws): return len({v[i] for v in Ws if all(v[j]==w[j] for j in range(3) if j!=i)})==1
W1=[w for w in W if not any(knows(i,w,W) for i in range(3))]
print('7 worlds after silence',W1, [ [knows(i,w,W1) for i in range(3)] for w in W1])
assert W1==[('R','R','R')]
# 8 princess 17 rooms, strategy 2..16,16..2
strat=list(range(2,17))+list(range(16,1,-1))
poss=set(range(1,18))
for t,r in enumerate(strat):
    poss.discard(r)
    if not poss: print('8 found by night',t+1); break
    poss={q for p in poss for q in (p-1,p+1) if 1<=q<=17}
assert not poss
# 9 Smith 2: car speed ratio from first problem, then half hour early
# first: walked 55, car saved 5 each way -> car covers in 5 what he walks in 55 => ratio 11
for early in (60,30):
    x=F(early,12)   # (early - x) = 11 x
    print('9 early',early,'saved',2*x)
# 13 Y pattern
print('13',sum(2**k for k in range(10)))
# 14
sols=[ab for ab in range(10,100) if 10<=4*ab<100 and 10<=2*ab<100 and 10*(4*ab)+2*ab==882]
print('14',sols,[24*a for a in sols]); assert sols==[21]
# 15 Josephus
def jos(n):
    c=list(range(1,n+1)); i=0
    while len(c)>1:
        i=(i+1)%len(c); c.pop(i)
    return c[0]
print('15',jos(10)); assert jos(10)==5
# 16 Smullyan: statement "you will not give me the dime"
for act in ['none','dime','quarter']:
    true = act!='dime'
    ok = (true and act!='none') or (not true and act=='none')
    print('16',act,ok)
# 17 stickers: A,B,C ; leave if see two white or deduce. B,C blue observed by A.
# If A white: B sees A white, C blue -> B reasons: if B white, C sees two whites and leaves at once; C doesn't -> B blue -> B leaves quickly. Symmetric for C.
# Simulate rounds: round0 people seeing two whites leave.
def sim(w):
    left={}
    W=list(itertools.product('BW',repeat=3))
    known=set(W)  # common-knowledge set of worlds consistent with public events
    for rnd in range(4):
        acts={}
        for i in range(3):
            if i in left: continue
            others=[w[j] for j in range(3) if j!=i]
            cand={v[i] for v in known if all(v[j]==w[j] for j in range(3) if j!=i)}
            if others.count('W')==2 or len(cand)==1: acts[i]=rnd
        # update public knowledge: in each world, who would leave this round
        def leavers(v):
            r=set()
            for i in range(3):
                if i in left: continue
                ot=[v[j] for j in range(3) if j!=i]
                cand={u[i] for u in known if all(u[j]==v[j] for j in range(3) if j!=i)}
                if ot.count('W')==2 or len(cand)==1: r.add(i)
            return r
        actual=leavers(w)
        known={v for v in known if leavers(v)==actual}
        for i in actual: left[i]=rnd
    return left
print('17 white A world:',sim(('W','B','B')),' blue A world:',sim(('B','B','B')))
# 19
for x in range(1,200):
    q,r=divmod(x*x,12)
    if r and (q+1)%2==0: assert r==4
print('19 lamb costs 4, harmonica', F(12-4,2))
