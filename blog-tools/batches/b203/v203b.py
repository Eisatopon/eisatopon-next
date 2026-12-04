import numpy as np, random, math
from scipy import ndimage
n=500; xs=np.linspace(-1,1,n); X,Y=np.meshgrid(xs,xs); R2=X*X+Y*Y
ann=(R2<1)&(R2>0.25)
best=0;random.seed(5)
for it in range(6000):
    mask=ann.copy()
    for _ in range(3):
        th=random.uniform(0,math.pi); c=random.uniform(-0.9,0.9)
        d=X*math.cos(th)+Y*math.sin(th)-c
        mask&=np.abs(d)>0.006
    lab,k=ndimage.label(mask)
    sizes=np.bincount(lab.ravel())[1:]; k=int((sizes>30).sum())
    if k>best: best=k; print(it,best,flush=True)
print('13 max found',best)
