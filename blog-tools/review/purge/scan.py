import json,re,sys,concurrent.futures as cf
sys.path.insert(0,'.');import bl
d=json.load(open('review/drafted.json'))
R=[]
for x in d:
    if isinstance(x,dict): R.append((x['batch'],x['id'],x['title'],x['reason']))
    else:
        m=re.match(r'([^ ]+)\s*\((.*)\)\s*$',x[0],re.S)
        R.append((m.group(1),x[1],x[2],m.group(2)) if m else (x[0],x[1],x[2],''))
seen={};R2=[]
for r in R:
    if r[1] in seen: continue
    seen[r[1]]=1;R2.append(r)
def f(r):
    try:
        p=bl.get(r[1]);return r,{'status':p.get('status'),'title':p.get('title'),'labels':p.get('labels',[]),'content':p.get('content',''),'published':p.get('published'),'url':p.get('url')}
    except Exception as e:
        return r,{'status':'GONE' if '404' in str(e) else 'ERR '+str(e)[:80]}
out=[]
with cf.ThreadPoolExecutor(6) as ex:
    for r,s in ex.map(f,R2): out.append({'batch':r[0],'id':r[1],'title':r[2],'reason':r[3],**s})
json.dump(out,open('review/purge/scan.json','w'),ensure_ascii=False)
import collections;print(len(out),collections.Counter(o['status'] for o in out))
