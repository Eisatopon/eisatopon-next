import json,sys,re,os,urllib.parse
sys.path.insert(0,'.'); sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
import bl
from aifix import fix
def listall():
    posts=[];tok=None
    while True:
        u=f'{bl.B}?status=live&fetchBodies=true&maxResults=500&fields=nextPageToken,items(id,title,labels,content,url)'+(f'&pageToken={tok}' if tok else '')
        r=bl.req(u); posts+=r.get('items',[]); tok=r.get('nextPageToken')
        if not tok: return posts
def prompt(c):
    u=re.findall(r'href="(https://chatgpt\.com/\?q=[^"]+)"',c)
    return urllib.parse.unquote(u[0]).split(':\n\n',1)[1].split('\n\nΔώσε μου')[0] if u else None
if __name__=='__main__':
    mode=sys.argv[1]
    posts=listall(); json.dump(posts,open('/tmp/claude-0/sp/live_all.json','w'),ensure_ascii=False)
    todo=[]
    for p in posts:
        if 'Πνευματικοί Λόγοι' in (p.get('labels') or []): continue
        c=p['content']
        if 'chatgpt.com/?q=' not in c: continue
        new,ch=fix(c)
        if not ch: continue
        t=prompt(new)
        if not t or len(t)<15 or 'blog' in t.lower(): print('SKIP',p['id'],repr((t or '')[:60])); continue
        todo.append((p,new,prompt(c),t))
    print('live',len(posts),'to fix',len(todo))
    json.dump([(p['id'],o,t) for p,_,o,t in todo],open('/tmp/claude-0/sp/aifix_plan.json','w'),ensure_ascii=False)
    if mode=='apply':
        bk='/home/user/eisatopon-next/blog-tools/aifix-backup'; os.makedirs(bk,exist_ok=True)
        done=0
        for p,new,_,_ in todo:
            f=f'{bk}/{p["id"]}.json'
            if not os.path.exists(f): json.dump(p,open(f,'w'),ensure_ascii=False)
            r=bl.patch(p['id'],dict(content=new)); done+=1
            assert r.get('status')=='LIVE',(p['id'],r.get('status'))
            if done%50==0: print('patched',done,flush=True)
        print('patched total',done)
