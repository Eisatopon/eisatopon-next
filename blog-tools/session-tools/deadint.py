# deadint.py: εσωτερικοί σύνδεσμοι προς αναρτήσεις που διαγράφηκαν ή πήγαν στο πρόχειρο
import json,os,re
from urllib.parse import urlparse
A='/tmp/claude-0/s/436192197584/scratchpad/audit/';R={p['id']:p for p in json.load(open(A+'rev.json'))}
for f in('geo','gri'):R.update({k:v for k,v in json.load(open(A+f+'/live.json')).items() if v.get('content')})
G={}
for f in os.listdir('removed-posts'):
    if f.endswith('.json'):
        try:p=json.load(open('removed-posts/'+f));u=p.get('url')
        except Exception:continue
        if isinstance(p,dict) and u:G[urlparse(u).path]=(p['id'],p['title'])
ids={v[0] for v in G.values()};O=[]
for i,p in R.items():
    if i in ids: continue
    for u in set(re.findall(r'href="(https?://(?:www\.)?eisatopon\.(?:gr|blogspot\.[a-z.]+)/[^"]*)"',p['content'])):
        q=urlparse(u).path
        if q in G:O.append((i,p['title'],u,G[q]))
json.dump(O,open(A+'deadint.json','w'),ensure_ascii=False);print(len(G),len(O))
for o in O[:60]:print(o[0],o[1][:60],'→',o[2][-60:],o[3][1][:60])
