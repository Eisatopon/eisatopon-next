"""gifslim.py <batch>: κινούμενες εικόνες του Blogger >3 MB → μικρότερη έκδοση (/s480/ ή /s400/) αν είναι <65% του αρχικού· τρέχει στο new-content.json."""
import json,re,sys,subprocess as sp
from concurrent.futures import ThreadPoolExecutor as T
b=sys.argv[1];p=f'batches/{b}/new-content.json';N=json.load(open(p));o=open(f'batches/{b}/ids.txt').read().split()
J=[(o.index(i),i,u) for i,v in N.items() for u in dict.fromkeys(re.findall(r'<img[^>]*?src="(https://blogger[^"]+)"',v['content']))]
def h(u):
    r=sp.run(['curl','-sIL','-m','20','-A','eisatopon-image-research/1.0',u],capture_output=True,text=True).stdout.lower();m=re.findall(r'content-length: (\d+)',r);return int(m[-1]) if m else 0
big=[(j,n) for j,n in zip(J,T(12).map(lambda j:h(j[2]),J)) if n>3e6]
def f(x):
    (k,i,u),n=x
    for z in('s480','s400'):
        v=re.sub(r'/s\d+(?:-[a-z0-9-]+)?/',f'/{z}/',u,count=1);m=h(v)
        if v!=u and 0<m<.65*n and(m<8e6 or z=='s400'):return k,i,u,v,n,m
    return k,i,u,None,n,0
for k,i,u,v,n,m in T(6).map(f,big):
    print(k,round(n/1e6,1),'→',round(m/1e6,1) if v else 'μένει','MB')
    if v:N[i]['content']=N[i]['content'].replace(f'src="{u}"',f'src="{v}"')
json.dump(N,open(p,'w'),ensure_ascii=False,indent=1)
