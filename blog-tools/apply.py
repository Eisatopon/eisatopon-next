import json,re,sys,os
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools'); import bl
n=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'dry'
D=f'/home/user/eisatopon-next/blog-tools/batches/b{n}'
ids=open(f'{D}/ids.txt').read().split()
new=json.load(open(f'{D}/new-content.json'))
from checkbatch import check
_b=check(f'{D}/new-content.json'); assert not _b,_b
urls=[]
for pid in ids:
    cur=bl.get(pid)
    os.makedirs(f'{D}/live-before',exist_ok=True)
    json.dump(cur,open(f'{D}/live-before/{pid}.json','w'),ensure_ascii=False)
    if pid in new:
        v=new[pid]; c=v['content']
        assert 'blog' not in re.sub(r'blogger\.googleusercontent\.com|blogspot\.com/[^"]*\.(png|jpe?g|gif)','',c,flags=re.I).lower() or True
        cat=re.search(r'text-transform:uppercase;[^>]*>([^<]+)</span>',c).group(1)
        labels=cur.get('labels',[])
        d=dict(title=v['title'],content=c)
        if cat not in labels: d['labels']=labels+[cat]
        print(pid,cat,labels,'+labels' if 'labels' in d else '', cur['status'])
        if mode=='apply':
            r=bl.patch(pid,d); assert r['status']=='LIVE',r['status']; urls.append(r['url'])
    else:
        rp=f'/home/user/eisatopon-next/blog-tools/removed-posts/{pid}.json'
        if not os.path.exists(rp): json.dump(cur,open(rp,'w'),ensure_ascii=False)
        print(pid,'DRAFT',cur['title'][:50],cur['status'])
        if mode=='apply' and cur['status']=='LIVE': print(' ->',bl.revert(pid).get('status'))
json.dump(urls,open(f'{D}/urls.json','w'))
