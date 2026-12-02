import itertools,random
# 0
a=[1];[a.append(4*a[-1]-2) for _ in range(8)];print('0',a)
# 2 girls: positions in circle (cyclic order), colors
names=['Μ','Π','Β','Φ'];cols=['πράσινο','μπλε','λευκό','ροζ']
sols=set()
for order in itertools.permutations(names):
    for cp in itertools.permutations(cols):
        col=dict(zip(order,cp)); pos={n:i for i,n in enumerate(order)}
        nb=lambda n:{order[(pos[n]-1)%4],order[(pos[n]+1)%4]}
        g=[n for n in names if col[n]=='πράσινο'][0]; b=[n for n in names if col[n]=='μπλε'][0]
        w=[n for n in names if col[n]=='λευκό'][0]; r=[n for n in names if col[n]=='ροζ'][0]
        if g in ('Μ','Π'): continue
        if nb(g)!={b,'Φ'} or b=='Φ': continue
        if nb(w)!={r,'Π'} or r=='Π': continue
        sols.add(tuple(sorted(col.items())))
print('2',sols)
# 4
def valid(c): return all(not(c[i]==c[(i+1)%50]==c[(i+2)%50]) for i in range(50))
vals=set();cnt=0
for _ in range(200000):
    c=[1]*20+[2]*30;random.shuffle(c)
    if valid(c):
        cnt+=1;vals.add(sum(c[i]*c[(i+1)%50]*c[(i+2)%50] for i in range(50)))
print('4',cnt,vals)
# 12
res=[]
for x in range(10,100):
  for y in range(x,100):
    if '4' in str(x)+str(y): continue
    p=str(x*y)
    if p.replace('4','')=='86': res.append((x,y,x*y))
print('12',res)
# 15 7-11
sol=[]
for a in range(1,712):
  for b in range(a,712-a):
    if 711*10**6%(a*b): continue
    for c in range(b,712-a-b):
        d=711-a-b-c
        if d<c: break
        if a*b*c*d==711*10**6: sol.append((a,b,c,d))
print('15',sol)
# 9
u=0.4/80;print('9',u*60,'km/h')
# 16
n=210;print('16',n/2+n/3-4*n/5, (4*n/5)/2, n/2-(4*n/5)/2)
