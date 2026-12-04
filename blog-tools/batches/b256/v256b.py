exec(open('v256.py').read().split('# 5 clock')[0].split("tot=area(V)")[0])
tot=area(V)
def half(R,a,b,ref):
    s=(b[0]-a[0])*(ref[1]-a[1])-(b[1]-a[1])*(ref[0]-a[0])
    return clip(R,a,b) if s>0 else clip(R,b,a)
def strip(c1,c2):
    a1,b1=P[c1[0]],P[c1[1]];a2,b2=P[c2[0]],P[c2[1]]
    R=half(V[:],a1,b1,a2 if abs((b1[0]-a1[0])*(a2[1]-a1[1])-(b1[1]-a1[1])*(a2[0]-a1[0]))>1e-9 else b2)
    R=half(R,a2,b2,a1 if abs((b2[0]-a2[0])*(a1[1]-a2[1])-(b2[1]-a2[1])*(a1[0]-a2[0]))>1e-9 else b1)
    return area(R)/tot
for c in (('RE','TC'),('RE','SD'),('AL','BK'),('LQ','MR'),('KF','JE'),('LR','MQ'),('LQ','MP')): print(c,strip(*c))
print('MR,LQ parallel?',P['M'],P['R'],P['L'],P['Q'])
print('KE,JF',strip('KE','JF'))
