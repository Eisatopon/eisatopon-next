import datetime,itertools,calendar
from fractions import Fraction as F
# 2 three hands
print('2',[k for k in range(11) if (708*k)%11==0])
# 3
out=[(y,m) for y in range(2011,2017) for m in range(1,13) if calendar.monthrange(y,m)[1]==31 and datetime.date(y,m,1).weekday()==5]
print('3',out)
# 5 calculator: digits 4,5 ; ops - x ; left-to-right and precedence equal
def ev_ltr(nums,ops):
    v=nums[0]
    for o,n in zip(ops,nums[1:]): v=v-n if o=='-' else v*n
    return v
def ev_prec(nums,ops):
    return eval(''.join(str(n)+(o.replace('x','*')) for n,o in zip(nums,list(ops)+[''])))
toks=[int(''.join(p)) for L in (1,2,3) for p in itertools.product('45',repeat=L)]
best={}
for k in range(1,5):
    for nums in itertools.product(toks,repeat=k):
        for ops in itertools.product('-x',repeat=k-1):
            a=ev_ltr(nums,ops);b=ev_prec(nums,ops)
            if a==b and 1<=a<=10:
                e=''.join(str(n)+o for n,o in zip(nums,list(ops)+['']))
                if a not in best or len(e)<len(best[a]): best[a]=e
print('5',dict(sorted(best.items())))
# 6 digits 1..9 in order with ops in {'',+,-,*}
for tgt in (2016,2015,2017):
    res=[]
    for ops in itertools.product(['','+','-','*'],repeat=8):
        e='1'+''.join(o+str(d) for o,d in zip(ops,range(2,10)))
        if eval(e)==tgt: res.append(e)
    one=[e for e in res if all(e.count(c)<=1 for c in '+-*')]
    print('6',tgt,len(res),sorted(res,key=len)[:3],'each op once:',one[:3])
# 14
nums=[7,4,3,1,24,695]
def ex(items):
    if len(items)==1: yield items[0];return
    for i in range(len(items)):
        for j in range(len(items)):
            if i==j: continue
            (a,ea),(b,eb)=items[i],items[j];rest=[items[k] for k in range(len(items)) if k not in (i,j)]
            ops=[(a+b,f'({ea}+{eb})'),(a-b,f'({ea}-{eb})'),(a*b,f'{ea}*{eb}')]+([(a/b,f'{ea}/{eb}')] if b else [])
            for o in ops: yield from ex(rest+[o])
sol=set()
for r in range(2,7):
    for sub in itertools.combinations(nums,r):
        for v,e in ex([(F(n),str(n)) for n in sub]):
            if v==2127: sol.add(e)
print('14',len(sol),sorted(sol,key=len)[:5])
# 11
print('11',1/(F(1,2)+F(1,4)-F(1,3)))
