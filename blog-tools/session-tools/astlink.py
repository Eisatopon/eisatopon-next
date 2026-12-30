"""astlink.py: έλεγχος όλων των συνδέσμων των ast1–ast3 → S/q/astlink.json"""
import json,re,html,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor as T
S='/tmp/claude-0/s/436192197584/scratchpad/';W={}
for b in(1,2,3):
    for k,i in enumerate(open(f'batches/ast{b}/ids.txt').read().split()):
        c=json.load(open(f'batches/ast{b}/{i}.json'))['content']
        for u in dict.fromkeys(re.findall(r'(?:href|<iframe[^>]*?src|<embed[^>]*?src|data)=["\']([^"\']+)',c)):
            u=html.unescape(u);u='https:'+u if u.startswith('//') else u
            if u.startswith('http') and not re.search('googleusercontent|bp.blogspot|eisatopon',u):W.setdefault(u,[]).append(f'ast{b}#{k}')
import subprocess,hashlib,os
os.makedirs(S+'q/astl',exist_ok=True)
def g(u):
    f=S+'q/astl/'+hashlib.md5(u.encode()).hexdigest()
    if os.path.exists(f+'.json'):return json.load(open(f+'.json'))
    q=urllib.parse.quote(u,safe=":/?&=%#,+~;@!$'()*")
    o=subprocess.run(['curl','-sL','-m','10','--max-redirs','6','-r','0-200000','-A','eisatopon-image-research/1.0','-o',f,'-w','%{http_code}\t%{content_type}\t%{url_effective}\t%{exitcode}',q],capture_output=True,text=True).stdout.split('\t')
    d=open(f,'rb').read() if os.path.exists(f) else b''
    t=re.search(rb'<title[^>]*>(.*?)</title>',d,re.S|re.I);m=re.search(rb'og:title" content="([^"]*)',d)
    h=(m or t);h=html.unescape(h.group(1).decode('utf8','replace')).strip()[:90] if h else d[:8].decode('latin1')
    r=[u,int(o[0]),o[1][:30],o[2],h if o[3]=='0' or d else 'exit '+o[3]];json.dump(r,open(f+'.json','w'));return r
with T(24) as t:R=list(t.map(g,W))
json.dump([list(r)+[W[r[0]]] for r in R],open(S+'q/astlink.json','w'),ensure_ascii=False)
from collections import Counter
print(len(R),Counter((urllib.parse.urlparse(r[0]).netloc,r[1],r[4][:40]) for r in R).most_common(45))
