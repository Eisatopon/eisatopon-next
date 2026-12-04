from collections import Counter
# #4 Marina
sol=[]
for L in range(100,999,2):
    R=L+1; s=str(L)+str(R)
    ds=sorted(set(map(int,s)))
    if len(ds)==3 and ds[2]-ds[0]==2 and sorted(Counter(s).values())==[1,2,3] and sum(map(int,s))==25: sol.append((L,R))
print('#4',sol)
# #12 cheque
print('#12',[(e,l) for e in range(100) for l in range(100) if 100*l+e-5==2*(100*e+l)])
# #14
print('#14',0.85*49+0.81*7+0.75*44)
# #15
m=3*50; p=170-15; print('#15',m,p,p-m,(p-m)/m*100)
# #17
print('#17 Alice min',20/12*60,'Men min',20/55*60)
# #19
print('#19',[(h,50-h) for h in range(51) if 4*h+2*(50-h)==130])
