# deadint.py: εσωτερικοί σύνδεσμοι προς αναρτήσεις που δεν υπάρχουν πια → q/deadint.json
import json,re,glob
from urllib.parse import urlparse
S='/tmp/claude-0/s/436192197584/scratchpad/q/';L=json.load(open(S+'all3.json'));rm={}
for f in glob.glob('removed-posts/*.json'):
    try:p=json.load(open(f))
    except Exception:continue
    if isinstance(p,dict) and p.get('url'):rm[urlparse(p['url']).path]=(p['id'],p['title'])
gone={v[0] for v in rm.values()}-{p['id'] for p in L}|set(open('batches/misc/ar1234_ids.txt').read().split())
live={urlparse(p['u']).path for p in L if p['id'] not in gone};N={}
for f in glob.glob('batches/ar[1-8]/new-content.json'):N.update(json.load(open(f)))
B=[]
for p in L:
    if p['id'] in gone:continue
    c=N[p['id']]['content'] if p['id'] in N else p['c']
    for u in set(re.findall(r'href=["\'](https?://(?:www\.)?eisatopon\.(?:gr|blogspot\.(?:com|gr))/\d{4}/\d\d/[^"\'#?]+\.html)',c)):
        q=urlparse(u).path
        if q not in live:B.append((p['id'],urlparse(p['u']).path,q,rm.get(q,('?','?'))[1][:60]))
print(len(B),'σε',len({b[0] for b in B}),'αναρτήσεις· γνωστές',sum(b[3]!='?' for b in B));json.dump(B,open(S+'deadint.json','w'),ensure_ascii=False)
for b in B[:70]:print(*b)
