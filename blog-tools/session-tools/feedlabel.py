# feedlabel.py "<ετικέτα>" <έξοδος.json>: ζωντανές αναρτήσεις ετικέτας από το δημόσιο feed, στη μορφή του API (χωρίς token)
import sys,json,urllib.request,urllib.parse,time
L={};s=1;tot=1
while s<=tot:
    u='https://www.eisatopon.gr/feeds/posts/default/-/'+urllib.parse.quote(sys.argv[1])+f'?alt=json&max-results=100&start-index={s}&orderby=published'
    for k in range(4):
        try:d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=60))['feed'];break
        except Exception as e:time.sleep(2+2*k)
    tot=int(d['openSearch$totalResults']['$t']);E=d.get('entry',[])
    if not E:break
    for e in E:
        i=e['id']['$t'].split('-')[-1];L[i]=dict(kind='blogger#post',id=i,status='LIVE',published=e['published']['$t'],updated=e['updated']['$t'],url=next(l['href'] for l in e['link'] if l['rel']=='alternate'),title=e['title']['$t'],content=e.get('content',{}).get('$t',''),labels=[c['term'] for c in e.get('category',[])],replies={'totalItems':e.get('thr$total',{}).get('$t','0')})
    s+=len(E)
json.dump(list(L.values()),open(sys.argv[2],'w'),ensure_ascii=False);print(len(L),'από',tot)
