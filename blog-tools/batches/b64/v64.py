import itertools,random
# 1 tile patterns up to rotation
def rot(g):  # g: tuple of 4 tile orientations at positions TL,TR,BR,BL ; rotate 90 cw: position i->i+1, orientation flips
  return tuple(1-g[(i-1)%4] for i in range(4))
seen=set();cls=0
for g in itertools.product([0,1],repeat=4):
  if g in seen: continue
  cls+=1;h=g
  for _ in range(4): seen.add(h);h=rot(h)
print('1',cls)
# 3 car thief
res=[]
for c in 'ABCD':
  for met,knew,drive in itertools.product([0,1],repeat=3):
    A=[met,c=='B',not knew]; B=[c!='D',None,c!='B']; C=[not met,c!='B',drive]; D=[None,not drive,c=='A']
    D[0]=not B[0]; B[1]=not D[2]
    if sum(A+B+C+D)==6: res.append((c,met,knew,drive))
print('3',res)
# 6
sq={0,1,4,9};tri={0,1,3,6};cube={0,1,8};prime={2,3,5,7}
X=lambda a,b:a!=b
sols=[]
for p in itertools.permutations(range(10)):
  A,B,C,D,E,F,G,H,I,J=p
  if A==0: continue
  if not X(A in sq,A in tri): continue
  if not X(B%2==0,B in cube): continue
  if not X(C in cube,C in tri): continue
  if not X(D%2==1,D in sq): continue
  if not X(E%2==1,E in cube): continue
  if not X(F%2==1,F in tri): continue
  if not X(G%2==1,G in prime): continue
  if not X(H%2==0,H in sq): continue
  if not X(I in sq,I in cube): continue
  if not X(J in prime,J in tri): continue
  if not(A<B and C<D and E<F and G<H and I<J): continue
  if not(A+B+C+D+E<F+G+H+I+J): continue
  sols.append(''.join(map(str,p)))
print('6',sols)
# 7
env=[1,2,4,8,16,32,64,128,256,489]
ok=all(any(sum(s)==n for r in range(1,11) for s in itertools.combinations(env,r)) for n in range(1,1001));print('7',ok,sum(env))
# 8 hats
win=0
for h in itertools.product([0,1],repeat=4):
  speakers=[i for i in range(4) if len({h[j] for j in range(4) if j!=i})==1]
  if speakers:
    i=speakers[0];other=[h[j] for j in range(4) if j!=i][0];guess=1-other
    win+= all((1-[h[j] for j in range(4) if j!=k][0])==h[k] for k in speakers)
  else:
    i=0;seen=[h[j] for j in range(4) if j!=i];guess=min(set(seen),key=seen.count);win+=guess==h[i]
print('8',win,'/16')
# 16 simulate Oh counts
for t in range(300):
  m=random.randint(1,8);n=random.randint(m+1,14)
  tick=[random.randint(1,m) for _ in range(n)]
  vals=set()
  for _ in range(20):
    random.shuffle(tick);occ=set();oh=0
    for s in tick:
      while s in occ: s+=1;oh+=1
      occ.add(s)
    vals.add(oh)
  assert len(vals)==1
print('16 ok')
# 17
primes={2,3,5,7,11};res=[]
for r in range(1,12):
  for f in range(1,12):
    st=[r in primes and f in primes,(r+f)%12==0,(r+f)%2==1,abs(r-f)==3,f>r]
    if st.count(False)==1: res.append((r,f,st.index(False)))
print('17',res)
print('19',2*(3+4-2)+3*(12+3+4))
print('13',4*28//4*0+2, 3*6, 4*28)
