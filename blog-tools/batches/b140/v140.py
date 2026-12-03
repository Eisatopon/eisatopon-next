import itertools,math
from fractions import Fraction as F
S=set()
for p in itertools.permutations(range(1,10)):
    a,b,c,d,e,f,g,h,i=p
    if F(a,10*b+c)+F(d,10*e+f)+F(g,10*h+i)==1: S.add(tuple(sorted([(a,10*b+c),(d,10*e+f),(g,10*h+i)])))
print('0',S)
c=0
for s in itertools.combinations(range(1,110),5):
    ss=set(s)
    if all((x-1 in ss) or (x+1 in ss) for x in s): c+=1
print('2',c)
n=10**9;z=0;k=5
while k<=n: z+=n//k;k*=5
print('3',z)
for name,f in [('main',lambda A,B:F(10*A+B+1,2)==10*B+A),('a',lambda A,B:F(10*A+B-2,2)==10*B+A),('b',lambda A,B:F(10*A+B-10,2)==10*B+A)]:
    print('7',name,[10*A+B for A in range(1,10) for B in range(0,10) if f(A,B)])
# 6 venn: regions a(only1) b(only2) c(only3) ab ac bc abc
cnt=0;ex=None
for p in itertools.permutations(range(1,8)):
    a,b,c,ab,ac,bc,abc=p
    s1=a+ab+ac+abc;s2=b+ab+bc+abc;s3=c+ac+bc+abc
    if s1==s2==s3: cnt+=1;ex=ex or p
print('6',cnt,ex)
# 9 zorro: a,b,c / c,d,e / e,f,g
cnt=0;ex=None
for p in itertools.permutations(range(1,8)):
    a,b,c,d,e,f,g=p
    if a+b+c==c+d+e==e+f+g: cnt+=1;ex=ex or p
print('9',cnt,ex)
# 10 triangle: side TR,m1,m2,BL ; BL,b1,BR ; TR,r1,BR
cnt=0;ex=None
for p in itertools.permutations(range(1,8)):
    TR,m1,m2,BL,b1,BR,r1=p
    if TR+m1+m2+BL==BL+b1+BR==TR+r1+BR: cnt+=1;ex=ex or p
print('10',cnt,ex)
# 14
ds=[]
for p in itertools.product(range(10),repeat=1): pass
def selfdesc():
    res=[]
    def rec(pos,cur,s):
        if pos==10:
            if all(cur.count(i)==cur[i] for i in range(10)): res.append(''.join(map(str,cur)))
            return
        for d in range(0,11-s):
            if d>9: break
            if pos==0 and d==0: continue
            rec(pos+1,cur+[d],s+d)
    rec(0,[],0);return res
print('14a',selfdesc())
best=min(int(''.join(p)) for p in itertools.permutations('0123456789') if p[0]!='0' and int(''.join(p))%2520==0)
print('14b',best)
poly=[]
def rec(s,used):
    if len(s)==10: poly.append(s);return
    for d in '0123456789':
        if d in used or (not s and d=='0'): continue
        t=s+d
        if int(t)%len(t)==0: rec(t,used|{d})
rec('',set());print('14c',poly)
# 18: blue=19, triples of remaining odd 1..17 summing 27
odds=[1,3,5,7,9,11,13,15,17]
parts=[]
for t1 in itertools.combinations(odds,3):
    if sum(t1)!=27: continue
    r=[x for x in odds if x not in t1]
    for t2 in itertools.combinations(r,3):
        if sum(t2)==27: parts.append((t1,t2,tuple(x for x in r if x not in t2)))
print('18',len(parts),parts[:2])
