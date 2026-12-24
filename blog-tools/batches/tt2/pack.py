import json,re,html,os,base64,io,urllib.request,urllib.parse,collections
from concurrent.futures import ThreadPoolExecutor as E
from PIL import Image
D='/tmp/claude-0/s/436192197584/scratchpad/tt/';P=json.load(open(D+'posts.json'))
O=json.load(open(D+'../orig.json'));need=[];rows=[];st=collections.Counter()
for k,p in enumerate(P):
    c=p['content'];d=html.unescape((re.findall(r'data-desc="([^"]*)"',c) or [''])[0])
    t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>|<!--.*?-->','',c,flags=re.S)))).strip()
    ims=re.findall(r'<img[^>]*?src="([^"]+)"',c)
    low=len(t)<70
    if low and ims: need.append((k,ims[0]))
    st[(re.match(r'^\W*([^:]+?)\s*:',p['title']).group(1),'low' if low else 'txt')]+=1
    rows.append((k,p['title'],O.get(p['id'],['',''])[1],d,t[:420],low,len(ims),p.get('labels',[]),p['published'][:4]))
json.dump(rows,open(D+'rows.json','w'),ensure_ascii=False);print(st,'need',len(need))
def dl(x):
    k,u=x
    try:
        if u.startswith('data:'): b=base64.b64decode(u.split(',',1)[1])
        else:
            u=html.unescape(u);u='https:'+u if u.startswith('//') else u
            b=urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u,safe=':/?&=%+,;@~-_.!*()'),headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=20).read()
        i=Image.open(io.BytesIO(b)).convert('RGB');i.thumbnail((700,700));i.save(D+f'img/{k}.jpg',quality=80);return 1
    except Exception as e: return (k,str(e)[:60])
r=list(E(16).map(dl,need));print('ok',r.count(1),[x for x in r if x!=1][:20])
