import itertools, datetime, math
from fractions import Fraction as F
print('sun',[(y,datetime.date(y,12,24).strftime('%A')) for y in range(1900,2100) if y%4!=0 and sum(1 for d in range(365) if (datetime.date(y,1,1)+datetime.timedelta(d)).weekday()==6)==53][:3])
def tilings(W,H,n):
    res=set()
    def rec(grid,cnt,sq):
        # find first empty
        for y in range(H):
            for x in range(W):
                if not grid[y][x]:
                    if cnt==n: return
                    for s in range(1,min(W-x,H-y)+1):
                        if all(not grid[y+j][x+i] for i in range(s) for j in range(s)):
                            for i in range(s):
                                for j in range(s): grid[y+j][x+i]=1
                            rec(grid,cnt+1,sq+[s])
                            for i in range(s):
                                for j in range(s): grid[y+j][x+i]=0
                        else: break
                    return
        if cnt==n: res.add(tuple(sorted(sq)))
    rec([[0]*W for _ in range(H)],0,[])
    return res
print('garden',[(W,H,tilings(W,H,4)) for W in range(1,14) for H in [14-W] if W>=H and tilings(W,H,4)])
print('soup',[F(30*k,20) for k in [F(10,3)]])
print('frac',max(sum(F(a,b) for a,b in zip(p[:3],p[3:])) for p in itertools.permutations(range(1,8),6)))
print('train',(3000-1000)/30*3.6)
r=5; print('pool',math.pi*r*r, 24*18/6, math.pi*r*r<=72)
print('pages',max(n for n in range(1,100) if n*(n+1)//2<2019))
print('years',[y for y in range(2020,10000) if y+int(str(y)[::-1])==11121][:2])
rule=lambda a,b:int(f'{a-b}{a+b}')
print('op',[rule(a,b) for a,b in [(6,4),(9,2),(5,2),(9,8),(10,6),(15,3),(17,4)]])
print('F8',[(f,l) for f in range(1,10) for l in range(10) if f!=l and (10*f+8)*(30+l)==2730])
print('mow',F(9,10)*70+F(1,10)*300)
print('wage',F(567,45),F(567*11,10)/F(45*9,10))
print('juice',45*F(4,5)**2, 45-45*F(4,5)**2)
def fish(N):
    out=[]
    for _ in range(3):
        t=F(N,2)+F(1,2); out.append(t); N-=t
    return out if N==0 and all(x.denominator==1 for x in out) else None
print('fish',[(N,fish(N)) for N in range(1,100) if fish(N)])
print('turtle',[(k,15*k,x,k+x,15*k+x) for k in range(1,13) for x in range(0,100) if 100<15*k<183 and 15*k+x==11*(k+x)])
pal=[]
for a in range(1,10):
  for b in range(10):
    for c in range(10):
      for d in range(10):
        n=int(f'{a}{b}{c}{d}{c}{b}{a}')
        if len({a,b,c,d})==4 and n%45==0 and 2*(a+b+c)+d==45: pal.append(n)
print('pal',pal)
print('towels',(750-160-20)//45)
