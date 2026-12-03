import itertools, math
r3=math.sqrt(3)/2
P={'T':(0,1),'UR':(r3,.5),'LR':(r3,-.5),'B':(0,-1),'LL':(-r3,-.5),'UL':(-r3,.5)}
names=['T','UR','LR','B','LL','UL']
segs=[(P[names[i]],P[names[(i+1)%6]]) for i in range(6)]
segs+=[(P['T'],P['LL']),(P['T'],P['LR']),(P['UL'],P['LR']),(P['UR'],P['LL']),(P['LL'],P['LR']),(P['T'],P['B'])]
def inter(s,t):
    (x1,y1),(x2,y2)=s;(x3,y3),(x4,y4)=t
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    if abs(d)<1e-12: return None
    a=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    b=-((x1-x2)*(y1-y3)-(y1-y2)*(x1-x3))/d
    if -1e-9<=a<=1+1e-9 and -1e-9<=b<=1+1e-9: return (round(x1+a*(x2-x1),6),round(y1+a*(y2-y1),6))
    return None
n=0;seen=set()
for a,b,c in itertools.combinations(segs,3):
    p,q,r=inter(a,b),inter(b,c),inter(a,c)
    if None in (p,q,r) or len({p,q,r})<3: continue
    # non-collinear
    if abs((q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]))<1e-9: continue
    key=frozenset((p,q,r))
    if key in seen: continue
    seen.add(key);n+=1
print('1 triangles',n)
# 19 shoelace
def area(v): return abs(sum(v[i][0]*v[(i+1)%len(v)][1]-v[(i+1)%len(v)][0]*v[i][1] for i in range(len(v))))/2
print('19',area([(0,0),(10,0),(7,7),(5,12),(3,7)]),area([(0,0),(10,0),(8,5),(5,12),(2,5)]))
# 2 mouse
pos=list(range(1,13));order=[];i=0
order.append(pos.pop(0)) # eats 1
# then moves clockwise eating every second remaining: skip one, eat next
i=0
while pos:
    i=(i+1)%len(pos);order.append(pos.pop(i))
print('2',order)
# 6 KRONA
L='КРОНАФ'
for p in itertools.permutations(range(10),6):
    m=dict(zip(L,p))
    if m['К']==0 or m['Ф']==0: continue
    a=int(''.join(str(m[c]) for c in 'КРОНА'));f=int(''.join(str(m[c]) for c in 'ФРАНК'))
    if 3*a==f: print('6',a,f,m)
# 14 long division
for q in range(100,1000):
    for a in range(1,10):
        if not 1000<=a*q<=9999: continue
        if not 100<=8*q<=999: continue
        for c in range(1,10):
            if not 1000<=c*q<=9999: continue
            D=(a*100+80+c)*q
            if not 100000<=D<=999999: continue
            s=str(D);f4=int(s[:4]);r1=f4-a*q
            if r1<0 or r1>=q: continue
            t2=r1*10+int(s[4])
            if not 100<=t2<=999: continue
            r2=t2-8*q
            if r2<0 or r2>=q: continue
            t3=r2*10+int(s[5])
            if not 1000<=t3<=9999: continue
            if t3==c*q: print('14',D,q,a*100+80+c)
# 4 triangle grid count for n rows
def tri(n): return sum((n-k+1)*(n-k+2)//2 for k in range(1,n+1))+sum((n-2*k+1)*(n-2*k+2)//2 for k in range(1,n//2+1))
print('4',[(n,tri(n)) for n in range(1,13)])
