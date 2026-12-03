import itertools,math,sys,io,contextlib
sys.path.insert(0,'/tmp/claude-0')
def lucky(n):
    d=list(map(int,str(n))); s=sum(d)
    if s%2: return False
    return any(sum(c)==s//2 for k in range(1,len(d)) for c in itertools.combinations(d,k))
print('lucky',next(n for n in range(1000,10000) if lucky(n) and (lucky(n-1) or lucky(n+1))), [n for n in range(1000,1100) if lucky(n)][:8])
seq=list('ΑΒΓΔΕΖΗΖΕΔΓΒ'); print('col',seq[(1999-1)%12])
M=[[8,6,14,11,5],[14,12,20,17,11],[10,8,16,13,7],[5,3,11,8,2],[7,5,13,10,4]]
print('48',set(sum(M[i][p[i]] for i in range(5)) for p in itertools.permutations(range(5))))
r=[M[i][0]-M[0][0] for i in range(5)]; c=[M[0][j] for j in range(5)]; print('rc',r,c,all(M[i][j]==r[i]+c[j] for i in range(5) for j in range(5)))
# triangle paths n rows
def tri(n):
    pts={(k,i) for k in range(n+1) for i in range(k+1)}
    B=(n,0); cnt=0
    def nb(p):
        k,i=p; return [(k,i-1),(k,i+1),(k+1,i),(k+1,i+1)]
    def dfs(p,seen):
        nonlocal cnt
        if p==B: cnt+=1; return
        for q in nb(p):
            if q in pts and q not in seen:
                seen.add(q); dfs(q,seen); seen.remove(q)
    dfs((0,0),{(0,0)}); return cnt
print('tri',[tri(n) for n in range(1,7)], [2**n*math.factorial(n) for n in range(1,7)])
print('pwd',sum(1 for s in itertools.product('0123456789',repeat=4) if len(set(s))==2))
print('999900',[n for n in range(-200,200) if n*(n+1)*(n+2)==999900])
r=[]
for a,b,c,d in itertools.permutations([2,3,4,5,8,9],4):
    x=700+10*a+d; y=10*b+a
    p1=x*a; p2=x*b*10; t=x*y
    if p1==1100*b+b and p2==10000+1000*d+600+10*c and t==16000+1100*c+b: r.append((a,b,c,d,a*a-b*d))
print('crypt',r)
tm=lambda N:[bin(i).count('1')%2 for i in range(N)]
s4=tm(4); s8=tm(8); s16=tm(16)
sg=lambda s:''.join('+-'[x] for x in s)
print('signs',sg(s4),sg(s8),sg(s16))
print('ok', all(sum((-1)**s4[i]*(n+i) for i in range(4))==0 for n in range(-20,20)),
      all(sum((-1)**s8[i]*(n+i)**2 for i in range(8))==0 for n in range(-20,20)),
      all(sum((-1)**s16[i]*(n+i)**3 for i in range(16))==0 for n in range(-20,20)))
print('sum',10**9*(10**9+1)//2)
# coin rolling around ring of 6 coins (hexagon of radius 2), unit radius
C=[(2*math.cos(k*math.pi/3),2*math.sin(k*math.pi/3)) for k in range(6)]
# rolling coin center at distance 2 from current coin center; double-contact points between neighbors outside
tot=0
for k in range(6):
    a=C[k]; b=C[(k+1)%6]; mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; h=math.sqrt(4-1)  # |ab|=2, dist from mid = sqrt(4-1)
    nrm=math.hypot(mx,my); P=(mx+h*mx/nrm,my+h*my/nrm)
    # angle at b between this point and next double point
    c2=C[(k+2)%6]; mx2,my2=(b[0]+c2[0])/2,(b[1]+c2[1])/2; n2=math.hypot(mx2,my2); Q=(mx2+h*mx2/n2,my2+h*my2/n2)
    ang=abs(math.atan2(Q[1]-b[1],Q[0]-b[0])-math.atan2(P[1]-b[1],P[0]-b[0]))
    ang=min(ang,2*math.pi-ang)
    tot+=ang
print('coin rotations',tot*2/(2*math.pi))  # center path radius 2, rotation = path/r /2π
