import itertools, math
from fractions import Fraction as F
# #0
ok=all(int('4'*n+'8'*(n-1)+'9')==((2*10**n+1)//3)**2 for n in range(1,40)); print('#0',ok,2109**2,667**2)
# #1
r=[(h,m) for h in range(24) for m in range(60) if h+m==15 and sum(map(int,str(h)+f'{m:02d}'))==6]; print('#1',len(r),r)
# #2
a=next(a for a in range(1,50) if 3*a+3==42); ages=list(range(a,a+7)); print('#2',ages,[x for x in ages if F(sum(ages)-x,6)==F(sum(ages),7)])
# #3 straddle 7-digit using digits 0,1,2
cnt=[]
for t in itertools.product('012',repeat=7):
    if t[0]=='0': continue
    s=''.join(t); ok=True
    for d in '12':
        pos=[i for i,c in enumerate(s) if c==d]
        if not pos: continue
        if len(pos)!=2: ok=False;break
        if s[pos[0]+1:pos[1]].count('0')!=int(d): ok=False;break
    if ok: cnt.append(s)
print('#3',len(cnt),cnt)
# #4
x=next(x for x in range(400) if (384 - (5*x+6*(384-x))/2 + (5*x+6*(384-x))/3)==2); print('#4',x)
# #6
att=0;tot=0
for a in range(64):
    for b in range(64):
        if a==b: continue
        r1,c1=divmod(a,8);r2,c2=divmod(b,8); tot+=1
        if r1==r2 or c1==c2 or abs(r1-r2)==abs(c1-c2): att+=1
print('#6',F(att,tot))
# #9 matchsticks: solve alpha
def f(al):
    x=2*math.cos(al); c=math.cos(al)
    disc=x*x*c*c-x*x+1
    if disc<0: return None
    y=x*c+math.sqrt(disc)
    return 2*y*math.sin(al/2)-1
lo,hi=math.radians(5),math.radians(30)
for _ in range(200):
    mid=(lo+hi)/2
    if f(lo)*f(mid)<=0: hi=mid
    else: lo=mid
print('#9 alpha deg',math.degrees(lo))
# #10 toast trivial lower bound 6 sides /2 =3
# #11 houses
cols=['κόκκινο','πράσινο','λευκό','μπλε']; ppl=['Μαρία','Ελένη','Γιάννης','Νίκος']
S=[]
for c in itertools.permutations(cols):
    for p in itertools.permutations(ppl):
        if not p.index('Μαρία')<c.index('πράσινο'): continue
        if c[2]!='λευκό': continue
        if c[p.index('Ελένη')]!='κόκκινο': continue
        g=p.index('Γιάννης')
        if g in (0,3) or not g>c.index('μπλε'): continue
        if p[3]!='Νίκος' or c[0]=='κόκκινο': continue
        S.append((p,c))
print('#11',S)
# #14
T=F(18,2); print('#14',T,T==F(5+3+8+2,4)+F(2,4)*T)
# #15 snail numerical (u<v): fraction phi' = u/(L+vt)
L,v,u=1.0,1.0,0.5
t_exact=L/v*(math.exp(v/u)-1)
phi=0;t=0;dt=1e-4
while phi<1: phi+=u/(L+v*t)*dt; t+=dt
print('#15',t,t_exact)
# #17
sols=[]
for K,O,N,H,A,U,S_,E,R in itertools.permutations(range(1,10),9):
    if E!=7: continue
    if not(K<H<S_ and O<A<E and N<U<R): continue
    if R%K or R%A: continue
    if 100*(K+H+S_)+10*(O+A+E)+(N+U+R)==2025: sols.append(dict(K=K,O=O,N=N,H=H,A=A,U=U,S=S_,E=E,R=R))
print('#17',sols)
# #18 equilateral hands: x hour angle (deg), m=12x, s=720x mod 360
found=[]
for k in range(0,11*720+1):
    for eps in (1,-1):
        x=F(120*eps+360*k,11)%360
        if x<0: continue
        m=(12*x)%360; s=(720*x)%360
        d=lambda a,b:(a-b)%360
        if sorted([d(m,x),d(s,x)])==[120,240]: found.append(x)
print('#18 found',found[:5])
# #19
print('#19',F(4)/(F(1,3)+1)*... if False else 'd/3v+d/v=4 -> d/v=3 ; still water 2d/(2v)=d/v=3')
