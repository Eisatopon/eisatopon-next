import itertools,math
exec(open('v127.py').read().split("P={")[0])
# all solutions SEND+MORE+GOLD=MONEY
L=sorted(set('SENDMOREGOLDMONEY'));S=[]
for p in itertools.permutations(range(10),len(L)):
    m=dict(zip(L,p))
    if 0 in (m['S'],m['M'],m['G']): continue
    if val('SEND',m)+val('MORE',m)+val('GOLD',m)==val('MONEY',m): S.append(val('MONEY',m))
print('0',len(S),min(S) if S else None,sorted(set(S))[:5])
h={'0':1,'4':1,'6':1,'9':1,'8':2}
print('2',[(i,2*sum(h.get(c,0) for c in str(i))) for i in range(1,11)])
s=57;seq=[s]
for _ in range(9): s+=s%10;seq.append(s)
print('4',seq)
print('13',[x for x in (232,234,235,240,256) if (x-33)%23==0 and x>33])
print('14',sum(1 for n in range(100,1000) if str(n)[0]>str(n)[1]>str(n)[2]))
print('17',1-0.5**2)
print('18',next(n for n in range(1,500) if 1-0.94**n>=0.99))
r=[]
for q in range(2,50):
    t=1
    for k in range(1,8):
        t+=q**k
        if k>=2 and math.isqrt(t)**2==t: r.append((q,k+1,t))
print('10',r)
# 5 clock HH:MM:SS MM/DD all 10 digits
import datetime
days=[31,29,31,30,31,30,31,31,30,31,30,31]
cands=[]
for mo in range(1,13):
    for d in range(1,days[mo-1]+1):
        dd=f'{mo:02d}{d:02d}'
        if len(set(dd))<4: continue
        for hh in range(24):
            for mm in range(60):
                for ss in range(60):
                    s=f'{hh:02d}{mm:02d}{ss:02d}'+dd
                    if len(set(s))==10: cands.append((mo,d,hh,mm,ss))
print('5',cands[0],cands[-1],len(cands))
