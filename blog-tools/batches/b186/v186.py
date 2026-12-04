import itertools, math, datetime
print('house',[(x,y,z) for x in range(100) for y in range(100) for z in range(100) if y+z==35 and x+y==45 and 3*y==x+y+z])
print('chairs',[k for k in range(2,40) if 4*k+3+2*(k-2)==101])
r=[]
for a in range(10):
  for b in range(10):
    for pos in [(1,2),(1,3),(2,3)] if False else []: pass
# insert two digits among 2019 keeping start 2 and end 9: positions between digits
cands=set()
base='2019'
for i in range(1,4):
  for j in range(i,4):
    for a in '0123456789':
      for b in '0123456789':
        s=list(base); s.insert(j,b); s.insert(i,a); n=''.join(s)
        if n[0]=='2' and n[-1]=='9' and len(set(n))==6 and int(n)%3==0 and int(n[:3])%3==0 and int(n[:4])%4==0 and (int(a)+int(b))%2==1:
            cands.add(int(n))
print('2019',sorted(cands), max(cands)-min(cands) if cands else None)
print('markers',[(b,5+b) for b in range(0,5) if 2*(5+b)==7*b])
print('div',[n for n in range(1,1000) if sum(1 for k in range(2,10) if n%k)==1])
seq=[2,7,14,23,34,47,62,79]; print('seq',[b-a for a,b in zip(seq,seq[1:])])
x=20
for _ in range(4): x=12*x-10*22
print('diamond',x)
print('lift',[(a,b,a+b) for a in range(1,100) for b in range(a,100) if a*b==238 and (a+4)*(b+4)==378])
cnt=0
for m in range(1,13):
    for d in range(1,32):
        try: datetime.date(2023,m,d)
        except: continue
        if d!=m and d<=12: cnt+=1
print('anti',cnt)
print('coins',[(dd,290-dd,2*dd+290-dd) for dd in range(291) if 2*dd*3==4*(290-dd)])
print('horse',[x+1 for x in range(36) if x+4*x+1==36])
print('statues',[(f,j,m) for f in range(1,200) for j in range(1,200) for m in [f+j] if f+m==j+34 and m+j==f+72])
