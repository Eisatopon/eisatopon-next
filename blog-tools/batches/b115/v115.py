import itertools, math, datetime
from fractions import Fraction as F
# 1A: 9 of 20-gon vertices -> isosceles triangle exists
def iso(a,b,c):
    def d(x,y): t=abs(x-y)%20; return min(t,20-t)
    s=[d(a,b),d(b,c),d(a,c)]; return len(set(s))<3
print('1A',all(any(iso(*t) for t in itertools.combinations(S,3)) for S in itertools.combinations(range(20),9)))
print('1A 8 suffices?',all(any(iso(*t) for t in itertools.combinations(S,3)) for S in itertools.combinations(range(20),8)))
# 1C runners
for s in itertools.permutations((1,2,3)):  # s[i]= start position of runner i+1
    for f in itertools.permutations((1,2,3)):
        if any(s[i]==i+1 or f[i]==i+1 for i in range(3)): continue
        r=s.index(1)
        if f[r]!=3: continue
        print('1C start',s,'finish',f,'first starter',r+1,'second finisher',f.index(2)+1)
# 5
c={5:0,6:0}
for y in range(2001,2401):
    w=datetime.date(y,1,1).weekday(); 
    if w in c: c[w]+=1
print('5 Sat',c[5],'Sun',c[6])
# 7 coins triangle side 5 rows 1..5
pts=[(r,i) for r in range(5) for i in range(r+1)]
def xy(p): r,i=p; return (i-r/2, r*math.sqrt(3)/2)
tri=[]
for a,b,cc in itertools.combinations(pts,3):
    A,B,C=xy(a),xy(b),xy(cc)
    d=lambda P,Q:(P[0]-Q[0])**2+(P[1]-Q[1])**2
    x,y,z=d(A,B),d(B,C),d(A,C)
    if abs(x-y)<1e-9 and abs(y-z)<1e-9: tri.append((pts.index(a),pts.index(b),pts.index(cc)))
ok=all(any(m>>a&1==m>>b&1==m>>cc&1 for a,b,cc in tri) for m in range(1<<15))
print('7 triangles',len(tri),'always mono',ok)
# 8 diamond paths
rows=[1,2,3,4,5,6,7,8,9,8,7,6,5,4,3,2,1]
cnt=[1]
for r in range(1,len(rows)):
    n=rows[r];prev=cnt
    if rows[r]>rows[r-1]: cnt=[(prev[j-1] if j-1>=0 else 0)+(prev[j] if j<len(prev) else 0) for j in range(n)]
    else: cnt=[prev[j]+prev[j+1] for j in range(n)]
print('8',cnt,math.comb(16,8))
# 9
s=sum(math.factorial(100)//math.factorial(100-k) for k in range(1,101))
e=sum(F(1,math.factorial(k)) for k in range(0,200))
print('9 match floor(e*100!)-1:', s==math.floor(e*math.factorial(100))-1, len(str(s)))
# 10
print('10 always even',all(math.prod(a-b for a,b in zip(range(1,10),p))%2==0 for p in itertools.permutations(range(1,10))))
# 11
print('11',[math.comb(n,4) for n in (5,6)])
# 13
sols=[]
evens=[2]*3+[4]*3+[6]*3+[8]*3
for p in set(itertools.permutations(evens)):
    cols=[p[0:3],p[3:6],p[6:9],p[9:12]]
    if all(top+sum(c)==19 for top,c in zip((1,3,5,7),cols)): sols.append(tuple(tuple(sorted(c)) for c in cols))
print('13',sorted(set(sols))[:5],len(set(sols)))
# 15
x=F(0)
for _ in range(3): x=(x+10)/2
print('15 reverse',x)
# 16
def a(n): return (n+1)//2 if n%2 else a(n//2)
print('16',[a(n) for n in range(1,45)])
# 18
print('18',[(q,e,d) for q,e,d in itertools.permutations(range(10),3) if q and 100*q+10*e+d==(q+e+d)*q*e*d])
# 19
p=F(1)
for k in range(1,101): p*=1+F(1,k)
print('19',p-1)
# 14 count
segs={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
flip={'a':'d','d':'a','b':'c','c':'b','f':'e','e':'f','g':'g'}
same=[d for d,s in segs.items() if set(flip[x] for x in s)==set(s)]
times=[f'{h:02d}:{m:02d}' for h in range(24) for m in range(60) if all(ch in same for ch in f'{h:02d}{m:02d}')]
print('14 same digits',same,len(times),times[:12])
