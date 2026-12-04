import itertools, datetime, math
from fractions import Fraction as F
print('gardens',[(a,F(a,3),a+8) for a in range(1,100) if 4*a==2*(F(a,3)+a+8)])
print('brick',[b for b in range(1,10) if b==1+F(b,2)])
print('chess',sum(k*k for k in range(1,9)))
res=set()
for y in range(1901,2100):
    for m in range(1,13):
        d=datetime.date(y,m,1); days=[(d+datetime.timedelta(i)) for i in range(40) if (d+datetime.timedelta(i)).month==m]
        if sum(x.weekday()==6 for x in days)==5 and sum(x.weekday()==0 for x in days)==4 and datetime.date(y,m,13).weekday()==4:
            res.add((m,datetime.date(y,1,1).strftime('%A'),datetime.date(y+1,1,1).strftime('%A')))
print('5sun',res)
print('raf',[(a,d) for d in range(2,200) for k in range(2,200) for a in [d*k] if 2*a*d==216])
print('rect',[(2*x,5*x,F(2*x+18,5*x+18)) for x in range(1,100) if 7*(2*x+9)==3*(5*x+9)])
print('pm',sum(range(1,11))%2, [c for c in itertools.product((1,-1),repeat=11) if sum(s*v for s,v in zip(c,range(1,12)))==0][:1])
sols=[]
for ds in itertools.combinations(range(1,10),3):
    if 3 not in ds: continue
    nums=[int(''.join(map(str,p))) for p in itertools.permutations(ds)]
    found=False
    for perm in itertools.permutations(nums):
        p=[(perm[0],perm[1]),(perm[2],perm[3]),(perm[4],perm[5])]
        dd=[abs(a-b) for a,b in p]
        if 1<=dd[0]<=9 and 10<=dd[1]<=99 and 100<=dd[2]<=999 and dd[2]%5==0: found=True;break
    if found: sols.append(ds)
print('3dig',sols)
print('meadow',[(1260//60*k,1260//45*k,1260//35*k) for k in range(1,5) if (1260//60+1260//45+1260//35)*k<100])
print('village',[(F(a+30,4),a-196) for a in range(196,2000) if F(a+30,4)==a-196+10])
print('axis',[(a,b) for a in range(1,100) for b in range(a+1,100) if (b-1)**2-(a-1)**2==39])
# 99 rods
tr=[(a,b,c) for c in range(1,100) for b in range(1,c) for a in range(1,b) if a*a+b*b==c*c]
tr.sort(key=lambda t:-t[0]*t[1])
best=[0,None]
def dfs(i,used,area,chosen):
    if area>best[0]: best[0]=area;best[1]=list(chosen)
    if i==len(tr): return
    # bound
    rem=sum(t[0]*t[1]/2 for t in tr[i:] if not (set(t)&used))
    if area+rem<=best[0]: return
    t=tr[i]
    if not set(t)&used:
        chosen.append(t); dfs(i+1,used|set(t),area+t[0]*t[1]/2,chosen); chosen.pop()
    dfs(i+1,used,area,chosen)
dfs(0,set(),0,[])
print('rods',len(tr),best)
