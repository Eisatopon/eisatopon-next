from itertools import permutations,product
import math
# 5 (bounds: count of 0 <=3 since only values 10 contain 0; others <=5 — total digits<=~22) self-referential: sentence i contains digit i once plus count c_i written in decimal
sols=[]
for c in product(range(1,4),range(1,13),*[range(1,6)]*8):
    cnt=[1]*10
    for x in c:
        for ch in str(x): cnt[int(ch)]+=1
    if list(c)==cnt: sols.append(c)
print('5',sols)
print('6',sum('2' in str(n) for n in range(1001,4000)))
# 8: legs=2heads+14 -> cows
print('8',{(h,c) for h in range(0,10) for c in range(0,20) if 2*h+4*c==2*(h+c)+14})
print('9',1200*5//30//4)
print('10',48*10/32,'dir: A cw,B ccw,C cw,D ccw,E cw')
print('11',{b+d for a,b,c,d,e in product(range(10),repeat=5) if e!=0 and a+b==c and c+d==10*e+a})
def crypt(a,b,c):
    L=sorted(set(a+b+c));S=[]
    for p in permutations(range(10),len(L)):
        m=dict(zip(L,p))
        if any(m[w[0]]==0 for w in (a,b,c)):continue
        v=lambda w:int(''.join(str(m[x]) for x in w))
        if v(a)+v(b)==v(c):S.append((v(a),v(b),v(c)))
    return S
print('14',crypt('ELBOW','WOOL','WORLD'))
print('19',math.sqrt(25+49-2*35*math.cos(2*math.pi/3)))
