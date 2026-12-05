from fractions import Fraction as F
from itertools import product, permutations, combinations
import math, random
# 0 Κέρβερος: κεφάλι κοιμάται [s+kp, s+kp+2)
heads=[(0,11),(2,6),(4,8)]
asleep=lambda t:all(((t-s)%p)<2 and t>=s for s,p in heads)
step=F(1,60)  # ανά δευτερόλεπτο
t=F(0); found=None
while t<2000:
    if all(asleep(t+F(k,60)) for k in range(0,10)) and asleep(t+F(10,60)-F(1,600)):
        found=t;break
    t+=step
print('0 αρχή κοινού ύπνου (λεπτά)',found,'τέλος περάσματος',found+F(1,6) if found is not None else None)
# ακριβές: κοινά διαστήματα
from math import lcm
iv=[]
for T in range(0,lcm(11,6,8)+20):
    lo=max(T, *[0]); 
L=lcm(11,6,8); ints=[]
for k1 in range(0,L//11+2):
    a1=(11*k1,11*k1+2)
    for k2 in range(0,L//6+2):
        a2=(2+6*k2,4+6*k2)
        for k3 in range(0,L//8+2):
            a3=(4+8*k3,6+8*k3)
            lo=max(a1[0],a2[0],a3[0]); hi=min(a1[1],a2[1],a3[1])
            if hi-lo>=F(1,6): ints.append((lo,hi))
print('0 κοινά διαστήματα',sorted(ints)[:3])
# 1 Περσεφόνη
r=math.hypot(9,40)-9; print('1 ακτίνα',r,'εφαπτομένη',math.sqrt(40**2-r**2))
# 2 πέντε πεντάρια
ex=['5/5+(5-5)/5','5/5+(5-5)*5','((5+5)/(5+5))**5','(5*5*5-5)/math.factorial(5)','55/5-5-5','math.log(5/math.sqrt(5))/math.log(5)+math.log(math.sqrt(5))/math.log(5)','5/(math.sqrt(5)*math.sqrt(5))*5/5']
print('2',[(round(eval(e),12)) for e in ex])
# 3 άλματα: διαιρέτες του 2023
D=[d for d in range(1,2024) if 2023%d==0]
best=None
for k in range(1,7):
    for c in product(D,repeat=k):
        for s in product([1,-1],repeat=k):
            if sum(a*b for a,b in zip(c,s))==-160: best=(k,c,s);break
        if best:break
    if best:break
print('3',D,best)
# 4
seqs=['00001','00100','01100','10010','10011']
for c in seqs:
    d=sorted(sum(x!=y for x,y in zip(c,o)) for o in seqs)
    if d==[0,1,2,3,4]: print('4',c)
# 6 γραφήματα με βαθμούς {1,2,2,3,3,3} σε 6 επισημασμένες κορυφές
E6=list(combinations(range(6),2)); cnt=0
for es in combinations(E6,7):
    deg=[0]*6
    for a,b in es: deg[a]+=1;deg[b]+=1
    if sorted(deg)==[1,2,2,3,3,3]: cnt+=1
print('6 χάρτες',cnt)
# 7
print('7',[(x,y) for x in range(1,1000) for y in range(1,1000) if 2584*x+4181*y==10**6])
fib=[None,'x','y']
a,b=(1,0),(0,1)
for i in range(18): a,b=b,(a[0]+b[0],a[1]+b[1])
print('7 20ός όρος =',b)
# 8
print('8',[n for n in range(1,200) if 13*(n+1)%n==0])
# 9 κάθε k (2..9) έχει k αντίγραφα με κενό 10-k ψηφίων, το 1 μία φορά: 45 θέσεις
N=45
def search():
    pos=[None]*N
    order=[6,5,7,4,8,3,9,2]
    def place(i):
        if i==len(order):
            return True
        k=order[i]; g=11-k
        for st in range(N-(k-1)*g):
            cells=[st+j*g for j in range(k)]
            if all(pos[c] is None for c in cells):
                for c in cells: pos[c]=k
                if place(i+1): return True
                for c in cells: pos[c]=None
        return False
    ok=place(0)
    return ok,pos
ok,pos=search(); print('9 δυνατό;',ok, ''.join(str(p or 1) for p in pos) if ok else '')
# 10 gcd
print('10',math.gcd(19,90),math.gcd(1990,3383),math.gcd(234,1001),math.gcd(661,7007))
# 11 ρολόι: ωροδείκτης 30°, λεπτοδείκτης 270° όπως φαίνονται
for th in (0,90,180,270):
    H=(30+th)%360; M=(270+th)%360
    err=(12*H-M)%360; print('11',th,H,M,'συνεπές' if err==0 else err)
# 12 υπολογιστές: ερώτηση = συνάρτηση f(κόσμος)->bool για τον αληθή, ρωτάμε τον Α
W=list(permutations('ΑΨΤ'))  # ρόλος υπολογιστή 0,1,2: Α=αληθής, Ψ=ψεύτης, Τ=τυχαίος
def solve(bad):
    for f in product([0,1],repeat=6):
        for ch in product(range(3),repeat=2):
            good=True
            for wi,w in enumerate(W):
                ans={'Α':{f[wi]},'Ψ':{1-f[wi]},'Τ':{0,1}}[w[0]]
                if any(w[ch[a]]==bad for a in ans): good=False;break
            if good: return f,ch
    return None
print('12 μη τυχαίος',solve('Τ')); print('12 μη ψεύτης',solve('Ψ'))
# 13 f∘f=g στο σύνολο Per2(g)
g=lambda x:3*abs(x)-4
S=[F(2),F(-1),F(4,5),F(-8,5)]
assert all(g(g(x))==x for x in S)
print('13 λύσεις στο S:',sum(1 for f in product(S,repeat=4) if all(dict(zip(S,f))[dict(zip(S,f))[x]]==g(x) for x in S)))
# 2-κύκλοι της g: έλεγχος σε πλέγμα + αναλυτικά
print('13 2-κύκλος',g(F(4,5)),g(F(-8,5)))
# 14
long_=14-F(28,3); flat=18-F(28,3); print('14',long_,flat,flat/long_,90*flat/long_,float(90*flat/long_))
# 15
sols=[]
for p in permutations('12346789'):
    P=int(''.join(p)+'5')
    if P%5==0:
        n=P//5; sols.append((n,sum(map(int,str(n)))))
print('15 πλήθος',len(sols),'αθροίσματα',sorted({s for _,s in sols}))
# 16 BFS 8!
start=tuple(range(8)); seen={start}; q=[start]
for s in q:
    for i in (2,7):
        t=(s[i],)+s[:i]+s[i+1:]
        if t not in seen: seen.add(t); q.append(t)
print('16 προσβάσιμες',len(seen),math.factorial(8))
# 18 ταινία: συμβολικός έλεγχος με ανακλάσεις
import sympy as sp
b,c=sp.symbols('b c',positive=True)
t=(2*c-b)/sp.sqrt(2)+sp.Rational(3,2)*b
a=2*c+b*(sp.sqrt(2)-1)+2*t
print('18 a/b',sp.nsimplify(sp.simplify(a.subs(c,b)/b)))
# 19 μαρτίνι: όγκος κώνου κομμένου από επίπεδο από χείλος (s=1) ως σημείο s στην απέναντι γενέτειρα
def vol_cut(s,N=400000):
    # κώνος: κορυφή (0,0,0), άξονας z, ύψος 1, ακτίνα 1 στο z=1
    rnd=random.Random(1); inside=0
    A=(1,0,1); B=(-s,0,s)
    # επίπεδο από A, B και κάθετο στο xz-επίπεδο: z = A_z + (x-A_x)*(B_z-A_z)/(B_x-A_x)
    for _ in range(N):
        x,y,z=rnd.uniform(-1,1),rnd.uniform(-1,1),rnd.uniform(0,1)
        if x*x+y*y<=z*z and z<=1+(x-1)*(s-1)/(-s-1): inside+=1
    return inside/N*4
V=math.pi/3
for h in (F(1,2),F(3,4)):
    s=float(h)**2
    print('19',h,'s=h²',s,'όγκος κομμένου/όγκος όρθιου υγρού',vol_cut(s)/(V*float(h)**3))
