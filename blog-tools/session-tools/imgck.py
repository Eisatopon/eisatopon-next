import json,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
b=sys.argv[1];N=json.load(open(b+'/new-content.json'));o=open(b+'/ids.txt').read().split();L=[]
for k,p in enumerate(o):
    if p in N:
        c=N[p]['content']
        L+=[(k,u) for u in re.findall(r'<img[^>]*src="(http[^"]+)"',c)]
        if 'mathbb{R}' in c or 'latexrender' in c or 'codecogs' in c:print('R/latex',k,re.findall(r'.{30}mathbb\{R\}',c)[:4])
f=lambda x:(x,subprocess.run(['curl','-sL','-m','25','-A','eisatopon-image-research/1.0','-o','/dev/null','-w','%{http_code} %{content_type}',x[1].replace('&amp;','&')],capture_output=True,text=True).stdout)
with ThreadPoolExecutor(8) as e:
    for x,r in e.map(f,L):
        if not (r.startswith('200') and 'image' in r):print('IMG',x[0],x[1][:110],r)
