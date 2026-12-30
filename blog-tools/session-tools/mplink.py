"""mplink.py: έλεγχος όλων των συνδέσμων των mp1–mp3 → S/q/mplink.json"""
import json,re,html,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor as T
S='/tmp/claude-0/s/436192197584/scratchpad/';W={}
for b in(1,2,3):
    for k,i in enumerate(open(f'batches/mp{b}/ids.txt').read().split()):
        c=json.load(open(f'batches/mp{b}/{i}.json'))['content']
        for u in dict.fromkeys(re.findall(r'(?:href|<iframe[^>]*?src|<embed[^>]*?src|data)=["\']([^"\']+)',c)):
            u=html.unescape(u);u='https:'+u if u.startswith('//') else u
            if u.startswith('http') and not re.search('googleusercontent|bp.blogspot|eisatopon',u):W.setdefault(u,[]).append(f'mp{b}#{k}')
def g(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u,safe=":/?&=%#,+~;@!$'()*"),headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=12);d=r.read(150000)
        t=re.search(rb'<title[^>]*>(.*?)</title>',d,re.S|re.I)
        return u,r.status,r.headers.get('content-type','')[:30],r.url,(html.unescape(t.group(1).decode('utf8','replace')).strip()[:90] if t else d[:8].decode('latin1'))
    except Exception as e:return u,getattr(e,'code',0),'',getattr(e,'url','') or '',str(e)[:80]
with T(32) as t:R=list(t.map(g,W))
json.dump([list(r)+[W[r[0]]] for r in R],open(S+'q/mplink.json','w'),ensure_ascii=False)
from collections import Counter
print(len(R),Counter((urllib.parse.urlparse(r[0]).netloc,r[1],r[4][:40]) for r in R).most_common(45))
