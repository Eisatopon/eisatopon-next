import sys,json,re,time
sys.path[:0]=['.','session-tools']
import bl
from sepfix import bad
from concurrent.futures import ThreadPoolExecutor as E
B='https://www.googleapis.com/blogger/v3/blogs/7136655045781905113/posts?maxResults=100&fetchBodies=true&status=live&fields=nextPageToken,items(id,title,url,content)'
R=[(f'{y}-{m:02d}-01T00:00:00Z',f'{y+(m==12)}-{m%12+1:02d}-01T00:00:00Z') for y in range(2008,2027) for m in range(1,13)]
def f(r):
    n=0;o=[];tok=''
    while True:
        for t in range(5):
            try: d=bl._req(B+f'&startDate={r[0]}&endDate={r[1]}'+(f'&pageToken={tok}' if tok else ''));break
            except Exception as e: time.sleep(3*(t+1));d=None
        if d is None: o.append(('ERR',r[0],0,0));break
        for p in d.get('items',[]):
            n+=1
            try: b=bad(p['content'])
            except Exception as e: b=[];o.append((p['id'],'PARSE',0,0))
            if b: o.append((p['id'],p['title'],max(x[2] for x in b),max(x[3] for x in b)))
        tok=d.get('nextPageToken')
        if not tok: break
    return n,o
r=list(E(14).map(f,R));L=[x for a,b in r for x in b];print('posts',sum(a for a,b in r),'flagged',len(L),'err',[x for x in L if x[0]=='ERR' or x[1]=='PARSE'][:5]);json.dump(L,open('/tmp/claude-0/s/436192197584/scratchpad/sep.json','w'),ensure_ascii=False)
