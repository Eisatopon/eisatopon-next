import json,re,html,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict,Counter
from urllib.parse import urlsplit
b=sys.argv[1];B=f'/home/user/eisatopon-next/blog-tools/batches/{b}/'
ids=open(B+'ids.txt').read().split();L={}
for k,p in enumerate(ids):
    c=json.load(open(B+p+'.json'))['content']
    L[k]=sorted({html.unescape(u).strip() for u in re.findall(r'<(?:a|iframe)\b[^>]*?(?:href|src)="(https?://[^"]+)"',c) if not re.search(r'blogger\.googleusercontent|bp\.blogspot|eisatopon\.(gr|blogspot)|mathematica\.gr|facebook\.com|artofproblemsolving|mathjax',u)})
def code(u,t=20):
    r=subprocess.run(['curl','-sL','-o','/dev/null','-A','eisatopon-image-research/1.0','-w','%{http_code} %{url_effective} %{content_type}','--max-time',str(t),u],capture_output=True,text=True).stdout.split(' ')
    c=r[0]
    if c[:1]=='2' and len(r)>1:
        a,b=urlsplit(u),urlsplit(r[1])
        if (a.path.strip('/') or a.query) and not b.path.strip('/') and not b.query: return 'HOM'      # ανακατεύθυνση στην αρχική
        if re.search(r'\.(pdf|docx?|zip|ps)$',a.path,re.I) and 'html' in ' '.join(r[2:]): return 'HTM' # σελίδα αντί για αρχείο
    return c
hosts=defaultdict(list)
for u in {u for v in L.values() for u in v}: hosts[urlsplit(u).netloc].append(u)
R={}
def lane(h):
    bad=0
    for u in hosts[h]:
        if bad>=6 and not any(R[x][0] in '23' for x in hosts[h] if x in R): R[u]='same-as-host '+R[hosts[h][0]];continue
        c=code(u); R[u]=c
        if c[0] not in '23': bad+=1
with ThreadPoolExecutor(12) as ex: list(ex.map(lane,hosts))
home={}
for h in hosts:
    if any(R[u][0] not in '23' for u in hosts[h]): home[h]=code('http://'+h+'/',15)
for k,v in L.items():
    d=[u for u in v if R[u][0] not in '23']
    if d:
        t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',json.load(open(B+ids[k]+'.json'))['content']))).strip()
        print(f'#{k} dead {len(d)}/{len(v)} text {len(t)}',dict(Counter((R[u][-3:],urlsplit(u).netloc,'home '+home[urlsplit(u).netloc]) for u in d)))
