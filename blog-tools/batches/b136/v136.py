from fractions import Fraction as F
import itertools,math
# 1: g(s) model check: verify x=-502,y=1508
x,y=-502,1508;print('1',3*x+y,x+3*y)
print('2',[N for N in range(10**6-60,10**6) if N+sum(map(int,str(N)))==10**6])
print('5',[5,25,61,113,181][-1]+68+16)
# 8
names=['Μαύρου','Κόκκινου','Λευκού'];hair=['μαύρα','κόκκινα','άσπρα']
for perm in itertools.permutations(hair):
    if any(perm[i]==hair[i] for i in range(3)): continue
    for spk in range(3):
        if spk==2: continue  # Sofia answered the speaker
        if perm[spk]!='μαύρα': continue
        print('8',dict(zip(['Έλλη','Νίνα','Σοφία'],perm)),'speaker',spk)
print('9',F(20,100)*F(1,10)+F(18,100)*F(1,3))
s=sum(int('9'*k) for k in range(1,22));print('10',s%1000)
print('12','each eats',F(8,3),'gives',3-F(8,3),5-F(8,3))
cnt=0;tot=0
for p in itertools.permutations(range(5)):
    if p[0]!=0: continue
    tot+=1
    if list(p)==[0,1,2,3,4] or list(p)==[0,4,3,2,1]: cnt+=1
print('13',F(cnt,tot))
print('14',1-F(math.factorial(7),math.factorial(5)*49))
print('15',F(1,2)**3)
print('16',5*math.hypot(12,5))
print('17',[(e,a) for a in range(100) for e in [a+10] if 2*e+4*a==200])
def lr(x,ops):
    v=F(x[0])
    for o,y in zip(ops,x[1:]): v={'+':v+y,'-':v-y,'*':v*y,'/':v/y}[o]
    return v
def pr(x,ops):
    expr=''.join(str(a)+o for a,o in zip(x,list(ops)+['']));return F(eval(expr.replace('/','*1.0/'))).limit_denominator(1000)
for name,ev in (('lr',lr),('prec',pr)):
    S=[]
    for p in itertools.permutations(range(1,10)):
        a,b,c,d,e,f,g,h,i=p
        if ev([a,b,c],'++')==14 and ev([d,e,f],'-*')==8 and ev([g,h,i],'*+')==11 and ev([a,d,g],'+/')==1 and ev([b,e,h],'+-')==8 and ev([c,f,i],'+-')==13: S.append(p)
    print('19',name,len(S),S[:3])
