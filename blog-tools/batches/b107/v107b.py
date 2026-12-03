import itertools
print('5',7*4*5*(6-1)*(3-2))
def pairs(ms,neq):
    sols=set()
    def rec(rem,acc):
        if not rem: sols.add(tuple(sorted(acc)));return
        c=max(rem);r=list(rem);r.remove(c)
        for i in range(len(r)):
            for j in range(i+1,len(r)):
                if r[i]+r[j]==c:
                    r2=r[:];a,b=r[i],r[j];r2.remove(a);r2.remove(b);rec(r2,acc+[(a,b,c)])
    rec(ms,[]);return sols
for k,ms in [(3,[1,1,2,3,4,4,5,5,6,8,9,10]),(10,[1,2,3,4,5,6,8,9,10,11,12,13])]:
    s=pairs(ms,4);print(k,len(s),sorted(s)[:3])
def L(ms,s1,s2,s3):
    out=set()
    for p in set(itertools.permutations(ms)):
        A,B,C,D,E,F,G,H,I,J,K,Lx=p
        if A+B==s1==C-D and E+F==s2==G*H and I+J==s3 and Lx!=0 and K==s3*Lx and A<=B and E<=F and I<=J and G<=H:
            out.add(p)
    return out
for k,ms,s in [(13,[0,1,1,2,2,3,3,4,6,6,7,7],(2,9,7)),(18,[0,1,1,2,2,3,4,5,6,7,8,9],(1,12,3))]:
    o=L(ms,*s);print(k,len(o),sorted(o)[:4])
# cube path
cube=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
nb={c:[d for d in cube if sum(abs(a-b) for a,b in zip(c,d))==1] for c in cube}
found=[0]
def dfs(path,seen):
    if found[0]: return
    if len(path)==27:
        if path[-1]==(1,1,1): found[0]=1
        return
    for n in nb[path[-1]]:
        if n not in seen:
            if n==(1,1,1) and len(path)<26: continue
            seen.add(n);path.append(n);dfs(path,seen);path.pop();seen.discard(n)
dfs([(0,0,0)],{(0,0,0)});print('cube path center last exists:',found[0])
# 1..100 max subset no diff 10
print('max',10*5)
