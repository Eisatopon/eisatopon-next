"""labelleft.py <out.json>: list all live posts, save id/title/labels/reviewed, print unreviewed counts per label."""
import sys,json,collections
sys.path.insert(0,'.');import bl
R=[];tok=None
while True:
    q=dict(status='LIVE',maxResults=500,fetchBodies='true',view='ADMIN',fields='nextPageToken,items(id,title,labels,published,content)')
    if tok:q['pageToken']=tok
    r=bl.lst(**q)
    for p in r.get('items',[]): R.append(dict(id=p['id'],t=p['title'],lab=p.get('labels',[]),y=p['published'][:10],rev='eis-meta' in p['content'] or 'eis-v2' in p['content']))
    tok=r.get('nextPageToken')
    if not tok: break
json.dump(R,open(sys.argv[1],'w'),ensure_ascii=False)
n=collections.Counter();a=collections.Counter()
for p in R:
    for l in p['lab'] or ['(χωρίς ετικέτα)']:
        a[l]+=1;n[l]+=not p['rev']
print('live',len(R),'unreviewed',sum(not p['rev'] for p in R))
for l,c in n.most_common(28): print(c,'/',a[l],l)
print('ΜΔ:',n['Μαθηματικοί διαγωνισμοί'],'/',a['Μαθηματικοί διαγωνισμοί'],[(p['id'],p['t'][:60],p['y']) for p in R if not p['rev'] and 'Μαθηματικοί διαγωνισμοί' in p['lab']][:20])
