import itertools, math
# 1
print('#1',[y for y in range(2001,2101) if all(y%k==1 for k in (2,3,5,7))])
# 2
print('#2',[(a,b,1900+10*a+b+a*b) for a in range(10) for b in range(10) if (10*b+a)-(10*a+b)==a+b and a+b>0])
# 4
A=int('1'*2022); print('#4',sum(map(int,str(A*2023))))
# 6
for G in itertools.product([0,1],repeat=5):
    g=sum(G); inn=5-g
    st=[g==0, inn==1, g==1, inn>=2, g>=2]
    if all((st[i]!=bool(G[i])) for i in range(5)): print('#6 guilty',G,g)
# 9 castle walls
L=[10,20,30,40,50,60,80,110]
def simple(poly):
    n=len(poly); segs=[(poly[i],poly[(i+1)%n]) for i in range(n)]
    def inter(s,t):
        (a,b),(c,d)=s,t
        def o(p,q,r): v=(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]); return (v>0)-(v<0)
        def on(p,q,r): return min(p[0],q[0])<=r[0]<=max(p[0],q[0]) and min(p[1],q[1])<=r[1]<=max(p[1],q[1])
        o1,o2,o3,o4=o(a,b,c),o(a,b,d),o(c,d,a),o(c,d,b)
        if o1!=o2 and o3!=o4: return True
        if o1==0 and on(a,b,c): return True
        if o2==0 and on(a,b,d): return True
        if o3==0 and on(c,d,a): return True
        if o4==0 and on(c,d,b): return True
        return False
    for i in range(n):
        for j in range(i+1,n):
            if j==i+1 or (i==0 and j==n-1): continue
            if inter(segs[i],segs[j]): return False
    return True
best=(0,None)
for H in itertools.combinations(L,4):
    V=[x for x in L if x not in H]
    Hs=[(p,s) for p in itertools.permutations(H) for s in itertools.product([1,-1],repeat=4) if s[0]==1 and sum(a*b for a,b in zip(p,s))==0]
    Vs=[(p,s) for p in itertools.permutations(V) for s in itertools.product([1,-1],repeat=4) if s[0]==1 and sum(a*b for a,b in zip(p,s))==0]
    for hp,hs in Hs:
        for vp,vsg in Vs:
            x=y=0; poly=[(0,0)]
            for i in range(4):
                x+=hp[i]*hs[i]; poly.append((x,y))
                y+=vp[i]*vsg[i]; poly.append((x,y))
            poly=poly[:-1]
            area=abs(sum(poly[i][0]*poly[(i+1)%8][1]-poly[(i+1)%8][0]*poly[i][1] for i in range(8)))/2
            if area>best[0] and simple(poly): best=(area,poly)
print('#9',best)
# 10
print('#10',199+991-math.gcd(199,991))
# 11
def divs(n): return [d for d in range(1,n+1) if n%d==0]
print('#11',[(N,d) for N in range(1,5000) for D in [divs(N)] if len(D)==6 for d in D if N**3==648*d])
# 12
print('#12',[(a,) for a in range(10,100) if int(str(a)*3)==a*10101][:1], 3*7*13*37)
# 13
print('#13',[(m,w,41-m-w) for m in range(42) for w in range(42-m) if 12*m+9*w+(41-m-w)==120])
# 15 Epaminondas lies Mon-Wed, Nikandros Thu-Sat. day 0=Mon..6=Sun
for d in range(7):
    Elies=d in (0,1,2); Nlies=d in (3,4,5)
    sE=(5 in (0,1,2))  # "I lie on Saturday" true?
    sN=((d+1)%7 in (3,4,5))
    if (sE!=Elies) and (sN!=Nlies): print('#15 day',d)
# 16
ans=['DDAE','CBAD','CDAC','BBCC']
print('#16',[c for c in map(''.join,itertools.product('ABCDE',repeat=4)) if all(sum(x==y for x,y in zip(c,a))==2 for a in ans)])
# 17
print('#17',[(A,G,M) for A,G,M in itertools.product([0,1],repeat=3) if (A or not G) and (G or M) and M==0])
# 19
res=[]
for r in range(8):
    for m in range(8):
        p=[r!=m, r>0, r>m, r>=m, r+m==3]
        if sum(p)==3: res.append((r,m))
print('#19',res)
