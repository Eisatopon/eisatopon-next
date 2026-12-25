"""sepall.py scan|apply : βρίσκει και διορθώνει σε όλο το ιστολόγιο κείμενο 2+ κομματιών (ή με τύπους) μέσα σε .separator. Ποτέ «Πνευματικοί Λόγοι»."""
import sys,json,re,time
sys.path[:0]=['.','session-tools'];import bl
from sepfix import bad,fix
from concurrent.futures import ThreadPoolExecutor as E
P='batches/sep1/before.json'
U='https://www.googleapis.com/blogger/v3/blogs/7136655045781905113/posts?maxResults=100&fetchBodies=true&status=live&view=ADMIN&fields=nextPageToken,items(id,title,url,labels,content)'
def txt(c): return re.sub(r'\s+','',re.sub(r'<[^>]+>','',c))
def f(r):
    o=[];tok='';n=0
    while True:
        d=None
        for t in range(6):
            try: d=bl._req(U+f'&startDate={r[0]}&endDate={r[1]}'+(f'&pageToken={tok}' if tok else ''),'GET',None);break
            except Exception as e:
                if '401' in str(e): raise
                time.sleep(2*(t+1))
        assert d is not None,r
        for p in d.get('items',[]):
            n+=1
            if 'Πνευματικοί Λόγοι' in p.get('labels',[]): continue
            c=p['content'];b=bad(c)
            if any(x[2]>=2 for x in b):o.append(p)
        tok=d.get('nextPageToken')
        if not tok: return n,o
if sys.argv[1]=='scan':
    R=[(f'{y}-{m:02d}-01T00:00:00Z',f'{y+(m==12)}-{m%12+1:02d}-01T00:00:00Z') for y in range(2008,2027) for m in range(1,13)]
    r=list(E(12).map(f,R));L=[x for a,b in r for x in b];print('posts',sum(a for a,b in r),'flagged',len(L));json.dump(L,open(P,'w'),ensure_ascii=False)
else:
    L=json.load(open(P));bak=[]
    def g(p):
        c=p['content'];n=c
        for pos,tag,k,_ in sorted(bad(c),reverse=True):
            if k<2: continue
            t2=re.sub(r'''\s*class=(["'])separator\1''','',tag)
            assert n[pos:pos+len(tag)]==tag or 'data:' in tag,p['id'];n=n[:pos]+t2+n[pos+len(tag):]
        if n==c: return 'same',p['id']
        assert txt(n)==txt(c) and re.findall('<img',n)==re.findall('<img',c)
        for t in range(5):
            try:
                q=bl.get(p['id'])
                if q['content']!=c: return 'changed',p['id']
                bl.patch(p['id'],{'content':n});return 'ok',p['id']
            except RuntimeError as e:
                if '401' in str(e): return '401',p['id']
                time.sleep(3*(t+1))
        return 'fail',p['id']
    r=list(E(6).map(g,L));import collections;print(collections.Counter(x[0] for x in r),[x for x in r if x[0] not in('ok',)][:10]);json.dump(r,open('batches/sep1/result.json','w'))
