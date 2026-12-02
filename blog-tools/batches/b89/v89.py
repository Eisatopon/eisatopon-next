import itertools,math
# 0 socks
for r in range(5):
    if r*(r-1)*2==4*3: print('0 red',r,'green pair prob',(4-r)*(3-r)/12)
# 1 statements
for v in itertools.product([0,1],repeat=6):
    A,B,G,D,E,Z=v
    t=[all(v[1:]),not any(v[2:]),sum(v[:2])==1,all(v[:3]),not any(v[:4]),not any(v[:5])]
    t2=[all(v[1:]),not any(v[2:]),sum(v[:2])>=1,all(v[:3]),not any(v[:4]),not any(v[:5])]
    if list(map(bool,v))==t and sum(v)==1: print('1 exactly-one reading',v)
    if list(map(bool,v))==t2 and sum(v)==1: print('1 at-least-one reading',v)
# 2
for a in range(1,10):
    for b in range(0,10):
        x=10*a+b; y=10*b+a; 
        for z in (100*a+b,100*b+a):
            if b and y-x==z-y and y>x: print('2',x,y,z,'speed',y-x)
# 4
def walks(n=8):
    c={0:1}
    for _ in range(n):
        d={}
        for k,v in c.items():
            for s in(1,-1): d[(k+s)%5]=d.get((k+s)%5,0)+v
        c=d
    return c[0]
print('4',walks())
# 7
L=36;Am=L+3;E_=Am-24;C=3*E_;print('7',L,Am,E_,C)
# 9.2
def nd(n): return sum(1 for d in range(1,n+1) if n%d==0)
m=max(nd(n) for n in range(100,1000));print('9.2',m,[n for n in range(100,1000) if nd(n)==m])
# 10
print('10',[n for n in range(1000,10000) if 2*n-1==int(str(n)[::-1])])
# 11
for t in range(540,800):
    pass
u=77/352;print('11 time',618+192*u,'check G arrives',540+160*(1-u-1/32))
# 14
best=None
for k in range(1,10**7):
    n=99*k; s=str(n)
    if s.startswith('97') and s.endswith('97') and sum(map(int,s))==99: best=n;break
print('14 first by k-scan',best)
# 18
n=1
while not(sum(map(int,str(n)))%17==0 and sum(map(int,str(n+1)))%17==0): n+=1
print('18',n)
# 14 proper
def comps(k,s):
    if k==0:
        if s==0: yield ''
        return
    for d in range(10):
        if d<=s and s-d<=9*(k-1):
            for r in comps(k-1,s-d): yield str(d)+r
for k in range(8,12):
    c=[int('97'+m+'97') for m in comps(k,67) if int('97'+m+'97')%99==0]
    if c: print('14',k,min(c),len(c)); break
