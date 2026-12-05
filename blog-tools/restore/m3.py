import json,numpy as np
from scipy import ndimage
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
def f(fn):
    try:
        im=Image.open(fn); im.seek(0); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im.convert('RGBA')); im=bg.convert('L')
        im.thumbnail((512,512)); a=np.asarray(im,float); L=ndimage.laplace(a)
        h,w=a.shape; T=[]
        for y in range(0,h-31,32):
            for x in range(0,w-31,32):
                t=a[y:y+32,x:x+32]
                if t.std()<8: continue
                T.append(L[y:y+32,x:x+32].var())
        if not T: return dict(fr=0,med=0,n=0)
        T=np.array(T); return dict(fr=float((T<30).mean()),med=float(np.median(T)),p75=float(np.percentile(T,75)),n=len(T))
    except Exception as e: return None
res=json.load(open('metrics.json')); fns=sorted({r[4]['fn'] for r in res if r[3]=='ok'})
with ProcessPoolExecutor(8) as ex: M=dict(zip(fns,ex.map(f,fns)))
json.dump(M,open('m3.json','w'))
v=sorted((m['p75'],k) for k,m in M.items() if m and m['n'])
print(len(v)); print([round(x) for x,_ in v[::max(1,len(v)//20)]])
from PIL import ImageDraw
S=Image.new('RGB',(6*260,5*200),'white'); d=ImageDraw.Draw(S)
for i,(s,k) in enumerate(v[:30]):
    im=Image.open(k).convert('RGB'); im.thumbnail((250,180)); S.paste(im,((i%6)*260,(i//6)*200+15)); d.text(((i%6)*260+2,(i//6)*200),f'{i} {s:.0f}',fill='red')
S.save('blur30.png')
