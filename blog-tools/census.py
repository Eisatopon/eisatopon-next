import json,urllib.request,urllib.parse,re,html,time,sys
B='https://www.googleapis.com/blogger/v3/blogs/7136655045781905113/posts'
H={'Authorization':'Bearer dummy'}
tok=None;n=0;out=open('census.jsonl','w')
while True:
    p={'maxResults':'500','fetchBodies':'true','status':'live','fields':'nextPageToken,items(id,url,title,published,labels,content)'}
    if tok:p['pageToken']=tok
    for a in range(5):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(B+'?'+urllib.parse.urlencode(p),headers=H),timeout=120));break
        except Exception as e:
            print('retry',str(e)[:80],flush=True);time.sleep(5*(a+1))
    else: sys.exit('fail')
    for it in d.get('items',[]):
        c=it.get('content','')
        t=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',c,flags=re.S|re.I)
        t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t).strip()
        links=re.findall(r'<a[^>]+href="([^"]+)"',c)
        ext=[l for l in links if 'eisatopon' not in l and 'blogger.googleusercontent' not in l and 'bp.blogspot' not in l]
        out.write(json.dumps(dict(id=it['id'],url=it['url'],title=it.get('title',''),y=it['published'][:4],lab=it.get('labels',[]),
            tl=len(t),w=len(t.split()),img=len(re.findall(r'<img',c,flags=re.I)),ext=len(ext),
            ifr=len(re.findall(r'<iframe|<embed|<object',c,flags=re.I)),pdf=len([l for l in links if '.pdf' in l.lower() or 'drive.google' in l or 'scribd' in l or 'docs.google' in l]),
            short='eis-short' in c,math=c.count('$')>=2 or 'latex' in c.lower(),sol=bool(re.search(r'Λύση|Απάντηση|λύση',t)),head=t[:160]),ensure_ascii=False)+'\n')
        n+=1
    tok=d.get('nextPageToken');print(n,flush=True)
    if not tok:break
