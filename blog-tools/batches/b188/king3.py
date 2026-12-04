# explicit construction for 65 citizens; each step validated: ups > downs, integers >=0, total 66
c=[1]*65; k=1; log=[]
def step(down, up, inc):
    global c,k
    new=c[:]
    for i in down: new[i]=0
    for i in up: new[i]+=inc
    nk=66-sum(new)
    ups=sum(new[i]>c[i] for i in range(65)); dn=sum(new[i]<c[i] for i in range(65))
    assert ups>dn and nk>=0 and all(x>=0 for x in new)
    log.append((ups,dn,k,nk)); c,k=new,nk
def holders(): return [i for i in range(65) if c[i]>0]
def zeros(): return [i for i in range(65) if c[i]==0]
# concentrate: 65 -> 33 -> 17 -> 9 -> 5 -> 3 -> 2 holders
for target in [33,17,9,5,3]:
    h=holders(); up=h[:target]; down=h[target:]
    step(down, up, 1)
h=holders(); step(h[2:], h[:2], 1)   # 3 -> 2 holders: 2 up, 1 down
h=holders(); z=zeros()[:3]; step(h, z, 1)  # final: 2 down to 0, 3 zeros -> 1
print(log); print('king',k,'citizens',sorted(x for x in c if x))
assert k==63
