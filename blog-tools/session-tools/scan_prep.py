import json,re,html,os,collections
S=os.environ['S']; P=json.load(open(S+'/q/all14.json'))
P=P if isinstance(P,list) else list(P.values())
import glob
done=set()
for b in ('ak1','ak2','ak3'):
    for f in glob.glob(f'batches/{b}/*.json'):
        done|=set(re.findall(r'\b\d{15,20}\b',open(f).read()))
R=[p for p in P if 'eis-meta' not in p['c'] and 'eis-v2' not in p['c'] and 'Πνευματικοί Λόγοι' not in p['l'] and p['id'] not in done]
imgs=collections.defaultdict(set); links=collections.defaultdict(set); empty=[]
for p in R:
    c=html.unescape(p['c'])
    for u in re.findall(r'<img[^>]*?\ssrc=["\']([^"\']+)',c): imgs['https:'+u if u.startswith('//') else u].add(p['id'])
    for u in re.findall(r'<(?:iframe|embed)[^>]*?\ssrc=["\']([^"\']+)',c): links['https:'+u if u.startswith('//') else u].add(p['id'])
    for u in re.findall(r'<a[^>]*?\shref=["\']([^"\']+)',c):
        if u.startswith('http') and not re.search(r'(blogger\.googleusercontent|bp\.blogspot|eisatopon\.(gr|blogspot))',u): links[u].add(p['id'])
    t=re.sub(r'<(script|style).*?</\1>','',c,flags=re.S); t=re.sub(r'<[^>]+>|\s+',' ',t).strip()
    if len(t)<15 and not re.search('<img|<iframe|<embed|<video|<object',c): empty.append(p['id'])
json.dump([p['id'] for p in R],open(S+'/scan/ids.json','w'))
json.dump({k:sorted(v) for k,v in imgs.items()},open(S+'/scan/imgs.json','w'))
json.dump({k:sorted(v) for k,v in links.items()},open(S+'/scan/links.json','w'))
json.dump(empty,open(S+'/scan/empty.json','w'))
from urllib.parse import urlsplit
def host(u):
    try:return urlsplit(u).netloc
    except: return '?'
print(len(P),len(R),'imgs',len(imgs),'links',len(links),'empty',len(empty))
print(collections.Counter(host(u) for u in imgs).most_common(12)); print(collections.Counter(host(u) for u in links).most_common(25))
